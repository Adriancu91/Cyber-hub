//! The paired devices and the pairing of the stand-in OS, with `../../imperechere`.
//!
//! `--tastatura FILE`: the lines added to it are pressed "at the computer", the only place where a device may be added:
//! `adauga` (a new code), `enter`, `c`, `esc`, `scoate N`, `control N da`, `control N nu`.
//! `--lucru FILE`: one line, `<list on the stick: da|nu> <row, of: N/M or -> <rows left> <seconds the GPU has been free, or ->`;
//! read again at every look. Without it, control is given as today.

use crate::{Args, Numbers, Out, clock, cripto, random};
use cyber_telecomanda_imperechere as pair;
use pair::{Answer, Devices, Pairing, State, Who, Work};
use std::sync::mpsc::{Receiver, RecvTimeoutError};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant};

pub struct Desk {
    devices: Devices,
    file: Option<String>,
    pairing: Option<Pairing>,
    address: String,
    /// What the phone in the pairing session must hear.
    say: Vec<String>,
    begun: Instant,
    hurry: u64,
    /// The control code: see `cod.rs`.
    pub code: crate::cod::Code,
}

pub type Shared = Arc<Mutex<Desk>>;

#[derive(Clone, Copy, PartialEq, Eq)]
pub enum Whose {
    Old,
    Device(u32),
    Pairing,
}

impl Desk {
    fn now(&self) -> u64 {
        self.begun.elapsed().as_millis() as u64 * self.hurry
    }

    fn new_code(&mut self) {
        let p = Pairing::new(&random().unwrap(), cripto::hmac, self.now());
        println!("os-de-proba: cod {}", p.code().unwrap().text());
        if let Some(q) = p.square(&self.address) {
            let rows: Vec<String> = (0..q.side()).map(|y| (0..q.side()).map(|x| if q.dark(x, y) { '1' } else { '0' }).collect()).collect();
            println!("os-de-proba: patrat {}", rows.join("/"));
        }
        self.pairing = Some(p);
    }

    /// The new file whole, then in the place of the old one.
    fn write(&self) -> bool {
        self.file.as_ref().is_some_and(|f| {
            let new = format!("{f}.nou");
            std::fs::write(&new, self.devices.whole()).and_then(|()| std::fs::rename(&new, f)).is_ok()
        })
    }

    fn pressed(&mut self, line: &str) {
        let f: Vec<&str> = line.split(' ').collect();
        let id = f.get(1).and_then(|v| v.parse().ok()).unwrap_or(0);
        match f[0] {
            "adauga" => self.new_code(),
            "enter" => self.answer(Answer::Look),
            "c" => self.answer(Answer::Control),
            "esc" => self.answer(Answer::No),
            "scoate" => {
                self.devices.remove(id);
                self.write();
            }
            "control" => {
                self.devices.set_control(id, f.get(2) == Some(&"da"));
                self.write();
            }
            "cod" => self.code.pressed(line.split_once(' ').map_or("", |l| l.1)),
            _ => {}
        }
    }

    fn answer(&mut self, a: Answer) {
        let now = self.now();
        let Some(p) = &mut self.pairing else { return };
        let added = p.answer(now, a, &mut self.devices, clock());
        let ok = added.is_some() && self.write();
        let p = self.pairing.as_mut().unwrap();
        self.say.extend(if added.is_some() { p.saved(ok, &mut self.devices) } else { p.refusal() });
    }
}

pub fn start(a: &Args) -> Shared {
    let old = a.devices.as_ref().and_then(|f| std::fs::read_to_string(f).ok()).unwrap_or_default();
    let mut desk = Desk {
        devices: Devices::read(&old).0,
        file: a.devices.clone(),
        pairing: None,
        address: a.pair.clone().unwrap_or_default(),
        say: Vec::new(),
        begun: Instant::now(),
        hurry: a.hurry,
        code: crate::cod::Code::open(a.code.clone()),
    };
    if a.pair.is_some() {
        desk.new_code();
    }
    let desk = Arc::new(Mutex::new(desk));
    let (keyboard, shared) = (a.keyboard.clone(), desk.clone());
    std::thread::spawn(move || {
        let (mut done, mut said) = (0, String::new());
        loop {
            std::thread::sleep(Duration::from_millis(15));
            let lines = keyboard.as_ref().and_then(|f| std::fs::read_to_string(f).ok()).unwrap_or_default();
            let mut d = shared.lock().unwrap();
            for l in lines.split_inclusive('\n').skip(done).filter(|l| l.ends_with('\n')) {
                done += 1;
                d.pressed(l.trim());
            }
            let now = d.now();
            let window = d.pairing.as_mut().map(|p| {
                p.tick(now);
                p.window(now, None)[0].clone()
            });
            // The code itself was printed already; the seconds would fill the terminal.
            if let Some(w) = window.filter(|w| *w != said && !w.starts_with("Codul")) {
                println!("os-de-proba: monitor: {w}");
                said = w;
            }
        }
    });
    desk
}

/// The keys to try at the greeting, after the one from the file.
pub fn keys(desk: &Shared) -> Vec<(Whose, Vec<u8>)> {
    let mut d = desk.lock().unwrap();
    let now = d.now();
    let mut out: Vec<_> = d.devices.all().iter().map(|o| (Whose::Device(o.id), o.key.hex().into_bytes())).collect();
    out.extend(d.pairing.as_mut().and_then(|p| p.key(now)).map(|k| (Whose::Pairing, k.hex().into_bytes())));
    out
}

/// The greeting was made with this one's key.
pub fn good(desk: &Shared, who: Whose, from_page: &[u8; 32], to_page: &[u8; 32]) -> bool {
    let mut d = desk.lock().unwrap();
    let now = d.now();
    match who {
        Whose::Old => true,
        Whose::Device(id) => {
            if d.devices.used(id, clock()) {
                d.write();
            }
            true
        }
        Whose::Pairing => d.pairing.as_mut().is_some_and(|p| p.opened(now, cripto::hmac, from_page, to_page)),
    }
}

pub fn missed(desk: &Shared) {
    let mut d = desk.lock().unwrap();
    let now = d.now();
    if let Some(p) = &mut d.pairing {
        p.missed(now);
    }
}

pub fn name(desk: &Shared, who: Whose) -> Option<String> {
    let Whose::Device(id) = who else { return None };
    desk.lock().unwrap().devices.get(id).map(|d| d.name.clone())
}

/// Taken out while it was connected.
pub fn gone(desk: &Shared, who: Whose) -> bool {
    matches!(who, Whose::Device(id) if desk.lock().unwrap().devices.get(id).is_none())
}

pub fn seconds(desk: &Shared) -> u64 {
    desk.lock().unwrap().now() / 1000
}

pub fn work(file: &Option<String>) -> Work {
    let text = file.as_ref().and_then(|f| std::fs::read_to_string(f).ok()).unwrap_or_default();
    let f: Vec<&str> = text.split_whitespace().collect();
    let [list, row, left, free] = f[..] else { return Work { free: Some(u64::MAX), ..Work::default() } };
    let row = row.split_once('/').and_then(|(n, of)| Some((n.parse().ok()?, of.parse().ok()?)));
    Work { list: list == "da", row, left: left.parse().unwrap_or(0), free: free.parse().ok() }
}

pub fn may(desk: &Shared, who: Whose, file: &Option<String>) -> Result<(), String> {
    let who = match who {
        Whose::Device(id) => Who::Device { control: desk.lock().unwrap().devices.get(id).is_some_and(|d| d.control) },
        _ => Who::Old,
    };
    pair::control::may(who, &work(file))
}

/// The session opened with the code: no picture, no mouse, nothing but the pairing.
pub fn session(desk: &Shared, out: &mut Out, rows: &Receiver<(Instant, String)>) -> Numbers {
    let mut n = Numbers::default();
    out.text("IMPERECHERE");
    let mut last = None;
    loop {
        match rows.recv_timeout(Duration::from_millis(15)) {
            Ok((_, line)) if line == "gata" => break,
            Ok((_, line)) => {
                n.rows.push(line.clone());
                let mut d = desk.lock().unwrap();
                let now = d.now();
                let back = d.pairing.as_mut().map(|p| p.row(now, &line));
                drop(d);
                back.into_iter().for_each(|m| out.message(m.as_bytes()));
            }
            Err(RecvTimeoutError::Timeout) => {}
            Err(RecvTimeoutError::Disconnected) => break,
        }
        let mut d = desk.lock().unwrap();
        d.say.drain(..).for_each(|m| out.message(m.as_bytes()));
        let over = d.pairing.as_ref().is_none_or(|p| matches!(p.state(), State::Paired { .. } | State::Dead(_)));
        if over && last.is_none() {
            // What died of its age has not been said yet.
            if let Some(m) = d.pairing.as_ref().and_then(Pairing::refusal) {
                out.message(m.as_bytes());
            }
            last = Some(Instant::now());
        }
        // The page says `gata`; one that does not is not waited for.
        if last.is_some_and(|t: Instant| t.elapsed() > Duration::from_secs(1)) {
            break;
        }
    }
    let mut d = desk.lock().unwrap();
    if let Some(p) = &mut d.pairing {
        p.left_by_phone();
    }
    n.facts.push("imperechere".into());
    n
}
