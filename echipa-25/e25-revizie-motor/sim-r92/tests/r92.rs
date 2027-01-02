//! Sesiunea 93 a reviziei motorului: regula PB-1 a Cyber-GPU la `2bce077` (576, R92-1).
//! Scrise de noi; predicția în `../PREDICTIE-R92-576.md`, înaintea rulării.
//! Testele TIPĂRESC ce iese; afirmă doar ce e socoteală (numărătoarea din F4).
use nvidia_ga104::pb1_verdict::*;
use std::collections::BTreeMap;

fn arm(loss: f64, v: Option<f64>) -> Arm {
    Arm { steps: ARM_STEPS, loss_last500: loss, v_ratio_median: v, nonfinite: 0, guard_redos: 0 }
}
fn good() -> Pb1Arms {
    Pb1Arms { m: arm(2.0, None), b: arm(2.0010, Some(1.00)), b2: arm(2.0004, Some(0.99)), c: arm(2.0100, Some(1.9)) }
}
const DONE: Pb1Stops = Pb1Stops { m: Stop::Done, b: Stop::Done, b2: Stop::Done, c: Stop::Done };

fn show(caz: &str, a: &Pb1Arms, s: &Pb1Stops) {
    let n = judge_stops(a, s);
    let v = judge_stops_574(a, s);
    println!("{caz}: nou {:?} | 574 {:?}", n, v);
}

#[test]
fn cazuri() {
    // F2: E1 și E2 din sim-r91.
    let mut a = good();
    a.b.steps = 2_100; a.b.v_ratio_median = None; a.b2.steps = 3_000;
    show("F2 E1", &a, &Pb1Stops { b: Stop::Guard, b2: Stop::Clock, ..DONE });
    let mut a = good();
    a.b.steps = 2_100; a.c.steps = 1_500; a.c.v_ratio_median = None;
    show("F2 E2", &a, &Pb1Stops { b: Stop::NonFinite, c: Stop::NonFinite, ..DONE });

    // F3: E3, E8, E9, E11, E12 din sim-r91.
    let mut a = good();
    a.m.guard_redos = 3; a.b.steps = 2_100; a.b.guard_redos = 40;
    show("F3 E3", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    let mut a = good();
    a.b.guard_redos = 40;
    show("F3 E8", &a, &DONE);
    let mut a = good();
    a.b.steps = 0; a.b.loss_last500 = f64::NAN; a.b.v_ratio_median = None;
    show("F3 E9", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    show("F3 E11", &good(), &Pb1Stops { b: Stop::Clock, ..DONE });
    let mut a = good();
    a.m.steps = 3_000;
    show("F3 E12", &a, &Pb1Stops { m: Stop::Guard, ..DONE });

    // F5: B gata la 4.000 cu un nefinit, C tăiat de ceas.
    let mut a = good();
    a.b.nonfinite = 1; a.c.steps = 3_000;
    show("F5", &a, &Pb1Stops { c: Stop::Clock, ..DONE });
    // F5b: la fel, dar pierderea lui B nefinită (fără nefinite numărate).
    let mut a = good();
    a.b.loss_last500 = f64::NAN; a.c.steps = 3_000;
    show("F5b", &a, &Pb1Stops { c: Stop::Clock, ..DONE });
    // F6: B gata la 4.000 cu un nefinit, B' tăiat de ceas.
    let mut a = good();
    a.b.nonfinite = 1; a.b2.steps = 3_000;
    show("F6", &a, &Pb1Stops { b2: Stop::Clock, ..DONE });
    // F6b: B gata cu un nefinit, C cu mediana lipsă (toate 4.000).
    let mut a = good();
    a.b.nonfinite = 1; a.c.v_ratio_median = None;
    show("F6b", &a, &DONE);
    // F7: B oprit de pază, M curat dar cu refaceri 5.
    let mut a = good();
    a.m.guard_redos = 5; a.b.steps = 2_100;
    show("F7", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    // F8: fără `oprit` la niciun rând, B scurt.
    let mut a = good();
    a.b.steps = 2_100;
    show("F8", &a, &Pb1Stops::UNKNOWN);
    println!("F8 judge: {:?}", judge(&a));
    // F9: rânduri amestecate: M fără `oprit`, B `paza`.
    let mut a = good();
    a.b.steps = 2_100;
    show("F9", &a, &Pb1Stops { m: Stop::Unknown, ..Pb1Stops { b: Stop::Guard, ..DONE } });
    // F10: B oprit de pază la 2.100 și B' oprit de pază la 2.100 (ambele), C tăiat.
    let mut a = good();
    a.b.steps = 2_100; a.b2.steps = 2_100; a.c.steps = 100;
    show("F10", &a, &Pb1Stops { b: Stop::Guard, b2: Stop::Guard, c: Stop::Clock, ..DONE });
}

fn kind(v: Pb1) -> &'static str {
    match v {
        Pb1::Trece => "TRECE",
        Pb1::Nu(_) => "NU",
        Pb1::Nedecis(_) => "NEDECIS",
    }
}

#[test]
fn f4_toate_combinatiile() {
    let stops_all = [Stop::Done, Stop::Guard, Stop::NonFinite, Stop::Clock, Stop::List, Stop::Unknown];
    let m_arms: Vec<(Arm, Stop)> = {
        let mut v = vec![];
        for st in [Stop::Done, Stop::Clock, Stop::Guard, Stop::Unknown] {
            for steps in [3_000u32, ARM_STEPS] {
                for nf in [0u64, 1] {
                    for loss in [2.0f64, f64::NAN, 0.0] {
                        v.push((Arm { steps, loss_last500: loss, v_ratio_median: None, nonfinite: nf, guard_redos: 0 }, st));
                    }
                }
            }
        }
        v
    };
    let b_arms: Vec<(Arm, Stop)> = {
        let mut v = vec![];
        for st in stops_all {
            for steps in [0u32, 2_100, ARM_STEPS] {
                for nf in [0u64, 1] {
                    for loss in [2.0010f64, 2.0200, f64::NAN] {
                        for vm in [None, Some(1.0), Some(1.3)] {
                            v.push((Arm { steps, loss_last500: loss, v_ratio_median: vm, nonfinite: nf, guard_redos: 0 }, st));
                        }
                    }
                }
            }
        }
        v
    };
    let c_arms: Vec<(Arm, Stop)> = {
        let mut v = vec![];
        for st in [Stop::Done, Stop::Clock, Stop::NonFinite] {
            for steps in [1_500u32, ARM_STEPS] {
                for vm in [None, Some(1.0), Some(1.9)] {
                    v.push((Arm { steps, loss_last500: 2.01, v_ratio_median: vm, nonfinite: 0, guard_redos: 0 }, st));
                }
            }
        }
        v
    };
    let mut total = 0u64;
    let mut changes: BTreeMap<String, u64> = BTreeMap::new();
    let mut bad_change = 0u64;
    let mut flagged: BTreeMap<String, u64> = BTreeMap::new();
    let mut trece_nou = 0u64;
    let mut trece_574 = 0u64;
    for (m, sm) in &m_arms {
        let m_clean = m.steps == ARM_STEPS && m.nonfinite == 0 && m.loss_last500.is_finite() && m.loss_last500 > 0.0;
        for (b, sb) in &b_arms {
            for (b2, sb2) in &b_arms {
                for (c, sc) in &c_arms {
                    let a = Pb1Arms { m: *m, b: *b, b2: *b2, c: *c };
                    let s = Pb1Stops { m: *sm, b: *sb, b2: *sb2, c: *sc };
                    let n = judge_stops(&a, &s);
                    let o = judge_stops_574(&a, &s);
                    total += 1;
                    if matches!(n, Pb1::Trece) { trece_nou += 1; }
                    if matches!(o, Pb1::Trece) { trece_574 += 1; }
                    if n != o {
                        *changes.entry(format!("{:?} -> {:?}", o, n)).or_default() += 1;
                        let broke = |x: &Arm, st: Stop| x.steps < ARM_STEPS && st.numeric();
                        let expected = m_clean && (broke(b, *sb) || broke(b2, *sb2));
                        if !expected || !matches!(n, Pb1::Nu(_)) { bad_change += 1; }
                    }
                    // Cazul semnalat de ei și înrudite: un B / B' ajuns la 4.000 (gata) care pică PB-1c
                    // (nefinite > 0 sau pierdere nefinită), lângă un M curat, iese altceva decât NU.
                    let fails_c_at_end = |x: &Arm, st: Stop| st == Stop::Done && x.steps == ARM_STEPS
                        && (x.nonfinite > 0 || !x.loss_last500.is_finite());
                    if m_clean && (fails_c_at_end(b, *sb) || fails_c_at_end(b2, *sb2)) && !matches!(n, Pb1::Nu(_)) {
                        *flagged.entry(format!("{:?}", n)).or_default() += 1;
                    }
                }
            }
        }
    }
    println!("F4 combinatii: {total}");
    println!("F4 TRECE: nou {trece_nou}, 574 {trece_574}");
    for (k, v) in &changes { println!("F4 schimbat {k}: {v}"); }
    println!("F4 schimbari in afara lui R92-1 sau nu spre NU: {bad_change}");
    for (k, v) in &flagged { println!("F5-clasa (B gata pica PB-1c, M curat, nu iese NU) {k}: {v}"); }
    let _ = kind;
    assert_eq!(bad_change, 0);
    assert_eq!(trece_nou, trece_574);
}
