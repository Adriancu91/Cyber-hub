//! The predictions: ../../predictii/T2c.md, W1, and the library's part of W5 - W9.

use cyber_telecomanda_avertizare::{Answer, Ask, Gate, Guard, Held, IDLE, KNOWN, Kind, NOTICE, READ, Row, SURE, Step, Work, stops};

fn row(n: u32, began: u64) -> Work {
    let name = format!("antrenare model-513, partea {n}");
    Work::Row(Row { n, of: 6, kind: if n % 2 == 1 { Kind::Training } else { Kind::Measure }, name, began, point: Some(began), again: true, clock: Some(began + 7200) })
}

/// The number in a message `AVZ <nr> ...` or `INT <nr> ...`.
fn number(m: &str) -> u32 {
    m.split_whitespace().nth(1).unwrap().parse().unwrap()
}

/// With control over the row `w` since `now`.
fn over(w: &Work, now: u64) -> Guard {
    let mut g = Guard::new(true);
    let Ask::Warn(m) = g.ask(now, w, true) else { panic!("fara avertizare") };
    assert_eq!(g.answer(now, &format!("stiu {}", number(&m)), w), Answer::Go);
    g.begin(now, w).unwrap();
    g
}

#[test]
fn off_is_as_today() {
    let mut g = Guard::new(false);
    assert_eq!(g.ask(10, &row(3, 5), true), Ask::Refuse("placa lucreaza, randul 3 din 6 (doar vedere)".into()));
    assert!(g.begin(10, &row(3, 5)).is_err());
    assert_eq!(g.ask(10, &Work::Free, true), Ask::Go);
    g.begin(10, &Work::Free).unwrap();
    assert_eq!(g.row(11, "k 1 1 Escape 0", &Work::Free), Gate::Do);
    assert_eq!(g.step(10_000, &Work::Free), Step::Stay);
    assert_eq!(g.step(10_001, &row(1, 10_001)), Step::End("placa video lucreaza"));
    g.end(10_001, "placa video lucreaza");
    assert!(g.lines().is_empty());
    // On, but asked by a page that cannot show the warning.
    assert!(matches!(Guard::new(true).ask(10, &row(3, 5), false), Ask::Refuse(_)));
}

#[test]
fn no_control_without_the_warning() {
    let w = row(3, 5);
    let mut g = Guard::new(true);
    assert!(g.begin(10, &w).is_err());
    let Ask::Warn(m) = g.ask(10, &w, true) else { panic!() };
    assert!(g.begin(11, &w).is_err(), "avertizarea aratata nu e un raspuns");
    let Ask::Warn(m2) = g.ask(12, &w, true) else { panic!() };
    assert_ne!(number(&m), number(&m2));
    assert_eq!(g.answer(12, &format!("stiu {}", number(&m)), &w), Answer::Nothing, "raspuns la una veche");
    assert_eq!(g.answer(12 + READ, &format!("stiu {}", number(&m2)), &w), Answer::Nothing, "prea tarziu");
    // Another row by the time of the answer: a new warning; by the time of the password: refused.
    let Ask::Warn(m) = g.ask(100, &w, true) else { panic!() };
    let Answer::Warn(m) = g.answer(101, &format!("stiu {}", number(&m)), &row(4, 101)) else { panic!() };
    assert_eq!(g.answer(102, &format!("stiu {}", number(&m)), &row(4, 101)), Answer::Go);
    assert!(g.begin(103, &row(5, 103)).is_err());
    let Ask::Warn(m) = g.ask(200, &w, true) else { panic!() };
    assert_eq!(g.answer(201, &format!("stiu {}", number(&m)), &w), Answer::Go);
    assert!(g.begin(201 + KNOWN, &w).is_err());
}

#[test]
fn what_may_stop_the_work_waits_for_one_more_yes() {
    assert!(stops("Escape", 0) && stops("KeyC", 2) && stops("KeyC", 3) && !stops("KeyC", 0) && !stops("KeyC", 1) && !stops("Enter", 2));
    let w = row(3, 5);
    let mut g = over(&w, 10);
    assert_eq!(g.row(11, "k 1 1 KeyA 0", &w), Gate::Do);
    let Gate::Ask(m) = g.row(12, "k 2 1 Escape 0", &w) else { panic!() };
    assert_eq!(m, format!("INT {} 30 tasta Escape 0", number(&m)));
    for (line, want) in [("k 3 0 Escape 0", Gate::Do), ("k 4 1 Escape 0", Gate::Drop), ("t 5 dd", Gate::Drop), ("m 6 5 5 1", Gate::Drop), ("m 7 5 5 0", Gate::Do), ("sus 8", Gate::Do)] {
        assert_eq!(g.row(12, line, &w), want, "{line}");
    }
    assert_eq!(g.answer(13, "da 999", &w), Answer::Nothing);
    let yes = format!("da {}", number(&m));
    assert_eq!(g.answer(13, &yes, &w), Answer::Do(Held::Key { code: "Escape".into(), modifiers: 0 }));
    assert_eq!(g.answer(13, &yes, &w), Answer::Nothing, "o singura data");
    // Renounced; too late.
    let Gate::Ask(m) = g.row(14, "k 9 1 KeyC 2", &w) else { panic!() };
    assert_eq!(g.answer(14, &format!("nu {}", number(&m)), &w), Answer::Nothing);
    assert_eq!(g.answer(14, &format!("da {}", number(&m)), &w), Answer::Nothing);
    let Gate::Ask(m) = g.command(15, "opreste-antrenarea acum parola-mea", &w) else { panic!() };
    assert_eq!(g.answer(15 + SURE, &format!("da {}", number(&m)), &w), Answer::Nothing);
    assert_eq!(g.step(15 + SURE, &w), Step::Stay);
    let Gate::Ask(m) = g.command(50, "opreste-antrenarea acum parola-mea", &w) else { panic!() };
    assert_eq!(g.answer(51, &format!("da {}", number(&m)), &w), Answer::Do(Held::Command("opreste-antrenarea acum parola-mea".into())));
    assert!(matches!(g.row(52, "tasta Esc", &w), Gate::Refuse(_)), "randurile vechi nu ocolesc intrebarea");
    assert!(!g.files());
    g.end(60, "vedere");
    let lines = g.lines();
    assert_eq!(lines, [
        "telecomanda: control cu placa ocupata: inceput; randul 3 din 6, in lucru de 5 s",
        "telecomanda: control cu placa ocupata: incheiat; randul 3 din 6, a tinut 50 s, taste 1, clicuri 0; confirmate: Escape, opreste-antrenarea; de ce: vedere",
    ]);
    // A free board asks nothing.
    let mut g = Guard::new(true);
    g.begin(0, &Work::Free).unwrap();
    assert_eq!((g.row(1, "k 1 1 Escape 0", &Work::Free), g.command(1, "reporneste", &Work::Free), g.files()), (Gate::Do, Gate::Do, true));
}

#[test]
fn it_ends_by_itself() {
    let w = row(3, 5);
    let mut g = over(&w, 100);
    for t in 101..400 {
        assert_eq!(g.row(t, &format!("m {t} {t} 5 0"), &w), Gate::Do);
        match g.step(t, &w) {
            Step::Stay => assert_ne!(t, 100 + IDLE - NOTICE),
            Step::Say(m) => assert_eq!((t, m.as_str()), (100 + IDLE - NOTICE, "TXT CONTROLUL SE INCHEIE in 30 s: nicio tasta si niciun clic")),
            other => panic!("{t}: {other:?}"),
        }
    }
    assert!(matches!(g.step(100 + IDLE, &w), Step::End(_)));
    // A key after the notice starts it again.
    let mut g = over(&w, 100);
    assert!(matches!(g.step(390, &w), Step::Say(_)));
    assert_eq!(g.row(391, "t 1 a", &w), Gate::Do);
    assert_eq!(g.step(400, &w), Step::Stay);
    assert!(matches!(g.step(391 + IDLE, &w), Step::End(_)));
}

#[test]
fn another_row_asks_again() {
    let (a, b) = (row(3, 5), row(4, 500));
    let mut g = over(&a, 490);
    assert_eq!(g.row(500, "t 1 abc", &b), Gate::Drop, "inainte sa intrebe `step`");
    let Step::Warn(m) = g.step(500, &b) else { panic!() };
    assert_eq!(g.row(501, "t 2 abc", &b), Gate::Drop);
    assert_eq!(g.step(501, &b), Step::Stay);
    assert_eq!(g.answer(502, &format!("stiu {}", number(&m)), &b), Answer::Nothing);
    assert_eq!(g.row(503, "t 3 abc", &b), Gate::Do);
    let lines = g.lines();
    assert!(lines.len() == 3 && lines[1].contains("incheiat; randul 3 din 6") && lines[2].contains("inceput; randul 4 din 6"), "{lines:?}");
    // The row ends: nothing is asked any more; what waited is gone.
    let Gate::Ask(q) = g.row(504, "k 4 1 Escape 0", &b) else { panic!() };
    assert_eq!(g.step(505, &Work::Free), Step::Say("AVZ 0".into()));
    assert_eq!(g.answer(505, &format!("da {}", number(&q)), &Work::Free), Answer::Nothing);
    assert!(g.lines()[0].ends_with("taste 3, clicuri 0; MASURATOARE ATINSA; de ce: randul s-a terminat"));
    assert_eq!(g.row(506, "k 5 1 Escape 0", &Work::Free), Gate::Do);
    // A new one begins and nobody answers; or the answer is no.
    let Step::Warn(m) = g.step(600, &row(5, 600)) else { panic!() };
    assert_eq!(g.step(600 + READ - 1, &row(5, 600)), Step::Stay);
    assert!(matches!(g.step(600 + READ, &row(5, 600)), Step::End(_)));
    assert!(matches!(g.answer(601, &format!("nu {}", number(&m)), &row(5, 600)), Answer::End(_)));
}

#[test]
fn the_example_in_the_document() {
    let w = Work::Row(Row { n: 3, of: 6, kind: Kind::Training, name: "antrenare\nmodel-513".into(), began: 1000, point: Some(5700), again: true, clock: Some(8280) });
    let mut g = Guard::new(true);
    assert_eq!(g.ask(6040, &w, true), Ask::Warn("AVZ 1 60\nfel antrenare\nrand 3 6\nde 5040\nreia 1\npunct 340\nceas 2240\nce antrenare model-513".into()));
    let mut g = Guard::new(true);
    assert_eq!(g.ask(6040, &Work::Pause { left: 2 }, true), Ask::Warn("AVZ 1 60\nfel pauza\nraman 2".into()));
}

/// W1: a million things in any order. A second, simple account of what was said is kept here, and compared.
#[test]
fn a_million_things_in_any_order() {
    let mut seed = 0x9E37_79B9_7F4A_7C15u64;
    let mut dice = |n: u64| {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        seed % n
    };
    let mut g = Guard::new(true);
    let (mut now, mut work, mut rows) = (1000u64, Work::Free, 0u32);
    // Warnings and questions shown: (number, the row's start, when) ; the rows somebody knows about.
    let (mut warned, mut asked): (Vec<(u32, u64)>, Vec<(u32, String)>) = (vec![], vec![]);
    let mut known: Option<u64> = None;
    let (mut control, mut done, mut drops, mut yes) = (false, 0, 0, 0);
    let began = |w: &Work| if let Work::Row(r) = w { Some(r.began) } else { None };
    let mut shown = 0;
    let note = |m: &str, w: &Work, warned: &mut Vec<(u32, u64)>, now: u64| if let Some(b) = began(w) { warned.push((number(m), b)); now } else { 0 };
    for i in 0..1_000_000u32 {
        now += [0, 0, 0, 1, 1, 7, 40][dice(7) as usize] * u64::from(dice(12) == 0);
        match dice(600) {
            0..4 => {
                now += 1; // two rows do not begin in the same second
                rows += 1;
                work = row(rows, now);
            }
            4 => work = Work::Free,
            5 => work = Work::Pause { left: 2 },
            _ => {}
        }
        let line = match dice(12) {
            0 => format!("k {i} 1 Escape 0"),
            1 => format!("k {i} 1 KeyC 2"),
            2 => format!("k {i} 0 KeyC 2"),
            3 => format!("m {i} 5 5 {}", dice(8)),
            4 => format!("t {i} abc"),
            5 => ["", "k", "k 5", "m 1 2", "tasta Esc", "text x", "k 1 1", "t", "m 1 2 3 999"][dice(9) as usize].into(),
            _ => format!("k {i} 1 KeyA 0"),
        };
        match dice(20) {
            0 if !control => {
                if let Ask::Warn(m) = g.ask(now, &work, true) { shown = note(&m, &work, &mut warned, now) }
            }
            1 | 2 => {
                // Mostly the newest question, sometimes any number.
                let nr = if dice(4) == 0 { dice(50) as u32 } else { warned.last().map_or(0, |w| w.0).max(asked.last().map_or(0, |a| a.0)) };
                let word = ["stiu", "stiu", "da", "da", "nu", "altceva"][dice(6) as usize];
                let hit = warned.iter().find(|w| w.0 == nr).map(|w| w.1);
                match g.answer(now, &format!("{word} {nr}"), &work) {
                    Answer::Do(held) => {
                        assert!(control && word == "da" && began(&work).is_none_or(|b| Some(b) == known));
                        let what = asked.iter().position(|a| a.0 == nr).expect("un da fara intrebare");
                        let text = match held { Held::Key { code, .. } => code, Held::Command(c) => c };
                        assert_eq!(asked.remove(what).1, text);
                        yes += 1;
                    }
                    Answer::Warn(m) => shown = note(&m, &work, &mut warned, now),
                    Answer::End(_) => { g.end(now, "x"); control = false; }
                    Answer::Go => { assert_eq!(word, "stiu"); known = hit.or(known); }
                    // Known only from the newest warning, in its time.
                    Answer::Nothing => if word == "stiu" && hit.is_some() && hit == began(&work) && warned.last().is_some_and(|w| w.0 == nr) && now < shown + READ { known = hit },
                }
            }
            3 if !control => control = g.begin(now, &work).is_ok(),
            4 => match g.command(now, "opreste", &work) {
                Gate::Do => assert!(control && began(&work).is_none()),
                Gate::Ask(m) => asked.push((number(&m), "opreste".into())),
                _ => {}
            },
            5 if dice(40) == 0 => { g.end(now, "x"); control = false; }
            6 | 7 => match g.step(now, &work) {
                Step::Warn(m) => shown = note(&m, &work, &mut warned, now),
                Step::End(_) => { g.end(now, "x"); control = false; }
                _ => {}
            },
            _ => match g.row(now, &line, &work) {
                Gate::Do => {
                    assert!(control);
                    // Letting go, or a move with nothing pressed, is no input.
                    let input = !(line.starts_with("k") && line.split(' ').nth(2) != Some("1") || line.starts_with("m") && line.split(' ').nth(4).is_none_or(|b| b == "0" || b == "999"));
                    if let (true, Some(b)) = (input, began(&work)) {
                        assert_eq!(known, Some(b), "{line}: placa lucreaza si nimeni n-a spus ca stie");
                        assert!(!line.contains("1 Escape") && !line.contains("1 KeyC"), "{line}");
                        done += 1;
                    }
                }
                Gate::Ask(m) => asked.push((number(&m), line.split(' ').nth(3).unwrap().into())),
                Gate::Drop => drops += 1,
                Gate::Refuse(_) => {}
            },
        }
        for l in g.lines() {
            assert!(l.starts_with("telecomanda: control cu placa ocupata: ") && !l.contains('\n') && !l.contains("abc"));
        }
    }
    println!("{done} randuri facute cu placa ocupata, {drops} oprite, {yes} confirmate, {rows} randuri de lista");
    assert!(done > 10_000 && drops > 1_000 && yes > 500, "proba n-a incercat destul: {done} {drops} {yes}");
}
