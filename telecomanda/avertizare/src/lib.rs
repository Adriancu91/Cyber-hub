//! Control from afar while the GPU works (`CONTROL-CU-AVERTIZARE.md`, `PROTOCOL.md` §14).
//!
//! One [`Guard`] for each session. It gives no control by itself: the session asks it before the steps that exist today (the
//! request, the password, each row of mouse and keys) and does what it answers. Made with `on = false` it only refuses while
//! something runs, as the OS does today.
//!
//! What it holds to, whatever the page sends:
//! - while a row of the list runs, no input reaches the OS before somebody said "I know, I want it" for that very row;
//! - `Esc`, `Ctrl + C` and the commands that stop or restart wait for one more yes;
//! - five minutes without a key or a click end the control;
//! - each control taken over a running row leaves two lines for the list's report, never what was typed.
//!
//! `no_std` + `alloc`, no dependencies, no `unsafe`, no panic on any row. Times are seconds of the clock that never goes back.

#![no_std]
#![forbid(unsafe_code)]

extern crate alloc;

use alloc::format;
use alloc::string::{String, ToString};
use alloc::vec::Vec;

/// Without a key or a click for this long, control ends.
pub const IDLE: u64 = 300;
/// It is said this long before.
pub const NOTICE: u64 = 30;
/// How long a warning waits for its answer.
pub const READ: u64 = 60;
/// How long the answer to it holds until the password is there.
pub const KNOWN: u64 = 180;
/// How long a key or a command waits for its second yes.
pub const SURE: u64 = 30;
/// The longest name of a row that is sent, in characters.
pub const NAME: usize = 120;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Kind {
    Training,
    /// A test whose figures are compared with others.
    Measure,
    Other,
}

/// The row of the list (or the work without a list) that runs now.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Row {
    /// The how-manieth of how many.
    pub n: u32,
    pub of: u32,
    pub kind: Kind,
    /// As it stands in the list, or what a person would call it.
    pub name: String,
    /// When it began: also what tells it from every other row.
    pub began: u64,
    /// When its last checkpoint was written, if it writes any.
    pub point: Option<u64>,
    /// Does the list ask for it to be taken up again after a cut (`reia`)?
    pub again: bool,
    /// When the list's safety clock restarts the machine.
    pub clock: Option<u64>,
}

/// What the OS does now.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Work {
    /// Nothing runs and nothing waits.
    Free,
    /// Between two rows, or something waits in the queue.
    Pause { left: u32 },
    Row(Row),
}

/// The work a "yes" was given for.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Job {
    Free,
    Pause,
    Row(u64),
}

impl Work {
    fn job(&self) -> Job {
        match self {
            Work::Free => Job::Free,
            Work::Pause { .. } => Job::Pause,
            Work::Row(r) => Job::Row(r.began),
        }
    }

    /// For the lines of the report and for a refusal.
    fn label(&self) -> String {
        match self {
            Work::Free => "placa libera".into(),
            Work::Pause { left } => format!("pauza in lista, mai sunt {left} randuri"),
            Work::Row(r) => format!("randul {} din {}", r.n, r.of),
        }
    }
}

/// What waits for a second yes.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Held {
    /// To be pressed and released once.
    Key { code: String, modifiers: u8 },
    /// To be run once, as it was given to [`Guard::command`].
    Command(String),
}

/// The answer to `control`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Ask {
    /// Go on as today (the password).
    Go,
    /// Send this message; go on only when [`Guard::answer`] says [`Answer::Go`].
    Warn(String),
    /// The text goes after `TXT CONTROL REFUZAT: `.
    Refuse(String),
}

/// May this row or command be done?
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Gate {
    Do,
    /// Not done and nothing to say: the page is showing a question, and this was on its way.
    Drop,
    /// Not done yet: send this message.
    Ask(String),
    /// Not done: the text goes after `TXT REFUZAT: `.
    Refuse(&'static str),
}

/// The answer to `stiu`, `da`, `nu`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Answer {
    /// Too late, a wrong number, or nothing was asked.
    Nothing,
    /// The warning is known: go on as today (the password).
    Go,
    /// Do it now, once.
    Do(Held),
    /// Another row runs by now: send this new warning.
    Warn(String),
    /// Take the control back: the text goes after `TXT CONTROL OPRIT: `.
    End(&'static str),
}

/// What [`Guard::step`] wants done.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Step {
    Stay,
    /// Send this message.
    Say(String),
    /// Let go of every key and button, then send this message: input waits for a new "I know".
    Warn(String),
    /// Take the control back: the text goes after `TXT CONTROL OPRIT: `.
    End(&'static str),
}

/// A control over a running row, for the report.
struct Touch {
    label: String,
    measure: bool,
    since: u64,
    keys: u32,
    clicks: u32,
    sure: Vec<String>,
}

struct Control {
    /// What the input goes over now, with somebody's knowledge.
    job: Job,
    /// The last key, text, click or turn of the wheel.
    last: u64,
    told: bool,
    buttons: u8,
    /// A new row runs and nobody has said "I know" yet: until when, and which.
    paused: Option<(u32, u64, Job)>,
    held: Option<(u32, u64, Held)>,
    touch: Option<Touch>,
}

enum State {
    View,
    Asked { number: u32, until: u64, job: Job },
    Known { until: u64, job: Job },
    Control(Control),
}

pub struct Guard {
    on: bool,
    number: u32,
    state: State,
    lines: Vec<String>,
}

fn field(f: Option<&str>) -> &str {
    f.unwrap_or("")
}

/// Seconds as a person reads them.
fn lasted(s: u64) -> String {
    match s {
        0..60 => format!("{s} s"),
        60..3600 => format!("{} min {} s", s / 60, s % 60),
        _ => format!("{} h {} min", s / 3600, s / 60 % 60),
    }
}

/// May this key stop what runs?
pub fn stops(code: &str, modifiers: u8) -> bool {
    code == "Escape" || code == "KeyC" && modifiers & 2 != 0
}

impl Guard {
    /// `on` = the OS was told, at its own keyboard, that control may be asked for while it works.
    pub fn new(on: bool) -> Guard {
        Guard { on, number: 0, state: State::View, lines: Vec::new() }
    }

    /// The lines for the list's report since the last call, in order.
    pub fn lines(&mut self) -> Vec<String> {
        core::mem::take(&mut self.lines)
    }

    /// May files be written or read for the page now? Not over a running row.
    pub fn files(&self) -> bool {
        !matches!(&self.state, State::Control(c) if c.job != Job::Free || c.paused.is_some())
    }

    /// Somebody asks for control; `knows` = with `control avertizare`, so the page can show a warning.
    pub fn ask(&mut self, now: u64, work: &Work, knows: bool) -> Ask {
        self.state = State::View;
        match work {
            Work::Free => Ask::Go,
            _ if self.on && knows => Ask::Warn(self.warn(now, work)),
            Work::Row(_) => Ask::Refuse(format!("placa lucreaza, {} (doar vedere)", work.label())),
            Work::Pause { .. } => Ask::Refuse(format!("{} (doar vedere)", work.label())),
        }
    }

    fn next(&mut self) -> u32 {
        self.number = self.number.wrapping_add(1).max(1);
        self.number
    }

    fn warn(&mut self, now: u64, work: &Work) -> String {
        let number = self.next();
        self.state = State::Asked { number, until: now + READ, job: work.job() };
        message(number, now, work)
    }

    /// The rows `stiu <nr>`, `da <nr>`, `nu <nr>`.
    pub fn answer(&mut self, now: u64, line: &str, work: &Work) -> Answer {
        let Some((word, nr)) = line.split_once(' ') else { return Answer::Nothing };
        let Ok(nr) = nr.parse::<u32>() else { return Answer::Nothing };
        match (&mut self.state, word) {
            (State::Asked { number, until, job }, "stiu") if nr == *number && now < *until => {
                let now_job = work.job();
                // What runs less than it was said needs no new warning.
                if matches!(now_job, Job::Row(_)) && now_job != *job {
                    return Answer::Warn(self.warn(now, work));
                }
                self.state = State::Known { until: now + KNOWN, job: now_job };
                Answer::Go
            }
            (State::Asked { number, .. }, "nu") if nr == *number => {
                self.state = State::View;
                Answer::Nothing
            }
            (State::Control(c), _) => match (c.paused, word) {
                // If yet another one runs by now, `step` asks again.
                (Some((number, until, job)), "stiu") if nr == number && now < until && job == work.job() => {
                    c.job = job;
                    (c.paused, c.last, c.told) = (None, now, false);
                    let line = c.over(now, "alt rand");
                    self.lines.extend(line);
                    self.open(now, work);
                    Answer::Nothing
                }
                (Some((number, ..)), "nu") if nr == number => Answer::End("ai renuntat"),
                (None, "da") if c.job == work.job() && c.held.as_ref().is_some_and(|h| h.0 == nr && now < h.1) => {
                    let (.., held) = c.held.take().unwrap_or((0, 0, Held::Command(String::new())));
                    (c.last, c.told) = (now, false);
                    if let Some(t) = &mut c.touch {
                        t.sure.push(match &held {
                            Held::Key { code, modifiers } if modifiers & 2 != 0 => format!("Ctrl + {code}"),
                            Held::Key { code, .. } => code.clone(),
                            // Its first word: what is written after it may be anything.
                            Held::Command(line) => field(line.split_whitespace().next()).chars().take(40).collect(),
                        });
                    }
                    Answer::Do(held)
                }
                (None, "nu") if c.held.as_ref().is_some_and(|h| h.0 == nr) => {
                    c.held = None;
                    Answer::Nothing
                }
                _ => Answer::Nothing,
            },
            _ => Answer::Nothing,
        }
    }

    /// The password was right: may the control begin? `Err` = the text after `TXT CONTROL REFUZAT: `.
    pub fn begin(&mut self, now: u64, work: &Work) -> Result<(), String> {
        let job = work.job();
        let known = match self.state {
            State::Known { until, job: said } => now < until && (said == job || !matches!(job, Job::Row(_))),
            _ => false,
        };
        if job != Job::Free && !(self.on && known) {
            self.state = State::View;
            return Err(format!("{}; cere din nou controlul", work.label()));
        }
        self.state = State::Control(Control { job, last: now, told: false, buttons: 0, paused: None, held: None, touch: None });
        self.open(now, work);
        Ok(())
    }

    /// The first line of a control over a running row.
    fn open(&mut self, now: u64, work: &Work) {
        let (State::Control(c), Work::Row(r)) = (&mut self.state, work) else { return };
        let label = work.label();
        self.lines.push(format!("telecomanda: control cu placa ocupata: inceput; {label}, in lucru de {}", lasted(now.saturating_sub(r.began))));
        c.touch = Some(Touch { label, measure: r.kind == Kind::Measure, since: now, keys: 0, clicks: 0, sure: Vec::new() });
    }

    /// A row that puts something in the OS: `m`, `r`, `k`, `t`, `sus`, or one of the older words.
    pub fn row(&mut self, now: u64, line: &str, work: &Work) -> Gate {
        let State::Control(c) = &mut self.state else { return Gate::Refuse("fara control") };
        // Something else began since the last `step`: it asks at its next turn, and until then nothing goes.
        let waits = c.paused.is_some() || c.held.is_some() || matches!(work.job(), Job::Row(_)) && work.job() != c.job;
        let mut f = line.split(' ');
        let (word, _) = (field(f.next()), f.next());
        let (mut keys, mut clicks) = (0, 0);
        let mut danger = None;
        match word {
            // What lets go always passes.
            "sus" => {
                c.buttons = 0;
                return Gate::Do;
            }
            "k" => {
                if field(f.next()) != "1" {
                    return Gate::Do;
                }
                let (code, modifiers) = (field(f.next()), field(f.next()).parse().unwrap_or(0));
                if stops(code, modifiers) {
                    danger = Some(Held::Key { code: code.into(), modifiers });
                }
                keys = 1;
            }
            "t" => keys = line.splitn(3, ' ').nth(2).map_or(0, |t| t.chars().count() as u32),
            "m" => {
                let buttons = field(f.nth(2)).parse().unwrap_or(0u8);
                let new = buttons & !c.buttons;
                if buttons != 0 && waits {
                    return Gate::Drop;
                }
                c.buttons = buttons;
                if new == 0 {
                    return Gate::Do; // a move, or a button let go: nobody is kept in control by it
                }
                clicks = new.count_ones();
            }
            "r" => {}
            // The older rows name keys in another way; the pages that can show a warning do not need them.
            _ if c.job != Job::Free || waits => return Gate::Refuse("cat lucreaza placa, doar randurile noi (m, r, k, t)"),
            _ => {}
        }
        if waits {
            return Gate::Drop;
        }
        (c.last, c.told) = (now, false);
        if let Some(held) = danger.filter(|_| c.job != Job::Free) {
            return self.hold(now, held);
        }
        if let Some(t) = &mut c.touch {
            t.keys = t.keys.saturating_add(keys);
            t.clicks = t.clicks.saturating_add(clicks);
        }
        Gate::Do
    }

    /// A command that stops or restarts something, given with this control: the button `opreste-antrenarea`, or a line written
    /// in a terminal, asked for before it runs. Which commands those are, the OS knows.
    pub fn command(&mut self, now: u64, line: &str, work: &Work) -> Gate {
        match &mut self.state {
            State::Control(c) if c.paused.is_some() || c.held.is_some() || matches!(work.job(), Job::Row(_)) && work.job() != c.job => Gate::Drop,
            State::Control(c) => {
                (c.last, c.told) = (now, false);
                if c.job == Job::Free { Gate::Do } else { self.hold(now, Held::Command(line.into())) }
            }
            _ => Gate::Refuse("fara control"),
        }
    }

    fn hold(&mut self, now: u64, held: Held) -> Gate {
        let number = self.next();
        let what = match &held {
            Held::Key { code, modifiers } => format!("tasta {code} {modifiers}"),
            Held::Command(line) => format!("comanda {}", clean(line)),
        };
        if let State::Control(c) = &mut self.state {
            c.held = Some((number, now + SURE, held));
        }
        Gate::Ask(format!("INT {number} {SURE} {what}"))
    }

    /// Several times a second while the session lasts.
    pub fn step(&mut self, now: u64, work: &Work) -> Step {
        let on = self.on;
        let State::Control(c) = &mut self.state else { return Step::Stay };
        let job = work.job();
        if !on {
            // As today: whatever starts takes the control away.
            return if job == Job::Free { Step::Stay } else { Step::End("placa video lucreaza") };
        }
        let waited = c.paused.map(|p| p.2);
        if job != c.job && waited != Some(job) {
            c.held = None;
            c.paused = None;
            if let Job::Row(_) = job {
                c.buttons = 0;
                let number = self.next();
                if let State::Control(c) = &mut self.state {
                    c.paused = Some((number, now + READ, job));
                }
                return Step::Warn(message(number, now, work));
            }
            // The row ended: nothing is touched any more, and less can be spoilt.
            c.job = job;
            (c.last, c.told) = (now, false);
            let line = c.over(now, "randul s-a terminat");
            self.lines.extend(line);
            return if job == Job::Free { Step::Say("AVZ 0".into()) } else { Step::Say(message(0, now, work)) };
        }
        if let Some((_, until, _)) = c.paused {
            return if now >= until { Step::End("lista a trecut la alt rand si nu a raspuns nimeni") } else { Step::Stay };
        }
        if c.held.as_ref().is_some_and(|h| now >= h.1) {
            c.held = None;
        }
        if job == Job::Free {
            return Step::Stay;
        }
        match now.saturating_sub(c.last) {
            IDLE.. => Step::End("5 minute fara nicio tasta si niciun clic"),
            quiet if quiet >= IDLE - NOTICE && !c.told => {
                c.told = true;
                Step::Say(format!("TXT CONTROLUL SE INCHEIE in {} s: nicio tasta si niciun clic", IDLE - quiet))
            }
            _ => Step::Stay,
        }
    }

    /// The control or the session ended, whatever ended it.
    pub fn end(&mut self, now: u64, why: &str) {
        if let State::Control(c) = &mut self.state {
            let line = c.over(now, why);
            self.lines.extend(line);
        }
        self.state = State::View;
    }
}

impl Control {
    /// The last line of a control over a row.
    fn over(&mut self, now: u64, why: &str) -> Option<String> {
        let t = self.touch.take()?;
        let sure = if t.sure.is_empty() { String::new() } else { format!("; confirmate: {}", t.sure.join(", ")) };
        let touched = if t.measure && (t.keys, t.clicks) != (0, 0) { "; MASURATOARE ATINSA" } else { "" };
        Some(format!("telecomanda: control cu placa ocupata: incheiat; {}, a tinut {}, taste {}, clicuri {}{sure}{touched}; de ce: {}",
            t.label, lasted(now.saturating_sub(t.since)), t.keys, t.clicks, clean(why)))
    }
}

/// One line, not too long.
fn clean(name: &str) -> String {
    name.chars().map(|c| if c.is_control() { ' ' } else { c }).take(NAME).collect::<String>().trim().to_string()
}

/// The warning, `AVZ `; number 0 = nothing to answer, only what runs now.
fn message(number: u32, now: u64, work: &Work) -> String {
    let mut m = format!("AVZ {number} {READ}");
    match work {
        Work::Free => {}
        Work::Pause { left } => m += &format!("\nfel pauza\nraman {left}"),
        Work::Row(r) => {
            let kind = match r.kind {
                Kind::Training => "antrenare",
                Kind::Measure => "masuratoare",
                Kind::Other => "altceva",
            };
            m += &format!("\nfel {kind}\nrand {} {}\nde {}\nreia {}", r.n, r.of, now.saturating_sub(r.began), u8::from(r.again));
            if let Some(p) = r.point {
                m += &format!("\npunct {}", now.saturating_sub(p));
            }
            if let Some(c) = r.clock {
                m += &format!("\nceas {}", c.saturating_sub(now));
            }
            m += &format!("\nce {}", clean(&r.name));
        }
    }
    m
}
