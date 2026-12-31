//! The "recorded" screen: the desktop made by a program (`codec/examples/ecrane`), moved the same way at every run.

#[path = "../../codec/examples/ecrane/mod.rs"]
mod ecrane;
#[path = "capturi.rs"]
#[allow(dead_code)]
mod capturi;

use capturi::{Answer, Captures, copy};
use cyber_telecomanda::Move;
use cyber_telecomanda_intrari::{ALT, CTRL, Event, LEFT, META, SHIFT, WHEEL_STEP, us_character};
use ecrane::{Desktop, Picture, photo};
use std::time::{Duration, Instant};

/// Steps of the desktop in a second: twice the rhythm the page asks for, so that the number of frames says what the remote
/// control can do, not how often the scene changes.
pub const STEPS: u32 = 30;
/// Two clicks this near in time (and 4 pixels in place) are a double click.
const DOUBLE: Duration = Duration::from_millis(500);

pub struct Scene {
    name: String,
    desk: Desktop,
    step: u32,
    marks: Vec<(usize, usize)>,
    typed: usize,
    dragged: Option<Move>,
    /// The window held by its title: which, and where in it.
    held: Option<(usize, usize, usize)>,
    click: Option<(Instant, u8, usize, usize)>,
    /// Where the page's mouse is; the scene moves the pointer too.
    mouse: (usize, usize),
    /// The OS's own screen instead (step T1-f): the captures, what stands still of them, the answer being written.
    shots: Option<(Captures, Picture, Answer)>,
    pub picture: Vec<u32>,
}

/// `intuneric:FOLDER`, `lumina:FOLDER` = the desktop; `kronos:FOLDER` = the window of Kronos on it, an answer being written.
fn shots(name: &str, w: usize, h: usize) -> Option<(Captures, Picture, Answer)> {
    let (kind, folder) = name.split_once(':')?;
    let c = Captures::read(folder.as_ref()).unwrap();
    let still = c.desktop(w, h, kind == "lumina", kind != "kronos");
    let answer = Answer::new(&c);
    Some((c, still, answer))
}

impl Scene {
    pub fn new(name: &str, w: usize, h: usize) -> Scene {
        let mut desk = Desktop::new(w, h);
        if name == "trasa" {
            (desk.windows[2].x, desk.windows[2].y) = (w * 2 / 10, h * 25 / 100);
        }
        Scene { name: name.into(), desk, step: 0, marks: vec![], typed: 0, dragged: None, held: None, click: None, mouse: (w / 2, h / 2), shots: shots(name, w, h), picture: vec![] }
    }

    /// `tot` goes through all of them, 4 seconds each.
    fn part(&self) -> &str {
        match self.name.as_str() {
            name if name.starts_with("kronos:") => "kronos",
            "tot" => ["mouse", "scris", "derulare", "fereastra", "meniu", "poza", "liniste"][(self.step / (4 * STEPS)) as usize % 7],
            name => name,
        }
    }

    pub fn advance(&mut self) {
        let (w, h, s) = (self.desk.w, self.desk.h, self.step as usize);
        match self.part() {
            "mouse" => self.desk.pointer = (w / 10 + s * 7 % (w * 8 / 10), h / 5 + s * 3 % (h / 2)),
            "scris" => self.write(char::from(b'a' + (s % 26) as u8)),
            "kronos" => self.shots.iter_mut().for_each(|s| s.2.write()),
            "derulare" => self.desk.scroll(1),
            "fereastra" => {
                self.drag(2, if s / 40 % 2 == 0 { -8 } else { 8 }, if s / 15 % 2 == 0 { -5 } else { 5 });
            }
            // A window dragged over the terminal, which scrolls 10 lines a second (step T1-i).
            "trasa" => {
                if s % 3 == 0 {
                    self.desk.scroll(1);
                }
                self.drag(2, if s / 60 % 2 == 0 { -3 } else { 3 }, if s / 25 % 2 == 0 { -4 } else { 4 });
            }
            "poza" if s % 15 == 0 => {
                let p = photo(640, 480, &mut self.desk.rng);
                let win = &mut self.desk.windows[1].pic;
                for r in 0..480.min(win.h - 30) {
                    let n = 640.min(win.w - 10);
                    win.px[(r + 26) * win.w + 5..][..n].copy_from_slice(&p.px[r * 640..][..n]);
                }
            }
            _ => {}
        }
        self.step += 1;
    }

    /// Where the user looks: at the mouse, or at the letter just written.
    pub fn eye(&self, writing: bool) -> (usize, usize) {
        if !writing {
            return self.mouse;
        }
        let win = &self.desk.windows[1];
        let (line, at) = ((win.pic.w - 20) / 6, self.typed.saturating_sub(1));
        (win.x + 8 + at % line * 6, win.y + win.pic.h - 80 + at / line % 3 * 12)
    }

    /// A letter in the editor, on lines no other window covers.
    pub fn write(&mut self, c: char) {
        let win = &mut self.desk.windows[1].pic;
        let line = (win.w - 20) / 6;
        let (x, y) = (8 + self.typed % line * 6, win.h - 80 + self.typed / line % 3 * 12);
        win.fill(x, y, 6, 9, 0xF0F0F0);
        win.text(x, y, &c.to_string(), 0x202020, 1);
        self.typed += 1;
    }

    fn drag(&mut self, window: usize, dx: isize, dy: isize) {
        let m = self.desk.drag(window, dx, dy);
        // Several steps can fall between two frames: the hint goes from where the window was in the last one.
        let from = self.dragged.unwrap_or(m);
        self.dragged = Some(Move { sx: from.sx, sy: from.sy, ..m });
    }

    /// What the page's mouse and keys do here: a window goes by its title, the wheel scrolls the terminal, letters go in
    /// the editor. `facts` = what was understood, for the test to compare with what it asked for.
    pub fn hand(&mut self, e: &Event, facts: &mut Vec<String>, typed: &mut String) {
        if matches!(e, Event::Button { .. }) {
            self.desk.pointer = self.mouse;
        }
        let (px, py) = self.desk.pointer;
        match e {
            Event::Move { x, y } => {
                let (x, y) = (usize::from(*x), usize::from(*y));
                if let Some((i, gx, gy)) = self.held {
                    let win = &self.desk.windows[i];
                    self.drag(i, x as isize - (gx + win.x) as isize, y as isize - (gy + win.y) as isize);
                }
                self.desk.pointer = (x, y);
                self.mouse = (x, y);
            }
            Event::Button { button, down: true } => {
                facts.push(format!("apasat {button} {px} {py}"));
                self.click(px, py);
                let twice = self.click.take().is_some_and(|(t, b, x, y)| {
                    b == *button && t.elapsed() <= DOUBLE && x.abs_diff(px) <= 4 && y.abs_diff(py) <= 4
                });
                if twice {
                    facts.push(format!("dublu {button} {px} {py}"));
                } else {
                    self.click = Some((Instant::now(), *button, px, py));
                }
                let title = |w: &ecrane::Window| (w.x..w.x + w.pic.w - 20).contains(&px) && (w.y..w.y + 22).contains(&py);
                if *button == LEFT && let Some(i) = self.desk.windows.iter().rposition(title) {
                    let win = &self.desk.windows[i];
                    self.held = Some((i, px - win.x, py - win.y));
                    facts.push(format!("prinsa {i} {} {}", win.x, win.y));
                }
            }
            Event::Button { button, .. } => {
                facts.push(format!("ridicat {button} {px} {py}"));
                if *button == LEFT && let Some((i, ..)) = self.held.take() {
                    facts.push(format!("lasata {i} {} {}", self.desk.windows[i].x, self.desk.windows[i].y));
                }
            }
            Event::Wheel { dx, dy } => {
                facts.push(format!("rotita {dx} {dy}"));
                self.desk.scroll((3 * dy / WHEEL_STEP).max(0) as usize);
            }
            Event::Key { code, down, again, modifiers } => {
                facts.push(format!("tasta {} {code} {modifiers}", if *again { "=" } else if *down { "+" } else { "-" }));
                if *down && modifiers & (CTRL | ALT | META) == 0 {
                    if let Some(c) = us_character(code, modifiers & SHIFT != 0) {
                        self.write(c);
                        typed.push(c);
                    }
                }
            }
            Event::Text(t) => {
                facts.push(format!("text {t}"));
                t.chars().for_each(|c| self.write(c));
                typed.push_str(t);
            }
        }
    }

    /// A click leaves a mark, so the picture answers it.
    pub fn click(&mut self, x: usize, y: usize) {
        self.marks.push((x.min(self.desk.w - 1), y.min(self.desk.h - 1)));
        if self.marks.len() > 8 {
            self.marks.remove(0);
        }
    }

    /// Draws the screen in `picture`; gives what moved since the last call (the window server's hint).
    pub fn draw(&mut self) -> Option<Move> {
        self.picture = match &self.shots {
            None => self.desk.show(),
            Some((c, still, answer)) => {
                let (w, h) = (still.w, still.h);
                let mut p = Picture { w, h, px: still.px.clone() };
                if self.part() == "kronos" {
                    copy(&mut p, ((w - answer.pic.w) / 2, (h - answer.pic.h) / 2), &answer.pic, (0, 0, answer.pic.w, answer.pic.h));
                }
                c.draw_pointer(&mut p, self.desk.pointer);
                p.px
            }
        };
        if self.name == "tot" && self.part() == "meniu" && self.step / 12 % 2 == 0 {
            let (w, h) = (self.desk.w, self.desk.h);
            for r in 0..340 {
                self.picture[(h - 372 + r) * w + 4..][..260].fill(if r % 23 < 2 { 0x40505C } else { 0x283038 });
            }
        }
        for (i, &(x, y)) in self.marks.iter().enumerate() {
            for r in y..(y + 10).min(self.desk.h) {
                self.picture[r * self.desk.w..][x..(x + 10).min(self.desk.w)].fill(0xFF4000 + 0x10 * i as u32);
            }
        }
        self.dragged.take()
    }
}
