//! Who was connected, when, for how long, with or without control (step T5), the OS's side. The form of the answer:
//! `telecomanda/PROTOCOL.md` §11.
//!
//! [`Log`] keeps the last sessions and what the sign on the OS's screen must say ([`Log::sign`]). Every change gives the
//! lines to add at the end of one text file; [`Log::read`] makes the list again from it, also when the power went off in
//! the middle of a line. The page may ask for the list and may give its own name, once in a session; it cannot change or
//! delete anything.
//!
//! The time comes from the OS with each call, in seconds since 1970 (UTC). A clock that goes back only shortens a session.
//!
//! `no_std` + `alloc`, no dependencies, no `unsafe`, no panic on any name, file or time.

#![no_std]
#![forbid(unsafe_code)]

extern crate alloc;

use alloc::collections::VecDeque;
use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;
use core::fmt::Write;

/// Sessions kept; the oldest go first.
pub const MAX_SESSIONS: usize = 80;
/// Groups of refused keys kept, apart from the sessions: whoever tries keys cannot push the sessions out of the list.
pub const MAX_REFUSED: usize = 20;
/// The longest name, in characters.
pub const MAX_NAME: usize = 40;
/// Refused keys nearer than this to one another are one group, in seconds.
const GROUP: u64 = 3600;
/// In a group, the file gets a line at most this often, in seconds.
const OFTEN: u64 = 60;
/// Ends a line cut by the power: it does not count (no name can hold this character).
const TORN: &str = "\u{1}\n";

/// How a session ended.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum End {
    /// The user closed it from the page (`gata`).
    User,
    /// The link fell, or the page was silent for too long.
    Lost,
    /// Someone at the computer stopped it.
    Stopped,
    /// The OS went off with the session open; found at the next start. How long it lasted is only "at least".
    Power,
}

#[derive(Clone, Debug, PartialEq, Eq)]
struct Session {
    from: u64,
    /// The last moment known to be in it.
    to: u64,
    control: u64,
    control_from: Option<u64>,
    /// `None` = it goes on.
    end: Option<End>,
    name: String,
}

#[derive(Clone, Debug, PartialEq, Eq)]
struct Refused {
    from: u64,
    to: u64,
    count: u64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
enum Entry {
    Session(Session),
    Refused(Refused),
}

/// What the OS's screen shows while a page is connected.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Sign {
    pub control: bool,
    /// "telefon privește de 3 min", "telefon are controlul de 3 min".
    pub text: String,
}

#[derive(Default)]
pub struct Log {
    /// The oldest first.
    entries: VecDeque<Entry>,
    /// Refused keys not yet in the file.
    waiting: Option<Refused>,
    written: Option<u64>,
    /// Lines in the file now.
    lines: usize,
    /// The file ends in the middle of a line: the next one must not be glued to it, nor make it look whole.
    torn: bool,
}

/// A name as it may be shown on a screen: nothing invisible, nothing that turns the text around, at most [`MAX_NAME`].
pub fn clean(name: &str) -> String {
    let hidden = |c: char| {
        c.is_control()
            || matches!(c, '\u{ad}' | '\u{34f}' | '\u{61c}' | '\u{115f}' | '\u{1160}' | '\u{17b4}' | '\u{17b5}' | '\u{180b}'..='\u{180f}'
                | '\u{200b}'..='\u{200f}' | '\u{2028}'..='\u{202e}' | '\u{2060}'..='\u{206f}' | '\u{2800}' | '\u{3164}' | '\u{fe00}'..='\u{fe0f}'
                | '\u{feff}' | '\u{ffa0}' | '\u{fff0}'..='\u{fffd}' | '\u{1d173}'..='\u{1d17a}' | '\u{e0000}'..='\u{e0fff}')
    };
    let mut out = String::new();
    let mut n = 0;
    for word in name.split(char::is_whitespace) {
        let mut letters = word.chars().filter(|&c| !hidden(c)).peekable();
        if letters.peek().is_none() {
            continue;
        }
        if n > 0 && n + 1 < MAX_NAME {
            out.push(' ');
            n += 1;
        }
        for c in letters {
            if n >= MAX_NAME {
                return out;
            }
            out.push(c);
            n += 1;
        }
        if n + 1 >= MAX_NAME {
            break;
        }
    }
    out
}

fn numbers<const N: usize>(rest: &str) -> Option<[u64; N]> {
    let mut out = [0; N];
    let mut parts = rest.split(' ');
    for o in &mut out {
        *o = parts.next()?.parse().ok()?;
    }
    parts.next().is_none().then_some(out)
}

impl Session {
    fn control_now(&self, now: u64) -> u64 {
        // Control for less than a second is still control.
        self.control.saturating_add(self.control_from.map_or(0, |c| now.saturating_sub(c).max(1)))
    }

    fn close(&mut self, now: u64, end: End) {
        self.to = self.to.max(now);
        self.control = self.control_now(now);
        self.control_from = None;
        self.end = Some(end);
    }
}

impl Log {
    pub fn new() -> Log {
        Log::default()
    }

    /// Makes the list again from the file. Lines that make no sense are passed over; a session without an end is one the
    /// power cut ([`End::Power`]).
    pub fn read(file: &str) -> Log {
        let mut log = Log::new();
        for line in file.split_inclusive('\n') {
            log.lines += 1;
            // Without its end it was cut by the power: what it says may be only half.
            match line.strip_suffix('\n') {
                Some(line) if line.ends_with('\u{1}') => {}
                Some(line) => drop(log.line(line)),
                None => log.torn = true,
            }
        }
        log.power();
        log
    }

    fn line(&mut self, line: &str) -> Option<()> {
        let (kind, rest) = line.split_once(' ')?;
        match kind {
            "+" => {
                let [now] = numbers(rest)?;
                self.power();
                self.open(now);
            }
            "n" => {
                let name = clean(rest);
                let s = self.current()?;
                if s.name.is_empty() {
                    s.name = name;
                }
            }
            "c" => {
                let [now] = numbers(rest)?;
                self.set_control(now, true)?;
            }
            "v" => {
                let [now] = numbers(rest)?;
                self.set_control(now, false)?;
            }
            "-" => {
                let (how, now) = rest.split_once(' ')?;
                let end = [End::User, End::Lost, End::Stopped, End::Power].into_iter().find(|&e| word(Some(e)) == how)?;
                let [now] = numbers(now)?;
                self.current()?.close(now, end);
            }
            // A whole session, as `whole` writes the ended ones.
            "s" => {
                let mut parts = rest.splitn(5, ' ');
                let mut next = || parts.next();
                let from: u64 = next()?.parse().ok()?;
                let long: u64 = next()?.parse().ok()?;
                let control = next()?.parse().ok()?;
                let how = next()?;
                let end = [End::User, End::Lost, End::Stopped, End::Power].into_iter().find(|&e| word(Some(e)) == how)?;
                let name = clean(next()?);
                self.power();
                self.push(Entry::Session(Session { from, to: from.saturating_add(long), control, control_from: None, end: Some(end), name }));
            }
            "x" => {
                let [from, to, count] = numbers(rest)?;
                self.group(Refused { from, to, count });
            }
            _ => {}
        }
        Some(())
    }

    fn current(&mut self) -> Option<&mut Session> {
        self.entries.iter_mut().rev().find_map(|e| match e {
            Entry::Session(s) => Some(s),
            Entry::Refused(_) => None,
        }).filter(|s| s.end.is_none())
    }

    fn power(&mut self) {
        if let Some(s) = self.current() {
            let last = s.to;
            s.close(last, End::Power);
        }
    }

    fn open(&mut self, now: u64) {
        self.push(Entry::Session(Session { from: now, to: now, control: 0, control_from: None, end: None, name: String::new() }));
    }

    fn set_control(&mut self, now: u64, on: bool) -> Option<()> {
        let s = self.current().filter(|s| s.control_from.is_some() != on)?;
        s.to = s.to.max(now);
        s.control = s.control_now(now);
        s.control_from = on.then_some(now);
        Some(())
    }

    fn push(&mut self, e: Entry) {
        let session = matches!(e, Entry::Session(_));
        self.entries.push_back(e);
        let same = |e: &Entry| matches!(e, Entry::Session(_)) == session;
        if self.entries.iter().filter(|e| same(e)).count() > if session { MAX_SESSIONS } else { MAX_REFUSED }
            && let Some(oldest) = self.entries.iter().position(same)
        {
            self.entries.remove(oldest);
        }
    }

    fn group(&mut self, new: Refused) {
        if let Some(Entry::Refused(r)) = self.entries.back_mut()
            && new.from.saturating_sub(r.to) < GROUP
        {
            r.to = r.to.max(new.to);
            r.count = r.count.saturating_add(new.count);
            return;
        }
        self.push(Entry::Refused(new));
    }

    /// The refused keys that wait, then `line`.
    fn add(&mut self, line: &str) -> String {
        let mut out = String::new();
        if core::mem::take(&mut self.torn) {
            out.push_str(TORN);
        }
        if let Some(r) = self.waiting.take() {
            let _ = writeln!(out, "x {} {} {}", r.from, r.to, r.count);
            self.written = Some(r.to);
            self.lines += 1;
        }
        if !line.is_empty() {
            let _ = writeln!(out, "{line}");
            self.lines += 1;
        }
        out
    }

    // ----- What happens. Each gives the text to add at the end of the file (`None` = nothing). -----

    /// A page with the right key is connected.
    pub fn begin(&mut self, now: u64) -> String {
        self.power(); // the OS has one place: a session still open was forgotten
        self.open(now);
        self.add(&format!("+ {now}"))
    }

    /// The page says its name (`nume …`). Only the first one in a session counts.
    pub fn name(&mut self, name: &str) -> Option<String> {
        let name = clean(name);
        let s = self.current().filter(|s| s.name.is_empty() && !name.is_empty())?;
        s.name.clone_from(&name);
        Some(self.add(&format!("n {name}")))
    }

    /// Control given (`true`) or taken back.
    pub fn control(&mut self, now: u64, on: bool) -> Option<String> {
        self.set_control(now, on)?;
        Some(self.add(&format!("{} {now}", if on { 'c' } else { 'v' })))
    }

    pub fn end(&mut self, now: u64, how: End) -> Option<String> {
        self.current()?.close(now, how);
        Some(self.add(&format!("- {} {now}", word(Some(how)))))
    }

    /// Someone tried with a wrong key. Many of them do not fill the file: the first one is written, then what gathered,
    /// once a minute.
    pub fn refused(&mut self, now: u64) -> Option<String> {
        self.group(Refused { from: now, to: now, count: 1 });
        let w = self.waiting.get_or_insert(Refused { from: now, to: now, count: 0 });
        w.to = w.to.max(now);
        w.count = w.count.saturating_add(1);
        // `abs_diff`: after a clock put back, too.
        self.written.is_none_or(|t| now.abs_diff(t) >= OFTEN).then(|| self.add(""))
    }

    /// Has the file grown enough to be written again from [`Log::whole`]? Worth asking at the start of the OS and after an end.
    pub fn long(&self) -> bool {
        self.lines > 4 * (MAX_SESSIONS + MAX_REFUSED)
    }

    /// The whole file, as short as it can be. In its place only once it is written whole beside the old one.
    pub fn whole(&mut self) -> String {
        (self.waiting, self.torn) = (None, false);
        let mut out = String::new();
        for e in &self.entries {
            let _ = match e {
                Entry::Session(s) if s.end.is_none() => {
                    let _ = writeln!(out, "+ {}", s.from);
                    if !s.name.is_empty() {
                        let _ = writeln!(out, "n {}", s.name);
                    }
                    s.control_from.map_or(Ok(()), |c| writeln!(out, "c {c}"))
                }
                Entry::Session(s) => writeln!(out, "s {}", fields(s, s.to)),
                Entry::Refused(r) => writeln!(out, "x {} {} {}", r.from, r.to, r.count),
            };
        }
        self.lines = out.lines().count();
        out
    }

    // ----- What is asked -----

    /// The answer to `legari`: the newest first.
    pub fn message(&self, now: u64) -> Vec<u8> {
        let mut out = format!("LEG {now}\n");
        for e in self.entries.iter().rev() {
            let _ = match e {
                Entry::Session(s) => writeln!(out, "s {}", fields(s, if s.end.is_none() { now } else { s.to })),
                Entry::Refused(r) => writeln!(out, "x {} {} {}", r.from, r.to, r.count),
            };
        }
        out.into_bytes()
    }

    /// What the screen of the OS shows now; `None` = nobody is connected.
    pub fn sign(&self, now: u64) -> Option<Sign> {
        let s = self.entries.iter().rev().find_map(|e| match e {
            Entry::Session(s) => Some(s),
            Entry::Refused(_) => None,
        }).filter(|s| s.end.is_none())?;
        let name = if s.name.is_empty() { "cineva" } else { &s.name };
        let (what, from) = s.control_from.map_or(("privește", s.from), |c| ("are controlul", c));
        let text = match now.saturating_sub(from) / 60 {
            0 => format!("{name} {what}"),
            m if m < 60 => format!("{name} {what} de {m} min"),
            m => format!("{name} {what} de {} h {} min", m / 60, m % 60),
        };
        Some(Sign { control: s.control_from.is_some(), text })
    }
}

/// `<from> <seconds> <seconds with control> <how it ended> <name>`
fn fields(s: &Session, to: u64) -> String {
    let (name, how) = (&s.name, word(s.end));
    format!("{} {} {} {how} {name}", s.from, to.saturating_sub(s.from), s.control_now(to))
}

fn word(end: Option<End>) -> &'static str {
    match end {
        None => "acum",
        Some(End::User) => "om",
        Some(End::Lost) => "cazut",
        Some(End::Stopped) => "oprit",
        Some(End::Power) => "pana",
    }
}
