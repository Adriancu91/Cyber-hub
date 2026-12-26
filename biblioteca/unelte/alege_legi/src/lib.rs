//! `alege_legi`: raftul „legi istorice” din Wikisource RO (pasul B4, `biblioteca/rafturi/legi.md` §8; Î21, 24 dec 2026).
//!
//! Doar alege și etichetează: niciun text nu se schimbă aici (curățarea e a lui `curata_texte`). Regulile, în ordine,
//! primul motiv câștigă: candidat (categorii sau începutul titlului) → `LISTA` → `NERECUNOSCUT` → `PARTID_NECLAR` →
//! `SCURT` → `FARA_DIACRITICE` → raftul (`ro` / `md`), anul (etichetă) și `DELICAT` (etichetă).
#![no_std]
extern crate alloc;
use alloc::string::String;

pub const CATEGORII: [&str; 6] = [
    "Documente legislative",
    "Documente constituționale",
    "Constituții ale României",
    "Legi",
    "Legi ale României",
    "Legi ale Republicii Moldova",
];
pub const INCEPUTURI: [&str; 9] =
    ["Legea nr", "Decretul", "Constituția", "Codul", "Hotărârea", "Ordonanța", "Regulamentul", "Statutul", "Înalt"];
const PARTID: [&str; 4] = ["Partid", "PMR", "PCR", "comuniștilor"];
const DELICATE: [&str; 3] = ["Tribunalului Militar Excepțional", "13/2017", "funcționarea limbilor"];
const CAT_MD: [&str; 3] = ["Republica Moldova", "Legi ale Republicii Moldova", "Basarabia"];
const TITLU_MD: [&str; 7] = ["Republicii Moldova", "-XI/", "-XII/", "-XIII/", "-XIV/", "-XV/", "-XV "];
const TEXT_MD: [&str; 5] = ["Republica Moldova", "Republicii Moldova", "R. Moldova", "R.Moldova", "R.S.S. Moldova"];

pub const MIN_CUVINTE: usize = 100;
/// 0.2.0 (26 dec 2026, după proba întâi): 40 în loc de 20 — constituția din 1923 (36 la mie) e bătută pe jumătate
/// fără diacritice; textele bune fără ortografia veche au cel puțin 42 (MĂSURAT pe cele 47 rămase la 0.1.0).
pub const MIN_SEMNE_LA_MIE: usize = 40;

/// Regula 1: e candidat dacă are una din categorii sau titlul începe cu unul din începuturi.
/// (O subpagină `A/…` a unui titlu `A` care începe așa începe și ea așa: nu cere o regulă aparte.)
pub fn candidat(titlu: &str, categorii: &[String]) -> bool {
    categorii.iter().any(|c| CATEGORII.contains(&c.as_str())) || INCEPUTURI.iter().any(|p| titlu.starts_with(p))
}

/// Semnele românești `ă â î ș ț ş ţ` (mari și mici) la mia de litere, rotunjit în jos (ca `curata_texte`).
pub fn semne_ro_la_mie(t: &str) -> usize {
    let (mut l, mut s) = (0usize, 0usize);
    for c in t.chars() {
        if c.is_alphabetic() {
            l += 1;
            if "ăâîșțşţĂÂÎȘȚŞŢ".contains(c) {
                s += 1;
            }
        }
    }
    if l == 0 { 0 } else { s * 1000 / l }
}

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

pub fn e_partid(titlu: &str) -> bool {
    PARTID.iter().any(|p| titlu.contains(p))
}

/// Regulile 2–6: motivul pentru care textul iese, sau `None` dacă rămâne.
pub fn motiv_afara(titlu: &str, text: &str, regula_70: &str, ortografie_veche: bool) -> Option<&'static str> {
    if titlu.contains("/Anexa") {
        return Some("LISTA");
    }
    if titlu.contains("Nistren") {
        return Some("NERECUNOSCUT");
    }
    if e_partid(titlu) && regula_70 != "intra" {
        return Some("PARTID_NECLAR");
    }
    if cuvinte(text) < MIN_CUVINTE {
        return Some("SCURT");
    }
    if !ortografie_veche && semne_ro_la_mie(text) < MIN_SEMNE_LA_MIE {
        return Some("FARA_DIACRITICE");
    }
    None
}

/// Primele `n` caractere (nu octeți).
fn cap(t: &str, n: usize) -> &str {
    match t.char_indices().nth(n) {
        Some((i, _)) => &t[..i],
        None => t,
    }
}

/// Regula 7: `md` sau `ro`.
pub fn raft(titlu: &str, categorii: &[String], text: &str) -> &'static str {
    let c = categorii.iter().any(|c| CAT_MD.contains(&c.as_str()));
    let t = TITLU_MD.iter().any(|p| titlu.contains(p));
    let x = { let h = cap(text, 300); TEXT_MD.iter().any(|p| h.contains(p)) };
    if c || t || x { "md" } else { "ro" }
}

/// Un an între 1800 și 2029, scris cu 4 cifre, fără cifre lipite de el, care începe la octetul `i`.
fn an_la(b: &[u8], i: usize) -> Option<u32> {
    if i + 4 > b.len() || !b[i..i + 4].iter().all(|c| c.is_ascii_digit()) {
        return None;
    }
    if i > 0 && b[i - 1].is_ascii_digit() || b.get(i + 4).map_or(false, |c| c.is_ascii_digit()) {
        return None;
    }
    let v = b[i..i + 4].iter().fold(0u32, |a, c| a * 10 + (c - b'0') as u32);
    if (1800..=2029).contains(&v) { Some(v) } else { None }
}

fn primul_an(b: &[u8], de_la: usize) -> Option<u32> {
    (de_la..b.len()).find_map(|i| an_la(b, i))
}

/// Regula 8, partea din titlu: întâi `(AAAA)`, apoi primul an după „ din ”, apoi un an după „/”, apoi primul an.
pub fn an_din_titlu(titlu: &str) -> Option<u32> {
    let b = titlu.as_bytes();
    for i in 0..b.len() {
        if b[i] == b'(' && b.get(i + 5) == Some(&b')') {
            if let Some(a) = an_la(b, i + 1) {
                return Some(a);
            }
        }
    }
    if let Some(p) = titlu.find(" din ") {
        if let Some(a) = primul_an(b, p + 5) {
            return Some(a);
        }
    }
    for i in 0..b.len() {
        if b[i] == b'/' {
            if let Some(a) = an_la(b, i + 1) {
                return Some(a);
            }
        }
    }
    primul_an(b, 0)
}

/// Regula 9.
pub fn delicat(titlu: &str) -> bool {
    e_partid(titlu) || DELICATE.iter().any(|p| titlu.contains(p))
}
