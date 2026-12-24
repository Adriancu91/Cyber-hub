//! Dublurile (REGULI-CURATARE.md §3): texte identice (după cuvintele normalizate) și aproape identice (asemănarea
//! Jaccard pe bucăți de 5 cuvinte ≥ pragul ales pe probă). Candidații se găsesc cu amprente MinHash în benzi (LSH), iar
//! hotărârea se ia pe Jaccard-ul exact, în numere întregi. Se păstrează primul text; următoarele se raportează.

use crate::jurnal::sir_json;
use crate::litere::e_litera;
use alloc::collections::{BTreeMap, BTreeSet};
use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

pub const BUCATA: usize = 5;
pub const K: usize = 64;
pub const BENZI: usize = 32;
const RAND: usize = K / BENZI;
/// Pragul, la mie: ales pe proba `unelte/alege_prag.py` (REGULI-CURATARE.md §3); nu se mai schimbă.
pub const TAU_MII: u64 = 500;
const P: u64 = (1 << 61) - 1;

/// Litera mică (ASCII, latin1, românești; sedila → virgulă), la fel la dubluri și la limbă.
pub fn mic(c: char) -> char {
    let o = c as u32;
    if c.is_ascii_uppercase() || ((0xC0..=0xDE).contains(&o) && o != 0xD7) {
        return char::from_u32(o + 32).unwrap();
    }
    match c {
        'Ă' => 'ă',
        'Â' => 'â',
        'Î' => 'î',
        'Ș' | 'Ş' | 'ş' => 'ș',
        'Ț' | 'Ţ' | 'ţ' => 'ț',
        _ => c,
    }
}

/// Cuvintele normalizate: bucăți de litere (§0) și cifre ASCII, cu literele mari făcute mici (ASCII, latin1, românești)
/// și sedila făcută virgulă.
pub fn cuvinte_norm(t: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut cur = String::new();
    for c in t.chars() {
        if e_litera(c) || c.is_ascii_digit() {
            cur.push(mic(c));
        } else if !cur.is_empty() {
            out.push(core::mem::take(&mut cur));
        }
    }
    if !cur.is_empty() {
        out.push(cur);
    }
    out
}

fn fnv(parti: &[String]) -> u64 {
    let mut h: u64 = 0xCBF29CE484222325;
    for (i, p) in parti.iter().enumerate() {
        if i > 0 {
            h = (h ^ b' ' as u64).wrapping_mul(0x100000001B3);
        }
        for &b in p.as_bytes() {
            h = (h ^ b as u64).wrapping_mul(0x100000001B3);
        }
    }
    h
}

/// Bucățile de 5 cuvinte, ca amprente FNV-1a pe 64 de biți, sortate și fără repetări.
pub fn bucati(ws: &[String]) -> Vec<u64> {
    let mut v: Vec<u64> = if ws.is_empty() {
        Vec::new()
    } else if ws.len() < BUCATA {
        alloc::vec![fnv(ws)]
    } else {
        (0..=ws.len() - BUCATA).map(|i| fnv(&ws[i..i + BUCATA])).collect()
    };
    v.sort_unstable();
    v.dedup();
    v
}

fn coeficienti() -> [(u64, u64); K] {
    let mut x: u64 = 0x2525;
    let mut urm = || {
        x = x.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = x;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    };
    let mut r = [(0u64, 0u64); K];
    for e in r.iter_mut() {
        let a = urm() % (P - 1) + 1;
        let b = urm() % P;
        *e = (a, b);
    }
    r
}

fn amprente(s: &[u64], ab: &[(u64, u64); K]) -> [u64; K] {
    let mut sig = [u64::MAX; K];
    for (i, &(a, b)) in ab.iter().enumerate() {
        for &h in s {
            let v = ((a as u128 * (h % P) as u128 + b as u128) % P as u128) as u64;
            if v < sig[i] {
                sig[i] = v;
            }
        }
    }
    sig
}

fn comune(a: &[u64], b: &[u64]) -> u64 {
    let (mut i, mut j, mut n) = (0, 0, 0);
    while i < a.len() && j < b.len() {
        if a[i] == b[j] {
            n += 1;
            i += 1;
            j += 1;
        } else if a[i] < b[j] {
            i += 1;
        } else {
            j += 1;
        }
    }
    n
}

/// Raportul dublurilor (`.jsonl`, câte un rând pe text nepăstrat) și rezumatul (`.json`), pentru textele date în ordine.
pub fn dubluri(docs: &[(String, String)]) -> (String, String) {
    let ab = coeficienti();
    let mut exacte: BTreeMap<Vec<String>, usize> = BTreeMap::new();
    let mut pastrate: Vec<(usize, Vec<u64>)> = Vec::new(); // (indicele textului, bucățile)
    let mut galeti: BTreeMap<(usize, [u64; RAND]), Vec<usize>> = BTreeMap::new();
    let mut rap = String::new();
    let (mut ident, mut aproape, mut goale, mut comp) = (0u64, 0u64, 0u64, 0u64);
    let id_json = |s: &str| {
        let mut o = String::new();
        sir_json(&mut o, s.chars());
        o
    };
    for (d, (id, text)) in docs.iter().enumerate() {
        let ws = cuvinte_norm(text);
        if ws.is_empty() {
            rap.push_str(&format!("{{\"id\":{},\"fel\":\"gol\"}}\n", id_json(id)));
            goale += 1;
            continue;
        }
        if let Some(&e) = exacte.get(&ws) {
            rap.push_str(&format!("{{\"id\":{},\"fel\":\"identic\",\"dublura_lui\":{}}}\n", id_json(id), id_json(&docs[e].0)));
            ident += 1;
            continue;
        }
        let s = bucati(&ws);
        let sig = amprente(&s, &ab);
        let mut benzi = [[0u64; RAND]; BENZI];
        for (j, b) in benzi.iter_mut().enumerate() {
            b.copy_from_slice(&sig[RAND * j..RAND * j + RAND]);
        }
        let mut cand: BTreeSet<usize> = BTreeSet::new();
        for (j, b) in benzi.iter().enumerate() {
            if let Some(l) = galeti.get(&(j, *b)) {
                cand.extend(l.iter().copied());
            }
        }
        comp += cand.len() as u64;
        let mut best: Option<(usize, u64, u64)> = None;
        for &c in &cand {
            let t = &pastrate[c].1;
            let inter = comune(&s, t);
            let uni = s.len() as u64 + t.len() as u64 - inter;
            if inter * 1000 >= TAU_MII * uni {
                let mai_bun = match best {
                    None => true,
                    Some((_, bi, bu)) => inter as u128 * bu as u128 > bi as u128 * uni as u128,
                };
                if mai_bun {
                    best = Some((c, inter, uni));
                }
            }
        }
        if let Some((c, inter, uni)) = best {
            rap.push_str(&format!(
                "{{\"id\":{},\"fel\":\"aproape\",\"dublura_lui\":{},\"comune\":{},\"reunite\":{},\"jaccard_mii\":{}}}\n",
                id_json(id),
                id_json(&docs[pastrate[c].0].0),
                inter,
                uni,
                inter * 1000 / uni
            ));
            aproape += 1;
            continue;
        }
        exacte.insert(ws, d);
        let k = pastrate.len();
        pastrate.push((d, s));
        for (j, b) in benzi.iter().enumerate() {
            galeti.entry((j, *b)).or_default().push(k);
        }
    }
    let rez = format!(
        "{{\n \"format\": \"curatare-dubluri\",\n \"versiune\": 1,\n \"documente\": {},\n \"pastrate\": {},\n \"identice\": {},\n \"aproape\": {},\n \"goale\": {},\n \"prag_jaccard_mii\": {},\n \"cuvinte_pe_bucata\": {},\n \"amprente\": {},\n \"benzi\": {},\n \"comparatii\": {}\n}}\n",
        docs.len(),
        pastrate.len(),
        ident,
        aproape,
        goale,
        TAU_MII,
        BUCATA,
        K,
        BENZI,
        comp
    );
    (rap, rez)
}

/// Citește textele dintr-un `.jsonl` (`{"id": "…", "text": "…"}` pe rând; alte chei se sar; rândurile goale se sar).
pub fn citeste_docs(s: &str) -> Result<Vec<(String, String)>, String> {
    use crate::jurnal::{obiect_plat, Val};
    let mut r = Vec::new();
    for (i, rand) in s.split('\n').enumerate() {
        if rand.trim_matches(|c| c == ' ' || c == '\t' || c == '\r').is_empty() {
            continue;
        }
        let o = obiect_plat(rand).map_err(|e| format!("rândul {}: {}", i + 1, e))?;
        let mut id = None;
        let mut text = None;
        for (k, v) in o {
            match (k.as_str(), v) {
                ("id", Val::Sir(x)) => id = Some(x.into_iter().collect::<String>()),
                ("text", Val::Sir(x)) => text = Some(x.into_iter().collect::<String>()),
                _ => {}
            }
        }
        match (id, text) {
            (Some(a), Some(b)) => r.push((a, b)),
            _ => return Err(format!("rândul {}: trebuie un obiect cu „id” și „text” (șiruri)", i + 1)),
        }
    }
    Ok(r)
}
