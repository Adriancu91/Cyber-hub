//! When control may be given (`IMPERECHERE.md` §4), and when it ends by itself.
//!
//! What counts is what the OS does now, not what is on the stick. The answer "no" always says why, and until when if that
//! is known. How control is then started stays as it is today.

use alloc::format;
use alloc::string::String;

/// The GPU must have been free for this long, in seconds, so that a pause between two rows is not taken for the end.
pub const REST: u64 = 60;
/// Without a key or a click for this long, control ends, in seconds.
pub const IDLE: u64 = 300;
/// From "work wants to start" to the end of control, in seconds.
pub const NOTICE: u64 = 60;

/// What the OS does now.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Work {
    /// Is there an automatic list on the stick?
    pub list: bool,
    /// The row that runs now and how many there are.
    pub row: Option<(u32, u32)>,
    /// Rows of the list and of the queue still to be done, without the one that runs.
    pub left: u32,
    /// For how many seconds the GPU has done nothing; `None` = it works.
    pub free: Option<u64>,
}

/// Whose key opened the session.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Who {
    /// The key from the file, of today.
    Old,
    /// A paired device: may it ask for control?
    Device { control: bool },
}

/// The text of a refusal goes after `TXT CONTROL REFUZAT: `.
pub fn may(who: Who, w: &Work) -> Result<(), String> {
    if let Some((n, of)) = w.row {
        return Err(format!("lista lucreaza, randul {n} din {of}"));
    }
    let Some(free) = w.free else { return Err("placa video lucreaza".into()) };
    if who == (Who::Device { control: false }) {
        return Err("aparatul acesta are voie doar sa priveasca".into());
    }
    if !w.list {
        return Ok(()); // as today
    }
    if w.left > 0 {
        return Err(format!("lista nu e gata: mai sunt {} randuri", w.left));
    }
    if free < REST {
        return Err(format!("placa e libera abia de {free} s; mai incearca peste {} s", REST - free));
    }
    if who == Who::Old {
        return Err("cu lista pe stick, doar un aparat imperecheat cu drept de control".into());
    }
    Ok(())
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Step {
    Stay,
    /// Say it once: control ends in this many seconds, because work wants to start.
    Notice(u64),
    /// The work that wanted to start is gone.
    NoLonger,
    /// Take control back now; the text goes after `TXT CONTROL OPRIT: `.
    End(&'static str),
}

/// Watches one session that has control. While it exists, the list and the queue start nothing.
#[derive(Clone, Copy, Debug)]
pub struct Keeper {
    last: u64,
    notice: Option<u64>,
}

impl Keeper {
    /// Control was just given; the times are seconds that never go back.
    pub fn new(now: u64) -> Keeper {
        Keeper { last: now, notice: None }
    }

    /// A key, a click, a move of the mouse, a text or a file came from the page.
    pub fn input(&mut self, now: u64) {
        self.last = self.last.max(now);
    }

    /// Once a second or so. `wants` = the list or the queue has something to start; `busy` = the GPU works already,
    /// whatever started it.
    pub fn step(&mut self, now: u64, wants: bool, busy: bool) -> Step {
        if busy {
            return Step::End("placa video lucreaza");
        }
        match self.notice {
            Some(at) if wants && now >= at => return Step::End("porneste lucrul pe placa"),
            Some(_) if !wants => {
                self.notice = None;
                return Step::NoLonger;
            }
            None if wants => {
                self.notice = Some(now.saturating_add(NOTICE));
                return Step::Notice(NOTICE);
            }
            _ => {}
        }
        if now.saturating_sub(self.last) >= IDLE {
            return Step::End("5 minute fara nicio tasta si niciun clic");
        }
        Step::Stay
    }

    /// Somebody pressed a key at the computer: it is theirs again.
    pub fn at_the_computer(&self) -> Step {
        Step::End("cineva scrie la calculator")
    }
}
