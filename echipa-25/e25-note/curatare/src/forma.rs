//! Forma textului (REGULI-CURATARE.md §2): capetele de rând, spațiile ciudate, antetele și subsolurile care se repetă pe
//! pagini, cuvintele rupte cu cratimă la capăt de rând, cuvintele lipite după semne de punctuație, spațiile și liniile goale
//! în plus. Pașii 10–17.

use crate::litere::{cuvinte, e_litera};
use crate::{Ambiguu, Pas, Schimbare};
use alloc::collections::{BTreeMap, BTreeSet};
use alloc::vec;
use alloc::vec::Vec;

pub type FnPas = fn(&[char]) -> Pas;
pub const PASI: [FnPas; 8] = [
    pas_capat_rand,
    pas_spatii_speciale,
    pas_antete,
    pas_despartire,
    pas_lipite,
    pas_spatii_capat,
    pas_spatii_multiple,
    pas_linii_goale,
];

fn e_mica(c: char) -> bool {
    let o = c as u32;
    c.is_ascii_lowercase() || "ăâîșțşţ".contains(c) || (0xDF..=0xF6).contains(&o) || (0xF8..=0xFF).contains(&o)
}

fn e_mare(c: char) -> bool {
    let o = c as u32;
    c.is_ascii_uppercase() || "ĂÂÎȘȚŞŢ".contains(c) || ((0xC0..=0xDE).contains(&o) && o != 0xD7)
}

fn e_spatiu_special(o: u32) -> bool {
    matches!(o, 0xA0 | 0x1680 | 0x202F | 0x205F | 0x3000) || (0x2000..=0x200A).contains(&o)
}

fn sch(poz: usize, lung: usize, nou: &str) -> Schimbare {
    Schimbare { poz, lung, nou: nou.chars().collect() }
}

pub fn pas_capat_rand(t: &[char]) -> Pas {
    let mut p = Pas::nou(10, "forma.capat_rand", t);
    let mut i = 0;
    while i < t.len() {
        if t[i] == '\r' {
            if t.get(i + 1) == Some(&'\n') {
                p.sch.push(sch(i, 2, "\n"));
                i += 2;
                continue;
            }
            p.sch.push(sch(i, 1, "\n"));
        } else if t[i] == '\u{2028}' || t[i] == '\u{2029}' {
            p.sch.push(sch(i, 1, "\n"));
        }
        i += 1;
    }
    p
}

/// Doar spații / taburi de la `i` până la `\n` (sau sfârșit).
fn capat_de_rand_dupa(t: &[char], mut i: usize) -> bool {
    while i < t.len() && (t[i] == ' ' || t[i] == '\t') {
        i += 1;
    }
    i >= t.len() || t[i] == '\n'
}

pub fn pas_spatii_speciale(t: &[char]) -> Pas {
    let mut p = Pas::nou(11, "forma.spatii_speciale", t);
    for (i, &c) in t.iter().enumerate() {
        let o = c as u32;
        if e_spatiu_special(o) {
            p.sch.push(sch(i, 1, " "));
        } else if matches!(o, 0x200B | 0x2060 | 0xFEFF) {
            p.sch.push(sch(i, 1, ""));
        } else if c == '\u{AD}' && !capat_de_rand_dupa(t, i + 1) {
            p.sch.push(sch(i, 1, ""));
        } else if o < 0x20 && c != '\t' && c != '\n' && c != '\u{c}' {
            p.amb.push(Ambiguu { poz: i, lung: 1, motiv: "semn de control C0" });
        }
    }
    p
}

/// Cheia unui rând pentru antete: fără spațiile de la capete, fiecare șir de cifre devine „#”.
fn cheie(r: &[char]) -> Vec<char> {
    let mut a = 0;
    let mut b = r.len();
    while a < b && (r[a] == ' ' || r[a] == '\t') {
        a += 1;
    }
    while b > a && (r[b - 1] == ' ' || r[b - 1] == '\t') {
        b -= 1;
    }
    let s = &r[a..b];
    let mut out = Vec::new();
    let mut i = 0;
    while i < s.len() {
        if s[i].is_ascii_digit() {
            while i < s.len() && s[i].is_ascii_digit() {
                i += 1;
            }
            out.push('#');
        } else {
            out.push(s[i]);
            i += 1;
        }
    }
    out
}

pub fn pas_antete(t: &[char]) -> Pas {
    let mut p = Pas::nou(12, "forma.antete", t);
    // paginile = bucățile dintre \f; rândurile fiecărei pagini ca (început, sfârșit) în t
    let mut pagini: Vec<Vec<(usize, usize)>> = Vec::new();
    let mut a = 0;
    for k in 0..=t.len() {
        if k == t.len() || t[k] == '\u{c}' {
            let mut rs = Vec::new();
            let mut b = a;
            for j in a..=k {
                if j == k || t[j] == '\n' {
                    rs.push((b, j));
                    b = j + 1;
                }
            }
            pagini.push(rs);
            a = k + 1;
        }
    }
    let n = pagini.len();
    if n < 3 {
        return p;
    }
    let prag = core::cmp::max(3, (3 * n + 9) / 10); // cel puțin 3 pagini și cel puțin 30 % din pagini
    let plin = |r: (usize, usize)| !cheie(&t[r.0..r.1]).is_empty();
    let mut sus: Vec<isize> = vec![0; n];
    let mut jos: Vec<isize> = pagini.iter().map(|rs| rs.len() as isize - 1).collect();
    let mut scoase: BTreeSet<(usize, usize)> = BTreeSet::new();
    for _runda in 0..2 {
        for capat_sus in [true, false] {
            let mut idx: Vec<Option<usize>> = Vec::with_capacity(n);
            for (q, rs) in pagini.iter().enumerate() {
                let l = rs.len() as isize;
                if capat_sus {
                    while sus[q] < l && (!plin(rs[sus[q] as usize]) || scoase.contains(&(q, sus[q] as usize))) {
                        sus[q] += 1;
                    }
                    idx.push(if sus[q] < l && sus[q] <= jos[q] { Some(sus[q] as usize) } else { None });
                } else {
                    while jos[q] >= 0 && (!plin(rs[jos[q] as usize]) || scoase.contains(&(q, jos[q] as usize))) {
                        jos[q] -= 1;
                    }
                    idx.push(if jos[q] >= 0 && jos[q] >= sus[q] { Some(jos[q] as usize) } else { None });
                }
            }
            let mut numar: BTreeMap<Vec<char>, usize> = BTreeMap::new();
            for (q, j) in idx.iter().enumerate() {
                if let Some(j) = *j {
                    let r = pagini[q][j];
                    if r.1 - r.0 <= 100 {
                        *numar.entry(cheie(&t[r.0..r.1])).or_insert(0) += 1;
                    }
                }
            }
            for (q, j) in idx.iter().enumerate() {
                if let Some(j) = *j {
                    let r = pagini[q][j];
                    if r.1 - r.0 <= 100 && numar[&cheie(&t[r.0..r.1])] >= prag {
                        scoase.insert((q, j));
                    }
                }
            }
        }
    }
    let mut v: Vec<(usize, usize)> = scoase.iter().map(|&(q, j)| pagini[q][j]).collect();
    v.sort_unstable();
    for (a, b) in v {
        p.sch.push(sch(a, b - a, ""));
    }
    p
}

/// Fără „le mi ți și ne vă se”: sunt și silabe de sfârșit de cuvânt („ca-le”, „bi-ne”, „Ia-și”).
const DREAPTA: [&str; 13] = ["un", "o", "a", "ai", "am", "au", "ați", "aș", "ar", "i", "l", "s", "n"];
const STANGA: [&str; 20] = [
    "într", "dintr", "printr", "s", "n", "c", "m", "l", "v", "Într", "Dintr", "Printr", "S", "N", "C", "M", "L", "V", "", "",
];

fn in_lista(w: &[char], l: &[&str]) -> bool {
    !w.is_empty() && l.iter().any(|x| !x.is_empty() && x.chars().eq(w.iter().copied()))
}

pub fn pas_despartire(t: &[char]) -> Pas {
    let mut p = Pas::nou(13, "forma.despartire", t);
    let cuv = cuvinte(t);
    let mut toate: BTreeSet<&[char]> = BTreeSet::new();
    for &(a, b) in &cuv {
        toate.insert(&t[a..b]);
    }
    let mut perechi: BTreeSet<(&[char], &[char])> = BTreeSet::new();
    for w in cuv.windows(2) {
        let ((a1, b1), (a2, b2)) = (w[0], w[1]);
        if a2 == b1 + 1 && t[b1] == '-' {
            perechi.insert((&t[a1..b1], &t[a2..b2]));
        }
    }
    let mut merged: Vec<char> = Vec::new();
    for &(a, b) in &cuv {
        if b >= t.len() || !matches!(t[b], '-' | '\u{AD}' | '\u{2010}') {
            continue;
        }
        let h = b;
        let mut j = h + 1;
        while j < t.len() && (t[j] == ' ' || t[j] == '\t') {
            j += 1;
        }
        if j >= t.len() || t[j] != '\n' {
            continue;
        }
        j += 1;
        while j < t.len() && (t[j] == ' ' || t[j] == '\t') {
            j += 1;
        }
        if j >= t.len() || !e_litera(t[j]) {
            continue;
        }
        let w = &t[a..b];
        let mut re = j;
        while re < t.len() && e_litera(t[re]) {
            re += 1;
        }
        let r = &t[j..re];
        if !e_mica(t[j]) {
            p.amb.push(Ambiguu { poz: h, lung: 1, motiv: "cratimă la capăt de rând urmată de literă mare" });
            continue;
        }
        merged.clear();
        merged.extend_from_slice(w);
        merged.extend_from_slice(r);
        let (nou, regula) = if toate.contains(&merged[..]) {
            ("", "forma.despartire")
        } else if perechi.contains(&(w, r)) || in_lista(r, &DREAPTA) || in_lista(w, &STANGA) {
            ("-", "forma.despartire_cratima")
        } else if t[h] == '\u{AD}' {
            ("", "forma.despartire")
        } else {
            ("", "forma.despartire_fara_dovada")
        };
        p.sch.push(sch(h, j - h, nou));
        p.reg.push(regula);
    }
    p
}

pub fn pas_lipite(t: &[char]) -> Pas {
    let mut p = Pas::nou(14, "forma.lipite", t);
    if t.len() >= 4 {
        for i in 2..t.len() - 2 {
            if ".!?,;:".contains(t[i]) && e_mica(t[i - 1]) && e_litera(t[i - 2]) && e_mare(t[i + 1]) && e_mica(t[i + 2]) {
                p.sch.push(sch(i + 1, 0, " "));
            }
        }
    }
    p
}

pub fn pas_spatii_capat(t: &[char]) -> Pas {
    let mut p = Pas::nou(15, "forma.spatii_capat", t);
    let mut i = 0;
    while i < t.len() {
        if t[i] == ' ' || t[i] == '\t' {
            let mut j = i;
            while j < t.len() && (t[j] == ' ' || t[j] == '\t') {
                j += 1;
            }
            if j >= t.len() || t[j] == '\n' || t[j] == '\u{c}' {
                p.sch.push(sch(i, j - i, ""));
            }
            i = j;
        } else {
            i += 1;
        }
    }
    p
}

pub fn pas_spatii_multiple(t: &[char]) -> Pas {
    let mut p = Pas::nou(16, "forma.spatii_multiple", t);
    let mut i = 0;
    while i < t.len() {
        if t[i] == ' ' {
            let mut j = i;
            while j < t.len() && t[j] == ' ' {
                j += 1;
            }
            if j - i >= 2 && i > 0 && !matches!(t[i - 1], '\n' | '\u{c}' | '\t') {
                p.sch.push(sch(i, j - i, " "));
            }
            i = j;
        } else {
            i += 1;
        }
    }
    p
}

pub fn pas_linii_goale(t: &[char]) -> Pas {
    let mut p = Pas::nou(17, "forma.linii_goale", t);
    let n = t.len();
    let mut i = 0;
    while i < n {
        if t[i] != '\n' {
            i += 1;
            continue;
        }
        let mut j = i;
        while j < n && t[j] == '\n' {
            j += 1;
        }
        let l = j - i;
        if i == 0 {
            p.sch.push(sch(i, l, ""));
        } else if j == n {
            if l >= 2 {
                p.sch.push(sch(i, l, "\n"));
            }
        } else if t[j] == '\u{c}' || t[i - 1] == '\u{c}' {
            p.sch.push(sch(i, l, ""));
        } else if l >= 3 {
            p.sch.push(sch(i, l, "\n\n"));
        }
        i = j;
    }
    p
}

/// Pasul 18 (§2b, doar cu `--lipeste`): rândurile unui paragraf de proză lipite într-unul (`\n` → spațiu).
pub const LIPIRE_PLIN_PROC: usize = 80;
pub const LIPIRE_MIN_LATIME: usize = 40;
pub const LIPIRE_MIN_RANDURI: usize = 5;
pub const LIPIRE_PROZA_PROC: usize = 40;
pub const LIPIRE_FRAZA_PROC: usize = 85;

fn e_lista_lipire(s: &[char]) -> bool {
    if matches!(s.first(), Some('*' | '-' | '•' | '–' | '—')) {
        return true;
    }
    let mut j = 0;
    while j < s.len() && s[j].is_ascii_digit() {
        j += 1;
    }
    j > 0 && j < s.len() && (s[j] == '.' || s[j] == ')')
}

pub fn pas_lipire(t: &[char]) -> Pas {
    let mut p = Pas::nou(18, "forma.lipire_rand", t);
    let mut linii: Vec<(usize, usize, bool)> = Vec::new(); // (început, sfârșit, urmează „\n”)
    let mut a = 0;
    for (i, &c) in t.iter().enumerate() {
        if c == '\n' || c == '\u{c}' {
            linii.push((a, i, c == '\n'));
            a = i + 1;
        }
    }
    linii.push((a, t.len(), false));
    let mut lung: Vec<usize> = linii
        .iter()
        .filter(|&&(a, b, _)| {
            let s: alloc::string::String = t[a..b].iter().collect();
            crate::dubluri::cuvinte_norm(&s).len() >= 2
        })
        .map(|&(a, b, _)| b - a)
        .collect();
    lung.sort_unstable();
    if lung.len() < LIPIRE_MIN_RANDURI {
        return p;
    }
    let w = lung[core::cmp::min((9 * lung.len()) / 10, lung.len() - 1)];
    if w < LIPIRE_MIN_LATIME {
        return p;
    }
    let plin = |a: usize, b: usize| (b - a) * 100 >= LIPIRE_PLIN_PROC * w;
    if lung.iter().filter(|&&x| x * 100 >= LIPIRE_PLIN_PROC * w).count() * 100 < LIPIRE_PROZA_PROC * lung.len() {
        return p;
    }
    let gol = |a: usize, b: usize| t[a..b].iter().all(|&c| c == ' ' || c == '\t');
    let mut blocuri: Vec<Vec<usize>> = Vec::new();
    let mut cur: Vec<usize> = Vec::new();
    for (k, &(a, b, nl)) in linii.iter().enumerate() {
        if gol(a, b) {
            if !cur.is_empty() {
                blocuri.push(core::mem::take(&mut cur));
            }
            continue;
        }
        cur.push(k);
        if !nl {
            blocuri.push(core::mem::take(&mut cur));
        }
    }
    if !cur.is_empty() {
        blocuri.push(cur);
    }
    for bl in &blocuri {
        for j in 0..bl.len().saturating_sub(1) {
            let (a1, b1, _) = linii[bl[j]];
            let (a2, b2, _) = linii[bl[j + 1]];
            let (sa, sb) = (&t[a1..b1], &t[a2..b2]);
            if !plin(a1, b1) {
                if e_mica(sb[0]) {
                    p.amb.push(Ambiguu { poz: b1, lung: 1, motiv: "rând scurt urmat de literă mică" });
                }
                continue;
            }
            if sb[0] == ' ' || sb[0] == '\t' || e_lista_lipire(sb) {
                continue;
            }
            let u = sa[sa.len() - 1];
            if u == '-' || u == '\u{ad}' || u == '\u{2010}' {
                p.amb.push(Ambiguu { poz: b1, lung: 1, motiv: "cratimă la capăt de rând" });
                continue;
            }
            if matches!(u, '.' | '!' | '?' | '…') && e_mare(sb[0]) && (b1 - a1) * 100 < LIPIRE_FRAZA_PROC * w {
                continue;
            }
            p.sch.push(sch(b1, 1, " "));
        }
    }
    p
}
