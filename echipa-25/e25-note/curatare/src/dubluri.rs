//! Dublurile (REGULI-CURATARE.md §3): texte identice (după cuvintele normalizate) și aproape identice (asemănarea
//! Jaccard pe bucăți de 5 cuvinte ≥ pragul ales pe probă). Candidații se găsesc cu amprente MinHash în benzi (LSH), iar
//! hotărârea se ia pe Jaccard-ul exact, în numere întregi. Se păstrează primul text; următoarele se raportează.
//! §3b: un text cuprins aproape întreg în altul (cuprinderea = bucăți comune / bucățile celui mic ≥ 0,800) e „cuprins”, cu
//! „mama” lui; dacă mama vine după, textul mic păstrat înainte e scos atunci.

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
/// Pragul cuprinderii, la mie: ales pe proba `unelte/alege_prag_cuprins.py` (REGULI-CURATARE.md §3b); nu se mai schimbă.
pub const TAU_C_MII: u64 = 800;
/// Câte cuvinte trebuie să aibă textul mic ca să poată fi „cuprins” (pus dinainte, §3b).
pub const MIN_CUV_C: usize = 20;
/// O bucată aflată în mai mult de atâtea texte păstrate nu mai e folosită la căutarea candidaților (§3b, doar viteza).
pub const PLAFON: usize = 64;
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
    dubluri_cu(docs, Some(PLAFON))
}

/// Ca `dubluri`, cu plafonul listelor de căutare ales (`None` = fără plafon: aceleași hotărâri ca o comparare cu toate).
pub fn dubluri_cu(docs: &[(String, String)], plafon: Option<usize>) -> (String, String) {
    let ab = coeficienti();
    let mut exacte: BTreeMap<Vec<String>, usize> = BTreeMap::new();
    let mut pastrate: Vec<(usize, Vec<u64>, usize)> = Vec::new(); // (indicele textului, bucățile, câte cuvinte)
    let mut viu: Vec<bool> = Vec::new();
    let mut galeti: BTreeMap<(usize, [u64; RAND]), Vec<usize>> = BTreeMap::new();
    let mut postari: BTreeMap<u64, Option<Vec<usize>>> = BTreeMap::new();
    let mut rap = String::new();
    let (mut ident, mut aproape, mut goale, mut comp, mut cupr, mut comp_c) = (0u64, 0u64, 0u64, 0u64, 0u64, 0u64);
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
        // §3b: loviturile în listele de căutare (doar texte vii); bucățile din liste pline sunt „necunoscute”.
        let mut lov: BTreeMap<usize, u64> = BTreeMap::new();
        let mut necun = 0u64;
        for h in &s {
            match postari.get(h) {
                Some(None) => necun += 1,
                Some(Some(l)) => {
                    for &k in l {
                        if viu[k] {
                            *lov.entry(k).or_insert(0) += 1;
                        }
                    }
                }
                None => {}
            }
        }
        let mut inghite: Option<(usize, u64)> = None; // „aproape” de unul păstrat, dar îl cuprinde și e mai mare
        if let Some((c, inter, uni)) = best {
            let t = &pastrate[c].1;
            if viu[c] && s.len() > t.len() && pastrate[c].2 >= MIN_CUV_C && inter * 1000 >= TAU_C_MII * t.len() as u64 {
                inghite = Some((c, inter));
            } else {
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
        }
        let ns = s.len() as u64;
        let mut mama: Option<(usize, u64)> = None;
        if ws.len() >= MIN_CUV_C {
            for (&k, &l) in &lov {
                let t = &pastrate[k].1;
                if t.len() >= s.len() && (l + necun) * 1000 >= TAU_C_MII * ns {
                    comp_c += 1;
                    let inter = comune(&s, t);
                    if inter * 1000 >= TAU_C_MII * ns && mama.map_or(true, |(_, bi)| inter > bi) {
                        mama = Some((k, inter));
                    }
                }
            }
        }
        if let Some((k, inter)) = mama {
            rap.push_str(&format!(
                "{{\"id\":{},\"fel\":\"cuprins\",\"mama\":{},\"comune\":{},\"bucati\":{},\"cuprindere_mii\":{}}}\n",
                id_json(id),
                id_json(&docs[pastrate[k].0].0),
                inter,
                ns,
                inter * 1000 / ns
            ));
            cupr += 1;
            continue;
        }
        exacte.insert(ws.clone(), d);
        let kb = pastrate.len();
        for (j, b) in benzi.iter().enumerate() {
            galeti.entry((j, *b)).or_default().push(kb);
        }
        if let Some((k, inter)) = inghite {
            viu[k] = false;
            let nt = pastrate[k].1.len() as u64;
            rap.push_str(&format!(
                "{{\"id\":{},\"fel\":\"cuprins\",\"mama\":{},\"comune\":{},\"bucati\":{},\"cuprindere_mii\":{}}}\n",
                id_json(&docs[pastrate[k].0].0),
                id_json(id),
                inter,
                nt,
                inter * 1000 / nt
            ));
            cupr += 1;
        }
        for (&k, &l) in &lov {
            let t = &pastrate[k].1;
            let nt = t.len() as u64;
            if viu[k] && t.len() < s.len() && pastrate[k].2 >= MIN_CUV_C && (l + necun) * 1000 >= TAU_C_MII * nt {
                comp_c += 1;
                let inter = comune(&s, t);
                if inter * 1000 >= TAU_C_MII * nt {
                    viu[k] = false;
                    rap.push_str(&format!(
                        "{{\"id\":{},\"fel\":\"cuprins\",\"mama\":{},\"comune\":{},\"bucati\":{},\"cuprindere_mii\":{}}}\n",
                        id_json(&docs[pastrate[k].0].0),
                        id_json(id),
                        inter,
                        nt,
                        inter * 1000 / nt
                    ));
                    cupr += 1;
                }
            }
        }
        for &h in &s {
            match postari.get_mut(&h) {
                None => {
                    postari.insert(h, Some(alloc::vec![kb]));
                }
                Some(e) => {
                    let plin = match e {
                        Some(l) => plafon.map_or(false, |p| l.len() >= p),
                        None => false,
                    };
                    if plin {
                        *e = None;
                    } else if let Some(l) = e {
                        l.push(kb);
                    }
                }
            }
        }
        pastrate.push((d, s, ws.len()));
        viu.push(true);
    }
    let vii = viu.iter().filter(|&&v| v).count();
    let rez = format!(
        "{{\n \"format\": \"curatare-dubluri\",\n \"versiune\": 2,\n \"documente\": {},\n \"pastrate\": {},\n \"identice\": {},\n \"aproape\": {},\n \"cuprinse\": {},\n \"goale\": {},\n \"prag_jaccard_mii\": {},\n \"prag_cuprindere_mii\": {},\n \"cuvinte_minime_cuprins\": {},\n \"cuvinte_pe_bucata\": {},\n \"amprente\": {},\n \"benzi\": {},\n \"plafon_cautare\": {},\n \"comparatii\": {},\n \"comparatii_cuprins\": {}\n}}\n",
        docs.len(),
        vii,
        ident,
        aproape,
        cupr,
        goale,
        TAU_MII,
        TAU_C_MII,
        MIN_CUV_C,
        BUCATA,
        K,
        BENZI,
        plafon.unwrap_or(0),
        comp,
        comp_c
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
