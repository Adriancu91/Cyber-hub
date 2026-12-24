//! One pairing: the code on the screen, the phone that comes with it, Enter at the real keyboard.
//!
//! ```text
//! Waiting --opened--> Opened --row `impereche`--> Asking --answer--> Saving --saved--> Paired
//!    any of them --time, 3 wrong keys, Esc, the link fell--> Dead
//! ```
//! The OS keeps at most one of these at a time. The clock is in milliseconds and never goes back (since the start of the
//! OS). [`Pairing::answer`] and [`Pairing::cancel`] are only for keys **of the real keyboard**.

use crate::{Code, Devices, Hmac, Key, Qr, devices::named};
use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

/// How long a code lives, ms.
pub const LIFE: u64 = 300_000;
/// Wrong keys at the greeting, from anyone, until the code dies.
pub const MISSES: u32 = 3;
/// Whoever came with the code has at least this long to be answered, ms.
pub const ANSWER: u64 = 60_000;
/// Enter does not count right after the question appeared: it was meant for something else, ms.
pub const TOO_SOON: u64 = 700;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Dead {
    Late,
    Misses,
    /// Esc, or "no" to the question.
    No,
    /// The phone went away before the answer.
    Left,
    /// The list of the devices could not be written, or is full.
    NotSaved,
}

impl Dead {
    pub fn why(self) -> &'static str {
        match self {
            Dead::Late => "codul a expirat",
            Dead::Misses => "prea multe incercari gresite; codul nu mai e bun",
            Dead::No => "refuzat de la calculator",
            Dead::Left => "aparatul a plecat inainte de raspuns; codul nu mai e bun",
            Dead::NotSaved => "OS-ul nu a putut tine minte aparatul",
        }
    }
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum State {
    /// The code is on the screen.
    Waiting,
    /// Somebody opened a session with it; the code is no longer good for anyone else.
    Opened,
    /// "`name`, `digits`. Do I connect it?"
    Asking { name: String, digits: String },
    /// Enter was pressed; the OS writes the list.
    Saving { id: u32 },
    Paired { id: u32, control: bool },
    Dead(Dead),
}

/// The three keys that answer the question.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Answer {
    /// Enter: it may look.
    Look,
    /// C: it may also ask for control.
    Control,
    /// Esc.
    No,
}

#[derive(Debug)]
pub struct Pairing {
    code: Code,
    key: Key,
    until: u64,
    asked: u64,
    misses: u32,
    device: Option<(Key, String)>,
    state: State,
}

impl Pairing {
    /// A new code; `random` from the OS's generator. Takes as long as [`crate::code::PASSES`] HMACs.
    pub fn new(random: &[u8; crate::code::LEN], hmac: Hmac, now: u64) -> Pairing {
        let code = Code::new(random);
        let key = code.key(hmac);
        Pairing { code, key, until: now.saturating_add(LIFE), asked: 0, misses: 0, device: None, state: State::Waiting }
    }

    pub fn state(&self) -> &State {
        &self.state
    }

    /// The code, for the screen: only while it is good.
    pub fn code(&self) -> Option<&Code> {
        (self.state == State::Waiting).then_some(&self.code)
    }

    /// The key to try at the greeting, after the devices' own: only while the code is good.
    pub fn key(&mut self, now: u64) -> Option<&Key> {
        self.tick(now);
        (self.state == State::Waiting).then_some(&self.key)
    }

    /// The square to scan: the page's address with the code behind `#`, which a browser never sends to anyone.
    /// `None` = the address is too long, or the code is gone: only the characters are shown.
    pub fn square(&self, page: &str) -> Option<Qr> {
        Qr::new(format!("{page}#cod={}", self.code()?.plain()).as_bytes())
    }

    /// Whole seconds left, for the screen.
    pub fn left(&self, now: u64) -> u64 {
        self.until.saturating_sub(now).div_ceil(1000)
    }

    /// Goes with the time; `true` = it has just died of it.
    pub fn tick(&mut self, now: u64) -> bool {
        let alive = matches!(self.state, State::Waiting | State::Opened | State::Asking { .. });
        if alive && now >= self.until {
            self.die(Dead::Late);
            return true;
        }
        false
    }

    fn die(&mut self, why: Dead) {
        self.state = State::Dead(why);
        self.device = None;
        self.key = Key([0; 32]);
        self.code = Code::new(&[0; crate::code::LEN]);
    }

    /// A greeting with a key that is none of the OS's.
    pub fn missed(&mut self, now: u64) {
        self.tick(now);
        if self.state == State::Waiting {
            self.misses += 1;
            if self.misses >= MISSES {
                self.die(Dead::Misses);
            }
        }
    }

    /// The greeting was made with [`Pairing::key`]. The two keys are the ones of the session's two directions.
    /// `false` = the code is no longer good: close the session as for a wrong key.
    pub fn opened(&mut self, now: u64, hmac: Hmac, page_to_os: &[u8; 32], os_to_page: &[u8; 32]) -> bool {
        self.tick(now);
        if self.state != State::Waiting {
            return false;
        }
        self.device = Some(Key::of_device(hmac, page_to_os, os_to_page));
        self.until = self.until.max(now.saturating_add(ANSWER));
        self.state = State::Opened;
        true
    }

    /// Any row of the pairing session; gives the message to send back. Only `impereche 1 <name>` does something, once.
    pub fn row(&mut self, now: u64, line: &str) -> String {
        self.tick(now);
        if let State::Dead(why) = self.state {
            return format!("IMP nu {}", why.why());
        }
        match (&self.state, &self.device, line.strip_prefix("impereche 1")) {
            (State::Opened, Some((_, digits)), Some(name)) if name.is_empty() || name.starts_with(' ') => {
                self.state = State::Asking { name: named(name), digits: digits.clone() };
                self.asked = now;
                "IMP asteapta".into()
            }
            _ => "TXT REFUZAT: aici se face doar imperecherea".into(),
        }
    }

    /// A key of the real keyboard. `Some(id)`: the device is in the list; the OS writes the list to its file, then calls
    /// [`Pairing::saved`]. `None`: nothing to write (it was "no", too soon, or there was no question).
    pub fn answer(&mut self, now: u64, answer: Answer, devices: &mut Devices, date: u64) -> Option<u32> {
        self.tick(now);
        if answer == Answer::No {
            self.cancel();
            return None;
        }
        let State::Asking { name, .. } = &self.state else { return None };
        if now < self.asked.saturating_add(TOO_SOON) {
            return None;
        }
        let (key, _) = self.device.take()?;
        match devices.add(name, answer == Answer::Control, key, date) {
            Some(id) => {
                self.state = State::Saving { id };
                Some(id)
            }
            None => {
                self.die(Dead::NotSaved);
                None
            }
        }
    }

    /// The list was written (`ok`) or not; gives the message for the phone, which keeps its key only after it.
    /// Not written = the device is taken out again.
    pub fn saved(&mut self, ok: bool, devices: &mut Devices) -> Option<String> {
        let State::Saving { id } = self.state else { return None };
        let control = devices.get(id).is_some_and(|d| d.control);
        if !ok {
            devices.remove(id);
            self.die(Dead::NotSaved);
            return self.refusal();
        }
        self.die(Dead::No); // forgets the code and the keys
        self.state = State::Paired { id, control };
        Some(format!("IMP gata {id} {}", u8::from(control)))
    }

    /// What the phone must hear when the pairing died while it was connected.
    pub fn refusal(&self) -> Option<String> {
        match self.state {
            State::Dead(why) => Some(format!("IMP nu {}", why.why())),
            _ => None,
        }
    }

    /// Esc, or the window with the code was closed.
    pub fn cancel(&mut self) {
        if matches!(self.state, State::Waiting | State::Opened | State::Asking { .. }) {
            self.die(Dead::No);
        }
    }

    /// The pairing session ended, whatever the reason. What is already in the list stays there.
    pub fn left_by_phone(&mut self) {
        if matches!(self.state, State::Opened | State::Asking { .. }) {
            self.die(Dead::Left);
        }
    }

    /// What the window on the OS's own screen says, line by line. `page` = the address, if the OS knows it.
    pub fn window(&self, now: u64, page: Option<&str>) -> Vec<String> {
        let mut out = Vec::new();
        match &self.state {
            State::Waiting => {
                let left = self.left(now);
                out.push(format!("Codul:  {}      mai tine {} min {:02} s", self.code.text(), left / 60, left % 60));
                if let Some(p) = page {
                    out.push(format!("Pagina: {p}"));
                }
                out.push("Spatiu = alt cod        Esc = renunt".into());
            }
            State::Opened => out.push("Un aparat a venit cu codul...".into()),
            State::Asking { name, digits } => {
                out.push(format!("{name}, {digits}. Il leg?"));
                out.push("Pe aparat trebuie sa fie acelasi numar.".into());
                out.push("Enter = doar vedere        C = si control        Esc = nu".into());
            }
            State::Saving { .. } => out.push("Tin minte aparatul...".into()),
            State::Paired { id, control } => {
                out.push(format!("Legat: aparatul {id}, {}.", if *control { "si control" } else { "doar vedere" }));
            }
            State::Dead(why) => out.push(format!("Nelegat: {}.", why.why())),
        }
        out
    }
}
