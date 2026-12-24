//! Diacriticele (REGULI-CURATARE.md §1.5–§1.7): compunerea semnelor despărțite, `ã` în loc de `ă`, sedila în loc de
//! virgulă. Ce nu e sigur (cuvinte străine, texte fără semne românești) rămâne neschimbat și intră la ambigue.

use crate::litere::{cuvinte, e_romana, numara, SEMN_PT, SEMN_PT_SLAB, SEMN_RO2, SEMN_TR};
use crate::{Ambiguu, Pas, Schimbare};
use alloc::vec;

fn compune(a: char, b: char) -> Option<char> {
    Some(match (a, b) {
        ('s', '\u{326}') => 'ș',
        ('S', '\u{326}') => 'Ș',
        ('t', '\u{326}') => 'ț',
        ('T', '\u{326}') => 'Ț',
        ('s', '\u{327}') => 'ş',
        ('S', '\u{327}') => 'Ş',
        ('t', '\u{327}') => 'ţ',
        ('T', '\u{327}') => 'Ţ',
        ('a', '\u{306}') => 'ă',
        ('A', '\u{306}') => 'Ă',
        ('a', '\u{302}') => 'â',
        ('A', '\u{302}') => 'Â',
        ('i', '\u{302}') => 'î',
        ('I', '\u{302}') => 'Î',
        _ => return None,
    })
}

pub fn pas_compunere(t: &[char]) -> Pas {
    let mut p = Pas::nou(7, "diacritice.compunere", t);
    let mut i = 0;
    while i + 1 < t.len() {
        if let Some(c) = compune(t[i], t[i + 1]) {
            p.sch.push(Schimbare { poz: i, lung: 2, nou: vec![c] });
            i += 2;
        } else {
            i += 1;
        }
    }
    p
}

pub fn pas_tilda(t: &[char]) -> Pas {
    let mut p = Pas::nou(8, "diacritice.tilda", t);
    let r = numara(t, SEMN_RO2);
    let pt = numara(t, SEMN_PT);
    let pt2 = numara(t, SEMN_PT_SLAB);
    let are_a = numara(t, "ăĂ");
    for (a, b) in cuvinte(t) {
        let w = &t[a..b];
        if !w.iter().any(|&c| c == 'ã' || c == 'Ã') {
            continue;
        }
        let strain = w.iter().any(|&c| !(e_romana(c) || c == 'ã' || c == 'Ã'));
        for k in a..b {
            let c = t[k];
            if c != 'ã' && c != 'Ã' {
                continue;
            }
            let urm = t.get(k + 1).copied();
            let motiv = if strain {
                Some("cuvânt cu litere străine")
            } else if pt > 0 || pt2 > r {
                Some("text cu litere portugheze")
            } else if are_a > 0 {
                Some("textul are și ă: ã poate fi străin")
            } else if r == 0 {
                Some("text fără semne românești")
            } else if matches!(urm, Some('o' | 'O' | 'e' | 'E')) {
                Some("ã urmat de o / e (portugheză?)")
            } else {
                None
            };
            match motiv {
                None => p.sch.push(Schimbare { poz: k, lung: 1, nou: vec![if c == 'ã' { 'ă' } else { 'Ă' }] }),
                Some(m) => p.amb.push(Ambiguu { poz: k, lung: 1, motiv: m }),
            }
        }
    }
    p
}

fn sed(c: char) -> Option<char> {
    match c {
        'ş' => Some('ș'),
        'Ş' => Some('Ș'),
        'ţ' => Some('ț'),
        'Ţ' => Some('Ț'),
        _ => None,
    }
}

pub fn pas_sedila(t: &[char]) -> Pas {
    let mut p = Pas::nou(9, "diacritice.sedila", t);
    let r = numara(t, SEMN_RO2);
    let tr = numara(t, SEMN_TR);
    let virgula = numara(t, "șȘ");
    for (a, b) in cuvinte(t) {
        let w = &t[a..b];
        if !w.iter().any(|&c| sed(c).is_some()) {
            continue;
        }
        let strain = w.iter().any(|&c| !e_romana(c));
        for k in a..b {
            let c = t[k];
            let nou = match sed(c) {
                Some(n) => n,
                None => continue,
            };
            let motiv = if strain {
                Some("cuvânt cu litere străine")
            } else if c == 'ţ' || c == 'Ţ' {
                None
            } else if tr > 0 {
                Some("text cu litere turcești")
            } else if virgula > 0 {
                Some("textul are și ș cu virgulă: ş poate fi străin")
            } else if r == 0 {
                Some("text fără semne românești")
            } else {
                None
            };
            match motiv {
                None => p.sch.push(Schimbare { poz: k, lung: 1, nou: vec![nou] }),
                Some(m) => p.amb.push(Ambiguu { poz: k, lung: 1, motiv: m }),
            }
        }
    }
    p
}
