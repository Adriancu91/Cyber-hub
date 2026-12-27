//! `crowell_text`: sursele cărții „Light and Matter” (Benjamin Crowell) și verificarea Î64 (b), 27 dec 2026.
//!
//! Cartea e scrisă în LaTeX, cu două straturi în plus (scrise de autor, descrise în fișierul `INTERNALS` al arhivei):
//! - blocuri de program `<% … %>` (eRuby: capitole, secțiuni, figuri) — [`fara_eruby`] le scoate și le numără;
//! - `__incl(cale)` / `__sincl(cale)` (macrouri m4: textul comun din `share/`) — [`desface`] le pune în loc, prin
//!   funcția de căutare dată, cel mult [`ADANCIME`] niveluri; ce nu se găsește sau se găsește de două ori se numără.
//!
//! Verificarea Î64 (b) (`rafturi/manuale.md` §9b, scrisă înainte de rulare): [`cuvinte`] (litere mici, doar litere și
//! cifre, cratima și apostroful lipesc, formulele `$…$` scoase), [`ngrame`] (secvențe de N cuvinte, FNV-1a pe 64 de biți,
//! algoritm public), [`acoperire`], [`trage`] (splitmix64, algoritm public; Fisher–Yates parțial).
//! Scris de noi, fără cod luat de altundeva. Nimic nu se rescrie: textul autorului doar se desface și se compară.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod m4;

/// Câte niveluri de `__incl` se desfac (în arhivă: capitol → text comun → exemplu).
pub const ADANCIME: u32 = 4;

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Numar {
    pub blocuri_eruby: u32,
    pub incluse: u32,
    pub lipsa: u32,
    pub doua: u32,
    pub prea_adanc: u32,
}

impl Numar {
    fn adauga(&mut self, o: &Numar) {
        self.blocuri_eruby += o.blocuri_eruby;
        self.incluse += o.incluse;
        self.lipsa += o.lipsa;
        self.doua += o.doua;
        self.prea_adanc += o.prea_adanc;
    }
}

/// Ce întoarce căutarea unui `__incl`.
pub enum Gasire {
    Text(String),
    Lipsa,
    Doua,
}

/// Scoate blocurile `<% … %>` (și `<%= … %>`). Un bloc neînchis ține până la capăt.
pub fn fara_eruby(t: &str) -> (String, u32) {
    let mut o = String::with_capacity(t.len());
    let mut rest = t;
    let mut n = 0;
    while let Some(i) = rest.find("<%") {
        o.push_str(&rest[..i]);
        n += 1;
        match rest[i + 2..].find("%>") {
            Some(j) => rest = &rest[i + 2 + j + 2..],
            None => { rest = ""; }
        }
    }
    o.push_str(rest);
    (o, n)
}

/// Desface `__incl(…)` și `__sincl(…)`; textul pus în loc trece prin aceleași reguli (după [`fara_eruby`]).
pub fn desface(t: &str, cauta: &mut dyn FnMut(&str) -> Gasire, adancime: u32) -> (String, Numar) {
    let (t, be) = fara_eruby(t);
    let mut nr = Numar { blocuri_eruby: be, ..Numar::default() };
    let mut o = String::with_capacity(t.len());
    let mut rest: &str = &t;
    loop {
        let a = rest.find("__incl(");
        let b = rest.find("__sincl(");
        let (i, lung) = match (a, b) {
            (None, None) => break,
            (Some(x), None) => (x, 7),
            (None, Some(y)) => (y, 8),
            (Some(x), Some(y)) => if x <= y { (x, 7) } else { (y, 8) },
        };
        o.push_str(&rest[..i]);
        let dupa = &rest[i + lung..];
        let Some(j) = dupa.find(')') else { o.push_str(&rest[i..]); rest = ""; break; };
        let cale = dupa[..j].trim();
        rest = &dupa[j + 1..];
        if adancime == 0 {
            nr.prea_adanc += 1;
            continue;
        }
        match cauta(cale) {
            Gasire::Text(x) => {
                nr.incluse += 1;
                let (d, n2) = desface(&x, cauta, adancime - 1);
                nr.adauga(&n2);
                o.push_str(&d);
            }
            Gasire::Lipsa => nr.lipsa += 1,
            Gasire::Doua => nr.doua += 1,
        }
    }
    o.push_str(rest);
    (o, nr)
}

fn ligatura(c: char) -> Option<&'static str> {
    match c {
        '\u{FB00}' => Some("ff"), '\u{FB01}' => Some("fi"), '\u{FB02}' => Some("fl"),
        '\u{FB03}' => Some("ffi"), '\u{FB04}' => Some("ffl"), _ => None,
    }
}

/// Cuvintele unui text, pentru comparare: litere mici, doar litere și cifre; cratima și apostroful (`'`, `’`) lipesc
/// cuvântul (și o cratimă urmată de capăt de rând: despărțirea din PDF); cu `fara_formule`, `$…$` și `$$…$$` ies.
pub fn cuvinte(t: &str, fara_formule: bool) -> Vec<String> {
    let mut v = Vec::new();
    let mut c = String::new();
    let ch: Vec<char> = t.chars().collect();
    let mut i = 0;
    let mut in_formula = false;
    while i < ch.len() {
        let x = ch[i];
        if fara_formule && x == '$' {
            if !c.is_empty() { v.push(core::mem::take(&mut c)); }
            in_formula = !in_formula;
            i += 1;
            while i < ch.len() && ch[i] == '$' { i += 1; }
            continue;
        }
        if in_formula { i += 1; continue; }
        if let Some(l) = ligatura(x) {
            c.push_str(l);
        } else if x.is_alphanumeric() {
            for m in x.to_lowercase() { c.push(m); }
        } else if (x == '-' || x == '\'' || x == '\u{2019}' || x == '\u{2010}' || x == '\u{00AD}') && !c.is_empty() {
            // lipește: sare și peste un capăt de rând imediat după cratimă
            let mut k = i + 1;
            if x != '\'' && x != '\u{2019}' {
                while k < ch.len() && (ch[k] == ' ' || ch[k] == '\n' || ch[k] == '\r') { k += 1; }
                if !(k > i + 1 && ch[i + 1..k].contains(&'\n')) { k = i + 1; }
            }
            if k < ch.len() && ch[k].is_alphanumeric() { i = k; continue; }
            v.push(core::mem::take(&mut c));
        } else if !c.is_empty() {
            v.push(core::mem::take(&mut c));
        }
        i += 1;
    }
    if !c.is_empty() { v.push(c); }
    v
}

fn fnv(ws: &[String]) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    for (k, w) in ws.iter().enumerate() {
        if k > 0 { h ^= 0x20; h = h.wrapping_mul(0x100000001b3); }
        for b in w.as_bytes() { h ^= *b as u64; h = h.wrapping_mul(0x100000001b3); }
    }
    h
}

/// Amprentele secvențelor de `n` cuvinte, ordonate și fără dubluri (pentru căutare binară).
pub fn ngrame(w: &[String], n: usize) -> Vec<u64> {
    let mut v: Vec<u64> = if w.len() < n { Vec::new() } else { (0..=w.len() - n).map(|i| fnv(&w[i..i + n])).collect() };
    v.sort_unstable();
    v.dedup();
    v
}

/// (găsite, toate): câte secvențe de `n` cuvinte ale lui `w` sunt în `set` (din [`ngrame`]).
pub fn acoperire(w: &[String], set: &[u64], n: usize) -> (usize, usize) {
    if w.len() < n { return (0, 0); }
    let tot = w.len() - n + 1;
    let g = (0..tot).filter(|&i| set.binary_search(&fnv(&w[i..i + n])).is_ok()).count();
    (g, tot)
}

/// splitmix64 (algoritm public).
pub struct Rng(pub u64);
impl Rng {
    pub fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    }
}

/// `k` indici din `0..n`, fără înlocuire, în ordinea tragerii (Fisher–Yates parțial).
pub fn trage(n: usize, k: usize, samanta: u64) -> Vec<usize> {
    let mut v: Vec<usize> = (0..n).collect();
    let mut r = Rng(samanta);
    let k = k.min(n);
    for i in 0..k {
        let j = i + (r.next() % (n - i) as u64) as usize;
        v.swap(i, j);
    }
    v.truncate(k);
    v
}

/// **C1** (0.2.0): textul unui capitol pentru cartea aleasă — întâi m4 (cu definițiile cărții, de ex. `lm.m4` +
/// `lmseries.m4`, și cu `__incl` prin `cauta`), apoi blocurile `<% … %>` scoase. Întoarce și câte condiții s-au ales.
pub fn carte(t: &str, definitii: &str, cauta: &mut dyn FnMut(&str) -> Gasire) -> (String, Numar, u32) {
    let mut m = m4::M4::nou(cauta);
    let _ = m.desface(definitii);
    let o = m.desface(t);
    let (o, be) = fara_eruby(&o);
    let (o, _) = titluri_eg(&o);
    let (o, _) = rame_trimiteri(&o);
    let (o, _, _) = index_si_trimiteri(&o);
    let mut nr = m.nr.clone();
    nr.blocuri_eruby = be;
    (o, nr, m.conditii)
}

/// Sfârșitul grupului `{…}` care începe la `i` (acolada deschisă), cu acolade în acolade; `None` dacă nu se închide.
fn grup(b: &[u8], i: usize) -> Option<usize> {
    let mut n = 0i32;
    let mut j = i;
    while j < b.len() {
        match b[j] {
            b'\\' => { j += 2; continue; }
            b'{' => n += 1,
            b'}' => { n -= 1; if n == 0 { return Some(j + 1); } }
            _ => {}
        }
        j += 1;
    }
    None
}

/// **C4** (0.2.0): titlul unui exemplu, `\begin{eg}{Titlu}`, devine paragraf de sine (rând gol înainte și după), ca să
/// nu se lipească de prima frază. Nimic nu se schimbă în titlu. Întoarce textul și câte titluri.
pub fn titluri_eg(t: &str) -> (String, u32) {
    let b = t.as_bytes();
    let cheie = b"\\begin{eg}{";
    let mut o = String::with_capacity(t.len() + 64);
    let (mut i, mut s, mut n) = (0usize, 0usize, 0u32);
    while i + cheie.len() <= b.len() {
        if &b[i..i + cheie.len()] == cheie {
            let a = i + cheie.len() - 1;
            if let Some(f) = grup(b, a) {
                o.push_str(&t[s..a]);
                o.push_str("\n\n");
                o.push_str(&t[a + 1..f - 1]);
                o.push_str("\n\n");
                n += 1;
                i = f;
                s = f;
                continue;
            }
        }
        i += 1;
    }
    o.push_str(&t[s..]);
    (o, n)
}

/// Numele trimiterilor (`\figref{a}`, `\subfigref{a}{b}`, `\ref{a}`, `\pageref{a}`); întoarce sfârșitul trimiterii
/// care începe la `i`, dacă e una.
fn trimitere(b: &[u8], i: usize) -> Option<usize> {
    for (nume, args) in [(&b"\\subfigref"[..], 2), (&b"\\figref"[..], 1), (&b"\\pageref"[..], 1), (&b"\\ref"[..], 1)] {
        if b[i..].starts_with(nume) && b.get(i + nume.len()) == Some(&b'{') {
            let mut j = i + nume.len();
            for _ in 0..args {
                if b.get(j) != Some(&b'{') { return None; }
                j = grup(b, j)?;
            }
            return Some(j);
        }
    }
    None
}

/// Cuvintele care stau lângă o trimitere doar ca s-o poarte (scrise de autor, dar fără înțeles fără numărul ei).
const PURTATOARE: &[&str] = &["figure", "figures", "fig.", "figs.", "see", "and", "p.", "page", "on", "also", "e.g.,", "cf."];

/// **C5** (0.2.0): ramele trimiterilor, care ar rămâne goale după ce trimiterea iese (numerele figurilor și ale
/// paginilor nu există în surse: le face LaTeX). Doar scoate:
/// - o paranteză al cărei conținut, fără trimiteri, `~`, virgule și cuvintele din [`PURTATOARE`], e gol
///   (`(figure \figref{a})`, `(p.~\pageref{b})`) — cu spațiul dinainte;
/// - `, \figref{a},` (trimiterea pusă între virgule) — amândouă virgulele;
/// - `on p.~\pageref{a}`, `on page \pageref{a}`, `, p.~\pageref{a}` — cu spațiul dinainte.
/// Restul trimiterilor le scoate apoi `latex_text` (R8 / `ARG_AFARA`). Întoarce textul și câte rame au ieșit.
pub fn rame_trimiteri(t: &str) -> (String, u32) {
    let b = t.as_bytes();
    let mut o = String::with_capacity(t.len());
    let mut n = 0u32;
    let mut i = 0usize;
    let mut s = 0usize;
    while i < b.len() {
        // (… trimiteri …)
        if b[i] == b'(' {
            if let Some(f) = t[i + 1..].find(')').map(|k| i + 1 + k) {
                let inner = &t[i + 1..f];
                if inner.contains('\\') && !inner.contains('(') && gol_fara_trimiteri(inner) {
                    let mut st = i;
                    while st > s && b[st - 1] == b' ' { st -= 1; }
                    o.push_str(&t[s..st]);
                    n += 1;
                    i = f + 1;
                    s = i;
                    continue;
                }
            }
        }
        // , \figref{a},
        if b[i] == b',' {
            let mut j = i + 1;
            while j < b.len() && (b[j] == b' ' || b[j] == b'\n' || b[j] == b'~') { j += 1; }
            if j < b.len() && (b[j..].starts_with(b"\\figref{") || b[j..].starts_with(b"\\subfigref{")) {
                if let Some(f) = trimitere(b, j) {
                    if b.get(f) == Some(&b',') {
                        o.push_str(&t[s..i]);
                        n += 1;
                        i = f + 1;
                        s = i;
                        continue;
                    }
                }
            }
        }
        // on p.~\pageref{a} / on page \pageref{a} / , p.~\pageref{a}
        let mut sarit = false;
        for pre in [&b" on p.~"[..], b" on p. ", b" on page ", b" on page~", b", p.~", b", p. "] {
            if b[i..].starts_with(pre) && b[i + pre.len()..].starts_with(b"\\pageref{") {
                if let Some(f) = trimitere(b, i + pre.len()) {
                    o.push_str(&t[s..i]);
                    n += 1;
                    i = f;
                    s = i;
                    sarit = true;
                    break;
                }
            }
        }
        if sarit { continue; }
        i += 1;
        while i < b.len() && !t.is_char_boundary(i) { i += 1; }
    }
    o.push_str(&t[s.min(t.len())..]);
    (o, n)
}

fn gol_fara_trimiteri(inner: &str) -> bool {
    let b = inner.as_bytes();
    let mut rest = String::new();
    let mut i = 0;
    let mut avea = false;
    while i < b.len() {
        if b[i] == b'\\' {
            if let Some(f) = trimitere(b, i) { avea = true; rest.push(' '); i = f; continue; }
            return false;
        }
        let c = inner[i..].chars().next().unwrap();
        rest.push(if c == '~' || c == ',' || c == ';' { ' ' } else { c });
        i += c.len_utf8();
    }
    avea && rest.split_whitespace().all(|w| PURTATOARE.contains(&w.to_lowercase().as_str()))
}

/// Semnul pus în locul unei trimiteri rămase după C5 (C6); `latex_text` îl lasă în text ca pe un cuvânt.
pub const SEMN_TRIMITERE: &str = "TRIMITERELIPSA";

/// **C7** (0.2.0): `\index{…}` iese peste tot (intrările de indice nu se tipăresc în pagină; autorul le pune și în
/// formule, `$\index{…}cuvânt$`). **C6a:** orice trimitere rămasă (`\figref`, `\subfigref`, `\ref`, `\pageref`) devine
/// [`SEMN_TRIMITERE`] — paragraful ei iese apoi întreg ([`fara_paragrafe_cu_semn`]), fiindcă numărul la care trimite nu
/// există în surse. Întoarce textul, câte `\index` și câte trimiteri.
pub fn index_si_trimiteri(t: &str) -> (String, u32, u32) {
    let b = t.as_bytes();
    let mut o = String::with_capacity(t.len());
    let (mut i, mut s, mut ni, mut nt) = (0usize, 0usize, 0u32, 0u32);
    while i < b.len() {
        if b[i] == b'\\' {
            if b[i..].starts_with(b"\\index{") {
                if let Some(f) = grup(b, i + 6) { o.push_str(&t[s..i]); ni += 1; i = f; s = i; continue; }
            }
            if let Some(f) = trimitere(b, i) {
                o.push_str(&t[s..i]);
                o.push_str(SEMN_TRIMITERE);
                nt += 1;
                i = f;
                s = i;
                continue;
            }
            i += 2;
            continue;
        }
        i += 1;
    }
    o.push_str(&t[s.min(t.len())..]);
    (o, ni, nt)
}

/// **C6b:** după `latex_text`, paragrafele (despărțite de un rând gol) cu [`SEMN_TRIMITERE`] ies întregi. Întoarce
/// textul rămas, câte paragrafe au ieșit și câte cuvinte aveau (numărate ca `latex_text`: bucăți cu cel puțin o literă).
pub fn fara_paragrafe_cu_semn(t: &str) -> (String, u32, usize) {
    let mut o: Vec<&str> = Vec::new();
    let (mut n, mut w) = (0u32, 0usize);
    for p in t.split("\n\n") {
        if p.contains(SEMN_TRIMITERE) {
            n += 1;
            w += p.split_whitespace().filter(|x| x.chars().any(|c| c.is_alphabetic())).count();
        } else {
            o.push(p);
        }
    }
    (o.join("\n\n"), n, w)
}
