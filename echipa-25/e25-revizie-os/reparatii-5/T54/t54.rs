// T54 (e25-revizie-os, trecerea 54): the decisions of OS `main` `d1adf89a`, isolated, on the processor.
// Written by us from the OS code read (not copied as a whole): `reluare::row_phase`, `gpu_i14::ckpt_513_after_patches`
// (without the K5 fingerprint), the choice in `ckpt_513_find` + the `Err(..) if after_k > 0` arm, `punct_nou_at` (only
// whether it writes the agreement), and the list loop of `auto.rs` (every row runs, whatever the row before said).
// Build: rustc -O t54.rs && ./t54     (no dependencies)

const PHASE_END: &str = "faza pe bucati incheiata";

// --- reluare::row_phase (d1adf89a, r. 90-108), without the K5 strip (no fingerprint in these signatures)
fn row_phase(point: Option<(&str, Option<&str>, usize)>, steps: usize, agreed: bool) -> (bool, &'static str) {
    let Some((sig, stopped, step)) = point else { return (false, "niciun punct de control") };
    if agreed {
        return (false, "rulare noua");
    }
    if stopped == Some(PHASE_END) {
        return (true, "capatul fazei pe bucati");
    }
    let tokens = sig.rsplit_once("; ").is_some_and(|(_, last)| last.starts_with("dupa bucati "));
    match (tokens, stopped.is_none() && step > 0 && step < steps) {
        (true, true) => (true, "simboluri, neterminata"),
        (true, false) => (false, "rulare terminata"),
        (false, _) => (false, "nu e o faza pe bucati incheiata"),
    }
}

// --- gpu_i14::ckpt_513_after_patches (r. 23739-23752), without the fingerprint branch
fn after_patches(patch: &str) -> Option<String> {
    let (row, k) = patch.rsplit_once("; bucati ")?;
    let k: usize = k.parse().ok().filter(|k| *k > 1)?;
    let (head, rest) = row.split_once("; lot ")?;
    let (lot, rest) = rest.split_once(" x ")?;
    let (n, tail) = rest.split_once(';')?;
    let n: usize = n.parse().ok()?;
    Some(format!("{}; lot {} x {};{}; dupa bucati {}", head, lot, n.checked_mul(k)?, tail, k))
}

// --- the probe's signature, the shape of `ckpt_513_signature` + the phase words (only the parts that matter here)
fn sig(steps: usize, s: Option<u32>, patches: bool) -> String {
    let mut r = format!("arh 513; pasi {}; rata kronos 0.0006 600 1800 9000", steps);
    if let Some(s) = s {
        r.push_str(&format!("; trecere proba {}", s as f64));
    }
    r.push_str("; start pachet; lot 6 x 128; ferestre pachet");
    if patches {
        r.push_str("; bucati 4");
    } else {
        r = after_patches(&format!("{}; bucati 4", r)).unwrap();
    }
    r
}

// --- the T54-2 repair (`gpu_i14::probe_end_of` + the line after `row_phase` in `row_phase_513`)
fn probe_end_of(sig: &str) -> Option<f64> {
    sig.split("; ").find_map(|part| part.strip_prefix("trecere proba ")).and_then(|v| v.trim().parse::<f64>().ok())
}

#[derive(Debug, PartialEq)]
enum Probe {
    PatchesFromStep1, // punct-proba.ck rewritten (the probe runs)
    TokensResumed,    // the phase end taken
    Refused,          // "trecerea la simboluri ... REFUZATA", nothing sent
}

/// What a `--faza-bucati` probe with `--trecere-proba s_now` (0 = none) does with the head of `punct-proba.ck`.
fn probe_run(point: Option<(&str, Option<&str>, usize)>, steps: usize, s_now: u32, repaired: bool) -> Probe {
    let (mut tokens, _) = row_phase(point, steps, false);
    if repaired && tokens && point.is_some_and(|(sg, _, _)| probe_end_of(sg) != (s_now > 0).then(|| f64::from(s_now))) {
        tokens = false;
    }
    let s = (s_now > 0).then_some(s_now);
    let ours = sig(steps, s, !tokens);
    let Some((theirs, stopped, _)) = point else { return Probe::PatchesFromStep1 };
    let from_patches = stopped == Some(PHASE_END) && after_patches(theirs).as_deref() == Some(ours.as_str());
    let found = theirs == ours || from_patches;
    match (found, tokens) {
        (true, true) => Probe::TokensResumed,
        (false, true) => Probe::Refused, // Err(why) if after_k > 0
        (_, false) => Probe::PatchesFromStep1, // a probe: "pornesc de la pasul 1", punct-proba.ck rewritten
    }
}

// --- the list of LISTA-NOPTII variant A: what happens to punct.ck 117 064
struct Disk {
    punct_step: usize,
    aside_copy: bool,
    leftover_new: bool, // a `.nou` of a cut copy: `punct-deoparte` says NU
    agreement: bool,
    aside_refused: bool, // T54-1 repair: ASIDE_REFUSED
}

fn run_list(rows: &[&str], d: &mut Disk, repaired: bool) -> Vec<String> {
    let mut out = Vec::new();
    d.aside_refused = false; // auto.rs: cleared at the list's start (repair)
    for r in rows {
        // auto.rs: every row runs; the text of the one before does not stop the list
        match *r {
            "antrenare punct-deoparte" => {
                let line = if d.leftover_new { "antrenare punct-deoparte: NU: a ramas .nou" } else { d.aside_copy = true; "antrenare punct-deoparte: GATA" };
                if repaired {
                    d.aside_refused = line.contains(": NU:");
                }
                out.push(line.to_string());
            }
            "antrenare punct-nou 117064" => {
                if repaired && d.aside_refused {
                    out.push("antrenare punct-nou: REFUZAT (T54-1)".into());
                } else if d.punct_step == 117064 {
                    d.agreement = true;
                    out.push("antrenare punct-nou: ACORD scris".into());
                } else {
                    out.push("antrenare punct-nou: REFUZAT: pasul numit".into());
                }
            }
            "<randul noptii>" => {
                // T46-2: a 16-layer row over the 12-layer punct.ck only with the agreement; its first checkpoint (4 000) replaces it
                if d.punct_step == 117064 && !d.agreement {
                    out.push("rand: REFUZAT (T46-2), nimic trimis".into());
                } else {
                    d.agreement = false;
                    d.punct_step = 4000;
                    out.push("rand: punct.ck scris dupa pasul 4000".into());
                }
            }
            _ => {}
        }
    }
    out
}

fn main() {
    let mut fail = 0;
    let mut check = |name: &str, got: String, want: &str| {
        let ok = got == want;
        if !ok {
            fail += 1;
        }
        println!("{} {}: {}{}", if ok { "OK " } else { "NU " }, name, got, if ok { String::new() } else { format!("   (asteptat: {})", want) });
    };

    let list = ["antrenare punct-513", "antrenare punct-deoparte", "antrenare punct-nou 117064", "<randul noptii>", "<randul noptii>", "antrenare punct-513"];
    for repaired in [false, true] {
        println!("\n== {} ==", if repaired { "CU REPARATIA" } else { "COD DE AZI (d1adf89a)" });
        // 1. copy refused -> ?
        let mut d = Disk { punct_step: 117064, aside_copy: false, leftover_new: true, agreement: false, aside_refused: false };
        let out = run_list(&list, &mut d, repaired);
        let lost = d.punct_step != 117064 && !d.aside_copy;
        check("1 varianta A, copia NU", format!("{} | 117064 pierdut fara copie: {}", out[0..3].join(" / "), lost), if repaired { "antrenare punct-deoparte: NU: a ramas .nou / antrenare punct-nou: REFUZAT (T54-1) / rand: REFUZAT (T46-2), nimic trimis | 117064 pierdut fara copie: false" } else { "antrenare punct-deoparte: NU: a ramas .nou / antrenare punct-nou: ACORD scris / rand: punct.ck scris dupa pasul 4000 | 117064 pierdut fara copie: true" });
        // 2. copy done -> as today
        let mut d = Disk { punct_step: 117064, aside_copy: false, leftover_new: false, agreement: false, aside_refused: false };
        let out = run_list(&list, &mut d, repaired);
        check("2 varianta A, copia GATA", format!("{} | copie: {}", out[0..3].join(" / "), d.aside_copy), "antrenare punct-deoparte: GATA / antrenare punct-nou: ACORD scris / rand: punct.ck scris dupa pasul 4000 | copie: true");
        // 2b. variant B (no copy row) -> as today
        let mut d = Disk { punct_step: 117064, aside_copy: false, leftover_new: false, agreement: false, aside_refused: false };
        let lb = ["antrenare punct-513", "antrenare punct-nou 117064", "<randul noptii>"];
        let out = run_list(&lb, &mut d, repaired);
        check("2b varianta B", out.join(" / "), "antrenare punct-nou: ACORD scris / rand: punct.ck scris dupa pasul 4000");

        // 3. PF-4 probe stopped at its change of phase, then another --faza-bucati probe
        let left = sig(8000, Some(600), true);
        let p = Some((left.as_str(), Some(PHASE_END), 2181usize));
        check("3a proba fara --trecere-proba dupa PF-4", format!("{:?}", probe_run(p, 8000, 0, repaired)), if repaired { "PatchesFromStep1" } else { "Refused" });
        check("3b proba cu alt S (900) dupa PF-4", format!("{:?}", probe_run(p, 8000, 900, repaired)), if repaired { "PatchesFromStep1" } else { "Refused" });
        // 3c. PF-4 cut in the middle of its tokens
        let mid = sig(8000, Some(600), false);
        let pm = Some((mid.as_str(), None, 5000usize));
        check("3c proba fara S dupa PF-4 taiata pe simboluri", format!("{:?}", probe_run(pm, 8000, 0, repaired)), if repaired { "PatchesFromStep1" } else { "Refused" });
        // 4. the same PF-4 probe again: resumes its second phase
        check("4 aceeasi proba PF-4 (S 600)", format!("{:?}", probe_run(p, 8000, 600, repaired)), "TokensResumed");
        check("4b aceeasi proba PF-4 taiata pe simboluri", format!("{:?}", probe_run(pm, 8000, 600, repaired)), "TokensResumed");
        // 4c. an ordinary probe's phase end (no S) and an ordinary probe: as today
        let plain = sig(26000, None, true);
        check("4c proba obisnuita, capatul ei", format!("{:?}", probe_run(Some((plain.as_str(), Some(PHASE_END), 20000)), 26000, 0, repaired)), "TokensResumed");
    }
    println!("\n{}", if fail == 0 { "TOATE CA IN ASTEPTARE" } else { "ABATERI" });
    std::process::exit(if fail == 0 { 0 } else { 1 });
}
