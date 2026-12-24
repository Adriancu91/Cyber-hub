//! The "recorded" screen: the desktop made by a program (`codec/examples/ecrane`), moved the same way at every run.

#[path = "../../codec/examples/ecrane/mod.rs"]
mod ecrane;

use cyber_telecomanda::Move;
use ecrane::{Desktop, photo};

/// Steps of the desktop in a second: twice the rhythm the page asks for, so that the number of frames says what the remote
/// control can do, not how often the scene changes.
pub const STEPS: u32 = 30;

pub struct Scene {
    name: String,
    desk: Desktop,
    step: u32,
    marks: Vec<(usize, usize)>,
    typed: usize,
    dragged: Option<Move>,
    pub picture: Vec<u32>,
}

impl Scene {
    pub fn new(name: &str, w: usize, h: usize) -> Scene {
        Scene { name: name.into(), desk: Desktop::new(w, h), step: 0, marks: vec![], typed: 0, dragged: None, picture: vec![] }
    }

    /// `tot` goes through all of them, 4 seconds each.
    fn part(&self) -> &str {
        match self.name.as_str() {
            "tot" => ["mouse", "scris", "derulare", "fereastra", "meniu", "poza", "liniste"][(self.step / (4 * STEPS)) as usize % 7],
            name => name,
        }
    }

    pub fn advance(&mut self) {
        let (w, h, s) = (self.desk.w, self.desk.h, self.step as usize);
        match self.part() {
            "mouse" => self.desk.pointer = (w / 10 + s * 7 % (w * 8 / 10), h / 5 + s * 3 % (h / 2)),
            "scris" => self.write(char::from(b'a' + (s % 26) as u8)),
            "derulare" => self.desk.scroll(1),
            "fereastra" => {
                let m = self.desk.drag(2, if s / 40 % 2 == 0 { -8 } else { 8 }, if s / 15 % 2 == 0 { -5 } else { 5 });
                // Several steps can fall between two frames: the hint goes from where the window was in the last one.
                let from = self.dragged.unwrap_or(m);
                self.dragged = Some(Move { sx: from.sx, sy: from.sy, ..m });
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

    /// A letter in the editor, on lines no other window covers.
    pub fn write(&mut self, c: char) {
        let win = &mut self.desk.windows[1].pic;
        let line = (win.w - 20) / 6;
        let (x, y) = (8 + self.typed % line * 6, win.h - 80 + self.typed / line % 3 * 12);
        win.fill(x, y, 6, 9, 0xF0F0F0);
        win.text(x, y, &c.to_string(), 0x202020, 1);
        self.typed += 1;
    }

    pub fn pointer(&mut self, x: usize, y: usize) {
        self.desk.pointer = (x.min(self.desk.w - 1), y.min(self.desk.h - 1));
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
        self.picture = self.desk.show();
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
