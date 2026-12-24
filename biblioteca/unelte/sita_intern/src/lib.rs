//! `sita_intern`: sita de program pentru firele de discuții (hotărârea centrului la Î23, 24 dec 2026, 20:40).
//!
//! Regulile (scrise în `biblioteca/rafturi/discutii.md` §6, aceleași la fiecare rulare):
//! 1. **jargonul de site** — cel mult 5 % din cuvintele firului pot fi: legături (`http…`, `www.…`), nume de pagini cu
//!    prefix de spațiu (`Format:`, `Special:`, `WP:`, `Utilizator:` …, lista [`PREFIXE`]), resturi de marcaj (`[[`,
//!    `]]`, `{{`, `}}`, `|`), nume de unelte ale site-ului (lista [`UNELTE`]);
//! 2. **doi vorbitori** — măcar un răspuns care nu e al celui care a întrebat;
//! 3. **un răspuns lung** — măcar un răspuns al altcuiva cu peste 20 de cuvinte;
//! 4. **fără date despre oameni prinse de program** — nicio adresă de e-mail, nicio adresă IPv4, niciun șir de 9 sau
//!    mai multe cifre (telefon);
//! 5. **verdictul cititorilor** (dacă e dat): un fir `SCOT` la cititori nu trece; unul cu `SEMN · NUME` nu trece până
//!    nu e anonimizat și recitit.
//! Sita nu schimbă niciun text: spune doar „trece” sau „oprit” și de ce.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

/// Prefixele de spațiu de nume care fac dintr-un cuvânt un nume de pagină (română și engleză).
pub const PREFIXE: &[&str] = &[
    "format:", "special:", "wp:", "wikipedia:", "utilizator:", "discuție utilizator:", "discuţie utilizator:",
    "discuție:", "discuţie:", "fișier:", "fişier:", "imagine:", "categorie:", "ajutor:", "modul:", "mediawiki:",
    "portal:", "proiect:", "user:", "user talk:", "talk:", "template:", "file:", "image:", "category:", "help:",
    "module:", "w:", "en:", "m:", "meta:", "commons:", "wikt:", "s:", "q:", "c:", "d:", "phab:", "mw:",
];

/// Numele de unelte și roboți ai site-ului (scrise mic). Lista e fixă; o schimbă doar o regulă nouă, scrisă.
pub const UNELTE: &[&str] = &[
    "awb", "autowikibrowser", "twinkle", "hotcat", "huggle", "pywikibot", "pywikipedia", "botul", "robotul", "bot",
    "toolserver", "toolforge", "wikidata", "visualeditor", "mediawiki", "gadget", "gadgetul", "monobook",
    "monobook.js", "common.js", "vector.js", "sinebot", "phabricator", "bugzilla", "sysop",
    "birocrat", "checkuser", "oversight", "ip-ul", "ip-uri", "rollback", "patrulare", "watchlist", "diff", "oldid",
];

/// Un fir, cum îl scrie `discutii` (`fire.jsonl`): doar câmpurile de care are nevoie sita.
pub struct Fir {
    pub id: String,
    pub intrebare: String,
    /// (textul răspunsului, e de la cel care a întrebat)
    pub raspunsuri: Vec<(String, bool)>,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Motiv {
    Trece,
    Jargon,
    UnVorbitor,
    FaraRaspunsLung,
    Oameni,
    ScotCititor,
    NumeCititor,
}

impl Motiv {
    pub fn nume(self) -> &'static str {
        match self {
            Motiv::Trece => "TRECE",
            Motiv::Jargon => "JARGON",
            Motiv::UnVorbitor => "UN_VORBITOR",
            Motiv::FaraRaspunsLung => "FARA_RASPUNS_LUNG",
            Motiv::Oameni => "OAMENI_PROGRAM",
            Motiv::ScotCititor => "SCOT_CITITOR",
            Motiv::NumeCititor => "NUME_CITITOR",
        }
    }
    pub const TOATE: [Motiv; 7] = [
        Motiv::Trece, Motiv::Jargon, Motiv::UnVorbitor, Motiv::FaraRaspunsLung, Motiv::Oameni, Motiv::ScotCititor,
        Motiv::NumeCititor,
    ];
}

/// Rezultatul sitei pe un fir.
pub struct Judecata {
    pub motiv: Motiv,
    pub cuvinte: usize,
    pub jargon: usize,
}

/// Verdictul cititorilor pentru un fir, dacă se știe.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Cititor {
    Pastrez,
    Scot,
    Semn,
    SemnNume,
}

fn cuvinte(t: &str) -> impl Iterator<Item = &str> {
    t.split(|c: char| c.is_whitespace()).filter(|w| !w.is_empty())
}

fn mic(w: &str) -> String {
    let mut s = String::with_capacity(w.len());
    for c in w.chars() {
        for l in c.to_lowercase() {
            s.push(l);
        }
    }
    s
}

/// Curăță punctuația de la capete (fără a atinge `:` din mijloc).
fn fara_punctuatie(w: &str) -> &str {
    w.trim_matches(|c: char| matches!(c, '.' | ',' | ';' | '!' | '?' | '(' | ')' | '"' | '\'' | '„' | '”' | '«' | '»'))
}

/// Este cuvântul „jargon de site” după regula 1?
pub fn e_jargon(w: &str) -> bool {
    if w.contains("[[") || w.contains("]]") || w.contains("{{") || w.contains("}}") || w == "|" || w.starts_with('|') {
        return true;
    }
    let m = mic(fara_punctuatie(w));
    if m.starts_with("http://") || m.starts_with("https://") || m.starts_with("www.") {
        return true;
    }
    for p in PREFIXE {
        if m.len() > p.len() && m.starts_with(p) {
            return true;
        }
    }
    UNELTE.iter().any(|u| *u == m)
}

/// Regula 4: e-mail, IPv4 sau un șir lung de cifre (telefon).
pub fn are_date_oameni(t: &str) -> bool {
    for w in cuvinte(t) {
        let w = fara_punctuatie(w);
        if let Some(i) = w.find('@') {
            let (a, b) = (&w[..i], &w[i + 1..]);
            if !a.is_empty() && b.contains('.') && !b.starts_with('.') && !b.ends_with('.') {
                return true;
            }
        }
        if e_ipv4(w) {
            return true;
        }
    }
    // cifre la rând (spațiile, punctele și liniuțele dintre ele nu rup șirul)
    let mut n = 0usize;
    let mut ultim_cifra = false;
    for c in t.chars() {
        if c.is_ascii_digit() {
            n += 1;
            ultim_cifra = true;
            if n >= 9 {
                return true;
            }
        } else if ultim_cifra && matches!(c, ' ' | '-' | '.' | '/') {
            // separatorul nu rupe, dar două separatoare la rând da
            ultim_cifra = false;
        } else {
            n = 0;
            ultim_cifra = false;
        }
    }
    false
}

fn e_ipv4(w: &str) -> bool {
    let p: Vec<&str> = w.split('.').collect();
    p.len() == 4
        && p.iter().all(|x| !x.is_empty() && x.len() <= 3 && x.bytes().all(|b| b.is_ascii_digit()))
        && p.iter().all(|x| x.parse::<u16>().map(|v| v <= 255).unwrap_or(false))
}

/// Sita pe un fir (regulile 1–5, în ordinea lor; primul motiv găsit câștigă, dar cuvintele se numără mereu).
pub fn judeca(f: &Fir, cititor: Option<Cititor>) -> Judecata {
    let mut total = 0usize;
    let mut jargon = 0usize;
    let mut oameni = are_date_oameni(&f.intrebare);
    for w in cuvinte(&f.intrebare) {
        total += 1;
        if e_jargon(w) {
            jargon += 1;
        }
    }
    let mut altii = false;
    let mut lung = false;
    for (t, de_la_el) in &f.raspunsuri {
        let mut n = 0usize;
        for w in cuvinte(t) {
            n += 1;
            if e_jargon(w) {
                jargon += 1;
            }
        }
        total += n;
        if !*de_la_el {
            altii = true;
            if n > 20 {
                lung = true;
            }
        }
        oameni |= are_date_oameni(t);
    }
    // 5 % fără împărțire: jargon * 20 > total
    let motiv = if jargon * 20 > total {
        Motiv::Jargon
    } else if !altii {
        Motiv::UnVorbitor
    } else if !lung {
        Motiv::FaraRaspunsLung
    } else if oameni {
        Motiv::Oameni
    } else {
        match cititor {
            Some(Cititor::Scot) => Motiv::ScotCititor,
            Some(Cititor::SemnNume) => Motiv::NumeCititor,
            _ => Motiv::Trece,
        }
    };
    Judecata { motiv, cuvinte: total, jargon }
}

/// Un rând din `verdicte` al cititorilor: `id · cuvinte · VERDICT · cod · îndreptări` (foaia `CITITOR.md`).
/// Întoarce (id, verdictul, codul e `INTERN`).
pub fn rand_verdict(r: &str) -> Option<(String, Cititor, bool)> {
    let p: Vec<&str> = r.split('·').map(|x| x.trim()).collect();
    if p.len() < 4 {
        return None;
    }
    let v = mic(p[2]);
    let cod = mic(p[3]);
    let cod1 = cod.split(|c: char| c.is_whitespace()).next().unwrap_or("");
    let c = match v.as_str() {
        "păstrez" | "pastrez" => Cititor::Pastrez,
        "scot" => Cititor::Scot,
        "semn" if cod1 == "nume" => Cititor::SemnNume,
        "semn" => Cititor::Semn,
        _ => return None,
    };
    Some((String::from(p[0]), c, cod1 == "intern"))
}
