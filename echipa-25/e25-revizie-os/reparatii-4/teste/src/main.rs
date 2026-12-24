//! e25-revizie-os, round 4: processor tests of R4-1 and R4-2 (SIMULARE: the logic ported by hand from
//! cyber-universe `main` at bb77acc6, in the same order of steps; no kernel, no board, no QEMU).
//! Each test runs today's logic and the repaired one; it passes only if today fails and repaired works.

use std::collections::BTreeMap;

// ---------------------------------------------------------------- R4-1: the phase of a `--faza-bucati` row (K5)

const DATA_TAG: &str = "; date ferestre ";
const INDEX_TAG: &str = " index ";
const PHASE_END: &str = "faza pe bucati incheiata";

fn is_hex(s: &str) -> bool {
    s.len() == 64 && s.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b))
}

/// nvidia_ga104::ckpt_guard::with_data (cyber-gpu 253b531).
fn with_data(sig: &str, w: &str, i: &str) -> Option<String> {
    if !is_hex(w) || !is_hex(i) || sig.contains(DATA_TAG) {
        return None;
    }
    Some(format!("{}{}{}{}{}", sig, DATA_TAG, w, INDEX_TAG, i))
}

/// nvidia_ga104::ckpt_guard::data_of.
fn data_of(sig: &str) -> Option<(&str, &str, &str)> {
    let at = sig.find(DATA_TAG)?;
    let rest = &sig[at + DATA_TAG.len()..];
    let (w, rest) = rest.split_at_checked(64)?;
    let i = rest.strip_prefix(INDEX_TAG)?;
    if !is_hex(w) || !is_hex(i) {
        return None;
    }
    Some((&sig[..at], w, i))
}

/// gpu_i14::ckpt_513_after_patches (P6-599 form).
fn after_patches(patch: &str) -> Option<String> {
    if let Some((base, f, i)) = data_of(patch) {
        return with_data(&after_patches(base)?, f, i);
    }
    let (row, k) = patch.rsplit_once("; bucati ")?;
    let k: usize = k.parse().ok().filter(|k| *k > 1)?;
    let (head, rest) = row.split_once("; lot ")?;
    let (lot, rest) = rest.split_once(" x ")?;
    let (n, tail) = rest.split_once(';')?;
    let n: usize = n.parse().ok()?;
    Some(format!("{}; lot {} x {};{}; dupa bucati {}", head, lot, n.checked_mul(k)?, tail, k))
}

/// shell::reluare::row_phase; `fixed` = with R4-1.
fn row_phase(point: Option<(&str, Option<&str>, usize)>, steps: usize, agreed: bool, fixed: bool) -> (bool, &'static str) {
    let Some((sig, stopped, step)) = point else { return (false, "niciun punct de control") };
    if agreed {
        return (false, "rulare noua, ceruta cu `antrenare punct-nou`");
    }
    if stopped == Some(PHASE_END) {
        return (true, "punctul de pe disc e capatul fazei pe bucati");
    }
    let sig = if fixed { data_of(sig).map_or(sig, |(b, _, _)| b) } else { sig };
    let tokens = sig.rsplit_once("; ").is_some_and(|(_, last)| last.starts_with("dupa bucati "));
    match (tokens, stopped.is_none() && step > 0 && step < steps) {
        (true, true) => (true, "punctul de pe disc e din faza pe simboluri, neterminata"),
        (true, false) => (false, "punctul de pe disc e al unei rulari terminate"),
        (false, _) => (false, "punctul de pe disc nu e al unei faze pe bucati incheiate"),
    }
}

/// What a `--faza-bucati` row does at its start (`train_513_resident`: row_phase_513, the signature, ckpt_513_find,
/// the branches after it), for one checkpoint on the disk.
fn row_start(base_patch: &str, fp: Option<&str>, disk: (&str, Option<&str>, usize), steps: usize, fixed: bool) -> String {
    let (tokens, why) = row_phase(Some(disk), steps, false, fixed);
    let patch_sig = format!("{}; bucati 4", base_patch);
    let mut sig = if tokens { after_patches(&patch_sig).unwrap() } else { patch_sig.clone() };
    if let Some(f) = fp {
        sig = with_data(&sig, f, f).unwrap();
    }
    let after_k = tokens;
    let (theirs, oprit, done) = disk;
    let from_patches = oprit == Some(PHASE_END) && after_patches(theirs).as_deref() == Some(sig.as_str());
    if theirs == sig || from_patches {
        return format!("faza {} ({}); REIAU dupa pasul {}", if tokens { "SIMBOLURI" } else { "BUCATI" }, why, done);
    }
    if after_k {
        return String::from("trecerea la simboluri REFUZATA; nimic trimis");
    }
    // ckpt_513_row_done(dir, path, sig): only the signature is compared.
    if after_patches(&sig).as_deref() == Some(theirs) {
        return format!("faza BUCATI ({}); randul --faza-bucati REFUZAT: ambele faze sunt gata; nimic trimis", why);
    }
    format!("faza BUCATI ({}); pornesc de la pasul 1", why)
}

fn test_r4_1() -> bool {
    println!("== R4-1: rândul --faza-bucati reluat după o tăiere în faza pe simboluri (amprenta K5)");
    let base = "vocabular 32000 E 768 capete 12 straturi 12 context 512; pasi 400; lot 2 x 128; date reale S141; mixt 1; F7 0; ferestre pachet";
    let fp = "db77b0f5".repeat(8);
    let patch_fp = with_data(&format!("{}; bucati 4", base), &fp, &fp).unwrap();
    let token_fp = after_patches(&patch_fp).unwrap();
    let cut = (token_fp.as_str(), None, 300usize);
    let today = row_start(base, Some(&fp), cut, 400, false);
    let fixed = row_start(base, Some(&fp), cut, 400, true);
    println!("  punctul de pe disc: faza pe simboluri, pasul 300 din 400, cu amprenta");
    println!("  azi:     {}", today);
    println!("  reparat: {}", fixed);
    let mut ok = today.contains("ambele faze sunt gata") && fixed.contains("REIAU dupa pasul 300") && fixed.contains("SIMBOLURI");
    // The night's normal road (both rows, no cut) is the same today and repaired.
    let end = (patch_fp.as_str(), Some(PHASE_END), 200usize);
    let (a, b) = (row_start(base, Some(&fp), end, 400, false), row_start(base, Some(&fp), end, 400, true));
    println!("  rândul 2 al nopții (capătul fazei pe bucăți): azi „{}”, reparat „{}”", a, b);
    ok &= a == b && a.contains("SIMBOLURI");
    // The 8 cases of the boot test (no fingerprint): the same answers; the 5 new ones with fingerprint: the expected ones.
    let token = after_patches(&format!("{}; bucati 4", base)).unwrap();
    let patch = format!("{}; bucati 4", base);
    let old_cases: [(Option<(&str, Option<&str>, usize)>, bool, bool); 8] = [
        (None, false, false),
        (Some((&patch, None, 200)), false, false),
        (Some((&patch, Some(PHASE_END), 200)), false, true),
        (Some((&patch, Some(PHASE_END), 200)), true, false),
        (Some((&token, None, 300)), false, true),
        (Some((&token, Some("buget"), 300)), false, false),
        (Some((&token, None, 400)), false, false),
        (Some(("model; pasi 400", None, 200)), false, false),
    ];
    let same = old_cases.iter().all(|(p, ag, want)| row_phase(*p, 400, *ag, false).0 == *want && row_phase(*p, 400, *ag, true).0 == *want);
    println!("  cele 8 cazuri fără amprentă ale testului de pornire, azi și reparat: {}", if same { "la fel, corecte" } else { "DIFERITE" });
    let new_cases: [((&str, Option<&str>, usize), bool); 5] = [
        ((&patch_fp, None, 200), false),
        ((&patch_fp, Some(PHASE_END), 200), true),
        ((&token_fp, None, 300), true),
        ((&token_fp, Some("buget"), 300), false),
        ((&token_fp, None, 400), false),
    ];
    let today_new = new_cases.iter().filter(|(p, want)| row_phase(Some(*p), 400, false, false).0 == *want).count();
    let fixed_new = new_cases.iter().filter(|(p, want)| row_phase(Some(*p), 400, false, true).0 == *want).count();
    println!("  cele 5 cazuri cu amprentă (adăugate în testul de pornire): corecte azi {} / 5, reparat {} / 5", today_new, fixed_new);
    ok &= same && today_new < 5 && fixed_new == 5;
    println!("  R4-1: {}", if ok { "TRECE (azi pică, reparat merge)" } else { "NU TRECE" });
    ok
}

// ---------------------------------------------------------------- R4-2: the rows-so-far file of a long run (Z5-1)

#[derive(Default)]
struct Disk {
    files: BTreeMap<String, Vec<String>>,
}

impl Disk {
    /// auto::free_name: the name itself, or with -2, -3, ... when it is taken.
    fn free_name(&self, base: &str) -> String {
        if !self.files.contains_key(&format!("{}.txt", base)) {
            return format!("{}.txt", base);
        }
        (2..).map(|i| format!("{}-{}.txt", base, i)).find(|n| !self.files.contains_key(n)).unwrap()
    }
}

/// randuri.rs: DRAFT and draft / save / new_run (R4-2).
#[derive(Default)]
struct Rows {
    draft: Option<(String, usize)>,
}

impl Rows {
    fn draft(&mut self, d: &mut Disk, lines: &[String]) {
        let (path, done) = match self.draft.clone() {
            Some(k) => k,
            None => {
                let p = d.free_name("/disk/raport/ciclu-auto-20261224-0300-randuri-513-pe-parcurs");
                d.files.entry(p.clone()).or_default();
                self.draft = Some((p.clone(), 0));
                (p, 0)
            }
        };
        let new = lines.get(done.min(lines.len())..).unwrap_or(&[]);
        if new.is_empty() {
            return;
        }
        d.files.get_mut(&path).unwrap().extend_from_slice(new);
        self.draft = Some((path, lines.len()));
    }
    fn save(&mut self, d: &mut Disk, lines: &[String]) {
        let draft = self.draft.take();
        let p = d.free_name("/disk/raport/ciclu-auto-20261224-0300-randuri-513");
        d.files.insert(p, lines.to_vec());
        if let Some((dp, _)) = draft {
            d.files.remove(&dp);
        }
    }
    fn new_run(&mut self) {
        self.draft.take();
    }
}

/// Two long runs in one power-on (one list): run 1 makes 2 checkpoints and returns an error (`steps_r?`, no `save`);
/// run 2 makes 3 checkpoints and finishes. Returns (rows of run 1 on the disk, rows of run 2 the draft had at its 3rd
/// checkpoint, files left).
fn two_runs(fixed: bool) -> (usize, usize, usize) {
    let mut d = Disk::default();
    let mut r = Rows::default();
    // Run 1.
    if fixed {
        r.new_run();
    }
    let mut l1 = Vec::new();
    for i in 0..2500 {
        l1.push(format!("r1 {}", i));
        if (i + 1) % 1000 == 0 {
            r.draft(&mut d, &l1);
        }
    }
    // ... an error: `steps_r?` returns before `randuri::save`.
    // Run 2.
    if fixed {
        r.new_run();
    }
    let mut l2 = Vec::new();
    let mut run2_in_draft = 0;
    for i in 0..3000 {
        l2.push(format!("r2 {}", i));
        if (i + 1) % 1000 == 0 {
            r.draft(&mut d, &l2);
            if i + 1 == 3000 {
                let p = &r.draft.as_ref().unwrap().0;
                run2_in_draft = d.files[p].iter().filter(|x| x.starts_with("r2 ")).count();
            }
        }
    }
    r.save(&mut d, &l2);
    let r1 = d.files.values().flatten().filter(|x| x.starts_with("r1 ")).count();
    (r1, run2_in_draft, d.files.len())
}

fn test_r4_2() -> bool {
    println!("== R4-2: două rulări lungi în aceeași pornire; prima se oprește cu o eroare înainte de `save`");
    let (a1, a2, af) = two_runs(false);
    let (b1, b2, bf) = two_runs(true);
    println!("  azi:     rândurile rulării 1 pe disc: {} (din 2000 scrise pe parcurs); rulării 2 în fișierul ei pe parcurs la al 3-lea punct: {} din 3000; fișiere: {}", a1, a2, af);
    println!("  reparat: rândurile rulării 1 pe disc: {} (din 2000 scrise pe parcurs); rulării 2 în fișierul ei pe parcurs la al 3-lea punct: {} din 3000; fișiere: {}", b1, b2, bf);
    let ok = a1 == 0 && a2 < 3000 && b1 == 2000 && b2 == 3000;
    println!("  R4-2: {}", if ok { "TRECE (azi pică, reparat merge)" } else { "NU TRECE" });
    ok
}

fn main() {
    let a = test_r4_1();
    let b = test_r4_2();
    println!("== {}", if a && b { "TOATE TREC" } else { "NU TREC TOATE" });
    std::process::exit(if a && b { 0 } else { 1 });
}
