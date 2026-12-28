//! Step T1-f: the encoder on the OS's own screens (three captures, moved by a program). Bytes and milliseconds a frame.
//!
//!   cargo run --release --bin capturi -- FOLDER        FOLDER = with the captures as .ppm; proba_t1f.py makes it

#[path = "../../../codec/examples/ecrane/mod.rs"]
mod ecrane;
#[path = "../capturi.rs"]
mod capturi;

use capturi::{Answer, Captures, copy, moved};
use cyber_telecomanda::{Encoder, Move, Screen};
use ecrane::{Picture, cec2_bytes};
use std::time::Instant;

struct Scene {
    enc: Encoder,
    out: Screen,
    old: Vec<u32>,
    /// `CEC3`, `CEC2`, encoder ms
    rows: Vec<(usize, usize, f64)>,
}

impl Scene {
    fn new(first: &Picture) -> Scene {
        let mut s = Scene { enc: Encoder::new(first.w, first.h).unwrap(), out: Screen::new(), old: vec![], rows: vec![] };
        s.step(first, &[]);
        s
    }

    fn step(&mut self, p: &Picture, hints: &[Move]) {
        let mut buf = vec![];
        let t = Instant::now();
        let sent = self.enc.frame(&p.px, p.w, hints, 0, 0, &mut buf).unwrap();
        let ms = t.elapsed().as_secs_f64() * 1e3;
        if sent.is_some() {
            self.out.apply(&buf).unwrap();
        }
        assert!(self.out.pixels == p.px, "DIFERA");
        self.rows.push((buf.len(), cec2_bytes((!self.old.is_empty()).then_some(&self.old[..]), &p.px, p.w, p.h), ms));
        self.old.clone_from(&p.px);
    }

    fn print(&self, name: &str, which: impl Fn(usize) -> bool) {
        let rows: Vec<_> = self.rows.iter().enumerate().filter(|(i, _)| which(*i)).map(|(_, r)| *r).collect();
        let n = rows.len();
        let mean = |f: &dyn Fn(&(usize, usize, f64)) -> usize| rows.iter().map(f).sum::<usize>() / n;
        let mut ms: Vec<f64> = rows.iter().map(|r| r.2).collect();
        ms.sort_by(f64::total_cmp);
        let (a, b) = (mean(&|r| r.0), mean(&|r| r.1));
        println!("| {name} | {n} | {a} | {} | {b} | {:.1} | {:.2} | {:.2} |", rows.iter().map(|r| r.0).max().unwrap(), b as f64 / a as f64, ms[n / 2], ms[n - 1]);
    }
}

fn main() {
    let folder = std::env::args().nth(1).expect("capturi FOLDER");
    let c = Captures::read(folder.as_ref()).unwrap();
    // The composed desktop is the capture itself at the capture's size: else the pieces would be wrong.
    for (light, whole) in [(false, &c.dark), (true, &c.light)] {
        let made = c.desktop(1280, 800, light, true);
        let differ = made.px.iter().zip(&whole.px).filter(|(a, b)| a != b).count();
        println!("compus fata de captura, {}: {differ} pixeli diferiti", if light { "lumina" } else { "intuneric" });
    }
    for (w, h) in [(1280, 800), (1920, 1080)] {
        println!("\n### {w} x {h}\n\n| Scena | cadre | octeti CEC3 (media) | cel mai mare | octeti CEC2 (media) | de cate ori mai mic | codor ms (median) | codor ms (max) |\n|---|---|---|---|---|---|---|---|");
        let (dark, light) = (c.desktop(w, h, false, true), c.desktop(w, h, true, true));
        for _ in 0..3 {
            drop(Scene::new(&dark)); // warm
        }
        let bare = c.desktop(w, h, false, false);
        let at = (w * 2 / 10, h / 9);
        let with = |win: &Picture, (x, y): (usize, usize)| {
            let mut p = Picture { w, h, px: bare.px.clone() };
            copy(&mut p, (x, y), win, (0, 0, win.w, win.h));
            p
        };
        let win = c.window();
        Scene::new(&dark).print("primul cadru: desktopul cu meniul", |_| true);
        Scene::new(&light).print("primul cadru: la fel, tema luminoasa", |_| true);
        Scene::new(&if w == 1280 { Picture { w, h, px: c.chat.px.clone() } } else { with(&win, at) }).print("primul cadru: chatul cu Kronos", |_| true);

        let chat = with(&win, at);
        let mut s = Scene::new(&chat);
        for i in 0..120 {
            let mut p = Picture { w, h, px: chat.px.clone() };
            c.draw_pointer(&mut p, (w / 10 + i * w / 160, h / 5 + i * h / 300));
            s.step(&p, &[]);
        }
        s.print("mouse, peste chat si grila", |i| i > 1);

        let mut s = Scene::new(&bare);
        for i in 0..20 {
            s.step(if i % 2 == 0 { &dark } else { &bare }, &[]);
        }
        s.print("meniu deschis / inchis", |i| i > 0);

        let mut a = Answer::new(&c);
        let mut s = Scene::new(&with(&a.pic, at));
        for _ in 0..42 * 8 {
            a.write();
            s.step(&with(&a.pic, at), &[]);
        }
        let climbs = |i: usize| i > 1 && (i - 1) % 42 == 0;
        s.print("raspunsul lui Kronos: o litera", |i| i > 0 && !climbs(i));
        s.print("raspunsul lui Kronos: conversatia urca un rand", climbs);

        for hinted in [true, false] {
            let mut xy = at;
            let mut s = Scene::new(&with(&win, xy));
            for i in 0..60 {
                let to = (if i < 30 { xy.0 - 7 } else { xy.0 + 9 }, if i % 20 < 10 { xy.1 - 6 } else { xy.1 + 7 });
                let m = moved(xy, to);
                xy = to;
                s.step(&with(&win, xy), if hinted { std::slice::from_ref(&m) } else { &[] });
            }
            s.print(if hinted { "fereastra trasa peste grila, cu indiciu" } else { "fereastra trasa peste grila, fara indiciu" }, |i| i > 0);
        }

        let mut s = Scene::new(&dark);
        for i in 0..10 {
            s.step(if i % 2 == 0 { &light } else { &dark }, &[]);
        }
        s.print("tema schimbata, tot ecranul", |i| i > 0);
    }
}
