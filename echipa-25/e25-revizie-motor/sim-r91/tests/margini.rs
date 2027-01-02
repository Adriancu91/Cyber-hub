//! Sesiunea 92 a reviziei motorului: cazuri de margine pentru `pb1_verdict::judge_stops` / `parse_arm_row`
//! la Cyber-GPU `6eb8e34` (R91-1). Scrise de noi; predicția în `../PREDICTIE-R91-574.md`, înaintea rulării.
//! Fiecare test TIPĂREȘTE ce iese (nu afirmă predicția), ca rezultatul să fie citit față de predicție.
use nvidia_ga104::pb1_verdict::*;

fn arm(loss: f64, v: Option<f64>) -> Arm {
    Arm { steps: ARM_STEPS, loss_last500: loss, v_ratio_median: v, nonfinite: 0, guard_redos: 0 }
}
fn good() -> Pb1Arms {
    Pb1Arms { m: arm(2.0, None), b: arm(2.0010, Some(1.00)), b2: arm(2.0004, Some(0.99)), c: arm(2.0100, Some(1.9)) }
}
const DONE: Pb1Stops = Pb1Stops { m: Stop::Done, b: Stop::Done, b2: Stop::Done, c: Stop::Done };

fn show(caz: &str, v: Pb1) {
    println!("{caz}: {:?} = {}", v, text(v));
}
fn show_row(caz: &str, row: &str) {
    match parse_arm_row(row) {
        Ok((n, a, s)) => println!("{caz}: citit {:?} {:?} pierdere500={} v={:?}", n, s, a.loss_last500, a.v_ratio_median),
        Err(e) => println!("{caz}: EROARE {e}"),
    }
}

#[test]
fn margini() {
    // E1: B stricat de pază, B' tăiat de ceas.
    let mut a = good();
    a.b.steps = 2_100; a.b.v_ratio_median = None;
    a.b2.steps = 3_000;
    show("E1", judge_stops(&a, &Pb1Stops { b: Stop::Guard, b2: Stop::Clock, ..DONE }));

    // E2: B oprit de nefinit, C (martorul stricat) oprit de nefinit.
    let mut a = good();
    a.b.steps = 2_100; a.c.steps = 1_500; a.c.v_ratio_median = None;
    show("E2", judge_stops(&a, &Pb1Stops { b: Stop::NonFinite, c: Stop::NonFinite, ..DONE }));

    // E3: B oprit de pază cu 40 de refaceri, M 3.
    let mut a = good();
    a.m.guard_redos = 3; a.b.steps = 2_100; a.b.guard_redos = 40;
    show("E3", judge_stops(&a, &Pb1Stops { b: Stop::Guard, ..DONE }));

    // E4–E7: rândurile.
    show_row("E4", "pb1 brat B\u{2032} pasi 4000 oprit gata pierdere500 2.0 v_median 1.0 nefinite 0 refaceri 0");
    show_row("E4b", "pb1 brat B\u{2019} pasi 4000 oprit gata pierdere500 2.0 v_median 1.0 nefinite 0 refaceri 0");
    show_row("E5", "pb1 brat B pasi 4000 oprit gata pierdere500 2,0010 v_median 1.0 nefinite 0 refaceri 0");
    show_row("E6", "pb1 brat B pasi 4.000 oprit gata pierdere500 2.0010 v_median 1.0 nefinite 0 refaceri 0");
    for x in ["nan", "NaN", "inf", "-inf", "-nan", "+inf", "infinity", "-NaN"] {
        show_row(&format!("E7 {x}"), &format!("pb1 brat B pasi 90 oprit nefinit pierdere500 {x} v_median lipsa nefinite 0 refaceri 0"));
    }

    // E8: B face 4.000 de pași cu 40 de refaceri, M 0.
    let mut a = good();
    a.b.guard_redos = 40;
    show("E8", judge_stops(&a, &DONE));

    // E9: B oprit de pază la pasul 0.
    let mut a = good();
    a.b.steps = 0; a.b.loss_last500 = f64::NAN; a.b.v_ratio_median = None;
    show("E9", judge_stops(&a, &Pb1Stops { b: Stop::Guard, ..DONE }));

    // E11: B oprit de `ceas` exact la 4.000 (ceasul cade după ultimul pas).
    show("E11", judge_stops(&good(), &Pb1Stops { b: Stop::Clock, ..DONE }));

    // E12: M oprit de pază, B bun: incomplet.
    let mut a = good();
    a.m.steps = 3_000;
    show("E12", judge_stops(&a, &Pb1Stops { m: Stop::Guard, ..DONE }));

    // E13: un rând cu tab-uri și spații duble.
    show_row("E13", "pb1\tbrat  B   pasi 4000 oprit gata pierdere500 2.0 v_median 1.0 nefinite 0 refaceri 0");
    // E14: rândul cu prefixul de timp al jurnalului (cum apar rândurile kronos: în raport).
    show_row("E14", "kronos: pb1 brat B pasi 4000 oprit gata pierdere500 2.0 v_median 1.0 nefinite 0 refaceri 0");
}
