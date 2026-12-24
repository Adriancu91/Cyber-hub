//! The paired devices: each with its own key, its name and what it may do.
//!
//! The file, a line each, written whole every time ([`Devices::whole`]: a new file, then renamed over the old one):
//! ```text
//! telecomanda-aparate 1 <the next number>
//! a <number> <paired at> <last session, 0 = none> <v = looks, c = control too> <64 hex digits> <name>
//! ```
//! A line that is not exactly so, or has no end, is left out: it never becomes a device with other rights.
//! The times are seconds since 1970 (UTC).

use crate::Key;
use alloc::format;
use alloc::string::{String, ToString};
use alloc::vec::Vec;
use cyber_telecomanda_legari::clean;
use core::fmt::Write;

/// At most this many; every one of them is a key to try at the greeting.
pub const MAX: usize = 8;
const HEAD: &str = "telecomanda-aparate 1 ";
/// The time of the last session is written again only after this long, in seconds.
const OFTEN: u64 = 3600;

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Device {
    /// Never given again, also after the device is taken out.
    pub id: u32,
    pub name: String,
    pub added: u64,
    pub last: u64,
    /// May it ask for control? Only the real keyboard changes this.
    pub control: bool,
    pub key: Key,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Devices {
    all: Vec<Device>,
    next: u32,
}

impl Default for Devices {
    fn default() -> Devices {
        Devices { all: Vec::new(), next: 1 }
    }
}

impl Devices {
    pub fn new() -> Devices {
        Devices::default()
    }

    /// From the file, and how many of its lines were left out (more than 0: keep a copy of the file before writing it again).
    pub fn read(file: &str) -> (Devices, usize) {
        let mut d = Devices::new();
        let mut bad = 0;
        let mut head = None;
        for (i, line) in file.split_inclusive('\n').enumerate() {
            let whole = line.strip_suffix('\n');
            if i == 0 && let Some(n) = whole.and_then(|l| l.strip_prefix(HEAD)).and_then(number::<u32>) {
                head = Some(n);
                continue;
            }
            match whole.and_then(parse) {
                Some(new) if d.all.len() < MAX && d.all.iter().all(|o| o.id != new.id && o.key != new.key) => d.all.push(new),
                _ => bad += 1,
            }
        }
        if head.is_none() && !file.is_empty() && bad == 0 {
            bad = 1;
        }
        let after = d.all.iter().map(|o| o.id).max().unwrap_or(0).saturating_add(1);
        d.next = head.unwrap_or(1).max(after);
        (d, bad)
    }

    pub fn whole(&self) -> String {
        let mut out = format!("{HEAD}{}\n", self.next);
        for d in &self.all {
            let right = if d.control { 'c' } else { 'v' };
            let _ = writeln!(out, "a {} {} {} {right} {} {}", d.id, d.added, d.last, d.key.hex(), d.name);
        }
        out
    }

    pub fn all(&self) -> &[Device] {
        &self.all
    }

    pub fn get(&self, id: u32) -> Option<&Device> {
        self.all.iter().find(|d| d.id == id)
    }

    pub fn full(&self) -> bool {
        self.all.len() >= MAX || self.next == u32::MAX
    }

    /// A new device; `None` = there is no more room.
    pub(crate) fn add(&mut self, name: &str, control: bool, key: Key, now: u64) -> Option<u32> {
        if self.full() || self.all.iter().any(|d| d.key == key) {
            return None;
        }
        let id = self.next;
        self.next += 1;
        self.all.push(Device { id, name: named(name), added: now, last: 0, control, key });
        Some(id)
    }

    /// Takes a device out. Its session, if it has one now, is closed by the OS (`TXT OPRIT: aparatul a fost scos`).
    /// This may come from a signed command too: it only takes a right away.
    pub fn remove(&mut self, id: u32) -> Option<Device> {
        let i = self.all.iter().position(|d| d.id == id)?;
        Some(self.all.remove(i))
    }

    /// Gives or takes the right to ask for control. **Only from the real keyboard** when it gives. `true` = something changed.
    pub fn set_control(&mut self, id: u32, on: bool) -> bool {
        self.all.iter_mut().find(|d| d.id == id && d.control != on).map(|d| d.control = on).is_some()
    }

    /// The device has just connected. `true` = the file is worth writing again.
    pub fn used(&mut self, id: u32, now: u64) -> bool {
        let Some(d) = self.all.iter_mut().find(|d| d.id == id) else { return false };
        let old = d.last;
        d.last = now;
        old == 0 || now.abs_diff(old) >= OFTEN
    }

    /// The text of `telecomanda aparate`; never a key. `date` writes a time as the OS writes it elsewhere;
    /// `old` = the key from the file still opens the remote control; `here` = the device connected now.
    pub fn list(&self, old: bool, here: Option<u32>, date: impl Fn(u64) -> String) -> String {
        let mut out = String::new();
        for d in &self.all {
            let last = match d.last {
                _ if here == Some(d.id) => "legat acum".to_string(),
                0 => "nelegat inca".to_string(),
                t => format!("ultima data {}", date(t)),
            };
            let right = if d.control { "si control" } else { "doar vedere" };
            let _ = writeln!(out, "{:>3}  {}  ({right}; adaugat {}; {last})", d.id, d.name, date(d.added));
        }
        if old {
            out.push_str("  -  cheia veche, din fisier\n");
        }
        if out.is_empty() {
            out.push_str("niciun aparat; adaugi unul cu: telecomanda adauga\n");
        }
        out
    }
}

/// A name fit for the screen and for the file; a device without one still has to be called something.
pub(crate) fn named(name: &str) -> String {
    let n = clean(name);
    if n.is_empty() { "aparat".into() } else { n }
}

/// Only digits, without a sign or zeros in front: one number has one form.
fn number<T: core::str::FromStr + ToString>(s: &str) -> Option<T> {
    let n: T = s.parse().ok()?;
    (n.to_string() == s).then_some(n)
}

fn parse(line: &str) -> Option<Device> {
    let mut f = line.splitn(7, ' ');
    if f.next()? != "a" {
        return None;
    }
    let (id, added, last) = (number(f.next()?)?, number(f.next()?)?, number(f.next()?)?);
    let control = match f.next()? {
        "c" => true,
        "v" => false,
        _ => return None,
    };
    let key = Key::from_hex(f.next()?)?;
    let name = f.next()?;
    (id > 0 && id < u32::MAX && !name.is_empty() && clean(name) == name).then(|| Device { id, name: name.into(), added, last, control, key })
}
