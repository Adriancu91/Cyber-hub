//! Sesiunea 94 a reviziei motorului: regula PB-1 a Cyber-GPU la `3d59586` (577, R93-1).
//! Scrise de noi; predicția în `../PREDICTIE-R93-577.md`, înaintea rulării.
//! Testele TIPĂRESC ce iese; afirmă doar ce e socoteală (numărătoarea din G4 / G5).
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
    println!("{caz}: nou {:?} | 576 {:?}", judge_stops(a, s), judge_stops_576(a, s));
}

#[test]
fn cazuri() {
    // G2: F5, F5b, F6, F6b din sim-r92.
    let mut a = good(); a.b.nonfinite = 1; a.c.steps = 3_000;
    show("G2 F5", &a, &Pb1Stops { c: Stop::Clock, ..DONE });
    let mut a = good(); a.b.loss_last500 = f64::NAN; a.c.steps = 3_000;
    show("G2 F5b", &a, &Pb1Stops { c: Stop::Clock, ..DONE });
    let mut a = good(); a.b.nonfinite = 1; a.b2.steps = 3_000;
    show("G2 F6", &a, &Pb1Stops { b2: Stop::Clock, ..DONE });
    let mut a = good(); a.b.nonfinite = 1; a.c.v_ratio_median = None;
    show("G2 F6b", &a, &DONE);

    // G3: F2, F3, F7–F10 din sim-r92.
    let mut a = good(); a.b.steps = 2_100; a.b.v_ratio_median = None; a.b2.steps = 3_000;
    show("G3 E1", &a, &Pb1Stops { b: Stop::Guard, b2: Stop::Clock, ..DONE });
    let mut a = good(); a.b.steps = 2_100; a.c.steps = 1_500; a.c.v_ratio_median = None;
    show("G3 E2", &a, &Pb1Stops { b: Stop::NonFinite, c: Stop::NonFinite, ..DONE });
    let mut a = good(); a.m.guard_redos = 3; a.b.steps = 2_100; a.b.guard_redos = 40;
    show("G3 E3", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    let mut a = good(); a.b.guard_redos = 40;
    show("G3 E8", &a, &DONE);
    let mut a = good(); a.b.steps = 0; a.b.loss_last500 = f64::NAN; a.b.v_ratio_median = None;
    show("G3 E9", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    show("G3 E11", &good(), &Pb1Stops { b: Stop::Clock, ..DONE });
    let mut a = good(); a.m.steps = 3_000;
    show("G3 E12", &a, &Pb1Stops { m: Stop::Guard, ..DONE });
    let mut a = good(); a.m.guard_redos = 5; a.b.steps = 2_100;
    show("G3 F7", &a, &Pb1Stops { b: Stop::Guard, ..DONE });
    let mut a = good(); a.b.steps = 2_100;
    show("G3 F8", &a, &Pb1Stops::UNKNOWN);
    println!("G3 F8 judge: {:?}", judge(&a));
    let mut a = good(); a.b.steps = 2_100;
    show("G3 F9", &a, &Pb1Stops { m: Stop::Unknown, ..Pb1Stops { b: Stop::Guard, ..DONE } });
    let mut a = good(); a.b.steps = 2_100; a.b2.steps = 2_100; a.c.steps = 100;
    show("G3 F10", &a, &Pb1Stops { b: Stop::Guard, b2: Stop::Guard, c: Stop::Clock, ..DONE });

    // G6: B tăiat de ceas la 3.000 cu un nefinit numărat, M curat, restul bun.
    let mut a = good(); a.b.steps = 3_000; a.b.nonfinite = 1;
    show("G6", &a, &Pb1Stops { b: Stop::Clock, ..DONE });
    // G7: B oprit de `lista` la 3.000 cu pierderea NaN.
    let mut a = good(); a.b.steps = 3_000; a.b.loss_last500 = f64::NAN;
    show("G7", &a, &Pb1Stops { b: Stop::List, ..DONE });
    // G8: B fără `oprit` la 4.000 cu un nefinit, C tăiat de ceas.
    let mut a = good(); a.b.nonfinite = 1; a.c.steps = 3_000;
    show("G8", &a, &Pb1Stops { b: Stop::Unknown, c: Stop::Clock, ..DONE });
}

#[test]
fn g4_g5_toate_combinatiile() {
    let stops_all = [Stop::Done, Stop::Guard, Stop::NonFinite, Stop::Clock, Stop::List, Stop::Unknown];
    let mut m_arms: Vec<(Arm, Stop)> = vec![];
    for st in [Stop::Done, Stop::Clock, Stop::Guard, Stop::Unknown] {
        for steps in [3_000u32, ARM_STEPS] {
            for nf in [0u64, 1] {
                for loss in [2.0f64, f64::NAN, 0.0] {
                    m_arms.push((Arm { steps, loss_last500: loss, v_ratio_median: None, nonfinite: nf, guard_redos: 0 }, st));
                }
            }
        }
    }
    let mut b_arms: Vec<(Arm, Stop)> = vec![];
    for st in stops_all {
        for steps in [0u32, 2_100, ARM_STEPS] {
            for nf in [0u64, 1] {
                for loss in [2.0010f64, 2.0200, f64::NAN] {
                    for vm in [None, Some(1.0), Some(1.3)] {
                        b_arms.push((Arm { steps, loss_last500: loss, v_ratio_median: vm, nonfinite: nf, guard_redos: 0 }, st));
                    }
                }
            }
        }
    }
    let mut c_arms: Vec<(Arm, Stop)> = vec![];
    for st in [Stop::Done, Stop::Clock, Stop::NonFinite] {
        for steps in [1_500u32, ARM_STEPS] {
            for vm in [None, Some(1.0), Some(1.9)] {
                c_arms.push((Arm { steps, loss_last500: 2.01, v_ratio_median: vm, nonfinite: 0, guard_redos: 0 }, st));
            }
        }
    }
    let fails_c = |x: &Arm| x.nonfinite > 0 || !x.loss_last500.is_finite();
    let (mut total, mut bad_change, mut trece_n, mut trece_o, mut g5_changes) = (0u64, 0u64, 0u64, 0u64, 0u64);
    let mut changes: BTreeMap<String, u64> = BTreeMap::new();
    let mut third: BTreeMap<String, u64> = BTreeMap::new();
    for (m, sm) in &m_arms {
        let m_clean = m.steps == ARM_STEPS && m.nonfinite == 0 && m.loss_last500.is_finite() && m.loss_last500 > 0.0;
        for (b, sb) in &b_arms {
            for (b2, sb2) in &b_arms {
                for (c, sc) in &c_arms {
                    let a = Pb1Arms { m: *m, b: *b, b2: *b2, c: *c };
                    let s = Pb1Stops { m: *sm, b: *sb, b2: *sb2, c: *sc };
                    let n = judge_stops(&a, &s);
                    let o = judge_stops_576(&a, &s);
                    total += 1;
                    if matches!(n, Pb1::Trece) { trece_n += 1; }
                    if matches!(o, Pb1::Trece) { trece_o += 1; }
                    if n != o {
                        let kind_o = match o { Pb1::Nedecis(w) => format!("NEDECIS {w:?}"), x => format!("{x:?}") };
                        *changes.entry(format!("{kind_o} -> {n:?}")).or_default() += 1;
                        let end_bad = |x: &Arm, st: Stop| st == Stop::Done && x.steps == ARM_STEPS && fails_c(x);
                        let expected = m_clean && (end_bad(b, *sb) || end_bad(b2, *sb2));
                        if !expected || !matches!(n, Pb1::Nu(_)) || !matches!(o, Pb1::Nedecis(_)) { bad_change += 1; }
                    }
                    // G5: fără motiv de oprire la niciun braț.
                    if *sm == Stop::Unknown && *sb == Stop::Unknown && *sb2 == Stop::Unknown && n != o { g5_changes += 1; }
                    // A treia ordine: B / B' scurt tăiat de ceas sau de listă, care pică PB-1c, lângă M curat.
                    let cut_bad = |x: &Arm, st: Stop| matches!(st, Stop::Clock | Stop::List) && x.steps < ARM_STEPS && fails_c(x);
                    if m_clean && (cut_bad(b, *sb) || cut_bad(b2, *sb2)) && !matches!(n, Pb1::Nu(_)) {
                        let k = match n { Pb1::Nedecis(w) => format!("NEDECIS {w:?}"), x => format!("{x:?}") };
                        *third.entry(k).or_default() += 1;
                    }
                }
            }
        }
    }
    println!("G4 combinatii: {total}; TRECE nou {trece_n}, 576 {trece_o}");
    for (k, v) in &changes { println!("G4 schimbat {k}: {v}"); }
    println!("G4 schimbari in afara lui R93-1 sau nu NEDECIS -> NU: {bad_change}");
    println!("G5 schimbari fara motiv de oprire: {g5_changes}");
    for (k, v) in &third { println!("G6-clasa (B scurt ceas/lista pica PB-1c, M curat, nu iese NU) {k}: {v}"); }
    assert_eq!(bad_change, 0);
    assert_eq!(trece_n, trece_o);
    assert_eq!(g5_changes, 0);
}

/// G9: propunerea R94-1 (a reviziei, nu a lor), ca să-i vedem urmarea pe grilă înainte s-o trimitem.
fn propunere(a: &Pb1Arms, s: &Pb1Stops) -> Pb1 {
    let n = judge_stops(a, s);
    if matches!(n, Pb1::Nedecis(Why::StopUnclear)) { return n; }
    let m_clean = a.m.steps == ARM_STEPS && a.m.nonfinite == 0 && a.m.loss_last500.is_finite() && a.m.loss_last500 > 0.0;
    let cut_nf = |x: &Arm, st: Stop| matches!(st, Stop::Clock | Stop::List) && x.steps < ARM_STEPS && x.nonfinite > 0;
    if m_clean && (cut_nf(&a.b, s.b) || cut_nf(&a.b2, s.b2)) { return Pb1::Nu(Why::NonFinite); }
    n
}

#[test]
fn g9_propunerea_r94_1() {
    let mut a = good(); a.b.steps = 3_000; a.b.nonfinite = 1;
    println!("G9 G6: prop {:?} | nou {:?}", propunere(&a, &Pb1Stops { b: Stop::Clock, ..DONE }), judge_stops(&a, &Pb1Stops { b: Stop::Clock, ..DONE }));
    let mut a = good(); a.b.steps = 0; a.b.loss_last500 = f64::NAN; a.b.v_ratio_median = None;
    println!("G9 B lista 0 pasi pierdere NaN: prop {:?}", propunere(&a, &Pb1Stops { b: Stop::List, ..DONE }));
    let stops_all = [Stop::Done, Stop::Guard, Stop::NonFinite, Stop::Clock, Stop::List, Stop::Unknown];
    let mut m_arms = vec![];
    for st in [Stop::Done, Stop::Clock, Stop::Guard, Stop::Unknown] { for steps in [3_000u32, ARM_STEPS] { for nf in [0u64, 1] { for loss in [2.0f64, f64::NAN, 0.0] {
        m_arms.push((Arm { steps, loss_last500: loss, v_ratio_median: None, nonfinite: nf, guard_redos: 0 }, st)); } } } }
    let mut b_arms = vec![];
    for st in stops_all { for steps in [0u32, 2_100, ARM_STEPS] { for nf in [0u64, 1] { for loss in [2.0010f64, 2.0200, f64::NAN] { for vm in [None, Some(1.0), Some(1.3)] {
        b_arms.push((Arm { steps, loss_last500: loss, v_ratio_median: vm, nonfinite: nf, guard_redos: 0 }, st)); } } } } }
    let mut c_arms = vec![];
    for st in [Stop::Done, Stop::Clock, Stop::NonFinite] { for steps in [1_500u32, ARM_STEPS] { for vm in [None, Some(1.0), Some(1.9)] {
        c_arms.push((Arm { steps, loss_last500: 2.01, v_ratio_median: vm, nonfinite: 0, guard_redos: 0 }, st)); } } }
    let (mut tn, mut tp, mut bad) = (0u64, 0u64, 0u64);
    let mut ch: BTreeMap<String, u64> = BTreeMap::new();
    let mut left: BTreeMap<String, u64> = BTreeMap::new();
    for (m, sm) in &m_arms { for (b, sb) in &b_arms { for (b2, sb2) in &b_arms { for (c, sc) in &c_arms {
        let a = Pb1Arms { m: *m, b: *b, b2: *b2, c: *c };
        let s = Pb1Stops { m: *sm, b: *sb, b2: *sb2, c: *sc };
        let (n, p) = (judge_stops(&a, &s), propunere(&a, &s));
        if matches!(n, Pb1::Trece) { tn += 1; }
        if matches!(p, Pb1::Trece) { tp += 1; }
        if n != p {
            let k = match n { Pb1::Nedecis(w) => format!("NEDECIS {w:?}"), x => format!("{x:?}") };
            *ch.entry(k).or_default() += 1;
            if !matches!(n, Pb1::Nedecis(_)) || !matches!(p, Pb1::Nu(_)) { bad += 1; }
        }
        let m_clean = m.steps == ARM_STEPS && m.nonfinite == 0 && m.loss_last500.is_finite() && m.loss_last500 > 0.0;
        let cut_bad = |x: &Arm, st: Stop| matches!(st, Stop::Clock | Stop::List) && x.steps < ARM_STEPS && (x.nonfinite > 0 || !x.loss_last500.is_finite());
        if m_clean && (cut_bad(b, *sb) || cut_bad(b2, *sb2)) && !matches!(p, Pb1::Nu(_)) && !matches!(p, Pb1::Nedecis(Why::StopUnclear)) {
            let nf_any = (cut_bad(b, *sb) && b.nonfinite > 0) || (cut_bad(b2, *sb2) && b2.nonfinite > 0);
            *left.entry(format!("{p:?} nefinite>0 la bratul taiat: {nf_any}")).or_default() += 1;
        }
    } } } }
    println!("G9 TRECE: nou {tn}, propunere {tp}");
    for (k, v) in &ch { println!("G9 schimbat {k} -> NU: {v}"); }
    println!("G9 schimbari care nu sunt NEDECIS -> NU: {bad}");
    for (k, v) in &left { println!("G9 ramas in clasa G6 {k}: {v}"); }
    assert_eq!(bad, 0);
    assert_eq!(tn, tp);
}
