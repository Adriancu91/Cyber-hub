use cyber_telecomanda_plafon::*;

const S: u64 = 1_000_000;

fn next(seed: &mut u64) -> u64 {
    *seed ^= *seed << 13;
    *seed ^= *seed >> 7;
    *seed ^= *seed << 17;
    *seed
}

/// Steps of `quiet` us, and of `with` when a frame falls in them; a frame lasts 5 ms. Until `end`.
fn train(g: &mut Guard, now: &mut u64, end: u64, quiet: u64, with: u64) -> u32 {
    let mut frames = 0;
    while *now < end {
        let from = *now;
        let met = g.start(*now);
        if met {
            frames += 1;
            g.done(*now + 5_000, true, false);
        }
        *now = from + if met { with } else { quiet };
        g.step(*now, *now - from);
    }
    frames
}

/// The example of `PROTOCOL.md` §12.
#[test]
fn the_messages_in_the_document() {
    let text = |s: State| String::from_utf8(s.message()).unwrap();
    assert_eq!(text(State::Free), "PLC liber 0");
    assert_eq!(text(State::Works(10)), "PLC lucreaza 10");
    assert_eq!(text(State::Measures), "PLC masoara 0");
    assert_eq!(text(State::Stopped), "PLC oprit 0");
}

#[test]
fn free_when_the_gpu_rests() {
    let mut g = Guard::new();
    for i in 0..100 {
        assert!(g.start(i));
        g.done(i, true, false);
    }
    assert_eq!(g.state(), State::Free);
    g.work(100, true);
    assert_eq!(g.state(), State::Works(10));
    assert!(g.start(100));
    g.done(101, true, false);
    assert!(!g.start(100 + S / 10 - 1) && g.start(100 + S / 10));
    // Half of a core: a frame that lasted 80 ms is followed by one after 160.
    g.done(100 + S / 10 + 80_000, true, false);
    assert!(!g.start(100 + S / 10 + 159_999) && g.start(100 + S / 10 + 160_000));
    // The work ends in the middle of a frame.
    g.work(2 * S, false);
    g.done(2 * S, true, false);
    assert!(g.start(2 * S + 1));
}

/// A GPU that works without telling of steps: the cap stays, nothing is judged.
#[test]
fn no_steps_no_verdict() {
    let mut g = Guard::new();
    g.work(0, true);
    let mut n = 0;
    for t in (0..100 * S).step_by(1000) {
        if g.start(t) {
            n += 1;
            g.done(t + 1000, true, false);
        }
    }
    assert_eq!((n, g.state(), g.verdict()), (1000, State::Works(10), None));
}

#[test]
fn down_to_a_picture_on_demand_and_up_again() {
    let mut g = Guard::new();
    let mut now = 0;
    g.work(0, true);
    train(&mut g, &mut now, 600 * S, 200_000, 260_000);
    assert_eq!(g.state(), State::Stopped);
    assert!(g.verdict().unwrap().cost > LIMIT);
    assert_eq!(train(&mut g, &mut now, 700 * S, 200_000, 260_000), 0);
    // A picture in three pieces, then no other for ten seconds, however often it is asked for.
    g.ask();
    let mut pieces = 0;
    let begun = now;
    while pieces < 3 {
        if g.start(now) {
            pieces += 1;
            g.done(now + 1000, true, pieces < 3);
        }
        now += 10_000;
    }
    assert!(now - begun < S / 2);
    let done = now;
    while !g.start(now) {
        g.ask();
        now += 10_000;
    }
    assert!((9 * S..11 * S).contains(&(now - done)), "{}", now - done);
    g.done(now, true, false);
    // The cause is gone: within three waits it is at the first level again, and stays.
    train(&mut g, &mut now, 3 * 3600 * S, 200_000, 200_000);
    assert_eq!(g.state(), State::Works(10));
}

/// A new work soon after: the level is kept. Much later: from the beginning.
#[test]
fn another_work() {
    let mut g = Guard::new();
    let mut now = 0;
    g.work(0, true);
    train(&mut g, &mut now, 600 * S, 200_000, 260_000);
    g.work(now, false);
    assert_eq!(g.state(), State::Free);
    g.work(now + 60 * S, true);
    assert_eq!(g.state(), State::Stopped);
    g.work(now + 61 * S, false);
    g.work(now + 3600 * S, true);
    assert_eq!(g.state(), State::Works(10));
}

/// The training dies in the middle of a pause: the picture comes back by itself.
#[test]
fn a_pause_has_an_end() {
    let mut g = Guard::new();
    let mut now = 0;
    g.work(0, true);
    while g.state() != State::Measures {
        let end = now + 1;
        train(&mut g, &mut now, end, 300_000, 300_000);
        assert!(now < 100 * S);
    }
    assert!(!g.start(now + S) && g.start(now + 3 * S));
}

/// G6: any calls in any order at any time. Never a panic, never more frames than the level allows.
#[test]
fn a_million_calls() {
    let mut s = 0xC0DE_u64;
    let mut seen = [0u32; 5];
    for turn in 0..200 {
        let mut g = Guard::new();
        // In the odd turns the clock jumps anywhere; in the others it goes forward, and the frames are counted.
        let wild = turn % 2 == 1;
        let (mut now, mut on, mut open) = (next(&mut s) % S, false, None);
        let (mut last, mut level) = (None::<u64>, State::Free);
        for _ in 0..5_000 {
            now = if wild { [0, u64::MAX, next(&mut s), now][next(&mut s) as usize % 4] } else { now + next(&mut s) % 120_000 };
            match next(&mut s) % 16 {
                0 if next(&mut s).is_multiple_of(40) => {
                    on = !on;
                    g.work(now, on);
                    last = None;
                }
                1 => g.ask(),
                2..=6 => {
                    let before = g.state();
                    if open.is_none() && g.start(now) {
                        open = Some(now);
                        // What the frame before was told, or a level up at this very start, whichever is faster; a picture
                        // on demand comes as fast as at the first level.
                        let rate = [before, g.state(), level].into_iter().map(|s| if let State::Works(n) = s { n } else { LEVELS[0] }).max().unwrap();
                        if let Some(last) = last.filter(|_| !wild && g.state() != State::Free) {
                            assert!(now - last >= S / u64::from(rate), "{rate} cadre / s");
                        }
                        last = Some(now).filter(|_| g.state() != State::Free);
                    }
                }
                7..=10 => {
                    if open.take().is_some() || wild {
                        level = g.state();
                        g.done(now, !next(&mut s).is_multiple_of(4), next(&mut s).is_multiple_of(3));
                    }
                }
                _ => g.step(now, if wild { next(&mut s) >> (next(&mut s) % 64) } else { 60_000 + next(&mut s) % 40_000 }),
            }
            seen[match g.state() {
                State::Free => 0,
                State::Works(10) => 1,
                State::Works(_) => 2,
                State::Measures => 3,
                State::Stopped => 4,
            }] += 1;
            assert!(g.state().message().len() <= 15);
        }
    }
    assert!(seen.iter().all(|&n| n > 0), "{seen:?}");
}
