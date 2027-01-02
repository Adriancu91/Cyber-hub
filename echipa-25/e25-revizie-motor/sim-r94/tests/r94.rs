//! Sesiunea 95 a reviziei motorului: regula PB-1 a Cyber-GPU la `ef6a72f` (578, R94-1).
//! Scrise de noi; predicția în `../PREDICTIE-R94-578.md`, înaintea rulării.
//! Testele TIPĂRESC ce iese; afirmă doar ce e socoteală (numărătorile de pe grilă).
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
    println!("{caz}: nou {:?} | 577 {:?}", judge_stops(a, s), judge_stops_577(a, s));
}

fn m_clean(m: &Arm) -> bool {
    m.steps == ARM_STEPS && m.nonfinite == 0 && m.loss_last500.is_finite() && m.loss_last500 > 0.0
}
fn cut(st: Stop) -> bool {
    matches!(st, Stop::Clock | Stop::List)
}

/// Propunerea reviziei din `sim-r93` (sesiunea 94), scrisă peste regula din 577: aceeași funcție, doar alt nume.
fn propunere(a: &Pb1Arms, s: &Pb1Stops) -> Pb1 {
    let n = judge_stops_577(a, s);
    if matches!(n, Pb1::Nedecis(Why::StopUnclear)) {
        return n;
    }
    let cut_nf = |x: &Arm, st: Stop| cut(st) && x.steps < ARM_STEPS && x.nonfinite > 0;
    if m_clean(&a.m) && (cut_nf(&a.b, s.b) || cut_nf(&a.b2, s.b2)) {
        return Pb1::Nu(Why::NonFinite);
    }
    n
}

#[test]
fn cazuri() {
    // H2: G6 cu ceas și cu listă, și la 0 pași.
    for (nume, st, pasi) in [("ceas", Stop::Clock, 3_000u32), ("lista", Stop::List, 3_000), ("lista 0 pasi", Stop::List, 0)] {
        let mut a = good();
        a.b.steps = pasi;
        a.b.nonfinite = 1;
        show(&format!("H2 B {nume}"), &a, &Pb1Stops { b: st, ..DONE });
        let mut a = good();
        a.b2.steps = pasi;
        a.b2.nonfinite = 1;
        show(&format!("H2 B' {nume}"), &a, &Pb1Stops { b2: st, ..DONE });
    }
    // H3: G7.
    let mut a = good();
    a.b.steps = 3_000;
    a.b.loss_last500 = f64::NAN;
    show("H3 G7", &a, &Pb1Stops { b: Stop::List, ..DONE });
    // Fără M curat: tot NEDECIS.
    let mut a = good();
    a.b.steps = 3_000;
    a.b.nonfinite = 1;
    a.m.nonfinite = 1;
    show("H2 fara M curat", &a, &Pb1Stops { b: Stop::Clock, ..DONE });

    // H7: rândurile raportului.
    let rand = |p: &str| {
        [
            "pb1 brat M pasi 4000 oprit gata pierdere500 2.0000 v_median lipsa nefinite 0 refaceri 0".to_string(),
            format!("pb1 brat B pasi 0 oprit ceas pierdere500 {p} v_median lipsa nefinite 0 refaceri 0"),
            "pb1 brat B' pasi 4000 oprit gata pierdere500 2.0004 v_median 0.99 nefinite 0 refaceri 0".to_string(),
            "pb1 brat C pasi 4000 oprit gata pierdere500 2.0100 v_median 1.9 nefinite 0 refaceri 0".to_string(),
        ]
    };
    for p in ["NaN", "nan", "lipsa"] {
        let r = rand(p);
        match parse_report(r.iter().map(String::as_str)) {
            Ok((a, s)) => println!("H7 pierdere500 {p}: citit, verdict {:?}", judge_stops(&a, &s)),
            Err(e) => println!("H7 pierdere500 {p}: eroare \"{e}\""),
        }
    }
}

#[test]
fn h4_h5_h6_h8_grila() {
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
    let losses = [2.0f64, f64::NAN, 0.0, f64::INFINITY];
    let (mut total, mut bad_change, mut trece_n, mut trece_o) = (0u64, 0u64, 0u64, 0u64);
    let (mut h5_diff, mut h6_changes, mut h8_checked, mut h8_diff) = (0u64, 0u64, 0u64, 0u64);
    let mut changes: BTreeMap<String, u64> = BTreeMap::new();
    let mut left: BTreeMap<String, u64> = BTreeMap::new();
    for (m, sm) in &m_arms {
        for (b, sb) in &b_arms {
            for (b2, sb2) in &b_arms {
                for (c, sc) in &c_arms {
                    let a = Pb1Arms { m: *m, b: *b, b2: *b2, c: *c };
                    let s = Pb1Stops { m: *sm, b: *sb, b2: *sb2, c: *sc };
                    let n = judge_stops(&a, &s);
                    let o = judge_stops_577(&a, &s);
                    total += 1;
                    trece_n += u64::from(matches!(n, Pb1::Trece));
                    trece_o += u64::from(matches!(o, Pb1::Trece));
                    let cut_nf = |x: &Arm, st: Stop| cut(st) && x.steps < ARM_STEPS && x.nonfinite > 0;
                    if n != o {
                        let kind_o = match o { Pb1::Nedecis(w) => format!("NEDECIS {w:?}"), x => format!("{x:?}") };
                        *changes.entry(format!("{kind_o} -> {n:?}")).or_default() += 1;
                        let expected = m_clean(m) && (cut_nf(b, *sb) || cut_nf(b2, *sb2));
                        if !expected || n != Pb1::Nu(Why::NonFinite) || o != Pb1::Nedecis(Why::Incomplete) {
                            bad_change += 1;
                        }
                    }
                    // H5: regula lor față de propunerea mea.
                    if n != propunere(&a, &s) {
                        h5_diff += 1;
                    }
                    // H6: fără motivul de oprire la niciun braț.
                    if *sm == Stop::Unknown && *sb == Stop::Unknown && *sb2 == Stop::Unknown && n != o {
                        h6_changes += 1;
                    }
                    // Ce rămâne NEDECIS în clasa „B / B' tăiat cu PB-1c picat, M curat”.
                    let cut_bad = |x: &Arm, st: Stop| {
                        cut(st) && x.steps < ARM_STEPS && (x.nonfinite > 0 || !x.loss_last500.is_finite())
                    };
                    if m_clean(m) && (cut_bad(b, *sb) || cut_bad(b2, *sb2)) && !matches!(n, Pb1::Nu(_)) {
                        let k = match n { Pb1::Nedecis(w) => format!("NEDECIS {w:?}"), x => format!("{x:?}") };
                        let nf = cut_nf(b, *sb) || cut_nf(b2, *sb2);
                        *left.entry(format!("{k}, nefinite>0 la bratul taiat: {nf}")).or_default() += 1;
                    }
                    // H8: la un braț tăiat, doar pierderea schimbată nu mută verdictul.
                    for which in 0..2 {
                        let (x, st) = if which == 0 { (b, *sb) } else { (b2, *sb2) };
                        if !cut(st) {
                            continue;
                        }
                        for l in losses {
                            let mut a2 = a;
                            let mut y = *x;
                            y.loss_last500 = l;
                            if which == 0 { a2.b = y } else { a2.b2 = y }
                            h8_checked += 1;
                            if judge_stops(&a2, &s) != n {
                                h8_diff += 1;
                            }
                        }
                    }
                }
            }
        }
    }
    println!("H4 combinatii: {total}; TRECE nou {trece_n}, 577 {trece_o}");
    for (k, v) in &changes {
        println!("H4 schimbat {k}: {v}");
    }
    println!("H4 schimbari in afara lui R94-1 sau nu incomplet -> NU: {bad_change}");
    for (k, v) in &left {
        println!("H4 ramas in clasa (B taiat pica PB-1c, M curat) {k}: {v}");
    }
    println!("H5 deosebiri fata de propunerea sim-r93: {h5_diff}");
    println!("H6 schimbari fara motiv de oprire: {h6_changes}");
    println!("H8 verificari {h8_checked}, verdict mutat doar de pierdere la un brat taiat: {h8_diff}");
    assert_eq!(bad_change, 0);
    assert_eq!(trece_n, trece_o);
    assert_eq!(h5_diff, 0);
    assert_eq!(h6_changes, 0);
    assert_eq!(h8_diff, 0);
}
