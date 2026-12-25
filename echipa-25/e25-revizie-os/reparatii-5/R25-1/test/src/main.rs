// e25-revizie-os, trecerea 25 (P6-613 / P6-600 / P6-309, OS `017a301b`): a CPU model of how `train_513_resident`
// treats "the first step", written from the code read (gpu_i14.rs: `prepare` r. 18778-19862, `run_steps` r. 20007-20140,
// the start-up line r. 16237, the R-3 line r. 21134). SIMULARE on the processor; it does not replace QEMU.
// `k` = the step of the whole run (`prepare(st, k)` reads batch k, step k + 1); the loop runs k = start .. steps,
// start = the checkpoint's `done` (0 for a new run).

#[derive(Clone, Copy, PartialEq)]
enum Rule {
    Today,    // "first step" = k == 0 (and the R-3 check at k < slots)
    Repaired, // "first step" = k == start (and k < start + slots)
}
#[derive(Clone, Copy, Default)]
struct Row {
    dead: bool,   // --fara-zone-moarte
    once: bool,   // --greutati-o-data
    v10opt: bool, // --pas-v10-opt (start-up f16 copies of the weights)
    slots: bool,  // --doua-locuri (two batch slots)
}
#[derive(Debug, Default)]
struct Out {
    steps_run: usize,
    refused: Option<&'static str>,
    checks: usize,          // lists `dead_zones::check` looked at
    said_checked: bool,     // the start-up line says the list is checked
    r3_da_line: bool,       // the closing "R-3: ... check: ... DA" line
    stale_first_step: bool, // a step read f16 weight copies never written in this run
}

fn run(rule: Rule, row: Row, start: usize, steps: usize) -> Out {
    let first = |k: usize| match rule {
        Rule::Today => k == 0,
        Rule::Repaired => k == start,
    };
    let n_slots = if row.slots { 2 } else { 1 };
    let check_now = |k: usize| match rule {
        Rule::Today => k < n_slots,
        Rule::Repaired => k < start + n_slots,
    };
    let mut o = Out { said_checked: row.dead, ..Default::default() };
    let mut once_mask: Option<()> = None;
    let mut dead_seen = false;
    let mut copies_written = false; // f16 copies of the CURRENT weights (written by the start-up list, then by each opt:pas)
    for k in start..steps {
        // prepare(st, k)
        let profile = first(k); // `mprof` is built only at the "first step"
        if row.dead && check_now(k) {
            o.checks += 1;
            if first(k) {
                dead_seen = true;
            }
        }
        if row.once {
            if first(k) {
                if !profile {
                    o.refused = Some("pasul 1 nu are profil");
                    break;
                }
                once_mask = Some(());
            }
            if once_mask.is_none() {
                o.refused = Some("NU A RULAT: greutati o data: lipsesc semnele copiilor");
                break;
            }
        }
        // run_steps: the start-up list goes before the step's parts, only at the "first step"
        if row.v10opt && first(k) {
            copies_written = true;
        }
        if row.v10opt && !copies_written {
            o.stale_first_step = true;
        }
        o.steps_run += 1;
        if row.v10opt {
            copies_written = true; // opt:pas writes the copies the next step reads
        }
    }
    o.r3_da_line = dead_seen;
    o
}

fn main() {
    let r3 = Row { dead: true, ..Default::default() };
    let r3s = Row { dead: true, slots: true, ..Default::default() };
    let once = Row { once: true, slots: true, ..Default::default() };
    let v10 = Row { v10opt: true, ..Default::default() };
    // (name, row, start, steps, what is right)
    type Ok = fn(&Out, &Row) -> bool;
    let good: Ok = |o, row| {
        o.refused.is_none()
            && !o.stale_first_step
            && (!row.dead || (o.checks == if row.slots { 2 } else { 1 } && o.r3_da_line && o.said_checked))
    };
    let cases: [(&str, Row, usize, usize); 8] = [
        ("(a) R-3, rulare noua de la pasul 1", r3, 0, 200),
        ("(b) R-3, reluare din 88.000", r3, 88_000, 88_200),
        ("(c) R-3 + --doua-locuri, rulare noua", r3s, 0, 200),
        ("(d) R-3 + --doua-locuri, reluare din 88.000", r3s, 88_000, 88_200),
        ("(e) --greutati-o-data, rulare noua", once, 0, 200),
        ("(f) --greutati-o-data, reluare (sau faza a doua)", once, 92_000, 170_000),
        ("(g) --pas-v10-opt, rulare noua", v10, 0, 200),
        ("(h) --pas-v10-opt, reluare", v10, 4_000, 8_000),
    ];
    let mut bad = [0usize; 2];
    for (name, row, start, steps) in cases.iter() {
        for (i, rule) in [Rule::Today, Rule::Repaired].iter().enumerate() {
            let o = run(*rule, *row, *start, *steps);
            let ok = good(&o, row);
            if !ok {
                bad[i] += 1;
            }
            println!(
                "  {:8} {:52} pasi {:6} refuz {:58} check {} DA {} vechi {}  {}",
                if i == 0 { "azi" } else { "reparat" },
                name,
                o.steps_run,
                format!("{:?}", o.refused),
                o.checks,
                o.r3_da_line,
                o.stale_first_step,
                if ok { "BINE" } else { "GRESIT" }
            );
        }
    }
    println!("R25-1: azi {} gresite, reparat {} gresite", bad[0], bad[1]);
    std::process::exit(if bad[0] > 0 && bad[1] == 0 { 0 } else { 1 });
}
