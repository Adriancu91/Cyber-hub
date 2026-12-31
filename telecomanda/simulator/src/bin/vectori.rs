//! A row of `CEC3` frames, good and broken, with what the Rust side makes of each: the page's decoder must say the same.
//! `vectori FILE`; each record: u8 (1 = taken, 0 = refused), u64 the screen's sum after it, u32 length, the frame.

#[path = "../../../codec/examples/ecrane/mod.rs"]
mod ecrane;

use cyber_telecomanda::{Encoder, Move, Screen};
use ecrane::{Desktop, Rng, photo};

struct Both {
    out: Vec<u8>,
    page: Screen,
    taken: usize,
    refused: usize,
}

impl Both {
    fn frame(&mut self, f: &[u8]) -> bool {
        let ok = self.page.apply(f).is_ok();
        *(if ok { &mut self.taken } else { &mut self.refused }) += 1;
        self.out.push(ok as u8);
        self.out.extend_from_slice(&if ok { self.page.hash() } else { 0 }.to_le_bytes());
        self.out.extend_from_slice(&(f.len() as u32).to_le_bytes());
        self.out.extend_from_slice(f);
        ok
    }
}

fn main() {
    let mut b = Both { out: vec![], page: Screen::new(), taken: 0, refused: 0 };
    let mut rng = Rng(77);
    let mut buf = Vec::new();
    let mut both = 0;
    // The desktop: scrolled, dragged, with photos, cut by a budget, with hints that lie. Sizes that end in part tiles.
    for (w, h) in [(700, 420), (641, 385), (1280, 720)] {
        let mut d = Desktop::new(w, h);
        let mut enc = Encoder::new(w, h).unwrap();
        for i in 0..50 {
            let mut hints = vec![];
            match i % 5 {
                0 => d.scroll(1 + i % 3),
                1 => hints.push(d.drag(i % 3, 13, -7)),
                2 => d.pointer = (rng.below(w), rng.below(h)),
                3 => hints.push(Move { sx: 5, sy: 9, dx: 40, dy: 2, w: 200, h: 100 }),
                _ => {}
            }
            let mut px = d.show();
            if i % 5 == 4 {
                let p = photo(150, 90, &mut rng);
                (0..90).for_each(|r| px[(r + 30) * w + 60..][..150].copy_from_slice(&p.px[r * 150..][..150]));
            }
            if enc.frame(&px, w, &hints, i as u32, if i % 7 == 6 { 4096 } else { 0 }, &mut buf).unwrap().is_some() {
                assert!(b.frame(&buf));
            }
        }
    }
    // Text that scrolls beside and under a window that is dragged: moves of both kinds in one frame (step T1-i).
    for (x, y) in [(768, 396), (600, 300), (256, 180), (60, 250)] {
        let mut d = Desktop::new(1280, 720);
        (d.windows[2].x, d.windows[2].y) = (x, y);
        let mut enc = Encoder::new(1280, 720).unwrap();
        enc.frame(&d.show(), 1280, &[], 0, 0, &mut buf).unwrap();
        assert!(b.frame(&buf));
        for i in 0..12 {
            d.scroll(1 + i % 3);
            let m = d.drag(2, 5, -6);
            let s = enc.frame(&d.show(), 1280, &[m], 0, if i % 5 == 4 { 2048 } else { 0 }, &mut buf).unwrap().unwrap();
            both += (s.moves > 1) as usize;
            assert!(b.frame(&buf));
        }
    }
    // Small screens with few or many colors: every kind of tile. Then each frame broken, and a whole one after it.
    for turn in 0..1500 {
        let (w, h) = (1 + rng.below(150), 1 + rng.below(90));
        let mut enc = Encoder::new(w, h).unwrap();
        let colors: Vec<u32> = (0..1 + rng.below(40)).map(|_| rng.next() as u32 & 0xFF_FFFF).collect();
        let mut px = vec![0; w * h];
        for _ in 0..3 {
            let run = 1 + rng.below(30);
            let mut c = colors[0];
            for i in 0..px.len() {
                if rng.below(run) == 0 { c = if turn % 9 == 0 { rng.next() as u32 & 0xFF_FFFF } else { colors[rng.below(colors.len())] } }
                if rng.below(4) != 0 { px[i] = c }
            }
            if enc.frame(&px, w, &[], 0, 0, &mut buf).unwrap().is_some() {
                assert!(b.frame(&buf));
            }
        }
        if buf.len() < 21 {
            continue; // nothing changed in the last picture
        }
        let mut bad = buf.clone();
        match rng.below(3) {
            0 => bad.truncate(4 + rng.below(bad.len() - 4)),
            1 => bad.extend_from_slice(&[0; 3]),
            _ => (0..1 + rng.below(3)).for_each(|_| {
                let at = 4 + rng.below(bad.len() - 4);
                bad[at] = rng.next() as u8;
            }),
        }
        // As a whole frame of its own, so that what is inside is read too.
        if bad.len() > 17 { (bad[16], bad[17]) = (1, 0) }
        b.frame(&bad);
    }
    let file = std::env::args().nth(1).expect("vectori FISIER");
    std::fs::write(file, &b.out).unwrap();
    println!("vectori: {} cadre bune, {} refuzate, {} octeti; {both} cu fereastra mutata si text derulat", b.taken, b.refused, b.out.len());
}
