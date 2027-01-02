// Trecerea 93 (e25-revizie-os): `copy`, `heal` and `record` of `kernel/src/shell/antrenare_pe_stick.rs` at 62f547b7
// (P6-765 = ro92-1.diff, letter for letter), over the in-memory stick of T92 (a name points at a chain; `rename` in the
// steps of `fat32.rs`: new name with size 0, then its size, then the old name gone). New here: a second power cut that
// falls inside `heal` itself (run 2), after a first cut at a rename (run 1). Run 3 and run 4 have no cut.
// The SHA-256 is not computed: a model is the string "sum:<x>", its sum is <x>.
use std::collections::BTreeMap;

#[derive(Clone, Copy, PartialEq, Debug)]
enum Cut { None, Model(u8), Sum(u8) }

/// Where the cut of run 2 falls inside `heal`: of the model or of the sum; 0 = after the name went, before the rename;
/// 1 / 2 = inside that rename, after its step 1 / 2.
#[derive(Clone, Copy)]
struct HealCut { sum: bool, at: u8 }

struct Stick {
    names: BTreeMap<String, (u32, usize)>, // name -> (chain, size in the directory entry)
    chains: BTreeMap<u32, Vec<u8>>,
    next: u32,
    cut: Cut,
    heal_cut: Option<HealCut>,
    reads: usize,  // whole reads of a copy on the stick
    writes: usize, // whole writes of a model to the stick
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
    /// `fat32::drop_name_if_shared` (r. 1072-1082: not a folder, not an empty name, same chain, two entries).
    fn drop_name_if_shared(&mut self, name: &str, other: &str) -> bool {
        match (self.names.get(name), self.names.get(other)) {
            (Some(a), Some(b)) if a.0 == b.0 => { self.names.remove(name); true }
            _ => false,
        }
    }
}

fn sum_line(sha: &str, name: &str) -> String { format!("{}  {}\n", sha, name) }

/// As `recorded` at 62f547b7.
fn recorded(st: &Stick, to: &str, name: &str) -> Option<String> {
    let path = format!("{}.sha256", to);
    if st.size(&path)? != 64 + 2 + name.len() + 1 { return None; }
    let buf = st.read(&path);
    let text = std::str::from_utf8(&buf).ok()?;
    let sha = text.get(..64)?;
    let hex = sha.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b));
    (hex && text == sum_line(sha, name)).then(|| sha.to_string())
}

/// `heal` at 62f547b7 r. 247-253, with the cut of run 2 put inside it. Err(TAIERE) = the run stopped there.
fn heal(st: &mut Stick, to: &str) -> Result<(), String> {
    let part = format!("{}.part", to);
    if st.kind(&part) && st.kind(to) && st.drop_name_if_shared(to, &part) {
        if let Some(h) = st.heal_cut {
            if h.sum == to.ends_with(".sha256") {
                st.heal_cut = None;
                if h.at == 0 { return Err(CUT.into()); }
                st.cut = if h.sum { Cut::Sum(h.at) } else { Cut::Model(h.at) };
            }
        }
        if st.rename(&part, to) == Err(CUT) { return Err(CUT.into()); } // `let _ =` in the kernel; a cut stops all
    }
    Ok(())
}

/// As `record` at 62f547b7 r. 281-307.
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
const OTHER_PART: &str = "/usb/kgr-din-os/model_513_pas_9.kgr.part";

/// As `copy` at 62f547b7 r. 165-241 for one model on the disk.
fn copy(st: &mut Stick, sha: &str) -> Result<String, String> {
    let model = format!("sum:{}", sha).into_bytes();
    heal(st, TO)?;
    heal(st, &format!("{}.sha256", TO))?;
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
    st.writes += 1;
    st.reads += 1; // the read back before the rename
    match st.rename(&part, TO) {
        Ok(()) => Ok(format!("COPIAT SI RECITIT{}", record(st, TO, NAME, sha)?)),
        Err(e) => Err(e.into()),
    }
}

fn sha(c: char) -> String { std::iter::repeat(c).take(64).collect() }

struct Case { what: &'static str, first: Cut, second: Option<HealCut>, other_part: bool }

fn main() {
    let cases = [
        Case { what: "H1. model taiat la timpul 1; in heal: taiere dupa stergerea numelui, inainte de redenumire", first: Cut::Model(1), second: Some(HealCut { sum: false, at: 0 }), other_part: false },
        Case { what: "H2. model taiat la timpul 1; redenumirea din heal taiata la timpul 1", first: Cut::Model(1), second: Some(HealCut { sum: false, at: 1 }), other_part: false },
        Case { what: "H3. model taiat la timpul 2; redenumirea din heal taiata la timpul 2", first: Cut::Model(2), second: Some(HealCut { sum: false, at: 2 }), other_part: false },
        Case { what: "H4. suma taiata la timpul 1; in heal: taiere dupa stergerea numelui", first: Cut::Sum(1), second: Some(HealCut { sum: true, at: 0 }), other_part: false },
        Case { what: "H5. suma taiata la timpul 1; redenumirea din heal taiata la timpul 1", first: Cut::Sum(1), second: Some(HealCut { sum: true, at: 1 }), other_part: false },
        Case { what: "H6. fara taiere; pe stick un .part al unui model care nu e pe disc (model_513_pas_9.kgr.part)", first: Cut::None, second: None, other_part: true },
    ];
    let good = sha('a');
    let mut bad = 0;
    let mut foreign_left = 0;
    for c in &cases {
        println!("{}", c.what);
        let mut st = Stick { names: BTreeMap::new(), chains: BTreeMap::new(), next: 0, cut: c.first, heal_cut: None, reads: 0, writes: 0 };
        if c.other_part { st.put(OTHER_PART, b"bucata dintr-o copie veche"); }
        let mut rows = vec![copy(&mut st, &good)];
        st.heal_cut = c.second;
        rows.push(copy(&mut st, &good));
        let (r0, w0) = (st.reads, st.writes);
        rows.push(copy(&mut st, &good));
        let (r3, w3) = (st.reads - r0, st.writes - w0);
        let r4_0 = st.reads;
        rows.push(copy(&mut st, &good));
        let r4 = st.reads - r4_0;
        let own_parts = st.names.keys().filter(|n| n.ends_with(".part") && n.as_str() != OTHER_PART).count();
        let other_left = st.kind(OTHER_PART);
        let model_ok = st.kind(TO) && st.read(TO) == format!("sum:{}", good).into_bytes();
        let sum_ok = recorded(&st, TO, NAME).as_deref() == Some(good.as_str());
        let wrong = !model_ok || !sum_ok || own_parts > 0 || r4 > 0 || rows[3].is_err() || rows[2].is_err();
        if wrong { bad += 1 }
        if other_left { foreign_left += 1 }
        let show = |r: &Result<String, String>| match r { Ok(s) => s.clone(), Err(e) => format!("REFUZAT/OPRIT: {}", e) };
        for (i, r) in rows.iter().enumerate() { println!("  rularea {}: {}", i + 1, show(r)); }
        println!("  rularea 3: {} recitiri, {} copieri noi | rularea 4: {} recitiri | model bun: {} | suma buna: {} | .part ale comenzii ramase: {} | .part strain ramas: {} | {}",
            r3, w3, r4, if model_ok { "da" } else { "NU" }, if sum_ok { "da" } else { "NU" }, own_parts,
            if other_left { "da" } else { "nu" }, if wrong { "GRESIT" } else { "bine" });
    }
    println!("TOTAL: 6 cazuri; gresite la capat {} / 6; .part strain ramas in {} caz(uri)", bad, foreign_left);
}
