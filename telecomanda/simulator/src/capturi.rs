//! The OS's own screens (step T1-f): three captures from QEMU, made to move. The pixels are the OS's; what moves them is this
//! program. `proba_t1f.py` writes the captures as `intuneric.ppm` (the desktop with its menu), `lumina.ppm` (the same, light) and
//! `chat.ppm` (the window of Kronos), 1280 x 800 each.

use super::ecrane::Picture;
use cyber_telecomanda::Move;
use std::path::Path;

/// The window of Kronos in its capture, and the cell of a letter.
const WINDOW: Rect = (159, 88, 962, 623);
const CELL: (usize, usize) = (12, 22);
/// The conversation in the window: what climbs when the answer needs one more line.
const TALK: Rect = (267, 63, 694, 455);
/// The last answer's bubble in the window: its place, the most letters on a line.
const BUBBLE: (usize, usize) = (281, 438);
const LETTERS: usize = 42;

/// x, y, width, height
type Rect = (usize, usize, usize, usize);

pub struct Captures {
    pub dark: Picture,
    pub light: Picture,
    pub chat: Picture,
    pointer: Vec<(usize, usize, u32)>,
}

pub fn copy(to: &mut Picture, (x, y): (usize, usize), from: &Picture, (sx, sy, w, h): Rect) {
    for r in 0..h {
        to.px[(y + r) * to.w + x..][..w].copy_from_slice(&from.px[(sy + r) * from.w + sx..][..w]);
    }
}

fn read(path: &Path) -> Result<Picture, String> {
    let bytes = std::fs::read(path).map_err(|e| format!("{}: {e}", path.display()))?;
    let pixels = bytes.strip_prefix(b"P6\n1280 800\n255\n").filter(|p| p.len() == 1280 * 800 * 3).ok_or("captura: nu e 1280 x 800")?;
    let px = pixels.chunks_exact(3).map(|c| u32::from(c[0]) << 16 | u32::from(c[1]) << 8 | u32::from(c[2])).collect();
    Ok(Picture { w: 1280, h: 800, px })
}

impl Captures {
    pub fn read(folder: &Path) -> Result<Captures, String> {
        let mut c = Captures { dark: read(&folder.join("intuneric.ppm"))?, light: read(&folder.join("lumina.ppm"))?, chat: read(&folder.join("chat.ppm"))?, pointer: vec![] };
        // The pointer stands on one color in the dark capture: taken from there, and out of the pictures.
        let (x0, y0) = (119, 415);
        let row = c.dark.px[y0 * 1280 + 116];
        for y in y0..y0 + 13 {
            for x in x0..x0 + 14 {
                let p = &mut c.dark.px[y * 1280 + x];
                if *p != row {
                    c.pointer.push((x - x0, y - y0, *p));
                    *p = row;
                }
            }
        }
        // In the chat it stands on "lumea", written many times: the same letters, five to the left.
        let clean = Picture { w: 1280, h: 800, px: c.chat.px.clone() };
        copy(&mut c.chat, (638, 398), &clean, (578, 398, 18, 24));
        Ok(c)
    }

    pub fn draw_pointer(&self, to: &mut Picture, (px, py): (usize, usize)) {
        for &(x, y, c) in &self.pointer {
            if px + x < to.w && py + y < to.h {
                to.px[(py + y) * to.w + px + x] = c;
            }
        }
    }

    /// The desktop at any size from 1280 x 800 up, made of the capture's own pieces.
    pub fn desktop(&self, w: usize, h: usize, light: bool, menu: bool) -> Picture {
        let from = if light { &self.light } else { &self.dark };
        let mut d = Picture::new(w, h, 0);
        for y in 0..h {
            for x in 0..w {
                d.px[y * w + x] = from.px[(80 + y % 40) * 1280 + 640 + x % 40];
            }
        }
        d.fill(0, h - 32, w, 32, from.px[780 * 1280 + 640]);
        copy(&mut d, (0, h - 32), from, (0, 768, 500, 32));
        copy(&mut d, (w - 220, h - 32), from, (1060, 768, 220, 32));
        // The clock and the card stand on the grid: only what is not the grid goes with them.
        for (sx, sy, rw, rh, x, y) in [(1100, 20, 170, 60, w - 180, 20), (940, 610, 330, 140, w - 340, h - 190)] {
            for r in 0..rh {
                for c in 0..rw {
                    let p = from.px[(sy + r) * 1280 + sx + c];
                    if p != from.px[(80 + (sy + r) % 40) * 1280 + 640 + (sx + c) % 40] {
                        d.px[(y + r) * w + x + c] = p;
                    }
                }
            }
        }
        if menu {
            let (mw, mh) = if light { (860, 616) } else { (600, 464) };
            copy(&mut d, (4, h - 32 - mh), from, (4, 768 - mh, mw, mh));
        }
        d
    }

    pub fn window(&self) -> Picture {
        let mut p = Picture::new(WINDOW.2, WINDOW.3, 0);
        copy(&mut p, (0, 0), &self.chat, WINDOW);
        p
    }
}

/// The window of Kronos while an answer is written in it, a letter at a time, with the letters of the capture.
pub struct Answer {
    pub pic: Picture,
    letters: Vec<Picture>,
    at: usize,
}

impl Answer {
    pub fn new(c: &Captures) -> Answer {
        // The letters: the lines of the answers that are there.
        let mut letters = vec![];
        for (y, n) in [(400, 42), (422, 20), (530, 14), (552, 36), (574, 6)] {
            for i in 0..n {
                let mut l = Picture::new(CELL.0, CELL.1, 0);
                copy(&mut l, (0, 0), &c.chat, (450 + i * CELL.0, y, CELL.0, CELL.1));
                letters.push(l);
            }
        }
        let mut a = Answer { pic: c.window(), letters, at: 0 };
        // The last answer goes away: a new one starts with an empty line, at the bottom.
        a.climb(false);
        a
    }

    /// The conversation goes up one line; the new line at the bottom is the bubble's (or, `inside` false, all of the bubble).
    fn climb(&mut self, inside: bool) {
        let (x, y, w, h) = TALK;
        let bottom = y + h - 6;
        let up = if inside { CELL.1 } else { 60 };
        for r in y..bottom - up {
            self.pic.px.copy_within((r + up) * self.pic.w + x..(r + up) * self.pic.w + x + w, r * self.pic.w + x);
        }
        let (paper, bg, edge) = (0x0D1A36, 0x060B1A, 0x1B2B52);
        self.pic.fill(x, bottom - up, w, up, bg);
        let width = LETTERS * CELL.0 + 20;
        let top = if inside { bottom - up - 1 } else { bottom - 30 };
        self.pic.fill(BUBBLE.0, top, width, bottom - top, edge);
        self.pic.fill(BUBBLE.0 + 1, top + usize::from(!inside), width - 2, bottom - top - 1 - usize::from(!inside), paper);
    }

    pub fn write(&mut self) {
        if self.at > 0 && self.at % LETTERS == 0 {
            self.climb(true);
        }
        let (x, y) = self.place();
        let l = &self.letters[self.at * 7 % self.letters.len()];
        let all = (0, 0, CELL.0, CELL.1);
        copy(&mut self.pic, (x, y), l, all);
        self.at += 1;
    }

    /// Where the next letter goes, in the window.
    pub fn place(&self) -> (usize, usize) {
        (BUBBLE.0 + 10 + self.at % LETTERS * CELL.0, TALK.1 + TALK.3 - 6 - CELL.1 - 4)
    }
}

/// The window held by its title and moved: the hint the window server would give.
pub fn moved(from: (usize, usize), to: (usize, usize)) -> Move {
    let n = |v: usize| v as u16;
    Move { sx: n(from.0), sy: n(from.1), dx: n(to.0), dy: n(to.1), w: n(WINDOW.2), h: n(WINDOW.3) }
}
