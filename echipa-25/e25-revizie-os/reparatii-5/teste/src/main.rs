//! e25-revizie-os, runda a cincea: testele pe procesor ale reparațiilor R5-1, EC1-1, EC1-2, PK-2 (trecerea 3).
//! Logica e scoasă din cod (OS `main` d6a92c82 + legarea `note-ec1`) și pusă lângă un sistem de fișiere în memorie.
//! Fiecare test rulează „azi” (codul de acum) și „reparat”; așteptat: azi PICĂ, reparat TRECE.
use std::collections::BTreeMap;

// ---------- R5-1: eticheta brațului DP (gpu_i14.rs, P6-601) ----------
const DP4_STEP_6X4_MS: f64 = 356.0;
const DP4_STEP_3X8_MS: f64 = 411.0;
fn arm_today(acc_n: usize) -> (&'static str, f64) {
    if acc_n == 4 { ("(b) 6 x 4", DP4_STEP_6X4_MS) } else { ("(a) 3 x 8", DP4_STEP_3X8_MS) }
}
fn arm_fixed(acc_n: usize) -> (&'static str, f64) {
    match acc_n {
        4 => ("(b) 6 x 4", DP4_STEP_6X4_MS),
        8 => ("(a) 3 x 8", DP4_STEP_3X8_MS),
        _ => ("- (nu e un brat al probei)", f64::NAN),
    }
}
fn r5_1(arm: fn(usize) -> (&'static str, f64)) -> bool {
    // Rândul `--pas-q8-adunare-2 ... --zone-comune --mareste-16` fără `--adunare-loturi-4` e primit de ciclu.rs (adunarea 2).
    let ok2 = !arm(2).0.contains("3 x 8");
    let ok4 = arm(4).0 == "(b) 6 x 4" && arm(4).1 == 356.0;
    let ok8 = arm(8).0 == "(a) 3 x 8" && arm(8).1 == 411.0;
    ok2 && ok4 && ok8
}

// ---------- EC1: fișierele notării (user/src/ec1.rs) ----------
#[derive(Default)]
struct Fs(BTreeMap<String, Vec<u8>>);
impl Fs {
    fn stat(&self, p: &str) -> i64 { self.0.get(p).map_or(-2, |d| d.len() as i64) }
}
const REPORT: &str = "ec1/note_m.json";
const TWENTY: &str = "ec1/20_raspunsuri_m.md";

/// One run: `answers` = this run's 20; `cut_after_probe` = power cut right after the empty probe write;
/// `sum_changes` = the model's sum differs at the end. Returns the exit code.
fn run(fs: &mut Fs, fixed: bool, answers: &str, cut_after_probe: bool, sum_changes: bool) -> i64 {
    if fixed && fs.stat(REPORT) == 0 {
        fs.0.remove(REPORT);
    }
    if fs.stat(REPORT) >= 0 {
        return 2;
    }
    fs.0.insert(REPORT.into(), Vec::new()); // write_new(&report, b"")
    if cut_after_probe {
        return -1; // power cut: the empty file stays
    }
    fs.0.remove(REPORT);
    // ... the long notes ...
    let table = format!("20: {}", answers).into_bytes();
    let named: String;
    if !fixed {
        if fs.stat(TWENTY) < 0 {
            fs.0.insert(TWENTY.into(), table.clone());
        }
        if sum_changes {
            return 3;
        }
        named = TWENTY.into();
    } else {
        if sum_changes {
            return 3;
        }
        if fs.stat(TWENTY) < 0 {
            fs.0.insert(TWENTY.into(), table.clone());
            named = TWENTY.into();
        } else if fs.0[TWENTY] == table {
            named = TWENTY.into();
        } else {
            named = String::new();
        }
    }
    let report = format!("douazeci={}\nraspunsuri={}", named, answers);
    fs.0.insert(REPORT.into(), report.into_bytes());
    0
}

/// The report's named file of the 20, if any, holds this run's answers.
fn report_honest(fs: &Fs) -> bool {
    let r = String::from_utf8(fs.0[REPORT].clone()).unwrap();
    let named = r.lines().next().unwrap().trim_start_matches("douazeci=").to_string();
    let answers = r.lines().nth(1).unwrap().trim_start_matches("raspunsuri=").to_string();
    named.is_empty() || fs.0.get(&named).map(|d| d == format!("20: {}", answers).as_bytes()).unwrap_or(false)
}

fn ec1_1(fixed: bool) -> bool {
    // (a) the first run fails the last check (the model changed on the stick) after its 20 are made; the next one, on the
    // right model, has other answers.
    let mut fs = Fs::default();
    let c1 = run(&mut fs, fixed, "A", false, true);
    let c2 = run(&mut fs, fixed, "B", false, false);
    let a = c1 == 3 && c2 == 0 && report_honest(&fs);
    // (b) the 20 of another run are there already (the report went elsewhere with --iesire, then was moved away).
    let mut fs = Fs::default();
    fs.0.insert(TWENTY.into(), b"20: VECHI".to_vec());
    let c = run(&mut fs, fixed, "NOU", false, false);
    let b = c == 0 && report_honest(&fs) && fs.0[TWENTY] == b"20: VECHI";
    a && b
}

fn ec1_2(fixed: bool) -> bool {
    let mut fs = Fs::default();
    let c1 = run(&mut fs, fixed, "A", true, false);
    let c2 = run(&mut fs, fixed, "A", false, false);
    c1 == -1 && c2 == 0 && report_honest(&fs)
}


// ---------- PK-2: mesajul de refuz al hărții (antrenare_pachet_refa.rs, legarea `pachet`) ----------
// The two forms of the expression, as in the kernel; `catch_unwind` stands for "the kernel did not panic".
fn pk2_today(want: &str) -> String { format!("reteta {}…", &want[..want.len().min(12)]) }
fn pk2_fixed(want: &str) -> String { format!("reteta {}…", want.get(..12).unwrap_or(want)) }
fn pk2(f: fn(&str) -> String) -> bool {
    // A recipe whose `date.harta.sha256` is not hex: an `ș` (2 bytes) over bytes 11-12; plus the normal cases.
    let cases = ["0123456789aș-rest", "ab", "0123456789abcdef"];
    std::panic::set_hook(Box::new(|_| {}));
    let ok = cases.iter().all(|w| std::panic::catch_unwind(|| f(w)).is_ok());
    let _ = std::panic::take_hook();
    ok && f("0123456789abcdef") == "reteta 0123456789ab…"
}

// DS-1: `goes_to_the_hub` of `user/src/bin/desface.rs` (legare `desfacere`), copied as it is today and as repaired.
// The kernel resolves `.` and `..` (`kernel/src/fs/vfs.rs`, `components`): these paths all end in `/usb/raport` or `/disk/raport`.
fn ds1_today(dir: &str) -> bool {
    let mut parts = dir.split('/').filter(|p| !p.is_empty()).skip(1);
    parts.next().is_some_and(|p| p.eq_ignore_ascii_case("raport"))
}

fn ds1_fixed(dir: &str) -> bool {
    let mut parts: Vec<&str> = Vec::new();
    for p in dir.split('/') {
        match p {
            "" | "." => {}
            ".." => {
                parts.pop();
            }
            p => parts.push(p),
        }
    }
    parts.get(1).is_some_and(|p| p.eq_ignore_ascii_case("raport"))
}

/// True when every path that the kernel opens inside a report folder is refused, and the ordinary ones are not.
fn ds1(f: fn(&str) -> bool) -> bool {
    let hub = ["/usb/raport", "/disk/raport/x", "/usb/RAPORT", "/usb//raport", "/usb/./raport", "/usb/x/../raport", "/disk/examene/../raport/iesire"];
    let ok = ["/disk/iesire", "/usb/desfacute", "/disk/examene/raport", "/usb/raport/../desfacute"];
    hub.iter().all(|d| f(d)) && ok.iter().all(|d| !f(d))
}

fn main() {
    let mut all = true;
    let mut line = |name: &str, today: bool, fixed: bool| {
        let good = !today && fixed;
        all &= good;
        println!("{:<6} azi: {:<5} reparat: {:<5} -> {}", name, if today { "TRECE" } else { "PICA" }, if fixed { "TRECE" } else { "PICA" }, if good { "ca in predictie" } else { "ALTFEL DECAT PREDICTIA" });
    };
    line("R5-1", r5_1(arm_today), r5_1(arm_fixed));
    line("EC1-1", ec1_1(false), ec1_1(true));
    line("EC1-2", ec1_2(false), ec1_2(true));
    line("PK-2", pk2(pk2_today), pk2(pk2_fixed));
    line("DS-1", ds1(ds1_today), ds1(ds1_fixed));
    println!("{}", if all { "TOATE TREC: azi pica, reparat merge" } else { "CEVA NU E CA IN PREDICTIE" });
    std::process::exit(if all { 0 } else { 1 });
}
