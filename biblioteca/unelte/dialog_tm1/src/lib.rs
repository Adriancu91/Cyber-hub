//! `dialog_tm1`: dialogurile Taskmaster-1 **scrise** (`self-dialogs.json`; rețeta `biblioteca/retete/dialog-en`, sursa
//! W2), curățate după regulile TM0–TM8 din `biblioteca/rafturi/discutii.md` §8c, scrise înainte de program (Î40,
//! varianta (1), „strict”, mers pe recomandare, 25 dec 16:58). Programul urmează pas cu pas martorul Python
//! (`retete/dialog-en/martor/tm1_martor.py`) și trebuie să scoată exact ce scoate el, la octet. Nu schimbă nimic din
//! cuvintele oamenilor: doar spațiile albe (TM1) și alegerea dialogurilor.
//!
//! * TM0 — dialogul nu e în lista de antrenare a autorilor (`train.csv`) → afară (dev și test: examenul lumii).
//! * TM1 — doar textul rostirilor; spațiile albe → un spațiu, capetele tăiate; rostirile goale cad (numărate).
//! * TM2 — sub două rostiri sau un singur vorbitor → afară.
//! * TM3 — **nume spus**: o rostire are eticheta `name.customer…` / `name.reservation…` a autorilor sau una din frazele
//!   [`FRAZE_NUME`] → afară.
//! * TM5 / TM4 — un șir de **cel puțin 13 / 7 cifre** (cu ` - . ( )` între ele): card / telefon → afară.
//! * TM6 — o adresă de **e-mail** → afară.
//! * TM7 — o **adresă de stradă** (un număr de 1–6 cifre urmat, în cel mult 4 cuvinte, de [`SUFIX`]) sau una din
//!   [`FRAZE_ADRESA`] → afară.
//! * TM8 — dialog identic (după TM1, cu vorbitorii) cu unul păstrat înainte, în ordinea id-urilor → afară.
//!
//! Biblioteca e `no_std + alloc`; programul `src/bin/dialog_tm1.rs` (cu `std`) citește și scrie fișierele.
//! **0.2.0 (26 dec 2026):** modulul [`tm3`] și programul `dialog_tm3`, pentru Taskmaster-3 (regulile M1–M10).
#![no_std]
extern crate alloc;
use alloc::collections::BTreeSet;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;
pub mod tm3;
use json::Val;

/// Cuvintele care încheie numele unei străzi (TM7), scrise mic, fără punct.
pub const SUFIX: &[&str] = &[
    "street", "st", "avenue", "ave", "road", "rd", "boulevard", "blvd", "drive", "dr", "lane", "ln", "way", "court", "ct",
    "place", "pl", "parkway", "pkwy", "highway", "hwy", "circle", "cir", "terrace", "trail", "square", "sq",
];
/// Frazele care spun un nume de om (TM3), căutate în rostirea scrisă mic.
pub const FRAZE_NUME: &[&str] =
    &["my name", "name is", "name's", "under the name", "last name", "first name", "full name", "name for", "name on"];
/// Frazele care spun o adresă (TM7), căutate în rostirea scrisă mic.
pub const FRAZE_ADRESA: &[&str] = &["lives at", "live at", "my address", "home address"];

/// Spațiu alb ca `str.isspace()` din Python (față de Rust, în plus U+001C–U+001F).
pub fn spatiu(c: char) -> bool {
    c.is_whitespace() || ('\u{1c}'..='\u{1f}').contains(&c)
}

/// TM1: `re.sub(r'\s+', ' ', s).strip()`.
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

/// `s.split()` din Python.
pub fn bucati(s: &str) -> Vec<&str> {
    s.split(spatiu).filter(|x| !x.is_empty()).collect()
}

/// Câte cuvinte are un text (`len(t.split())`).
pub fn cuvinte(s: &str) -> usize {
    bucati(s).len()
}

fn mic(s: &str) -> String {
    s.to_lowercase()
}

fn cifra(c: char) -> bool {
    c.is_ascii_digit()
}

/// Cel mai lung șir de cifre ASCII cu ` - . ( )` între ele: câte cifre are (TM4 / TM5).
pub fn cifre_lungi(t: &str) -> usize {
    let v: Vec<char> = t.chars().collect();
    let (mut best, mut i, n) = (0usize, 0usize, v.len());
    while i < n {
        if cifra(v[i]) {
            let (mut j, mut k, mut last) = (i, 0usize, i);
            while j < n && (cifra(v[j]) || " -.()".contains(v[j])) {
                if cifra(v[j]) {
                    k += 1;
                    last = j;
                }
                j += 1;
            }
            best = best.max(k);
            i = last + 1;
        } else {
            i += 1;
        }
    }
    best
}

fn eticheta(c: char) -> bool {
    c.is_ascii_alphanumeric() || c == '-'
}

/// TM6: un `@` cu o literă sau cifră ASCII înainte și, după el, `eticheta(.eticheta)*.LL` (ca
/// `re.match(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", rest)`).
pub fn email(t: &str) -> bool {
    let v: Vec<char> = t.chars().collect();
    for (a, &c) in v.iter().enumerate() {
        if c != '@' || a == 0 || !v[a - 1].is_ascii_alphanumeric() {
            continue;
        }
        let r = &v[a + 1..];
        // eticheta de început (nevidă), apoi „.” + etichetă; la fiecare punct: urmează două litere?
        let mut i = 0;
        while i < r.len() && eticheta(r[i]) {
            i += 1;
        }
        if i == 0 {
            continue;
        }
        loop {
            if i >= r.len() || r[i] != '.' {
                break;
            }
            if r.len() > i + 2 && r[i + 1].is_ascii_alphabetic() && r[i + 2].is_ascii_alphabetic() {
                return true;
            }
            let s = i + 1;
            i = s;
            while i < r.len() && eticheta(r[i]) {
                i += 1;
            }
            if i == s {
                break;
            }
        }
    }
    false
}

/// Cuvintele rostirii, fără `.,;:!?"'()` la capete, scrise mic.
pub fn cuvinte_mici(t: &str) -> Vec<String> {
    bucati(t).into_iter().map(|w| mic(w.trim_matches(|c: char| ".,;:!?\"'()".contains(c)))).collect()
}

/// TM7: adresa de stradă.
pub fn strada(t: &str) -> bool {
    let w = cuvinte_mici(t);
    for (i, x) in w.iter().enumerate() {
        let n = x.chars().count();
        if n >= 1 && n <= 6 && x.chars().all(cifra) {
            if w[i + 1..w.len().min(i + 5)].iter().any(|y| SUFIX.contains(&y.as_str())) {
                return true;
            }
        }
    }
    let m = mic(t);
    FRAZE_ADRESA.iter().any(|f| m.contains(f))
}

/// TM3: numele spus.
pub fn nume(t: &str, adnot: &[&str]) -> bool {
    if adnot.iter().any(|a| a.contains("name.customer") || a.contains("name.reservation")) {
        return true;
    }
    let m = mic(t);
    FRAZE_NUME.iter().any(|f| m.contains(f))
}

#[derive(Default, Debug, PartialEq, Eq)]
pub struct Numaratori {
    pub total: usize,
    pub tm0: usize,
    pub tm2: usize,
    pub tm3: usize,
    pub tm4: usize,
    pub tm5: usize,
    pub tm6: usize,
    pub tm7: usize,
    pub tm8: usize,
    pub ramase: usize,
    pub rostiri: usize,
    pub rostiri_goale: usize,
    pub cuvinte: usize,
}

impl Numaratori {
    /// Rândul tipărit de martor (`json.dumps(c, separators=(",", ":"))`).
    pub fn json(&self) -> String {
        alloc::format!(
            "{{\"total\":{},\"TM0\":{},\"TM2\":{},\"TM3\":{},\"TM4\":{},\"TM5\":{},\"TM6\":{},\"TM7\":{},\"TM8\":{},\"ramase\":{},\"rostiri\":{},\"rostiri_goale\":{},\"cuvinte\":{}}}",
            self.total, self.tm0, self.tm2, self.tm3, self.tm4, self.tm5, self.tm6, self.tm7, self.tm8, self.ramase,
            self.rostiri, self.rostiri_goale, self.cuvinte
        )
    }
}

/// Un dialog oprit (doar id-ul și regula, fără text).
pub struct Oprit {
    pub id: String,
    pub regula: &'static str,
}

fn sir<'a>(v: &'a Val, k: &str) -> &'a str {
    v.camp(k).and_then(|x| x.sir()).unwrap_or("")
}

/// Trece prin tot `self-dialogs.json` (o listă de dialoguri). `antrenare` = id-urile din `train.csv`.
/// `scrie` primește fiecare rând de ieșire (JSON, fără `\n`), în ordinea id-urilor.
pub fn proceseaza(
    data: &str,
    antrenare: &BTreeSet<String>,
    mut scrie: impl FnMut(&str),
    oprite: &mut Vec<Oprit>,
) -> Result<Numaratori, &'static str> {
    let mut ii: Vec<(String, usize, usize)> = Vec::new();
    for (s, f) in json::elemente(data)? {
        let v = json::citeste(&data[s..f])?;
        ii.push((String::from(sir(&v, "conversation_id")), s, f));
    }
    ii.sort_by(|a, b| a.0.cmp(&b.0));
    let mut c = Numaratori::default();
    let mut vazut: BTreeSet<String> = BTreeSet::new();
    for (k, s, f) in ii {
        c.total += 1;
        if !antrenare.contains(&k) {
            c.tm0 += 1;
            oprite.push(Oprit { id: k, regula: "TM0" });
            continue;
        }
        let v = json::citeste(&data[s..f])?;
        // (vorbitorul, textul după TM1, etichetele)
        let mut ro: Vec<(String, String, Vec<String>)> = Vec::new();
        if let Some(Val::Lista(l)) = v.camp("utterances") {
            for u in l {
                let t = norm(sir(u, "text"));
                if t.is_empty() {
                    c.rostiri_goale += 1;
                    continue;
                }
                let mut ad = Vec::new();
                if let Some(Val::Lista(sg)) = u.camp("segments") {
                    for x in sg {
                        if let Some(Val::Lista(an)) = x.camp("annotations") {
                            for a in an {
                                ad.push(String::from(sir(a, "name")));
                            }
                        }
                    }
                }
                ro.push((String::from(sir(u, "speaker")), t, ad));
            }
        }
        let vorbitori: BTreeSet<&str> = ro.iter().map(|x| x.0.as_str()).collect();
        let regula = if ro.len() < 2 || vorbitori.len() < 2 {
            Some("TM2")
        } else if ro.iter().any(|(_, t, a)| nume(t, &a.iter().map(|x| x.as_str()).collect::<Vec<_>>())) {
            Some("TM3")
        } else {
            let mx = ro.iter().map(|(_, t, _)| cifre_lungi(t)).max().unwrap_or(0);
            if mx >= 13 {
                Some("TM5")
            } else if mx >= 7 {
                Some("TM4")
            } else if ro.iter().any(|(_, t, _)| email(t)) {
                Some("TM6")
            } else if ro.iter().any(|(_, t, _)| strada(t)) {
                Some("TM7")
            } else {
                None
            }
        };
        if let Some(r) = regula {
            match r {
                "TM2" => c.tm2 += 1,
                "TM3" => c.tm3 += 1,
                "TM4" => c.tm4 += 1,
                "TM5" => c.tm5 += 1,
                "TM6" => c.tm6 += 1,
                _ => c.tm7 += 1,
            }
            oprite.push(Oprit { id: k, regula: r });
            continue;
        }
        let mut cheie = String::new();
        for (i, (sp, t, _)) in ro.iter().enumerate() {
            if i > 0 {
                cheie.push('\n');
            }
            cheie.push_str(sp);
            cheie.push('\t');
            cheie.push_str(t);
        }
        if vazut.contains(&cheie) {
            c.tm8 += 1;
            oprite.push(Oprit { id: k, regula: "TM8" });
            continue;
        }
        vazut.insert(cheie);
        c.ramase += 1;
        c.rostiri += ro.len();
        c.cuvinte += ro.iter().map(|(_, t, _)| cuvinte(t)).sum::<usize>();
        let mut o = alloc::format!(
            "{{\"id\":{},\"sursa\":\"Taskmaster-1 (self-dialogs)\",\"licenta\":\"CC BY 4.0\",\"scenariu\":{},\"rostiri\":[",
            json::sir_json(&k),
            json::sir_json(sir(&v, "instruction_id"))
        );
        for (i, (sp, t, _)) in ro.iter().enumerate() {
            if i > 0 {
                o.push(',');
            }
            o.push_str(if sp == "USER" { "{\"cine\":\"U\",\"text\":" } else { "{\"cine\":\"S\",\"text\":" });
            o.push_str(&json::sir_json(t));
            o.push('}');
        }
        o.push_str("]}");
        scrie(&o);
    }
    Ok(c)
}
