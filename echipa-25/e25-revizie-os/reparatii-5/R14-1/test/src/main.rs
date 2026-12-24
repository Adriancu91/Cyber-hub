// R14-1 (e25-revizie-os): the decision of `ckpt_513_find` (OS main b04649d1, kernel/src/drivers/gpu_i14.rs) on the head of
// a checkpoint, written again here over the real `ckpt_guard` of Cyber-GPU 1951888: today's rule and the repaired one.
// Only the signature part; the checks after it (start, step, budget, the five regions) are the same in both and not modelled.
use nvidia_ga104::ckpt_guard as g;

const PHASE_END: &str = "faza pe bucati";

/// Today: Ok = taken; Err = why not.
fn today(theirs: &str, oprit: Option<&str>, sig: &str) -> Result<(), String> {
    find(theirs, oprit, sig, false, false)
}
fn repaired(theirs: &str, oprit: Option<&str>, sig: &str, nf_where: bool) -> Result<(), String> {
    find(theirs, oprit, sig, nf_where, true)
}
fn after_patches(patch: &str) -> Option<String> {
    if let Some((base, f, i)) = g::data_of(patch) {
        return g::with_data(&after_patches(base)?, f, i).ok();
    }
    let (row, k) = patch.rsplit_once("; bucati ")?;
    let k: usize = k.parse().ok().filter(|k| *k > 1)?;
    let (head, rest) = row.split_once("; lot ")?;
    let (lot, rest) = rest.split_once(" x ")?;
    let (n, tail) = rest.split_once(';')?;
    let n: usize = n.parse().ok()?;
    Some(format!("{}; lot {} x {};{}; dupa bucati {}", head, lot, n.checked_mul(k)?, tail, k))
}
fn find(theirs: &str, oprit: Option<&str>, sig: &str, before_k5_ok: bool, fixed: bool) -> Result<(), String> {
    let from_patches = oprit == Some(PHASE_END) && after_patches(theirs).as_deref() == Some(sig);
    let before_k5 = fixed
        && before_k5_ok
        && oprit.is_none()
        && g::data_of(theirs).is_none()
        && g::data_of(sig).is_some_and(|(base, _, _)| base == theirs);
    if !(theirs == sig || from_patches || before_k5) {
        if g::data_of(sig).is_some() {
            g::resume_data_verdict(theirs, sig)?;
        }
        return Err(format!("punctul de pe disc e al altui rand ({})", theirs));
    }
    if oprit == Some(PHASE_END) && !from_patches {
        return Err(String::from("capatul fazei pe bucati"));
    }
    Ok(())
}

fn main() {
    let f = g::sha256_hex(b"ferestre S230");
    let i = g::sha256_hex(b"index fb5501ec");
    let f2 = g::sha256_hex(b"alte ferestre");
    // The shape of A2's token-phase signature (the words are synthetic; only their order matters).
    let base = "vocabular 16384 E 768; pasi 170000; lot 6 x 512; ferestre pachet; dupa bucati 4";
    let patch_base = "vocabular 16384 E 768; pasi 170000; lot 6 x 128; ferestre pachet; bucati 4";
    let now = g::with_data(base, &f, &i).unwrap();
    let now_other_data = g::with_data(base, &f2, &i).unwrap();
    let other_row = g::with_data("vocabular 16384 E 768; pasi 160000; lot 6 x 512; ferestre pachet; dupa bucati 4", &f, &i).unwrap();
    // (name, point's signature, oprit, run's signature, --nefinit-unde, today expected Ok?, repaired expected Ok?)
    let cases: Vec<(&str, String, Option<&str>, String, bool, bool, bool)> = vec![
        ("A  punctul 88.000 (36dee32, fara amprenta), randul Q-25 + --nefinit-unde", base.into(), None, now.clone(), true, false, true),
        ("B  acelasi punct, randul Q-25 FARA --nefinit-unde (o rulare care scrie)", base.into(), None, now.clone(), false, false, false),
        ("C  punct vechi al altui rand, cu --nefinit-unde", base.into(), None, other_row.clone(), true, false, false),
        ("D  punct vechi = capatul fazei pe bucati, cu --nefinit-unde", patch_base.into(), Some(PHASE_END), now.clone(), true, false, false),
        ("E  punct vechi cu acelasi text dar oprit la buget, cu --nefinit-unde", base.into(), Some("buget"), now.clone(), true, false, false),
        ("F  punct cu amprenta, aceleasi date, fara --nefinit-unde", now.clone(), None, now.clone(), false, true, true),
        ("G  punct cu amprenta, alte date, cu --nefinit-unde", now.clone(), None, now_other_data.clone(), true, false, false),
        ("H  capatul fazei pe bucati cu amprenta -> simboluri, fara --nefinit-unde", g::with_data(patch_base, &f, &i).unwrap(), Some(PHASE_END), now.clone(), false, true, true),
    ];
    let (mut bad_today, mut bad_fixed) = (0, 0);
    for (name, theirs, oprit, sig, nf, want_t, want_r) in &cases {
        let t = today(theirs, *oprit, sig);
        let r = repaired(theirs, *oprit, sig, *nf);
        let ok_t = t.is_ok() == *want_t;
        let ok_r = r.is_ok() == *want_r;
        if !ok_t { bad_today += 1; }
        if !ok_r { bad_fixed += 1; }
        println!("{}\n   azi:     {} {}\n   reparat: {} {}", name,
            if t.is_ok() { "PRIMIT" } else { "refuzat" }, t.err().unwrap_or_default(),
            if r.is_ok() { "PRIMIT" } else { "refuzat" }, r.err().unwrap_or_default());
        let _ = (ok_t, ok_r);
    }
    // What "today" is expected to do is today's code: the only case where the wish differs is A.
    println!("\nabateri fata de asteptare: azi {} (asteptat 0: azi se comporta cum e scris), reparat {}", bad_today, bad_fixed);
    let a_today = today(&cases[0].1, None, &cases[0].3);
    println!("cazul A azi: {}", a_today.as_ref().err().map(|s| s.as_str()).unwrap_or("PRIMIT"));
    println!("cazul A reparat: {}", if repaired(&cases[0].1, None, &cases[0].3, true).is_ok() { "PRIMIT" } else { "refuzat" });
    if bad_fixed != 0 || a_today.is_ok() {
        std::process::exit(1);
    }
}
