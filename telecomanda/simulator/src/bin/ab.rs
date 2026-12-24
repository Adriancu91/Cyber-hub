//! What the remote control's work costs a "training" on this machine, measured as in C-198 step 2.4: blocks of 50 steps, one
//! without it (A), one with it (B), one after the other. B = the whole screen changes 10 times in a second and goes through the
//! `CEC3` encoder and the cipher; no network. The steps are real work on the processor; there is no GPU here, so this says
//! something only about processors and memory, and only about this machine.
//!
//!   cargo run --release --bin ab [-- BLOCKS BUDGET]     BUDGET = bytes in a frame, 0 = no limit

#[path = "../antrenare.rs"]
#[allow(dead_code)]
mod antrenare;
#[path = "../cripto.rs"]
#[allow(dead_code)]
mod cripto;

use cyber_telecomanda::Encoder;
use cyber_telecomanda_plafon::Guard;
use std::sync::Arc;
use std::sync::atomic::{AtomicBool, Ordering::Relaxed};
use std::time::Duration;

const STEPS: usize = 50;

fn median(v: &mut [u64]) -> u64 {
    v.sort_unstable();
    v[v.len() / 2]
}

fn main() {
    let arg = |i: usize, usual: usize| std::env::args().nth(i).and_then(|v| v.parse().ok()).unwrap_or(usual);
    let (blocks, budget) = (arg(1, 8), arg(2, 65536));
    let (on, end) = (Arc::new(AtomicBool::new(false)), Arc::new(AtomicBool::new(false)));
    let (load, stop) = (on.clone(), end.clone());
    let frames = std::thread::spawn(move || {
        let (w, h) = (1920, 1080);
        // Two whole screens of text-like bands with noise in them.
        let screens: Vec<Vec<u32>> = (1..3u32).map(|s| {
            let mut x = s;
            (0..w * h).map(|i| {
                x = x.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
                if i / w / 8 % 3 == 0 { x >> 8 } else { s * 0x20_3040 }
            }).collect()
        }).collect();
        let mut encoder = Encoder::new(w, h).unwrap();
        // The cipher as in a session, with nothing secret in it.
        let mut way = cripto::session(&[], &[1; 32], &[0; 48], &[9; 48]).0;
        let mut guard = Guard::new();
        guard.work(antrenare::now(), true);
        let (mut out, mut all, mut us) = (Vec::new(), 0usize, Vec::new());
        while !stop.load(Relaxed) {
            if !load.load(Relaxed) || !guard.start(antrenare::now()) {
                std::thread::sleep(Duration::from_millis(1));
                continue;
            }
            let t = antrenare::now();
            let made = encoder.frame(&screens[all % 2], w, &[], 0, budget, &mut out).unwrap();
            for p in out.chunks(4096) {
                std::hint::black_box(way.seal(p));
            }
            us.push(antrenare::now() - t);
            guard.done(antrenare::now(), true, made.is_some_and(|s| s.more));
            all += 1;
        }
        (all, median(&mut us))
    });
    let mut memory = vec![7u64; 1 << 19];
    let n = (70.0 * antrenare::speed(&mut memory)) as u32;
    let mut medians = [Vec::new(), Vec::new()];
    for block in 0..blocks {
        on.store(block % 2 == 1, Relaxed);
        let mut steps: Vec<u64> = (0..STEPS).map(|_| {
            let t = antrenare::now();
            antrenare::work(&mut memory, n);
            antrenare::now() - t
        }).collect();
        let m = median(&mut steps);
        println!("ab: bloc {} {}: {STEPS} pasi, pasul median {m} us", block + 1, if block % 2 == 1 { "B (ecranul la distanta)" } else { "A (fara)" });
        medians[block % 2].push(m);
    }
    end.store(true, Relaxed);
    let (all, us) = frames.join().unwrap();
    let [a, b] = &mut medians;
    let (a, b) = (median(a), median(b));
    println!("ab: B / A = {} la mie ({b} / {a} us); {all} cadre, un cadru (codor + criptare) {us} us; buget {budget}", (b * 1000).div_ceil(a));
}
