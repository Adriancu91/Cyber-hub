// Trecerea 91 (e25-revizie-os): `record` / `recorded` of `kernel/src/shell/antrenare_pe_stick.rs` at 740e81f0 (P6-762),
// rewritten here over a stick kept in memory, with a fault that can be put on a write; `today` = as at 740e81f0, `fixed` =
// with ro91-1.diff (sum written to `<name>.sha256.part`, renamed when whole; own `.part` removed on failure; a foreign sum
// that is not the copy's is said with ATENTIE). The SHA-256 itself is not computed: a model is a string "sum:<x>", its
// sum is <x> (what matters here is only which file is read and what is left on the stick).
use std::collections::BTreeMap;

#[derive(Clone, Copy, PartialEq)]
enum Fault { None, WriteErr, CutAfterCreate }

struct Stick { files: BTreeMap<String, Vec<u8>>, fault: Fault, stick_reads: usize }

impl Stick {
    fn kind(&self, p: &str) -> bool { self.files.contains_key(p) }
    fn size(&self, p: &str) -> Option<usize> { self.files.get(p).map(|f| f.len()) }
    fn create(&mut self, p: &str) -> Result<(), &'static str> {
        self.files.insert(p.into(), Vec::new());
        Ok(())
    }
    /// The fault hits only `.sha256` writes, once.
    fn write(&mut self, p: &str, data: &[u8]) -> Result<usize, &'static str> {
        match self.fault {
            Fault::WriteErr => { self.fault = Fault::None; Err("eroare de scriere") }
            Fault::CutAfterCreate => {
                self.fault = Fault::None;
                self.files.get_mut(p).unwrap().extend_from_slice(&data[..10]);
                Err("TAIERE")
            }
            Fault::None => { self.files.get_mut(p).unwrap().extend_from_slice(data); Ok(data.len()) }
        }
    }
    fn rename(&mut self, a: &str, b: &str) -> Result<(), &'static str> {
        let f = self.files.remove(a).ok_or("lipsa")?;
        self.files.insert(b.into(), f);
        Ok(())
    }
    fn remove(&mut self, p: &str) { self.files.remove(p); }
}

fn sum_line(sha: &str, name: &str) -> String { format!("{}  {}\n", sha, name) }

/// As `recorded` at 740e81f0 r. 247-260 (same size test, hex test, exact line).
fn recorded(st: &Stick, to: &str, name: &str) -> Option<String> {
    let path = format!("{}.sha256", to);
    let buf = st.files.get(&path)?;
    if buf.len() != 64 + 2 + name.len() + 1 { return None; }
    let text = std::str::from_utf8(buf).ok()?;
    let sha = text.get(..64)?;
    let hex = sha.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b));
    (hex && text == sum_line(sha, name)).then(|| sha.to_string())
}

/// As `record` at 740e81f0 r. 265-280. A cut returns "TAIERE" (the run stops there).
fn record_today(st: &mut Stick, to: &str, name: &str, sha: &str) -> String {
    let path = format!("{}.sha256", to);
    if st.kind(&path) { return format!("; {}.sha256 exista deja, nu scriu peste el", name); }
    let line = sum_line(sha, name);
    let done = st.create(&path).and_then(|_| st.write(&path, line.as_bytes())).map(|_| ());
    match done { Ok(()) => format!("; suma in {}.sha256", name), Err(e) => format!("; suma nescrisa ({})", e) }
}

/// With ro91-1.diff.
fn record_fixed(st: &mut Stick, to: &str, name: &str, sha: &str) -> String {
    let path = format!("{}.sha256", to);
    if st.kind(&path) {
        let warn = if recorded(st, to, name).as_deref() == Some(sha) { "" } else { " (ATENTIE: nu e suma acestei copii)" };
        return format!("; {}.sha256 exista deja, nu scriu peste el{}", name, warn);
    }
    let part = format!("{}.part", path);
    if st.kind(&part) { st.remove(&part); }
    let line = sum_line(sha, name);
    let done = st.create(&part).and_then(|_| st.write(&part, line.as_bytes())).and_then(|_| st.rename(&part, &path));
    match done {
        Ok(()) => format!("; suma in {}.sha256", name),
        Err("TAIERE") => "; suma nescrisa (TAIERE)".into(), // a cut: nothing runs after it
        Err(e) => { st.remove(&part); format!("; suma nescrisa ({})", e) }
    }
}

type Rec = fn(&mut Stick, &str, &str, &str) -> String;

/// One run of `model-pe-stick` for one model already on the disk (as `copy` r. 165-240): the verdict row.
fn run(st: &mut Stick, disk_sha: &str, rec: Rec) -> String {
    let (name, to) = ("model_513_pas_4.kgr", "/usb/kgr-din-os/model_513_pas_4.kgr");
    let model = format!("sum:{}", disk_sha).into_bytes();
    if let Some(there) = st.size(to) {
        if there != model.len() { return "NU E PE STICK: alt fisier".into(); }
        if recorded(st, to, name).as_deref() == Some(disk_sha) { return "DEJA PE STICK (copia nu e recitita)".into(); }
        st.stick_reads += 1;
        let copy_sha = String::from_utf8(st.files[to].clone()).unwrap()[4..].to_string();
        if copy_sha == disk_sha { return format!("DEJA PE STICK (recitita){}", rec(st, to, name, disk_sha)); }
        return "NU E PE STICK: alt fisier".into();
    }
    st.files.insert(to.into(), model);
    st.stick_reads += 1; // the read back after the write
    format!("COPIAT SI RECITIT{}", rec(st, to, name, disk_sha))
}

fn sha(c: char) -> String { std::iter::repeat(c).take(64).collect() }

struct Case { what: &'static str, fault: Fault, foreign: Option<String>, spoil_copy_after: bool }

/// (the 4 rows, stick reads of runs 2-4, the .sha256 left is good for `sha256sum -c`?, an ATENTIE when it is not)
fn play(c: &Case, rec: Rec) -> (Vec<String>, usize, bool, bool) {
    let good = sha('a');
    let mut st = Stick { files: BTreeMap::new(), fault: c.fault, stick_reads: 0 };
    let sum_path = "/usb/kgr-din-os/model_513_pas_4.kgr.sha256";
    if let Some(f) = &c.foreign { st.files.insert(sum_path.into(), sum_line(f, "model_513_pas_4.kgr").into_bytes()); }
    let mut rows = vec![run(&mut st, &good, rec)];
    if c.spoil_copy_after {
        let p = "/usb/kgr-din-os/model_513_pas_4.kgr";
        st.files.insert(p.into(), format!("sum:{}", sha('b')).into_bytes());
    }
    let before = st.stick_reads;
    for _ in 0..3 { rows.push(run(&mut st, &good, rec)); }
    let left_ok = st.files.get(sum_path).map(|b| b == sum_line(&good, "model_513_pas_4.kgr").as_bytes()).unwrap_or(false);
    let warned = rows.iter().any(|r| r.contains("ATENTIE"));
    (rows, st.stick_reads - before, left_ok, warned)
}

fn main() {
    let cases = [
        Case { what: "1. scrierea sumei merge (martor)", fault: Fault::None, foreign: None, spoil_copy_after: false },
        Case { what: "2. eroare de scriere dupa creare", fault: Fault::WriteErr, foreign: None, spoil_copy_after: false },
        Case { what: "3. taiere de curent dupa creare (10 octeti pe stick)", fault: Fault::CutAfterCreate, foreign: None, spoil_copy_after: false },
        Case { what: "4. .sha256 strain cu alta suma langa copia noua", fault: Fault::None, foreign: Some(sha('c')), spoil_copy_after: false },
        Case { what: "5. .sha256 strain cu suma buna (martor)", fault: Fault::None, foreign: Some(sha('a')), spoil_copy_after: false },
        Case { what: "6. copia stricata dupa scriere, aceeasi marime (alegerea P6-762)", fault: Fault::None, foreign: None, spoil_copy_after: true },
    ];
    let (mut bad_t, mut bad_f) = (0, 0);
    for c in &cases {
        println!("{}", c.what);
        for (tag, rec) in [("azi    ", record_today as Rec), ("reparat", record_fixed as Rec)] {
            let (rows, reads, left_ok, warned) = play(c, rec);
            // wrong = a broken sum left for good (runs 2-4 reading the stick every time and the file still bad), or a
            // foreign sum that is not the copy's, not said.
            let broken = !left_ok && reads == 3 && c.foreign.is_none();
            let unsaid = c.foreign.as_deref().is_some_and(|f| f != sha('a')) && !warned;
            let wrong = broken || unsaid;
            if wrong { if tag.starts_with("azi") { bad_t += 1 } else { bad_f += 1 } }
            println!("  {}: rularea 1: {}", tag, rows[0]);
            println!("  {}: rularile 2-4: {} | recitiri de pe stick: {} | .sha256 bun la capat: {} | {}",
                tag, rows[3], reads, if left_ok { "da" } else { "NU" }, if wrong { "GRESIT" } else { "bine" });
        }
    }
    println!("TOTAL: 6 cazuri; azi {} / 6 gresite, reparat {} / 6 (cazul 6: la fel la amandoua, alegerea planului P6-762)", bad_t, bad_f);
}
