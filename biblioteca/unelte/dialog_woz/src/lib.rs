//! `dialog_woz`: dialogurile MultiWOZ 2.0 (rețeta `biblioteca/retete/dialog-en`, sursa W1), curățate după regulile
//! MW0–MW6 din `biblioteca/rafturi/discutii.md` §7, scrise înainte de program și probate pe trei probe de câte 30 de
//! dialoguri citite. Programul urmează pas cu pas martorul Python (`retete/dialog-en/martor/woz_martor.py`) și trebuie
//! să scoată exact ce scoate el, la octet (`tests/compara.sh`). Nu schimbă nimic din cuvintele oamenilor: doar
//! spațiile albe (MW2) și alegerea dialogurilor.
//!
//! * MW0 — dialogurile din listele de validare și de test ale autorilor → afară (examenul lumii pe acest set).
//! * MW1 — doar textul rostirilor, din 2.0; fără etichete și fără textul sarcinii (`goal`, scris după un șablon).
//! * MW2 — spațiile albe (ca `\s` din Python) → un spațiu; capetele tăiate.
//! * MW3 — peste 30 % din cuvintele utilizatorului sunt bucăți de 6 cuvinte copiate din textul sarcinii → afară.
//! * MW4 — dialogul se oprește fără încheiere ([`inchis`]) → afară.
//! * MW6 — o rostire are un rând lipit din tabelul bazei de date ([`tabel`]) → afară.
//! * MW5 — dialog identic (după MW2) cu unul păstrat înainte, în ordinea numelor → afară.
//!
//! Biblioteca e `no_std + alloc`; programul `src/bin/dialog_woz.rs` (cu `std`) citește și scrie fișierele.
#![no_std]
extern crate alloc;
use alloc::collections::BTreeSet;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;
use json::Val;

// ---------------------------------------------------------------------------------------------------------------------
// Semnele, cu înțelesul din Python (`str.isspace`, `\w` din `re`).

/// Spațiu alb ca `str.isspace()` din Python (față de Rust, în plus U+001C–U+001F).
pub fn spatiu(c: char) -> bool {
    c.is_whitespace() || ('\u{1c}'..='\u{1f}').contains(&c)
}
fn litera(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

/// MW2: `re.sub(r'\s+', ' ', s).strip()`.
pub fn norm(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut sp = false;
    for c in s.chars() {
        if spatiu(c) {
            sp = true;
        } else {
            if sp && !o.is_empty() {
                o.push(' ');
            }
            sp = false;
            o.push(c);
        }
    }
    o
}

/// Câte cuvinte are un text (`len(t.split())`).
pub fn cuvinte(s: &str) -> usize {
    let mut n = 0;
    let mut in_c = false;
    for c in s.chars() {
        let e = !spatiu(c);
        if e && !in_c {
            n += 1;
        }
        in_c = e;
    }
    n
}

// ---------------------------------------------------------------------------------------------------------------------
// Căutarea unor vorbe întregi, fără să ții seama de litere mari (ca `\b(a|b|…)\b` cu `re.I`; vorbele sunt ASCII mic).

fn are_vorba(t: &[char], alt: &[&str]) -> bool {
    for i in 0..t.len() {
        if i > 0 && litera(t[i - 1]) {
            continue;
        }
        for a in alt {
            let a: Vec<char> = a.chars().collect();
            if i + a.len() > t.len() {
                continue;
            }
            if (0..a.len()).all(|j| t[i + j].to_ascii_lowercase() == a[j]) {
                let f = i + a.len();
                if f == t.len() || !litera(t[f]) {
                    return true;
                }
            }
        }
    }
    false
}

const SYS_INCH: &[&str] = &[
    "bye", "goodbye", "good-bye", "welcome", "great day", "nice day", "good day", "lovely day", "pleasure", "enjoy",
    "anything else", "thank you for", "thanks for", "glad", "have a great", "have a good", "have a nice",
    "have a wonderful",
];
const USR_INCH: &[&str] = &[
    "bye", "goodbye", "good-bye", "thank", "thanks", "thx", "that's all", "thats all", "that is all",
    "that will be all", "all i need", "all for now", "cheers", "perfect", "great",
];
const USR_CONT: &[&str] =
    &["also", "another", "need", "want", "looking", "book", "can you", "could you", "would like", "i'd like", "id like"];

/// MW4: dialogul are încheiere dacă ultima rostire (a celui care ajută) are o vorbă de încheiere, sau dacă penultima
/// (a utilizatorului) are una și nu cere nimic mai departe (fără „also”, „need”, „book”…, fără semnul întrebării).
pub fn inchis(log: &[&str]) -> bool {
    let s: Vec<char> = log[log.len() - 1].chars().collect();
    if are_vorba(&s, SYS_INCH) {
        return true;
    }
    let u: Vec<char> = if log.len() > 1 { log[log.len() - 2].chars().collect() } else { Vec::new() };
    are_vorba(&u, USR_INCH) && !(are_vorba(&u, USR_CONT) || u.contains(&'?'))
}

/// MW6: un rând lipit din tabelul bazei de date (capul de coloane).
pub fn tabel(s: &str) -> bool {
    s.contains("book (optional)") || (s.contains("leaveAt") && s.contains("arriveBy")) || s.contains("area pricerange")
}

// ---------------------------------------------------------------------------------------------------------------------
// MW3: bucățile copiate din textul sarcinii.

/// `re.findall(r"[a-z0-9']+", re.sub(r'<[^>]+>', ' ', s.lower()))`.
pub fn tok(s: &str) -> Vec<String> {
    let l: Vec<char> = s.to_lowercase().chars().collect();
    let mut f: Vec<char> = Vec::with_capacity(l.len());
    let mut i = 0;
    while i < l.len() {
        if l[i] == '<' {
            let mut j = i + 1;
            while j < l.len() && l[j] != '>' {
                j += 1;
            }
            if j < l.len() && j > i + 1 {
                f.push(' ');
                i = j + 1;
                continue;
            }
        }
        f.push(l[i]);
        i += 1;
    }
    let mut o = Vec::new();
    let mut cur = String::new();
    for c in f {
        if c.is_ascii_lowercase() || c.is_ascii_digit() || c == '\'' {
            cur.push(c);
        } else if !cur.is_empty() {
            o.push(core::mem::take(&mut cur));
        }
    }
    if !cur.is_empty() {
        o.push(cur);
    }
    o
}

fn bucati(ws: &[String], n: usize) -> BTreeSet<String> {
    let mut o = BTreeSet::new();
    if ws.len() >= n {
        for i in 0..=ws.len() - n {
            o.insert(ws[i..i + n].join(" "));
        }
    }
    o
}

/// (cuvinte copiate, cuvinte ale utilizatorului): rostirile utilizatorului sunt cele cu număr par (0, 2, …).
pub fn sablon(sarcina: &str, log: &[&str], n: usize) -> (usize, usize) {
    let g = bucati(&tok(sarcina), n);
    let (mut tw, mut cw) = (0, 0);
    for (i, t) in log.iter().enumerate() {
        if i % 2 == 1 {
            continue;
        }
        let ws = tok(t);
        tw += ws.len();
        let mut acop = alloc::vec![false; ws.len()];
        if ws.len() >= n {
            for j in 0..=ws.len() - n {
                if g.contains(&ws[j..j + n].join(" ")) {
                    for x in acop.iter_mut().skip(j).take(n) {
                        *x = true;
                    }
                }
            }
        }
        cw += acop.iter().filter(|x| **x).count();
    }
    (cw, tw)
}

/// Textul sarcinii: `goal.message`, fie șir, fie listă de șiruri unite cu un spațiu (ca martorul).
fn sarcina(v: &Val) -> String {
    match v.camp("goal").and_then(|g| g.camp("message")) {
        Some(Val::Sir(s)) => s.clone(),
        Some(Val::Lista(l)) => {
            let p: Vec<&str> = l.iter().filter_map(|x| x.sir()).collect();
            p.join(" ")
        }
        _ => String::new(),
    }
}

// ---------------------------------------------------------------------------------------------------------------------

#[derive(Default, Debug, PartialEq)]
pub struct Numaratori {
    pub total: usize,
    pub mw0: usize,
    pub mw3: usize,
    pub mw4: usize,
    pub mw6: usize,
    pub mw5: usize,
    pub ramase: usize,
    pub rostiri: usize,
    pub cuvinte: usize,
}

impl Numaratori {
    /// La fel ca `print(json.dumps(c))` din martor.
    pub fn json(&self) -> String {
        alloc::format!(
            "{{\"total\": {}, \"MW0\": {}, \"MW3\": {}, \"MW4\": {}, \"MW6\": {}, \"MW5\": {}, \"ramase\": {}, \
             \"rostiri\": {}, \"cuvinte\": {}}}",
            self.total, self.mw0, self.mw3, self.mw4, self.mw6, self.mw5, self.ramase, self.rostiri, self.cuvinte
        )
    }
}

/// Un dialog oprit (doar numele și regula, fără text).
pub struct Oprit {
    pub id: String,
    pub regula: &'static str,
}

/// Trece prin tot `data.json` (obiectul nume → dialog). `afara` = numele din listele de validare și de test.
/// `scrie` primește fiecare rând de ieșire (JSON, fără `\n`), în ordinea numelor.
pub fn proceseaza(
    data: &str,
    afara: &BTreeSet<String>,
    mut scrie: impl FnMut(&str),
    oprite: &mut Vec<Oprit>,
) -> Result<Numaratori, &'static str> {
    let mut ii = json::intrari(data)?;
    ii.sort_by(|a, b| a.0.cmp(&b.0));
    let mut c = Numaratori::default();
    let mut vazut: BTreeSet<String> = BTreeSet::new();
    for (k, s, f) in ii {
        c.total += 1;
        if afara.contains(&k) {
            c.mw0 += 1;
            oprite.push(Oprit { id: k, regula: "MW0" });
            continue;
        }
        let v = json::citeste(&data[s..f])?;
        let log: Vec<&str> = match v.camp("log") {
            Some(Val::Lista(l)) => l.iter().map(|t| t.camp("text").and_then(|x| x.sir()).unwrap_or("")).collect(),
            _ => Vec::new(),
        };
        let (cw, tw) = sablon(&sarcina(&v), &log, 6);
        if cw * 10 > tw * 3 {
            c.mw3 += 1;
            oprite.push(Oprit { id: k, regula: "MW3" });
            continue;
        }
        if log.is_empty() || !inchis(&log) {
            c.mw4 += 1;
            oprite.push(Oprit { id: k, regula: "MW4" });
            continue;
        }
        let txt: Vec<String> = log.iter().map(|t| norm(t)).collect();
        if txt.iter().any(|t| tabel(t)) {
            c.mw6 += 1;
            oprite.push(Oprit { id: k, regula: "MW6" });
            continue;
        }
        let cheie = txt.join("\n");
        if vazut.contains(&cheie) {
            c.mw5 += 1;
            oprite.push(Oprit { id: k, regula: "MW5" });
            continue;
        }
        vazut.insert(cheie);
        c.ramase += 1;
        c.rostiri += txt.len();
        c.cuvinte += txt.iter().map(|t| cuvinte(t)).sum::<usize>();
        let mut o = alloc::format!(
            "{{\"id\":{},\"sursa\":\"MultiWOZ 2.0\",\"licenta\":\"MIT\",\"rostiri\":[",
            json::sir_json(&k)
        );
        for (i, t) in txt.iter().enumerate() {
            if i > 0 {
                o.push(',');
            }
            o.push_str(if i % 2 == 0 { "{\"cine\":\"U\",\"text\":" } else { "{\"cine\":\"S\",\"text\":" });
            o.push_str(&json::sir_json(t));
            o.push('}');
        }
        o.push_str("]}");
        scrie(&o);
    }
    Ok(c)
}
