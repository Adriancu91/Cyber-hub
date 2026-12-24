//! Codările (REGULI-CURATARE.md §1.1–§1.4): semnul de ordine (BOM), UTF-8 citit greșit ca cp1252 / latin1, semnele de
//! control C1 rămase din latin1, cp1250 / ISO-8859-2 citit ca latin1. Și citirea unui fișier care nu e UTF-8 (§1.0).

use crate::litere::{cuvinte, e_romana, in_set, SEMN_IS, TARE_UTF8};
use crate::tabele_cod::{CP1250, CP1252, LATIN2};
use crate::{Ambiguu, Pas, Schimbare};
use alloc::string::String;
use alloc::vec;
use alloc::vec::Vec;

pub fn pas_bom(t: &[char]) -> Pas {
    let mut p = Pas::nou(1, "cod.bom", t);
    if t.first() == Some(&'\u{FEFF}') {
        p.sch.push(Schimbare { poz: 0, lung: 1, nou: Vec::new() });
    }
    p
}

/// Octetul din care ar fi venit semnul dacă un text UTF-8 a fost citit ca cp1252 sau ca latin1.
pub fn octet(c: char) -> Option<u8> {
    let o = c as u32;
    if (0x80..=0xFF).contains(&o) {
        return Some(o as u8);
    }
    for (i, &u) in CP1252[..0x20].iter().enumerate() {
        if u != 0 && u as u32 == o {
            return Some(0x80 + i as u8);
        }
    }
    None
}

fn lung_utf8(b: u8) -> usize {
    match b {
        0xC2..=0xDF => 1,
        0xE0..=0xEF => 2,
        0xF0..=0xF4 => 3,
        _ => 0,
    }
}

/// Decodarea strictă a unei secvențe UTF-8 complete (RFC 3629): fără forme prea lungi, fără surogate, cel mult U+10FFFF.
fn dec_utf8(bs: &[u8]) -> Option<char> {
    let b0 = bs[0];
    let (min2, max2) = match b0 {
        0xE0 => (0xA0, 0xBF),
        0xED => (0x80, 0x9F),
        0xF0 => (0x90, 0xBF),
        0xF4 => (0x80, 0x8F),
        _ => (0x80, 0xBF),
    };
    if !(min2..=max2).contains(&bs[1]) {
        return None;
    }
    let mut v: u32 = match bs.len() {
        2 => (b0 & 0x1F) as u32,
        3 => (b0 & 0x0F) as u32,
        _ => (b0 & 0x07) as u32,
    };
    for &b in &bs[1..] {
        v = (v << 6) | (b & 0x3F) as u32;
    }
    char::from_u32(v)
}

pub fn pas_utf8(t: &[char], nr: u32) -> Pas {
    let mut p = Pas::nou(nr, "cod.utf8_citit_cp1252", t);
    let n = t.len();
    let mut i = 0;
    while i < n {
        let k = match octet(t[i]) {
            Some(b) => lung_utf8(b),
            None => 0,
        };
        if k == 0 {
            i += 1;
            continue;
        }
        let mut bs: Vec<u8> = vec![octet(t[i]).unwrap()];
        let mut j = i + 1;
        while j < n && bs.len() <= k {
            match octet(t[j]) {
                Some(b) if (0x80..=0xBF).contains(&b) => {
                    bs.push(b);
                    j += 1;
                }
                _ => break,
            }
        }
        if bs.len() == 1 {
            i += 1;
            continue;
        }
        if bs.len() < k + 1 {
            p.amb.push(Ambiguu { poz: i, lung: j - i, motiv: "secvență UTF-8 ruptă" });
            i = j;
            continue;
        }
        match dec_utf8(&bs) {
            None => p.amb.push(Ambiguu { poz: i, lung: j - i, motiv: "secvență UTF-8 nevalidă" }),
            Some(c) => p.sch.push(Schimbare { poz: i, lung: j - i, nou: vec![c] }),
        }
        i = j;
    }
    let u = (0..p.sch.len()).filter(|&k| e_tare(&p.sch, k)).count();
    let motiv = if u == 0 {
        Some("fără semne sigure de UTF-8 citit greșit")
    } else if semne_latin2(t) > u {
        Some("textul pare cp1250 / latin2 citit ca latin1")
    } else {
        None
    };
    if let Some(m) = motiv {
        for s in core::mem::take(&mut p.sch) {
            p.amb.push(Ambiguu { poz: s.poz, lung: s.lung, motiv: m });
        }
        p.amb.sort_by_key(|a| a.poz);
    }
    p
}

/// Semn sigur de UTF-8 citit greșit: o literă românească, un semn tipografic, sau ceva ce e iar UTF-8 citit greșit
/// (un semn de la 0x80–0x9F în latin1 / cp1252; ori o literă latin1 care poate începe o secvență, lipită de o schimbare
/// care dă un semn de continuare: stricare de două ori).
fn e_tare(sch: &[Schimbare], k: usize) -> bool {
    let c = sch[k].nou[0];
    let o = c as u32;
    if in_set(c, TARE_UTF8) || (0x80..=0x9F).contains(&o) || matches!(octet(c), Some(b) if b < 0xA0) {
        return true;
    }
    if (0xC2..=0xF4).contains(&o) && k + 1 < sch.len() && sch[k + 1].poz == sch[k].poz + sch[k].lung {
        return matches!(octet(sch[k + 1].nou[0]), Some(b) if (0x80..=0xBF).contains(&b));
    }
    false
}

/// Câte din º ª þ Þ stau lângă o literă ASCII (semnul unui text cp1250 / latin2 citit ca latin1).
fn semne_latin2(t: &[char]) -> usize {
    let n = t.len();
    (0..n)
        .filter(|&k| {
            in_set(t[k], L2_SEMNE)
                && ((k > 0 && t[k - 1].is_ascii_alphabetic()) || (k + 1 < n && t[k + 1].is_ascii_alphabetic()))
        })
        .count()
}

pub fn pas_c1(t: &[char]) -> Pas {
    let mut p = Pas::nou(5, "cod.c1_citit_latin1", t);
    for (i, &c) in t.iter().enumerate() {
        let o = c as u32;
        if (0x80..=0x9F).contains(&o) {
            let u = CP1252[(o - 0x80) as usize];
            if u == 0 {
                p.amb.push(Ambiguu { poz: i, lung: 1, motiv: "semn de control C1 fără pereche în cp1252" });
            } else {
                p.sch.push(Schimbare { poz: i, lung: 1, nou: vec![char::from_u32(u as u32).unwrap()] });
            }
        }
    }
    p
}

fn l2(c: char) -> Option<char> {
    match c {
        'º' => Some('ș'),
        'ª' => Some('Ș'),
        'þ' => Some('ț'),
        'Þ' => Some('Ț'),
        _ => None,
    }
}

const L2_SEMNE: &str = "ºªþÞ";

pub fn pas_latin2(t: &[char]) -> Pas {
    let mut p = Pas::nou(6, "cod.latin2_citit_latin1", t);
    let islandez = t.iter().any(|&c| in_set(c, SEMN_IS));
    for (a, b) in cuvinte(t) {
        let w = &t[a..b];
        if !w.iter().any(|&c| in_set(c, L2_SEMNE)) {
            continue;
        }
        let motiv = if islandez {
            Some("text cu litere islandeze")
        } else if w.iter().any(|&c| !(e_romana(c) || l2(c).is_some() || c == 'ã' || c == 'Ã')) {
            Some("cuvânt cu litere străine")
        } else if w == ['º'] || w == ['ª'] || (w.len() == 2 && (w[0] == 'n' || w[0] == 'N') && (w[1] == 'º' || w[1] == 'ª')) {
            Some("prescurtare posibilă (nº, 1º)")
        } else {
            None
        };
        for k in a..b {
            if let Some(nou) = l2(t[k]) {
                match motiv {
                    None => p.sch.push(Schimbare { poz: k, lung: 1, nou: vec![nou] }),
                    Some(m) => p.amb.push(Ambiguu { poz: k, lung: 1, motiv: m }),
                }
            }
        }
    }
    p
}

/// Codările din care se poate citi un fișier (§1.0).
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Cod {
    Utf8,
    Cp1250,
    Latin2,
    Latin1,
}

impl Cod {
    pub fn din_nume(s: &str) -> Option<Cod> {
        match s {
            "utf8" => Some(Cod::Utf8),
            "cp1250" => Some(Cod::Cp1250),
            "latin2" => Some(Cod::Latin2),
            "latin1" => Some(Cod::Latin1),
            _ => None,
        }
    }
}

/// Citește octeții în codarea dată. `Err(poz)` = primul octet care nu se poate citi.
pub fn decodeaza(date: &[u8], cod: Cod) -> Result<String, usize> {
    match cod {
        Cod::Utf8 => match core::str::from_utf8(date) {
            Ok(s) => Ok(String::from(s)),
            Err(e) => Err(e.valid_up_to()),
        },
        _ => {
            let mut s = String::with_capacity(date.len());
            for (i, &b) in date.iter().enumerate() {
                if b < 0x80 || cod == Cod::Latin1 {
                    s.push(b as char);
                    continue;
                }
                let tab = if cod == Cod::Cp1250 { &CP1250 } else { &LATIN2 };
                let u = tab[(b - 0x80) as usize];
                if u == 0 {
                    return Err(i);
                }
                s.push(char::from_u32(u as u32).unwrap());
            }
            Ok(s)
        }
    }
}
