//! **C1** (27 dec 2026): partea de m4 de care au nevoie sursele lui Crowell, după regulile publice ale lui GNU m4
//! (manualul m4: citirea numelor, argumentele, ghilimelele, `ifelse`, `eval`, `define`, `dnl`, `include`) și după
//! fișierul `INTERNALS` al arhivei: m4 e chemat cu `-P` (comenzile proprii ale lui m4 au în față `m4_`), ghilimelele
//! sunt `[:` … `:]`, comentariul e `//%` până la capătul rândului. Ce face:
//! - un text între ghilimele iese fără ghilimele (un singur nivel) și nu se desface;
//! - `m4_define(nume, corp)` ține minte macroul (`$1`…`$9` în corp); un macrou cunoscut se desface, iar ce iese se
//!   citește din nou (ca la m4);
//! - `m4_ifelse(a, b, da[, nu])` (și lanțul `a, b, da, c, d, da2, …, nu`), `m4_eval(…)` cu `||`, `&&`, `!`, `==`, `!=`, numere;
//! - `m4_dnl` scoate restul rândului cu tot cu capătul lui; `m4_changecom` / `m4_changequote` se sar (sunt cele de mai sus);
//! - `__incl(cale)`, `__sincl(cale)`, `m4_include(cale)`, `m4_sinclude(cale)`: textul se ia prin funcția de căutare
//!   dată și se citește din nou;
//! - comentariul `//%…` iese întreg, până la capătul rândului (abatere știută: m4 l-ar lăsa în text; LaTeX ar ascunde
//!   oricum partea de după `%`, iar `//` nu e al autorului).
//! Fără cod luat de altundeva.
use crate::{Gasire, Numar};
use alloc::collections::BTreeMap;
use alloc::string::{String, ToString};
use alloc::vec::Vec;

pub struct M4<'a> {
    pub def: BTreeMap<String, String>,
    pub cauta: &'a mut dyn FnMut(&str) -> Gasire,
    pub nr: Numar,
    /// câte `m4_ifelse` au fost alese
    pub conditii: u32,
    adancime: u32,
}

const BUILTIN: &[&str] = &[
    "m4_define", "m4_ifelse", "m4_eval", "m4_dnl", "m4_include", "m4_sinclude", "m4_changecom", "m4_changequote",
    "__incl", "__sincl",
];

fn e_nume_start(c: u8) -> bool { c.is_ascii_alphabetic() || c == b'_' }
fn e_nume(c: u8) -> bool { c.is_ascii_alphanumeric() || c == b'_' }

impl<'a> M4<'a> {
    pub fn nou(cauta: &'a mut dyn FnMut(&str) -> Gasire) -> Self {
        M4 { def: BTreeMap::new(), cauta, nr: Numar::default(), conditii: 0, adancime: 0 }
    }

    /// Citește și desface tot textul.
    pub fn desface(&mut self, t: &str) -> String {
        self.adancime += 1;
        let mut o = String::with_capacity(t.len());
        if self.adancime > 64 {
            self.nr.prea_adanc += 1;
            self.adancime -= 1;
            return o;
        }
        let b = t.as_bytes();
        let mut i = 0;
        while i < b.len() {
            if b[i..].starts_with(b"[:") {
                let (inner, j) = citat(t, i);
                o.push_str(inner);
                i = j;
            } else if b[i..].starts_with(b"//%") {
                while i < b.len() && b[i] != b'\n' { i += 1; }
            } else if e_nume_start(b[i]) && (i == 0 || !e_nume(b[i - 1])) {
                let s = i;
                while i < b.len() && e_nume(b[i]) { i += 1; }
                let nume = &t[s..i];
                if nume == "m4_dnl" {
                    while i < b.len() && b[i] != b'\n' { i += 1; }
                    if i < b.len() { i += 1; }
                    continue;
                }
                let cunoscut = BUILTIN.contains(&nume) || self.def.contains_key(nume);
                if !cunoscut { o.push_str(nume); continue; }
                let mut args: Vec<String> = Vec::new();
                if i < b.len() && b[i] == b'(' {
                    let (brute, j) = argumente(t, i);
                    i = j;
                    for a in brute { let a = a.trim_start(); args.push(self.desface(a)); }
                }
                let iesire = self.chemare(nume, &args);
                let r = self.desface(&iesire);
                o.push_str(&r);
            } else {
                let c = t[i..].chars().next().unwrap();
                o.push(c);
                i += c.len_utf8();
            }
        }
        self.adancime -= 1;
        o
    }

    fn chemare(&mut self, nume: &str, a: &[String]) -> String {
        let arg = |k: usize| a.get(k).cloned().unwrap_or_default();
        match nume {
            "m4_define" => { if !a.is_empty() { self.def.insert(arg(0).trim().to_string(), arg(1)); } String::new() }
            "m4_changecom" | "m4_changequote" => String::new(),
            "m4_eval" => alloc::format!("{}", eval(&arg(0))),
            "m4_ifelse" => {
                self.conditii += 1;
                let mut k = 0;
                loop {
                    if a.len() < k + 3 { return if a.len() == k + 1 { arg(k) } else { String::new() }; }
                    if arg(k) == arg(k + 1) { return arg(k + 2); }
                    k += 3;
                }
            }
            "__incl" | "__sincl" | "m4_include" | "m4_sinclude" => {
                let mut c = arg(0).trim().to_string();
                if nume.starts_with("m4_") {
                    // m4_include(__share/x.tex) a fost scris deja ca __incl; aici căile cu „../share/…” sau „../../share/…”
                    if let Some(x) = c.strip_suffix(".tex") { c = x.to_string(); }
                    // `__share` (dosarul comun al capitolului, dat de make) nu e definit aici: `__share/x` se caută ca la `__incl(x)`
                    if let Some(x) = c.strip_prefix("__share/") { c = x.to_string(); }
                    if !c.starts_with("../../share/") {
                        if let Some(p) = c.find("../share/") { c = alloc::format!("../../{}", &c[p + 3..]); }
                    }
                }
                match (self.cauta)(&c) {
                    Gasire::Text(x) => { self.nr.incluse += 1; x }
                    Gasire::Lipsa => { self.nr.lipsa += 1; String::new() }
                    Gasire::Doua => { self.nr.doua += 1; String::new() }
                }
            }
            _ => {
                let corp = self.def.get(nume).cloned().unwrap_or_default();
                let mut o = String::new();
                let cb = corp.as_bytes();
                let mut i = 0;
                while i < cb.len() {
                    if cb[i] == b'$' && i + 1 < cb.len() && cb[i + 1].is_ascii_digit() {
                        let k = (cb[i + 1] - b'0') as usize;
                        if k == 0 { o.push_str(nume) } else { o.push_str(&arg(k - 1)) }
                        i += 2;
                    } else {
                        let c = corp[i..].chars().next().unwrap();
                        o.push(c);
                        i += c.len_utf8();
                    }
                }
                o
            }
        }
    }
}

/// `[: … :]` cu ghilimele în ghilimele; întoarce interiorul și poziția de după. Neînchis: până la capăt.
fn citat(t: &str, i: usize) -> (&str, usize) {
    let b = t.as_bytes();
    let mut j = i + 2;
    let mut niv = 1;
    while j < b.len() {
        if b[j..].starts_with(b"[:") { niv += 1; j += 2; continue; }
        if b[j..].starts_with(b":]") { niv -= 1; if niv == 0 { return (&t[i + 2..j], j + 2); } j += 2; continue; }
        j += 1;
    }
    (&t[i + 2..], b.len())
}

/// Argumentele de la `(` până la `)` pereche: virgulele de pe nivelul de sus despart; ghilimelele rămân (le scoate desfacerea).
fn argumente(t: &str, i: usize) -> (Vec<&str>, usize) {
    let b = t.as_bytes();
    let mut v = Vec::new();
    let mut j = i + 1;
    let mut s = j;
    let mut par = 0;
    while j < b.len() {
        if b[j..].starts_with(b"[:") { let (_, k) = citat(t, j); j = k; continue; }
        match b[j] {
            b'(' => par += 1,
            b')' => { if par == 0 { v.push(&t[s..j]); return (v, j + 1); } par -= 1; }
            b',' if par == 0 => { v.push(&t[s..j]); s = j + 1; }
            _ => {}
        }
        j += 1;
    }
    v.push(&t[s..]);
    (v, b.len())
}

/// `m4_eval`: numere întregi, `!`, `==`, `!=`, `&&`, `||`, paranteze. Ce nu se înțelege dă 0.
pub fn eval(e: &str) -> i64 {
    let t: Vec<char> = e.chars().filter(|c| !c.is_whitespace()).collect();
    let mut p = 0;
    let v = sau(&t, &mut p);
    if p == t.len() { v } else { 0 }
}
fn sau(t: &[char], p: &mut usize) -> i64 {
    let mut v = si(t, p);
    while *p + 1 < t.len() && t[*p] == '|' && t[*p + 1] == '|' { *p += 2; let w = si(t, p); v = ((v != 0) || (w != 0)) as i64; }
    v
}
fn si(t: &[char], p: &mut usize) -> i64 {
    let mut v = egal(t, p);
    while *p + 1 < t.len() && t[*p] == '&' && t[*p + 1] == '&' { *p += 2; let w = egal(t, p); v = ((v != 0) && (w != 0)) as i64; }
    v
}
fn egal(t: &[char], p: &mut usize) -> i64 {
    let mut v = unar(t, p);
    loop {
        if *p + 1 < t.len() && t[*p] == '=' && t[*p + 1] == '=' { *p += 2; let w = unar(t, p); v = (v == w) as i64; }
        else if *p + 1 < t.len() && t[*p] == '!' && t[*p + 1] == '=' { *p += 2; let w = unar(t, p); v = (v != w) as i64; }
        else { return v; }
    }
}
fn unar(t: &[char], p: &mut usize) -> i64 {
    if *p < t.len() && t[*p] == '!' { *p += 1; return (unar(t, p) == 0) as i64; }
    if *p < t.len() && t[*p] == '(' { *p += 1; let v = sau(t, p); if *p < t.len() && t[*p] == ')' { *p += 1; } return v; }
    let s = *p;
    while *p < t.len() && t[*p].is_ascii_digit() { *p += 1; }
    t[s..*p].iter().collect::<String>().parse().unwrap_or(0)
}
