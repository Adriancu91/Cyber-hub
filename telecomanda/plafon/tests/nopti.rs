//! Whole nights of invented trainings: G1 - G5 of `predictii/T6.md`. SIMULATION: what it says is how the rule judges, not what
//! the remote control costs on the real GPU.
use cyber_telecomanda_plafon::*;

const S: u64 = 1_000_000;
const NIGHT: u64 = 12 * 3600 * S;

pub struct Dice(u64);
impl Dice {
    fn next(&mut self) -> f64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 >> 11) as f64 / (1u64 << 53) as f64
    }
    /// About a normal one: twelve even ones.
    fn normal(&mut self) -> f64 {
        (0..12).map(|_| self.next()).sum::<f64>() - 6.0
    }
}

#[derive(Clone, Copy)]
struct Night {
    seed: u64,
    /// A step without noise, in microseconds; what a frame adds to each step it meets, in parts of it.
    step: f64,
    harm: f64,
    /// The same, but added to all the steps while frames come: also the ones between two frames.
    around: f64,
    noise: f64,
    /// How much slower the training is at the end of the night, by itself.
    drift: f64,
    /// Every so many seconds (at random, on average) its speed jumps by itself by up to 5 %.
    jumps: Option<f64>,
    long: u64,
}

#[derive(Default, Debug)]
struct Told {
    /// (the time, the state) at each change.
    states: Vec<(u64, State)>,
    /// Steps until the first level down.
    first: Option<u64>,
    down: usize,
    steps: u64,
    jumps: usize,
    /// How much longer everything took than without a remote control, in parts.
    lost: f64,
    paused: f64,
    frames: u64,
}

fn rate(s: State) -> Option<u32> {
    match s {
        State::Works(n) => Some(n),
        State::Stopped => Some(0),
        _ => None,
    }
}

/// The screen changes all the time and somebody looks at it from the first minute on.
fn night(n: Night) -> Told {
    let mut d = Dice(n.seed * 0x9E37_79B9 + 1);
    let mut g = Guard::new();
    let mut t = Told::default();
    g.work(0, true);
    let (mut now, mut clean, mut speed) = (0u64, 0u64, 1.0);
    let mut busy: Option<u64> = None; // the frame made now is ready at...
    let mut frame = 0; // the last one was ready at...
    let mut level = LEVELS[0];
    let mut next_jump = n.jumps.map_or(f64::MAX, |j| j * S as f64 * 2.0 * d.next());
    t.states.push((0, g.state()));
    while now < n.long {
        if now as f64 > next_jump {
            speed = 0.95 + 0.1 * d.next();
            next_jump += n.jumps.unwrap() * S as f64 * 2.0 * d.next();
            t.jumps += 1;
        }
        let odd = if d.next() < 0.02 { 0.95 + 0.4 * d.next() } else { 1.0 };
        let own = n.step * speed * odd * (1.0 + n.noise * d.normal()) * (1.0 + n.drift * now as f64 / n.long as f64);
        let from = now;
        let mut end = from + own as u64;
        let mut met = busy.is_some();
        if now.saturating_sub(frame) < 150_000 {
            end += (own * n.around) as u64;
        }
        if met {
            end += (own * n.harm) as u64;
        }
        while now < end {
            if busy.is_some_and(|b| now >= b) {
                busy = None;
                frame = now;
                g.done(now, true, false);
            }
            if busy.is_none() && now > 60 * S && g.start(now) {
                t.frames += 1;
                busy = Some(now + 4_000 + (8_000.0 * d.next()) as u64);
                if !met {
                    met = true;
                    end += (own * n.harm) as u64;
                }
            }
            let state = g.state();
            if state != t.states.last().unwrap().1 {
                t.states.push((now, state));
            }
            if state == State::Measures {
                t.paused += 2_000.0 / n.long as f64;
            }
            now += 2_000;
        }
        now = end;
        clean += own as u64;
        t.steps += 1;
        g.step(now, now - from);
        if let Some(l) = rate(g.state()) {
            if l < level {
                t.down += 1;
                t.first.get_or_insert(t.steps - 60 * S / n.step as u64);
            }
            level = l;
        }
    }
    t.lost = now as f64 / clean as f64 - 1.0;
    t
}

const USUAL: Night = Night { seed: 1, step: 70_400.0, harm: 0.0, around: 0.0, noise: 0.004, drift: 0.02, jumps: None, long: NIGHT };

/// Runs them side by side, two at a time.
fn all(nights: Vec<Night>) -> Vec<Told> {
    std::thread::scope(|s| {
        let halves: Vec<_> = nights.chunks(nights.len().div_ceil(2)).map(|c| s.spawn(move || c.iter().map(|&n| night(n)).collect::<Vec<_>>())).collect();
        halves.into_iter().flat_map(|h| h.join().unwrap()).collect()
    })
}

#[test]
fn g1_no_harm_no_blame() {
    let nights = (0..20).map(|i| Night { seed: i + 1, step: if i % 2 == 0 { 70_400.0 } else { 271_000.0 }, ..USUAL }).collect();
    let told = all(nights);
    let bad = told.iter().filter(|t| t.down > 0).count();
    let paused = told.iter().map(|t| t.paused).fold(0.0, f64::max);
    println!("G1: {bad} din 20 de nopti cu o coborare; pauze cel mult {:.2} % din timp; cadre / s {:.1}", 100.0 * paused, told[1].frames as f64 / 43_140.0);
    assert!(bad <= 1 && paused <= 0.02);
}

#[test]
fn g2_harm_is_found_and_bounded() {
    for step in [70_400.0, 271_000.0] {
        let told = all([0.03, 0.10, 0.50].into_iter().flat_map(|harm| (0..4).map(move |i| Night { seed: i + 50, step, harm, ..USUAL })).collect());
        for (i, t) in told.iter().enumerate() {
            let last = t.states.iter().rev().find_map(|s| rate(s.1));
            println!("G2: pas {} ms, paguba {} %: prima coborare dupa {:?} pasi, {} coborari, pierdut {:.2} %, la sfarsit {:?} cadre / s", step / 1e3, [3, 10, 50][i / 4], t.first, t.down, 100.0 * t.lost, last);
            assert!(t.first.unwrap() <= 250 && t.lost <= 0.01);
        }
    }
}

/// Not in the predictions: a harm that does not stop with the frame.
#[test]
fn harm_between_frames_is_found_too() {
    for step in [70_400.0, 271_000.0] {
        let told = all((0..4).map(|i| Night { seed: i + 70, step, around: 0.03, ..USUAL }).collect());
        println!("in plus: pas {} ms, paguba de 3 % si intre cadre: prima coborare dupa {:?} pasi; pierdut cel mult {:.2} %", step / 1e3,
            told.iter().map(|t| t.first.unwrap()).max().unwrap(), 100.0 * told.iter().map(|t| t.lost).fold(0.0, f64::max));
        assert!(told.iter().all(|t| t.first.unwrap() <= 250 && t.lost <= 0.01));
    }
}

/// The harm asked for is the whole one: a step of 271 ms always meets a frame at 10 a second.
#[test]
fn g3_the_limit() {
    let make = |harm| (0..10).map(|i| Night { seed: i + 90, step: 271_000.0, harm, ..USUAL }).collect();
    let (low, high) = (all(make(0.005)), all(make(0.02)));
    println!("G3: la 0,5 %: {} din 10 coboara; la 2 %: {} din 10", low.iter().filter(|t| t.down > 0).count(), high.iter().filter(|t| t.down > 0).count());
    assert!(low.iter().all(|t| t.down == 0) && high.iter().all(|t| t.down > 0));
}

#[test]
fn g4_its_own_jumps() {
    let told = all((0..20).map(|i| Night { seed: i + 200, step: if i % 2 == 0 { 70_400.0 } else { 271_000.0 }, jumps: Some(2160.0), ..USUAL }).collect());
    let (down, jumps) = told.iter().fold((0, 0), |a, t| (a.0 + t.down, a.1 + t.jumps));
    println!("G4: {jumps} salturi, {down} coborari gresite");
    assert!(jumps > 200 && down * 100 <= jumps);
}

/// Only written down, not judged.
#[test]
fn g5_much_noise() {
    let told = all((0..20).map(|i| Night { seed: i + 300, step: if i % 2 == 0 { 70_400.0 } else { 271_000.0 }, noise: 0.01, ..USUAL }).collect());
    println!("G5: {} din 20 de nopti cu o coborare gresita", told.iter().filter(|t| t.down > 0).count());
}
