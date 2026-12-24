//! The predictions: ../../predictii/T2d.md, K1 and K2, and the library's part of K5 - K8.

use cyber_telecomanda_cod::{Bad, Damaged, Door, Kept, Lock, Say, TRIES, Try, WAIT, state};

#[path = "../../simulator/src/cripto.rs"]
#[allow(dead_code)]
mod cripto;
use cripto::hmac;

const GOOD: &str = "casa42verde";

/// A cheap stand-in for HMAC, for the test that makes a million tries: what it must do is differ.
fn quick(key: &[u8], parts: &[&[u8]]) -> [u8; 32] {
    let mut h = 0xcbf2_9ce4_8422_2325u64;
    for b in key.iter().chain(parts.iter().flat_map(|p| p.iter())) {
        h = (h ^ u64::from(*b)).wrapping_mul(0x100_0000_01b3);
    }
    let mut out = [0; 32];
    out.chunks_mut(8).enumerate().for_each(|(i, c)| c.copy_from_slice(&h.rotate_left(i as u32 * 13).to_le_bytes()));
    out
}

/// The same lock with one pass, so that the tests do not wait.
fn cheap(text: &str) -> Lock {
    let salt = [7u8; 16];
    let hex = |b: &[u8]| b.iter().map(|b| format!("{b:02x}")).collect::<String>();
    let sum = quick(text.as_bytes(), &[&salt, &1u32.to_be_bytes()]);
    Lock::read(&format!("CYBER-COD 1\n{} 1 {} 0\n", hex(&salt), hex(&sum))).unwrap()
}

fn yes(_: &str) -> bool {
    true
}

#[test]
fn which_codes_are_taken() {
    let set = |t: &str| Lock::new(t, [1; 16], quick).map(|_| ());
    for t in [GOOD, "Casa 42-Verde", "835129", "a1b2c3", &"xyzw7".repeat(6)] {
        assert_eq!(set(t), Ok(()), "{t}");
    }
    for t in ["", "12345", "a b c d e", &"xyzw7".repeat(7)] {
        assert_eq!(set(t), Err(Bad::Length), "{t}");
    }
    for t in ["111111", "121212", "123456", "987654", "ABCDEFG"] {
        assert_eq!(set(t), Err(Bad::Easy), "{t}");
    }
    for t in ["casă42verde", "parola!7", "casa_42\n"] {
        assert_eq!(set(t), Err(Bad::Letters), "{t}");
    }
}

#[test]
fn the_sum_is_the_one_of_the_standard() {
    // PBKDF2-HMAC-SHA256 (RFC 8018) of `casa42verde`, 50 000 passes, worked out by another program (Python's `hashlib`).
    let l = Lock::new("Casa42 verde", [9; 16], hmac).unwrap();
    let line = "09090909090909090909090909090909 50000 e86104af06a000bf557dfe2c7dfabfaa3244c8284447284a70387462618716f6 0";
    assert_eq!(l.file(), format!("CYBER-COD 1\n{line}\n"));
}

#[test]
fn a_look_at_a_code() {
    let mut l = Lock::new("Casa42 verde", [9; 16], hmac).unwrap();
    let t = std::time::Instant::now();
    assert_eq!(l.attempt("casa42verdf", hmac, yes), Try::Wrong(4));
    println!("o incercare: {:.1} ms", t.elapsed().as_secs_f64() * 1e3);
    assert_eq!(l.attempt("CASA-42-VERDE", hmac, yes), Try::Right);
    assert_eq!(l.left(), TRIES);
    // What is kept and what can be printed do not hold the code.
    let all = format!("{:?} {} {}", l, l.file(), state(&Some(Ok(l.clone())))).to_lowercase();
    assert!(!all.contains("casa42") && !all.contains("verde"));
}

#[test]
fn closed_after_five() {
    let mut l = cheap(GOOD);
    for left in (0..TRIES).rev() {
        assert_eq!(l.attempt("altceva99", quick, yes), Try::Wrong(left));
    }
    assert_eq!(l.attempt(GOOD, quick, yes), Try::Closed);
    let mut l = Lock::read(&l.file()).unwrap(); // the machine was restarted
    assert_eq!(l.attempt(GOOD, quick, yes), Try::Closed);
    l.open();
    assert_eq!(l.attempt(GOOD, quick, yes), Try::Right);
    // Not a code: not counted. Not kept: not looked at, even if it is the right one.
    assert_eq!(l.attempt("ab", quick, yes), Try::NotACode);
    assert_eq!(l.left(), TRIES);
    assert_eq!(l.attempt(GOOD, quick, |_| false), Try::NotKept);
    // Cut between the writing and the answer: the try stays counted.
    let mut kept = String::new();
    l.open();
    l.attempt("altceva99", quick, |f| {
        kept = f.into();
        true
    });
    assert_eq!(Lock::read(&kept).unwrap().left(), TRIES - 1);
}

#[test]
fn a_damaged_file_is_closed() {
    let whole = cheap(GOOD).file();
    assert_eq!(Lock::read(&whole).unwrap().file(), whole);
    for i in 0..whole.len() {
        assert_eq!(Lock::read(&whole[..i]), Err(Damaged), "taiat la {i}");
    }
    let longer = [whole.clone() + "\n", whole.clone() + "x", whole.replace(" 0\n", " 6\n"), whole.replace(" 1 ", " 0 "), whole.replace(" 1 ", " 4000000 "), whole.replace(" 0\n", " +0\n"), whole.replace(" 0\n", " 00\n")];
    for f in longer {
        assert_eq!(Lock::read(&f), Err(Damaged), "{f:?}");
    }
    let mut kept: Kept = Some(Err(Damaged));
    let mut d = Door::default();
    assert!(matches!(d.ask(1, &kept, true), Say::Refuse(_)));
    assert!(matches!(d.code(1, GOOD, &mut kept, quick, yes), Say::Refuse(_)));
    assert!(d.begin(1, &kept).is_err());
}

#[test]
fn the_example_in_the_document() {
    let mut kept: Kept = Some(Ok(cheap(GOOD)));
    let mut d = Door::default();
    assert!(matches!(d.ask(10, &kept, false), Say::Refuse(_)), "o pagina care nu stie");
    assert_eq!(d.ask(10, &kept, true), Say::Ask("COD 5".into()));
    assert_eq!(d.code(20, "casa42 galben", &mut kept, quick, yes), Say::Ask("COD 4".into()));
    assert_eq!(d.code(30, "casa42 verde", &mut kept, quick, yes), Say::Go);
    assert_eq!(d.begin(40, &kept), Ok(()));
    // Good for one control only; then the times; then another code set meanwhile.
    assert!(d.begin(41, &kept).is_err());
    assert_eq!(d.ask(50, &kept, true), Say::Ask("COD 5".into()));
    assert!(matches!(d.code(50 + WAIT, GOOD, &mut kept, quick, yes), Say::Refuse(_)));
    d.ask(500, &kept, true);
    assert_eq!(d.code(501, GOOD, &mut kept, quick, yes), Say::Go);
    assert!(d.begin(501 + WAIT, &kept).is_err());
    d.ask(900, &kept, true);
    assert_eq!(d.code(901, GOOD, &mut kept, quick, yes), Say::Go);
    let other: Kept = Some(Ok(Lock::new("altul77cod", [8; 16], quick).unwrap()));
    assert!(d.begin(902, &other).is_err());
    // No code at the computer: as today, whatever the page knows.
    assert_eq!((d.ask(1, &None, false), d.ask(1, &None, true), d.begin(2, &None)), (Say::Go, Say::Go, Ok(())));
}

/// K1: anything, in any order; beside it a simple count of what may be.
#[test]
fn a_million_things_in_any_order() {
    let mut s = 0x9e37_79b9_7f4a_7c15u64;
    let mut dice = move |n: u64| {
        s ^= s << 13;
        s ^= s >> 7;
        s ^= s << 17;
        (s >> 11) % n
    };
    let codes = [GOOD, "altul77cod", "Casa 42 Verde", "gresit123", "ab", "", "gresit!!", "casa42verd"];
    let right = |now: usize, t: usize| if now == 0 { t == 0 || t == 2 } else { t == 1 };
    // `disk` = the file; `code` = which of the two codes is set; `wrong` = wrong ones in a row, by our own count.
    let (mut disk, mut code, mut wrong) = (cheap(GOOD).file(), 0usize, 0u32);
    let mut kept: Kept = Some(Ok(cheap(GOOD)));
    let mut door = Door::default();
    let (mut now, mut known): (u64, Option<(u64, usize)>) = (0, None);
    let (mut asked, mut set) = (None::<u64>, 0u32);
    let (mut controls, mut rights, mut closed, mut restarts) = (0, 0, 0, 0);
    for _ in 0..1_000_000 {
        now += dice(30);
        match dice(20) {
            0..=5 => {
                let knows = dice(8) != 0;
                let said = door.ask(now, &kept, knows);
                (known, asked) = (None, None);
                match said {
                    Say::Ask(m) => {
                        assert!(knows && wrong < 5 && m == format!("COD {}", 5 - wrong));
                        asked = Some(now + WAIT);
                    }
                    Say::Refuse(_) => assert!(!knows || wrong >= 5),
                    Say::Go => panic!("fara cod"),
                }
            }
            6..=12 => {
                let t = dice(codes.len() as u64) as usize;
                let writes = dice(12) != 0;
                let before = disk.clone();
                let said = door.code(now, codes[t], &mut kept, quick, |f| {
                    if writes {
                        disk = f.into();
                    }
                    writes
                });
                let open = asked.is_some_and(|u| now < u) && wrong < 5;
                let a_code = !matches!(t, 4..=6);
                (known, asked) = (None, None);
                if !open {
                    assert!(matches!(said, Say::Refuse(_)) && disk == before);
                } else if !a_code {
                    assert_eq!(said, Say::Ask(format!("COD {}", 5 - wrong)));
                    asked = Some(now + WAIT);
                } else if !writes {
                    // Not looked at, whatever it was; in memory it counts until a restart reads the file.
                    assert!(matches!(said, Say::Refuse(_)) && disk == before);
                    wrong += 1;
                } else if right(code, t) {
                    assert_eq!(said, Say::Go);
                    (known, wrong) = (Some((now + WAIT, code)), 0);
                    rights += 1;
                } else {
                    wrong += 1;
                    if wrong < 5 {
                        assert_eq!(said, Say::Ask(format!("COD {}", 5 - wrong)));
                        asked = Some(now + WAIT);
                    } else {
                        assert!(matches!(said, Say::Refuse(_)));
                        closed += 1;
                    }
                }
            }
            13..=16 => {
                let may = door.begin(now, &kept).is_ok();
                assert_eq!(may, known.is_some_and(|(u, c)| now < u && c == code));
                controls += u32::from(may);
                (known, asked) = (None, None);
            }
            17 => {
                // The machine is restarted: what counts is what is on the disk.
                kept = Some(Lock::read(&disk));
                let left = u32::from(kept.as_ref().unwrap().as_ref().unwrap().left());
                assert!(5 - left <= wrong, "mai multe greseli decat au fost");
                wrong = 5 - left;
                door = Door::default();
                (known, asked) = (None, None);
                restarts += 1;
            }
            18 if dice(6) == 0 => {
                if let Some(Ok(l)) = &mut kept {
                    l.open();
                    disk = l.file();
                }
                wrong = 0;
            }
            _ if dice(40) == 0 => {
                // Another code, set at the computer; its salt is always new.
                code = 1 - code;
                set += 1;
                let mut salt = [0; 16];
                salt[..4].copy_from_slice(&set.to_le_bytes());
                let l = Lock::new(["casa42verde", "altul77cod"][code], salt, |k, p| if p.len() == 2 { quick(k, p) } else { [0; 32] }).unwrap();
                // One pass, as the others here.
                disk = l.file().replace(" 50000 ", " 1 ");
                kept = Some(Lock::read(&disk));
                (known, wrong) = (None, 0);
            }
            _ => {}
        }
    }
    println!("{controls} controale, {rights} coduri bune, inchis de {closed} ori, {restarts} reporniri, {set} coduri noi");
    assert!(controls > 1000 && rights > 1000 && closed > 100 && restarts > 1000 && set > 100);
}
