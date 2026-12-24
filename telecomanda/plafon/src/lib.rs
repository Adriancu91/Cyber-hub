//! How many frames the remote control may make while the GPU works (step T6), the OS's side. The form of the messages:
//! `telecomanda/PROTOCOL.md` §12.
//!
//! [`Guard`] stands between the OS's loop and the encoder: [`Guard::start`] says whether a frame may begin now,
//! [`Guard::done`] tells it how that went. While the GPU works there are at most [`LEVELS`]`[0]` frames in a second, and
//! the frames take at most half of one core.
//!
//! It also measures. The training says how long each step lasted ([`Guard::step`]); the steps that met a frame, and the ones
//! soon after a frame, are held against the ones far from any. When the remote control costs the training more than [`LIMIT`], twice one after the other,
//! it goes one level down; the last level is no frame at all, only a picture when somebody asks for one. After a while it
//! tries one level up again. A training that becomes slower by itself is not the remote control's fault: before each
//! verdict the steps far from frames are measured anew, with a short pause if the screen never rests.
//!
//! The time comes from the OS with each call, in microseconds, from the clock that only goes forward (since the start of the
//! OS, not the hour of the day). Nothing here touches the GPU or the training.
//!
//! `no_std` + `alloc`, no dependencies, no `unsafe`, no panic on any call in any order.

#![no_std]
#![forbid(unsafe_code)]

extern crate alloc;

use alloc::collections::VecDeque;
use alloc::format;
use alloc::vec::Vec;

/// Frames in a second while the GPU works, from the first level to the last; 0 = only a picture when asked.
pub const LEVELS: [u32; 4] = [10, 5, 2, 0];
/// What the remote control may cost the training, in thousandths. The plan says 10; two are kept in hand.
pub const LIMIT: u64 = 8;
/// A verdict looks at this many steps that met a frame...
const WITH: usize = 50;
/// ... or, when the screen changes rarely, at what met one in this many steps, if there are at least `FEW`.
const LONG: u32 = 400;
const FEW: usize = 10;
/// And at the last quiet steps: the ones that began this long after the last frame, so that nothing of it is left in them.
const QUIET: usize = 25;
const GAP: u64 = SECOND / 5;
/// After this many steps, those are too old.
const OLD: u32 = 2000;
/// The first steps of a training are not like the others.
const WARM: u32 = 10;
/// Frames remembered, to know which steps met one.
const FRAMES: usize = 32;

const SECOND: u64 = 1_000_000;
/// Between two pictures asked for, at the last level.
const PICTURE: u64 = 10 * SECOND;
/// The first wait before a level up; doubled each time it was in vain.
const WAIT: u64 = 30 * 60 * SECOND;
const LONGEST: u64 = 8 * 3600 * SECOND;
/// The GPU at rest for longer than this: what starts then is another work, and begins from the first level.
const APART: u64 = 10 * 60 * SECOND;

/// What the page is told (`PLC `).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum State {
    /// The GPU rests: no cap from here.
    Free,
    /// It works: at most this many frames in a second.
    Works(u32),
    /// A short pause, to measure the training without frames.
    Measures,
    /// The frames cost the training too much: none until it ends, or until the next try; a picture when asked.
    Stopped,
}

impl State {
    /// The body of the message, for the page.
    pub fn message(self) -> Vec<u8> {
        let (word, frames) = match self {
            State::Free => ("liber", 0),
            State::Works(n) => ("lucreaza", n),
            State::Measures => ("masoara", 0),
            State::Stopped => ("oprit", 0),
        };
        format!("PLC {word} {frames}").into_bytes()
    }
}

/// The last verdict, for the OS's log and for the test on the real GPU.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Verdict {
    /// The median step, in microseconds: that met a frame, that came soon after one (0 = there was none), and far from any.
    pub with: u64,
    pub after: u64,
    pub quiet: u64,
    /// Of 1000 steps, how many met a frame.
    pub share: u64,
    /// What the frames cost the training, in thousandths.
    pub cost: u64,
}

pub struct Guard {
    works: bool,
    /// When the GPU last stopped working.
    off: Option<u64>,
    level: usize,
    /// The frame that is being made, since when.
    open: Option<u64>,
    /// The next frame not before this.
    next: u64,
    /// When the last frames were made: from, to.
    frames: VecDeque<(u64, u64)>,
    /// Steps since the work began.
    steps: u32,
    /// The last quiet steps; the number of the last one.
    quiet: VecDeque<u64>,
    quiet_at: u32,
    /// The block now being gathered: the steps that met a frame, the ones soon after one, and how many quiet ones.
    with: Vec<u64>,
    after: Vec<u64>,
    without: u32,
    /// The block before was over the limit.
    over: bool,
    /// The pause; the time without a step after which it is given up.
    pause: bool,
    until: u64,
    /// When to try a level up, how long to wait the next time, and whether the level now is such a try.
    up: u64,
    wait: u64,
    tried: bool,
    /// A picture was asked for; when the last one was ready.
    picture: bool,
    pictured: Option<u64>,
    last: Option<Verdict>,
}

impl Default for Guard {
    fn default() -> Guard {
        Guard::new()
    }
}

fn median<'a>(of: impl IntoIterator<Item = &'a u64>) -> u64 {
    let mut v: Vec<u64> = of.into_iter().copied().collect();
    let mid = v.len() / 2;
    if v.is_empty() { 0 } else { *v.select_nth_unstable(mid).1 }
}

impl Guard {
    pub fn new() -> Guard {
        Guard {
            works: false,
            off: None,
            level: 0,
            open: None,
            next: 0,
            frames: VecDeque::new(),
            steps: 0,
            quiet: VecDeque::new(),
            quiet_at: 0,
            with: Vec::new(),
            after: Vec::new(),
            without: 0,
            over: false,
            pause: false,
            until: 0,
            up: 0,
            wait: WAIT,
            tried: false,
            picture: false,
            pictured: None,
            last: None,
        }
    }

    /// The GPU begins or ends a work. Said again without a change it does nothing.
    pub fn work(&mut self, now: u64, on: bool) {
        if on == self.works {
            return;
        }
        self.works = on;
        if on {
            if self.off.is_none_or(|t| now.saturating_sub(t) > APART) {
                (self.level, self.wait, self.tried) = (0, WAIT, false);
            }
            (self.steps, self.next, self.up) = (0, 0, now.saturating_add(self.wait));
            self.quiet.clear();
            self.block();
            self.over = false;
        } else {
            self.off = Some(now);
        }
        (self.pause, self.picture) = (false, false);
    }

    /// May a frame begin now? After `true` comes [`Guard::done`], always.
    pub fn start(&mut self, now: u64) -> bool {
        if self.works {
            if self.pause && now >= self.until {
                // No steps come: there is nothing to measure.
                self.pause = false;
                self.block();
            }
            if self.level > 0 && now >= self.up {
                self.level -= 1;
                (self.tried, self.over, self.up) = (true, false, now.saturating_add(self.wait));
                self.block();
            }
            let may = match LEVELS[self.level] {
                0 => self.picture && (self.pictured.is_none_or(|t| now.saturating_sub(t) >= PICTURE)),
                _ => !self.pause,
            };
            if !may || now < self.next {
                return false;
            }
        }
        self.open = Some(now);
        true
    }

    /// The frame that [`Guard::start`] let begin is made and on its way. `sent` = something had changed; `more` = the budget
    /// cut it, the rest comes in the next ones.
    pub fn done(&mut self, now: u64, sent: bool, more: bool) {
        let Some(from) = self.open.take() else { return };
        if !self.works {
            return;
        }
        // At the last level a picture may come in pieces: as fast as at the first one.
        let rate = u64::from(if LEVELS[self.level] == 0 { LEVELS[0] } else { LEVELS[self.level] });
        self.next = from.saturating_add((SECOND / rate).max(now.saturating_sub(from).saturating_mul(2)));
        if sent {
            if self.frames.len() == FRAMES {
                self.frames.pop_front();
            }
            self.frames.push_back((from, now));
        }
        if self.picture && !more {
            (self.picture, self.pictured) = (false, Some(now));
        }
    }

    /// Somebody wants to see the screen now (`poza`), or has just connected: at the last level, one whole picture, at most one
    /// in ten seconds. A picture asked for too early comes when its time does.
    pub fn ask(&mut self) {
        self.picture = self.works && LEVELS[self.level] == 0;
    }

    /// A step of the training ended at `end` and lasted `long`. It may be told a little later, in order; also while nobody is
    /// connected: then the quiet steps are already known when somebody connects.
    pub fn step(&mut self, end: u64, long: u64) {
        if !self.works || long == 0 {
            return;
        }
        self.steps = self.steps.saturating_add(1);
        if self.steps <= WARM {
            return;
        }
        let from = end.saturating_sub(long);
        let near = |gap: u64| self.open.is_some_and(|o| o < end) || self.frames.iter().any(|&(a, b)| a < end && b.saturating_add(gap) > from);
        let (met, soon) = (near(0), near(GAP));
        if !soon {
            if self.quiet.len() == QUIET {
                self.quiet.pop_front();
            }
            self.quiet.push_back(long);
            self.quiet_at = self.steps;
        }
        if self.pause {
            // The next step is awaited for as long as five like this one.
            self.until = end.saturating_add(long.saturating_mul(5)).saturating_add(SECOND);
            if self.quiet.len() == QUIET {
                self.pause = false;
                self.judge(end);
            }
            return;
        }
        if LEVELS[self.level] == 0 {
            return;
        }
        if met {
            self.with.push(long);
        } else if soon {
            self.after.push(long);
        } else if !self.with.is_empty() {
            // Before the first frame nobody was looking: those steps say nothing about how many meet one.
            self.without += 1;
        }
        let all = (self.with.len() + self.after.len()) as u32 + self.without;
        if self.with.len() < WITH && all < LONG {
            return;
        }
        if self.with.len() < FEW {
            self.block();
            return;
        }
        if self.steps - self.quiet_at > OLD {
            self.quiet.clear();
        }
        if self.quiet.len() < QUIET {
            self.pause = true;
            self.until = end.saturating_add(long.saturating_mul(5)).saturating_add(SECOND);
        } else {
            self.judge(end);
        }
    }

    fn block(&mut self) {
        self.with.clear();
        self.after.clear();
        self.without = 0;
    }

    fn judge(&mut self, now: u64) {
        let (with, after, quiet) = (median(&self.with), median(&self.after), median(&self.quiet).max(1));
        let all = (self.with.len() + self.after.len()) as u64 + u64::from(self.without);
        // Each kind of step weighs as often as it came.
        let more = |of: u64, n: usize| u128::from(of.saturating_sub(quiet)) * n as u128;
        let cost = 1000 * (more(with, self.with.len()) + more(after, self.after.len())) / (u128::from(quiet) * u128::from(all.max(1)));
        let cost = u64::try_from(cost).unwrap_or(u64::MAX);
        self.last = Some(Verdict { with, after, quiet, share: 1000 * self.with.len() as u64 / all.max(1), cost });
        self.block();
        if cost <= LIMIT {
            self.over = false;
            return;
        }
        // The next block is held against other quiet steps than this one.
        self.quiet.clear();
        if !core::mem::replace(&mut self.over, true) {
            return;
        }
        self.over = false;
        if core::mem::take(&mut self.tried) {
            self.wait = self.wait.saturating_mul(2).min(LONGEST);
        }
        self.level = (self.level + 1).min(LEVELS.len() - 1);
        self.up = now.saturating_add(self.wait);
        self.picture = false;
    }

    pub fn state(&self) -> State {
        match LEVELS[self.level] {
            _ if !self.works => State::Free,
            0 => State::Stopped,
            _ if self.pause => State::Measures,
            n => State::Works(n),
        }
    }

    pub fn verdict(&self) -> Option<Verdict> {
        self.last
    }
}
