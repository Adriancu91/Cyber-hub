//! `felii_cantar`: feliile de ~10 MB din rafturi și busola pentru testul 4, treapta 1 („cântarul rafturilor”, C-217 (B)),
//! rețeta `biblioteca/retete/cantar-rafturi/RETETA.md`. Sesiunea `biblioteca`, tura a patruzeci și doua, 29 dec 2026.
//!
//! Programul **nu schimbă niciun cuvânt**: doar alege texte întregi (și taie ultimul text al unei felii la un spațiu).
//! Regulile, aceleași la fiecare rulare:
//! - FC1 ordinea: fiecare text primește amprenta FNV-1a pe 64 de biți (algoritm public) a octeților `cantar-1\0` + textul;
//!   textele se iau crescător după amprentă (la egalitate: după locul din fișier). Nu se alege după lungime sau după gust.
//! - FC2 textele goale (doar spații) nu intră (`gol`).
//! - FC3 feliile: textele se pun pe rând în felia 0 cât încap în `octeti`; primul text care nu mai încape e tăiat la ultimul
//!   spațiu dinainte de limită (dacă rămâne ceva din el), restul lui se aruncă, apoi începe felia următoare; se fac `parti`
//!   felii, una după alta, deci **despărțite** (niciun text în două felii).
//! - FC4 busola (doar cu `--busola`), înaintea feliilor; primul motiv câștigă:
//!   B1 `LUNGIME` — sub 1.500 sau peste 30.000 de caractere; B2 `CIFRE` — peste 5 % din caractere sunt cifre;
//!   B3 `LITERE` — sub 75 % din caracterele care nu sunt spații sunt litere (`litera`); B4 `FARA_DIACRITICE` — mai puțin de o literă
//!   ă â î ș ț (ori ş ţ, mici sau mari) la 200 de caractere; B5 `RANDURI_SCURTE` — peste 30 % din rândurile nevide au sub 30
//!   de caractere (liste, tabele).
//! Cuvintele se numără ca în rețete: bucăți despărțite de spații (spațiu = `char::is_whitespace`, proprietatea Unicode
//! White_Space; martorul folosește aceeași listă).
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

pub const VERSIUNE: &str = "felii_cantar 0.1.0";
pub const SARE: &[u8] = b"cantar-1\0";

/// FNV-1a pe 64 de biți peste `a` urmat de `b`.
pub fn fnv1a64(a: &[u8], b: &[u8]) -> u64 {
    let mut h: u64 = 0xcbf2_9ce4_8422_2325;
    for &x in a.iter().chain(b.iter()) {
        h ^= x as u64;
        h = h.wrapping_mul(0x0000_0100_0000_01b3);
    }
    h
}

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

/// „Literă” pentru B3, aleasă ca să fie aceeași în orice limbaj: A–Z, a–z, U+00C0–U+024F (fără × ÷), greaca U+0370–U+03FF,
/// chirilica U+0400–U+04FF.
pub fn litera(c: char) -> bool {
    let v = c as u32;
    c.is_ascii_alphabetic()
        || ((0xC0..=0x24F).contains(&v) && v != 0xD7 && v != 0xF7)
        || (0x370..=0x3FF).contains(&v)
        || (0x400..=0x4FF).contains(&v)
}

/// Motivul pentru care un text NU poate fi în busolă (FC4), sau `None` dacă trece.
pub fn motiv_busola(t: &str) -> Option<&'static str> {
    let (mut n, mut cifre, mut nespatii, mut litere, mut diacr) = (0usize, 0usize, 0usize, 0usize, 0usize);
    for c in t.chars() {
        n += 1;
        if c.is_ascii_digit() {
            cifre += 1;
        }
        if !c.is_whitespace() {
            nespatii += 1;
            if litera(c) {
                litere += 1;
            }
        }
        if matches!(c, 'ă' | 'â' | 'î' | 'ș' | 'ț' | 'ş' | 'ţ' | 'Ă' | 'Â' | 'Î' | 'Ș' | 'Ț' | 'Ş' | 'Ţ') {
            diacr += 1;
        }
    }
    if n < 1500 || n > 30000 {
        return Some("LUNGIME");
    }
    if cifre * 100 > n * 5 {
        return Some("CIFRE");
    }
    if litere * 100 < nespatii * 75 {
        return Some("LITERE");
    }
    if diacr * 200 < n {
        return Some("FARA_DIACRITICE");
    }
    let (mut r, mut scurte) = (0usize, 0usize);
    for l in t.split('\n') {
        let l = l.trim();
        if l.is_empty() {
            continue;
        }
        r += 1;
        if l.chars().count() < 30 {
            scurte += 1;
        }
    }
    if scurte * 100 > r * 30 {
        return Some("RANDURI_SCURTE");
    }
    None
}

/// Cel mai lung început al lui `t` de cel mult `max` octeți care se oprește înaintea unui spațiu (FC3); fără spațiile de la
/// sfârșit. Gol dacă nu există niciun spațiu înainte de limită.
pub fn taie_la_spatiu(t: &str, max: usize) -> &str {
    if t.len() <= max {
        return t;
    }
    let mut cap = 0usize;
    for (i, c) in t.char_indices() {
        if i > max {
            break;
        }
        if c.is_whitespace() {
            cap = i;
        }
    }
    t[..cap].trim_end()
}

pub struct Bucata<'a> {
    pub nr: usize,
    pub parte: usize,
    pub text: &'a str,
    pub taiat: bool,
}

#[derive(Default)]
pub struct Numaratori {
    pub texte_intrare: usize,
    pub gol: usize,
    pub busola_afara: Vec<(&'static str, usize)>,
    pub busola_trec: usize,
    /// pe felie: (texte, tăiate, octeți, cuvinte)
    pub felii: Vec<(usize, usize, usize, usize)>,
}

/// Feliile (FC1–FC4). `texte[i]` = textul de pe locul `i` din fișier.
pub fn felii<'a>(texte: &[&'a str], octeti: usize, parti: usize, busola: bool) -> (Vec<Bucata<'a>>, Numaratori) {
    let mut nr = Numaratori { texte_intrare: texte.len(), ..Default::default() };
    for m in ["LUNGIME", "CIFRE", "LITERE", "FARA_DIACRITICE", "RANDURI_SCURTE"] {
        nr.busola_afara.push((m, 0));
    }
    let mut ord: Vec<(u64, usize)> = Vec::new();
    for (i, t) in texte.iter().enumerate() {
        if t.trim().is_empty() {
            nr.gol += 1;
            continue;
        }
        if busola {
            if let Some(m) = motiv_busola(t) {
                for x in nr.busola_afara.iter_mut() {
                    if x.0 == m {
                        x.1 += 1;
                    }
                }
                continue;
            }
            nr.busola_trec += 1;
        }
        ord.push((fnv1a64(SARE, t.as_bytes()), i));
    }
    ord.sort();
    let mut out = Vec::new();
    let (mut p, mut loc) = (0usize, octeti);
    nr.felii.push((0, 0, 0, 0));
    for &(_, i) in ord.iter() {
        if p >= parti {
            break;
        }
        let t = texte[i];
        if t.len() <= loc {
            loc -= t.len();
            out.push(Bucata { nr: i, parte: p, text: t, taiat: false });
            let f = &mut nr.felii[p];
            f.0 += 1;
            f.2 += t.len();
            f.3 += cuvinte(t);
            continue;
        }
        let b = taie_la_spatiu(t, loc);
        if !b.is_empty() {
            out.push(Bucata { nr: i, parte: p, text: b, taiat: true });
            let f = &mut nr.felii[p];
            f.0 += 1;
            f.1 += 1;
            f.2 += b.len();
            f.3 += cuvinte(b);
        }
        p += 1;
        loc = octeti;
        if p < parti {
            nr.felii.push((0, 0, 0, 0));
        }
    }
    (out, nr)
}

/// Un rând de ieșire: `{"raft": …, "parte": …, "nr": …, "taiat": …, "text": …}` + `\n`.
pub fn rand(raft: &str, b: &Bucata) -> String {
    let mut o = String::from("{\"raft\": ");
    json::scrie_sir(&mut o, raft);
    o.push_str(&alloc::format!(", \"parte\": {}, \"nr\": {}, \"taiat\": {}, \"text\": ", b.parte, b.nr, b.taiat));
    json::scrie_sir(&mut o, b.text);
    o.push_str("}\n");
    o
}

pub fn numaratori_json(raft: &str, octeti: usize, busola: bool, n: &Numaratori) -> String {
    let mut o = String::from("{\"program\": ");
    json::scrie_sir(&mut o, VERSIUNE);
    o.push_str(", \"raft\": ");
    json::scrie_sir(&mut o, raft);
    o.push_str(&alloc::format!(
        ", \"octeti_pe_felie\": {}, \"busola\": {}, \"texte_intrare\": {}, \"gol\": {}",
        octeti, busola, n.texte_intrare, n.gol
    ));
    if busola {
        o.push_str(&alloc::format!(", \"busola_trec\": {}, \"busola_afara\": {{", n.busola_trec));
        for (k, (m, c)) in n.busola_afara.iter().enumerate() {
            if k > 0 {
                o.push_str(", ");
            }
            o.push_str(&alloc::format!("\"{}\": {}", m, c));
        }
        o.push('}');
    }
    o.push_str(", \"felii\": [");
    for (k, f) in n.felii.iter().enumerate() {
        if k > 0 {
            o.push_str(", ");
        }
        o.push_str(&alloc::format!(
            "{{\"parte\": {}, \"texte\": {}, \"taiate\": {}, \"octeti\": {}, \"cuvinte\": {}}}",
            k, f.0, f.1, f.2, f.3
        ));
    }
    o.push_str("]}\n");
    o
}
