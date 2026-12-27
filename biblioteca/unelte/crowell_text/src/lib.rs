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
