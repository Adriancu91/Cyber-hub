//! The keys here come from a stand-in hash, so that the tests need nothing else: that the true ones are the same in the OS,
//! in the page and in Python is checked by `simulator/proba_imperechere.py`.

use cyber_telecomanda_imperechere::control::{IDLE, NOTICE, REST, may};
use cyber_telecomanda_imperechere::pairing::{ANSWER, LIFE, TOO_SOON};
use cyber_telecomanda_imperechere::{Answer, Code, Dead, Devices, Keeper, Key, Pairing, Qr, State, Step, Who, Work, devices};

/// Not a hash for use: only different for different inputs.
fn hash(key: &[u8], parts: &[&[u8]]) -> [u8; 32] {
    let mut h = [0xcbf2_9ce4_8422_2325u64, 1, 2, 3];
    for (i, w) in h.iter_mut().enumerate() {
        for &b in key.iter().chain(&[i as u8, 255]).chain(parts.iter().copied().flatten()) {
            *w = (*w ^ u64::from(b)).wrapping_mul(0x100_0000_01b3).rotate_left(29);
        }
    }
    core::array::from_fn(|i| (h[i / 8] >> (8 * (i % 8))) as u8)
}

struct Dice(u64);
impl Dice {
    fn roll(&mut self, n: u64) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 >> 11) % n
    }
}

const R: [u8; 12] = [7, 3, 19, 3, 9, 23, 26, 29, 2, 16, 11, 28];

fn at_the_question(devices: &Devices) -> Pairing {
    let mut p = Pairing::new(&R, hash, 0);
    assert!(p.opened(1000, hash, &[1; 32], &[2; 32]));
    assert_eq!(p.row(1100, "impereche 1 telefon Adrian"), "IMP asteapta");
    assert!(devices.all().len() < devices::MAX);
    p
}

fn paired(devices: &mut Devices, seed: u8, name: &str, answer: Answer) -> u32 {
    let mut p = Pairing::new(&[seed; 12], hash, 0);
    assert!(p.opened(0, hash, &[seed; 32], &[2; 32]));
    p.row(0, &format!("impereche 1 {name}"));
    let id = p.answer(TOO_SOON, answer, devices, 1000 + u64::from(seed)).unwrap();
    assert_eq!(p.saved(true, devices).unwrap(), format!("IMP gata {id} {}", u8::from(answer == Answer::Control)));
    id
}

#[test]
fn a_code_is_read_as_people_write_it() {
    let c = Code::new(&R);
    assert_eq!(c.text(), "73K3-9QTX-2GBW");
    for t in ["73K3-9QTX-2GBW", "73k39qtx2gbw", " 73 k3 - 9q tx - 2g bw "] {
        assert_eq!(Code::parse(t).as_ref(), Some(&c), "{t}");
    }
    assert_eq!(Code::parse("OIL0-0000-0000").unwrap().text(), "0110-0000-0000");
    for t in ["", "73K3-9QTX-2GB", "73K3-9QTX-2GBW7", "73K3-9QTX-2GBU", "73K3-9QTX-2GBă", "73K3_9QTX_2GBW"] {
        assert!(Code::parse(t).is_none(), "{t}");
    }
    // Every byte of the generator counts the same.
    let mut seen = std::collections::BTreeMap::new();
    for b in 0..=255 {
        let c = Code::new(&[b; 12]);
        assert_eq!(Code::parse(&c.text()), Some(c.clone()));
        *seen.entry(c.plain()).or_insert(0) += 1;
    }
    assert!(seen.len() == 32 && seen.values().all(|&n| n == 8));
    // Neither a code nor a key gets into a log.
    let p = Pairing::new(&R, hash, 0);
    let said = format!("{p:?} {c:?} {:?}", c.key(hash));
    assert!(!said.contains(&c.plain()) && !said.contains(&c.key(hash).hex()), "{said}");
}

#[test]
fn a_whole_pairing() {
    let mut d = Devices::new();
    let mut p = Pairing::new(&R, hash, 0);
    assert_eq!(p.window(0, Some("https://exemplu.test/"))[0], "Codul:  73K3-9QTX-2GBW      mai tine 5 min 00 s");
    assert_eq!(p.square("https://exemplu.test/telecomanda.html").unwrap().side(), 33);
    assert!(p.square(&"x".repeat(200)).is_none(), "a long address: only the characters");
    assert_eq!(p.key(10).unwrap().hex(), Code::new(&R).key(hash).hex());
    assert!(p.opened(1000, hash, &[1; 32], &[2; 32]));
    // From here on the code is good for nobody.
    assert!(p.key(1001).is_none() && p.code().is_none() && p.square("x").is_none());
    assert!(!p.opened(1002, hash, &[3; 32], &[4; 32]));
    // Before the name: nothing to answer; other rows do nothing.
    assert_eq!(p.answer(2000, Answer::Look, &mut d, 5), None);
    for row in ["control", "m 1 5 5 1", "salut 1 cec3", "impereche 2 x", "impereche 1x", "cadru-intreg", ""] {
        assert!(p.row(2000, row).starts_with("TXT REFUZAT"), "{row}");
        assert_eq!(*p.state(), State::Opened);
    }
    assert_eq!(p.row(3000, "impereche 1  telefon\u{202e} \u{7}Adrian "), "IMP asteapta");
    let (key, digits) = Key::of_device(hash, &[1; 32], &[2; 32]);
    assert_eq!(*p.state(), State::Asking { name: "telefon Adrian".into(), digits: digits.clone() });
    assert_eq!(p.window(3000, None)[0], format!("telefon Adrian, {digits}. Il leg?"));
    // The name cannot be changed under the question.
    assert!(p.row(3001, "impereche 1 altul").starts_with("TXT REFUZAT"));
    // An Enter meant for something else does not count.
    assert_eq!(p.answer(3000 + TOO_SOON - 1, Answer::Look, &mut d, 5), None);
    assert_eq!(p.answer(3000 + TOO_SOON, Answer::Control, &mut d, 5), Some(1));
    assert_eq!(p.answer(9000, Answer::Look, &mut d, 5), None);
    assert_eq!(p.saved(true, &mut d).as_deref(), Some("IMP gata 1 1"));
    assert_eq!(p.saved(true, &mut d), None);
    assert_eq!(*p.state(), State::Paired { id: 1, control: true });
    p.left_by_phone();
    assert!(!p.tick(u64::MAX));
    assert_eq!(*p.state(), State::Paired { id: 1, control: true });
    let one = &d.all()[0];
    assert_eq!((one.name.as_str(), one.added, one.last, one.control, &one.key), ("telefon Adrian", 5, 0, true, &key));
}

#[test]
fn how_a_code_dies() {
    let mut d = Devices::new();
    // Time: at 5 minutes, not before.
    let mut p = Pairing::new(&R, hash, 50);
    assert!(p.key(49 + LIFE).is_some() && p.left(49 + LIFE) == 1);
    assert!(p.key(50 + LIFE).is_none());
    assert_eq!(*p.state(), State::Dead(Dead::Late));
    assert!(!p.opened(51 + LIFE, hash, &[1; 32], &[2; 32]));
    // Three wrong keys.
    let mut p = Pairing::new(&R, hash, 0);
    p.missed(1);
    p.missed(2);
    assert!(p.key(3).is_some());
    p.missed(3);
    assert!(p.key(4).is_none() && *p.state() == State::Dead(Dead::Misses));
    // Esc, with the code on the screen and at the question.
    let mut p = Pairing::new(&R, hash, 0);
    p.cancel();
    assert!(p.key(1).is_none());
    let mut p = at_the_question(&d);
    assert_eq!(p.answer(5000, Answer::No, &mut d, 5), None);
    assert_eq!(p.refusal().as_deref(), Some("IMP nu refuzat de la calculator"));
    // The phone went away: Enter after that does nothing.
    let mut p = at_the_question(&d);
    p.left_by_phone();
    assert_eq!(p.answer(5000, Answer::Look, &mut d, 5), None);
    assert_eq!(*p.state(), State::Dead(Dead::Left));
    // Whoever comes in the last second still gets a minute for the answer, and no more.
    for (after, good) in [(ANSWER - 1, true), (ANSWER, false)] {
        let mut p = Pairing::new(&R, hash, 0);
        assert!(p.opened(LIFE - 1, hash, &[1; 32], &[2; 32]));
        p.row(LIFE, "impereche 1 x");
        let mut e = Devices::new();
        assert_eq!(p.answer(LIFE - 1 + after, Answer::Look, &mut e, 5).is_some(), good);
        assert_eq!(e.all().len(), usize::from(good));
    }
    // The file could not be written: the device is not kept.
    let mut p = at_the_question(&d);
    assert!(p.answer(5000, Answer::Control, &mut d, 5).is_some());
    assert!(p.saved(false, &mut d).unwrap().starts_with("IMP nu "));
    assert!(d.all().is_empty());
    // A full list.
    for i in 0..8 {
        paired(&mut d, i, "x", Answer::Look);
    }
    let mut p = Pairing::new(&R, hash, 0);
    p.opened(0, hash, &[99; 32], &[2; 32]);
    p.row(0, "impereche 1 al noualea");
    assert_eq!(p.answer(5000, Answer::Look, &mut d, 5), None);
    assert!(p.refusal().unwrap().contains("nu a putut"));
    assert_eq!(d.all().len(), 8);
}

/// A million keys, rows and hours in any order: a device gets into the list only after Enter or C at a question, with the
/// right that key gives, and a dead code never comes back.
#[test]
fn any_order_of_events() {
    let mut dice = Dice(24);
    let mut p = Pairing::new(&R, hash, 0);
    let (mut d, mut now, mut dead, mut added) = (Devices::new(), 0, false, 0);
    for _ in 0..1_000_000 {
        now += dice.roll(400) * dice.roll(40);
        let (before, asking) = (d.all().len(), matches!(p.state(), State::Asking { .. }));
        let mut answer = None;
        match dice.roll(12) {
            0 if dice.roll(3) == 0 => {
                p = Pairing::new(&core::array::from_fn(|_| dice.roll(256) as u8), |k, _| [k[0]; 32], now); // quick: its key is not used
                dead = false;
            }
            1 => drop(p.opened(now, hash, &[dice.roll(256) as u8; 32], &[dice.roll(256) as u8; 32])),
            2 | 3 => drop(p.row(now, ["impereche 1 telefon", "impereche 1", "m 1 1 1 1", "impereche"][dice.roll(4) as usize])),
            4 | 5 => answer = Some(Answer::Look),
            6 => answer = Some(Answer::Control),
            7 if dice.roll(4) == 0 => answer = Some(Answer::No),
            8 if dice.roll(4) == 0 => p.missed(now),
            9 if dice.roll(8) == 0 => p.left_by_phone(),
            10 => drop(p.saved(dice.roll(4) > 0, &mut d)),
            _ => drop(p.tick(now)),
        }
        if let Some(a) = answer {
            let id = p.answer(now, a, &mut d, now);
            assert_eq!(id.is_some(), d.all().len() > before);
            if let Some(id) = id {
                assert!(asking && a != Answer::No && !dead);
                assert_eq!(d.get(id).unwrap().control, a == Answer::Control);
                added += 1;
            }
        } else {
            assert!(d.all().len() <= before);
        }
        dead |= matches!(p.state(), State::Dead(_));
        assert!(!dead || p.key(now).is_none() && matches!(p.state(), State::Dead(_)));
        if d.full() {
            d.remove(d.all()[dice.roll(8) as usize].id);
        }
    }
    assert!(added > 1000, "{added}");
}

#[test]
fn the_list_of_the_devices() {
    let mut d = Devices::new();
    assert_eq!(paired(&mut d, 1, "telefon", Answer::Control), 1);
    assert_eq!(paired(&mut d, 2, "", Answer::Look), 2);
    assert_eq!(paired(&mut d, 3, "laptop vechi", Answer::Look), 3);
    assert!(d.used(1, 5000) && !d.used(1, 5001) && d.used(1, 9000) && !d.used(77, 1));
    assert_eq!(d.remove(3).unwrap().name, "laptop vechi");
    assert!(d.remove(3).is_none());
    assert!(d.set_control(2, true) && !d.set_control(2, true) && d.set_control(1, false) && !d.set_control(9, true));
    let file = d.whole();
    assert_eq!(Devices::read(&file), (d.clone(), 0));
    // A number is never given twice.
    assert_eq!(paired(&mut Devices::read(&file).0, 4, "alt", Answer::Look), 4);
    let said = d.list(true, Some(2), |t| format!("[{t}]"));
    assert_eq!(said, "  1  telefon  (doar vedere; adaugat [1001]; ultima data [9000])\n  2  aparat  (si control; adaugat [1002]; legat acum)\n  -  cheia veche, din fisier\n");
    assert!(d.all().iter().all(|o| !said.contains(&o.key.hex()) && !format!("{o:?}").contains(&o.key.hex())));
    assert!(Devices::new().list(false, None, |_| String::new()).starts_with("niciun aparat"));
}

/// The file cut at every byte, then a million files with something broken in them: whatever is read was in the true list,
/// with the same key and no more rights.
#[test]
fn a_broken_file() {
    let mut d = Devices::new();
    for (i, name) in ["telefon Adrian", "laptop", "ăîșț 📱", "x"].iter().enumerate() {
        paired(&mut d, i as u8, name, if i % 2 == 0 { Answer::Look } else { Answer::Control });
    }
    let file = d.whole();
    for cut in (0..file.len()).filter(|&i| file.is_char_boundary(i)) {
        let (r, bad) = Devices::read(&file[..cut]);
        assert_eq!(r.all(), &d.all()[..r.all().len()]);
        assert!(r.all().len() < 4 && (bad > 0 || file[..cut].ends_with('\n') || cut == 0));
    }
    let mut dice = Dice(7);
    let lines: Vec<&str> = file.split_inclusive('\n').collect();
    let mut kept = 0;
    for _ in 0..1_000_000 {
        // A line of the file, spoiled by one to three bytes: out, in, or another in its place.
        let mut l = lines[dice.roll(5) as usize].as_bytes().to_vec();
        let whole = l.clone();
        for _ in 0..=dice.roll(3) {
            let (at, b) = (dice.roll(l.len() as u64) as usize, b" \n\0acv0123456789-+f"[dice.roll(19) as usize]);
            match dice.roll(3) {
                0 => drop(l.remove(at)),
                1 => l.insert(at, b),
                _ => l[at] = b,
            }
            if l.is_empty() {
                break;
            }
        }
        for got in Devices::read(&String::from_utf8_lossy(&l)).0.all() {
            kept += 1;
            // One letter for another cannot be told from a true line; then the line was written so, whole.
            let line = String::from_utf8_lossy(&l).into_owned();
            assert!(line.contains(&got.key.hex()) && line.contains(&format!(" {} {} ", if got.control { 'c' } else { 'v' }, got.key.hex())), "{line:?}");
            assert!(l == whole || !got.name.is_empty());
        }
    }
    assert!(kept > 1000);
    // The same key or number twice: only the first one counts.
    let twice = format!("{}{}", file, lines[1].replace(" v ", " c "));
    let (r, bad) = Devices::read(&twice);
    assert_eq!((r.all(), bad), (d.all(), 1));
    // A number has one form.
    for (good, bad) in [("a 1 ", "a 01 "), ("a 1 ", "a +1 "), (" 1000 ", " +1000 ")] {
        assert!(file.contains(good));
        assert_eq!(Devices::read(&file.replacen(good, bad, 1)).0.all().len(), 3);
    }
    // Too many lines, and a file that is something else.
    let many: String = (1..100).map(|i| format!("a {i} 0 0 v {:064x} n\n", i)).collect();
    assert_eq!(Devices::read(&many).0.all().len(), devices::MAX);
    assert_eq!(Devices::read("ceva\ncu totul altceva"), (Devices::new(), 2));
}

/// Every state of the OS against the table of `IMPERECHERE.md` §4, written here a second time.
#[test]
fn when_control_may_be_given() {
    let mut yes = 0;
    for list in [false, true] {
        for row in [None, Some((3, 7))] {
            for left in [0, 1, 4] {
                for free in [None, Some(0), Some(REST - 1), Some(REST), Some(u64::MAX)] {
                    for who in [Who::Old, Who::Device { control: false }, Who::Device { control: true }] {
                        let got = may(who, &Work { list, row, left, free });
                        let works = row.is_some() || free.is_none();
                        let want = match (works, list, who) {
                            (true, _, _) | (_, _, Who::Device { control: false }) => false,
                            (_, false, _) => true,
                            (_, true, Who::Old) => false,
                            (_, true, Who::Device { .. }) => left == 0 && free >= Some(REST),
                        };
                        assert_eq!(got.is_ok(), want, "{list} {row:?} {left} {free:?} {who:?}: {got:?}");
                        assert!(got.is_ok() || !got.unwrap_err().is_empty());
                        yes += u32::from(want);
                    }
                }
            }
        }
    }
    assert!(yes > 0);
    let w = Work { list: true, row: Some((3, 7)), left: 4, free: None };
    assert_eq!(may(Who::Old, &w).unwrap_err(), "lista lucreaza, randul 3 din 7");
}

#[test]
fn control_ends_by_itself() {
    let mut k = Keeper::new(100);
    assert_eq!(k.step(99 + IDLE, false, false), Step::Stay);
    k.input(99 + IDLE);
    assert_eq!(k.step(100 + IDLE, false, false), Step::Stay);
    assert!(matches!(k.step(99 + 2 * IDLE, false, false), Step::End(w) if w.contains("5 minute")));
    // Work wants to start: said once, then the end, also while the user is busy.
    let mut k = Keeper::new(0);
    assert_eq!(k.step(10, true, false), Step::Notice(NOTICE));
    k.input(40);
    assert_eq!(k.step(9 + NOTICE, true, false), Step::Stay);
    assert!(matches!(k.step(10 + NOTICE, true, false), Step::End(_)));
    // It is gone meanwhile; the next one gives a whole minute again.
    let mut k = Keeper::new(0);
    k.step(10, true, false);
    assert_eq!(k.step(50, false, false), Step::NoLonger);
    assert_eq!(k.step(60, true, false), Step::Notice(NOTICE));
    assert_eq!(k.step(61, true, false), Step::Stay);
    // The GPU works: at once.
    assert!(matches!(Keeper::new(0).step(0, false, true), Step::End(_)));
    assert!(matches!(Keeper::new(0).at_the_computer(), Step::End(_)));
}

#[test]
fn the_square() {
    assert!(Qr::new(&[0; 180]).is_some() && Qr::new(&[0; 181]).is_none());
    let q = Qr::new(b"").unwrap();
    assert_eq!(q.side(), 21);
    // Outside is the white frame; the three large eyes are where a reader looks for them.
    assert!(!q.dark(21, 0) && !q.dark(0, usize::MAX));
    for n in [0, 20, 60, 100, 180] {
        let q = Qr::new(&vec![b'a'; n]).unwrap();
        let far = q.side() - 7;
        for (x, y) in [(0, 0), (far, 0), (0, far)] {
            assert!((0..7).all(|i| q.dark(x + i, y) && q.dark(x, y + i) && q.dark(x + 6, y + i) && q.dark(x + i, y + 6)));
            assert!(q.dark(x + 3, y + 3) && !q.dark(x + 1, y + 1));
        }
    }
}
