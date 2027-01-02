// Trecerea 92 (e25-revizie-os): `copy` (the part for a name already on the stick, and the new copy) and `record` of
// `kernel/src/shell/antrenare_pe_stick.rs` at 80a227a5 (P6-763), rewritten here over a stick kept in memory where a name
// points at a chain (as in FAT: two names can point at one chain), with `rename` in the steps of `fat32.rs` r. 1022-1067
// (the new name with size 0, then its size, then the old name gone) and a power cut put after step 1 or step 2.
// `today` = as at 80a227a5, `fixed` = with ro92-1.diff (`heal`: when `<to>` and `<to>.part` are one file, the name `<to>`
// goes and the rename is done again, as `bucati::recover`). The SHA-256 itself is not computed: a model is the string
// "sum:<x>", its sum is <x> (what matters here is only which names point where and what each run says).
use std::collections::BTreeMap;

#[derive(Clone, Copy, PartialEq, Debug)]
enum Cut { None, Model(u8), Sum(u8) }

struct Stick {
    names: BTreeMap<String, (u32, usize)>, // name -> (chain, size in the directory entry)
    chains: BTreeMap<u32, Vec<u8>>,
    next: u32,
    cut: Cut,
    reads: usize, // whole reads of a copy on the stick
}

const CUT: &str = "TAIERE";

impl Stick {
    fn kind(&self, p: &str) -> bool { self.names.contains_key(p) }
    fn size(&self, p: &str) -> Option<usize> { self.names.get(p).map(|e| e.1) }
    fn read(&self, p: &str) -> Vec<u8> {
        let (c, n) = self.names[p];
        self.chains[&c][..n.min(self.chains[&c].len())].to_vec()
    }
    fn put(&mut self, p: &str, data: &[u8]) {
        self.next += 1;
        self.chains.insert(self.next, data.to_vec());
        self.names.insert(p.into(), (self.next, data.len()));
    }
    /// `fat32::remove` with R16-1: only the name goes when another name still points at the chain.
    fn remove(&mut self, p: &str) {
        if let Some((c, _)) = self.names.remove(p) {
            if !self.names.values().any(|e| e.0 == c) { self.chains.remove(&c); }
        }
    }
    /// `fat32::rename`: step 1 = new name, size 0; step 2 = its size (flushed); then the old name goes.
    fn rename(&mut self, a: &str, b: &str) -> Result<(), &'static str> {
        if self.kind(b) { return Err("exista"); }
        let (c, n) = *self.names.get(a).ok_or("lipsa")?;
        let which = if b.ends_with(".sha256") { Cut::Sum(0) } else { Cut::Model(0) };
        let stage = match (self.cut, which) { (Cut::Model(s), Cut::Model(_)) | (Cut::Sum(s), Cut::Sum(_)) => s, _ => 0 };
        self.names.insert(b.into(), (c, 0));
        if stage == 1 { self.cut = Cut::None; return Err(CUT); }
        self.names.insert(b.into(), (c, n));
        if stage == 2 { self.cut = Cut::None; return Err(CUT); }
        self.names.remove(a);
        Ok(())
    }
    /// `fat32::drop_name_if_shared`.
    fn drop_name_if_shared(&mut self, name: &str, other: &str) -> bool {
        match (self.names.get(name), self.names.get(other)) {
            (Some(a), Some(b)) if a.0 == b.0 => { self.names.remove(name); true }
            _ => false,
        }
    }
}

fn sum_line(sha: &str, name: &str) -> String { format!("{}  {}\n", sha, name) }

/// As `recorded` at 80a227a5 r. 247-260.
fn recorded(st: &Stick, to: &str, name: &str) -> Option<String> {
    let path = format!("{}.sha256", to);
    if st.size(&path)? != 64 + 2 + name.len() + 1 { return None; }
    let buf = st.read(&path);
    let text = std::str::from_utf8(&buf).ok()?;
    let sha = text.get(..64)?;
    let hex = sha.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b));
    (hex && text == sum_line(sha, name)).then(|| sha.to_string())
}

/// ro92-1.diff.
fn heal(st: &mut Stick, to: &str) {
    let part = format!("{}.part", to);
    if st.kind(&part) && st.kind(to) && st.drop_name_if_shared(to, &part) {
        let _ = st.rename(&part, to);
    }
}

/// As `record` at 80a227a5 r. 265-291 (P6-763), the same today and fixed (ro92-1.diff heals the sum in `copy`).
fn record(st: &mut Stick, to: &str, name: &str, sha: &str) -> Result<String, String> {
    let path = format!("{}.sha256", to);
    if st.kind(&path) {
        let warn = if recorded(st, to, name).as_deref() == Some(sha) { "" } else { " (ATENTIE: nu e suma acestei copii)" };
        return Ok(format!("; {}.sha256 exista deja, nu scriu peste el{}", name, warn));
    }
    let part = format!("{}.part", path);
    if st.kind(&part) { st.remove(&part); }
    st.put(&part, sum_line(sha, name).as_bytes());
    match st.rename(&part, &path) {
        Ok(()) => Ok(format!("; suma in {}.sha256", name)),
        Err(CUT) => Err(CUT.into()),
        Err(e) => { st.remove(&part); Ok(format!("; suma nescrisa ({})", e)) }
    }
}

const NAME: &str = "model_513_pas_4.kgr";
const TO: &str = "/usb/kgr-din-os/model_513_pas_4.kgr";

/// As `copy` at 80a227a5 r. 165-240 for one model already on the disk; `fixed` heals the model, then its sum, first
/// (ro92-1.diff, second form: the first form healed the sum only inside `record`, which a good sum never reaches). Err(TAIERE) = the run
/// stopped there; Err(other) = the refusal row.
fn copy(st: &mut Stick, sha: &str, fixed: bool) -> Result<String, String> {
    let model = format!("sum:{}", sha).into_bytes();
    if fixed { heal(st, TO); heal(st, &format!("{}.sha256", TO)); }
    if let Some(there) = st.size(TO) {
        if there != model.len() { return Err(format!("pe stick e alt fisier cu acelasi nume ({} octeti); nu scriu peste el", there)); }
        if recorded(st, TO, NAME).as_deref() == Some(sha) { return Ok("DEJA PE STICK (copia nu e recitita)".into()); }
        st.reads += 1;
        if st.read(TO)[4..] == *sha.as_bytes() {
            return Ok(format!("DEJA PE STICK (recitita){}", record(st, TO, NAME, sha)?));
        }
        return Err(format!("pe stick e alt fisier cu acelasi nume ({} octeti); nu scriu peste el", there));
    }
    let part = format!("{}.part", TO);
    if st.kind(&part) { st.remove(&part); }
    st.put(&part, &model);
    st.reads += 1; // the read back before the rename
    match st.rename(&part, TO) {
        Ok(()) => Ok(format!("COPIAT SI RECITIT{}", record(st, TO, NAME, sha)?)),
        Err(e) => Err(e.into()),
    }
}

fn sha(c: char) -> String { std::iter::repeat(c).take(64).collect() }

struct Case { what: &'static str, cut: Cut, foreign: bool }

fn main() {
    let cases = [
        Case { what: "1. fara taiere (martor)", cut: Cut::None, foreign: false },
        Case { what: "2. taiere la redenumirea modelului, dupa timpul 1 (numele nou cu 0 octeti)", cut: Cut::Model(1), foreign: false },
        Case { what: "3. taiere la redenumirea modelului, dupa timpul 2 (doua nume pe un lant)", cut: Cut::Model(2), foreign: false },
        Case { what: "4. taiere la redenumirea sumei (P6-763), dupa timpul 1", cut: Cut::Sum(1), foreign: false },
        Case { what: "5. taiere la redenumirea sumei, dupa timpul 2", cut: Cut::Sum(2), foreign: false },
        Case { what: "6. model strain de alta marime + .part strain (alt lant) (martor de siguranta)", cut: Cut::None, foreign: true },
    ];
    let good = sha('a');
    let (mut bad_t, mut bad_f) = (0, 0);
    for c in &cases {
        println!("{}", c.what);
        for (tag, fixed) in [("azi    ", false), ("reparat", true)] {
            let mut st = Stick { names: BTreeMap::new(), chains: BTreeMap::new(), next: 0, cut: c.cut, reads: 0 };
            if c.foreign {
                st.put(TO, b"alt fisier, scris de altcineva");
                st.put(&format!("{}.part", TO), b"un .part strain");
            }
            let before: Vec<(String, Vec<u8>)> = st.names.keys().map(|n| (n.clone(), st.read(n))).collect();
            let mut rows = vec![copy(&mut st, &good, fixed)];
            let mut reads34 = 0;
            for i in 2..=4 {
                let r0 = st.reads;
                rows.push(copy(&mut st, &good, fixed));
                if i >= 3 { reads34 += st.reads - r0; }
            }
            let parts: Vec<&String> = st.names.keys().filter(|n| n.ends_with(".part")).collect();
            let model_ok = st.kind(TO) && st.read(TO) == format!("sum:{}", good).into_bytes();
            let sum_ok = recorded(&st, TO, NAME).as_deref() == Some(good.as_str());
            let wrong = if c.foreign {
                // the foreign files must stay byte for byte
                before.iter().any(|(n, b)| !st.kind(n) || st.read(n) != *b)
            } else {
                !model_ok || !sum_ok || !parts.is_empty() || reads34 > 0 || rows[3].is_err()
            };
            if wrong { if fixed { bad_f += 1 } else { bad_t += 1 } }
            let show = |r: &Result<String, String>| match r { Ok(s) => s.clone(), Err(e) => format!("REFUZAT/OPRIT: {}", e) };
            println!("  {}: rularea 1: {} | rularea 2: {}", tag, show(&rows[0]), show(&rows[1]));
            println!("  {}: rularea 4: {} | recitiri in rularile 3-4: {} | model bun: {} | suma buna: {} | .part ramase: {} | {}",
                tag, show(&rows[3]), reads34, if model_ok { "da" } else { "NU" }, if sum_ok { "da" } else { "NU" },
                parts.len(), if wrong { "GRESIT" } else { "bine" });
        }
    }
    println!("TOTAL: 6 cazuri; azi {} / 6 gresite, reparat {} / 6", bad_t, bad_f);
}
