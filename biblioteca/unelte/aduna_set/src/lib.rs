//! `aduna_set`: adună un set de antrenare din textele deja citite de cititori (tura a șaptesprezecea, 25 dec 2026;
//! setul „conversație în română”, `biblioteca/seturi/conversatie-ro.md`, rețeta `retete/conversatie-ro/RETETA.md`).
//!
//! Regulile (aceleași la fiecare rulare; primul motiv găsit câștigă):
//! 1. `EXAMEN` — id-ul e pe o listă de examene (EC-1 și altele): nu intră niciodată;
//! 2. `NECITIT` — nu are verdict al cititorilor;
//! 3. verdictul: `SCOT` → afară cu codul lui; `SEMN · NUME` → afară până la anonimizare și recitire; `SEMN · INTERN` →
//!    partea B doar dacă sita `sita_intern` a spus `TRECE`; orice alt `SEMN` (DELICAT, GRESIT, VECHI, GAURA …) → afară;
//!    `PĂSTREZ` → partea A;
//! 4. dacă se dă și textul nou (după anonimizare): intră doar textul **la octet același** cu cel citit (altfel
//!    `SCHIMBAT`: se recitește);
//! 5. îndreptările din jurnal: fiecare se pune doar dacă la locul scris stă exact „cum era”; altfel `JURNAL_NEPOTRIVIT`;
//!    mai mult de 1 % din cuvintele textului atinse → `INDREPTARI_PESTE_1` (regula lui Adrian, 24 dec 15:46);
//!    **excepția Î44 (b), 25 dec 16:50, „mers pe recomandare”:** un text sub 100 de cuvinte cu **o singură**
//!    îndreptare care ar trece de 1 % rămâne în set **fără îndreptare** (cum l-a scris omul), numărat separat;
//! 6. partea B intră în ordinea dată de o amprentă (FNV-1a pe 64 de biți, algoritm public) a semințeii și a id-ului, cât
//!    timp B rămâne cel mult `doza` % din cuvintele setului (A + B); la primul text care nu mai încape, se oprește
//!    (nu sare la texte mai scurte, ca să nu aleagă după lungime).
//! Programul nu scrie niciun text nou: doar textele citite, cu îndreptările cititorilor.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

/// Verdictul cititorilor pentru un text (foaia `CITITOR.md`).
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Verdict {
    Pastrez,
    Scot(String),
    Semn(String),
}

fn mare(w: &str) -> String {
    let mut s = String::with_capacity(w.len());
    for c in w.chars() {
        for l in c.to_uppercase() {
            s.push(l);
        }
    }
    s
}

/// Desparte un rând de jurnal sau de verdicte: `·`, tab sau `|`, câmpurile fără spațiile de la capete.
pub fn campuri(r: &str) -> Vec<&str> {
    r.split(|c: char| c == '·' || c == '\t' || c == '|').map(|x| x.trim()).collect()
}

/// Un rând din `verdicte`: `id · cuvinte citite · VERDICT · cod · îndreptări`. Întoarce (id, cuvinte, verdict).
pub fn rand_verdict(r: &str) -> Option<(String, usize, Verdict)> {
    let p = campuri(r);
    if p.len() < 3 || p[0].is_empty() {
        return None;
    }
    let n = p[1].replace('.', "").parse::<usize>().ok()?;
    let v = mare(p[2]);
    let cod = p.get(3).map(|c| mare(c.split(|x: char| x.is_whitespace()).next().unwrap_or(""))).unwrap_or_default();
    let ver = match v.as_str() {
        "PĂSTREZ" | "PASTREZ" => Verdict::Pastrez,
        "SCOT" => Verdict::Scot(cod),
        "SEMN" => Verdict::Semn(cod),
        _ => return None,
    };
    Some((String::from(p[0]), n, ver))
}

/// O îndreptare a cititorului: `id · al câtelea cuvânt · cum era · cum e · felul`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Indreptare {
    pub id: String,
    /// al câtelea cuvânt (de la 1, cum numără un om)
    pub loc: usize,
    pub era: String,
    pub e: String,
    pub fel: String,
}

/// Un rând din `jurnal`; exact 5 câmpuri, altfel `None` (rândul e stricat și textul lui iese).
pub fn rand_jurnal(r: &str) -> Option<Indreptare> {
    let p = campuri(r);
    if p.len() != 5 || p[0].is_empty() || p[2].is_empty() {
        return None;
    }
    let loc = p[1].parse::<usize>().ok()?;
    if loc == 0 {
        return None;
    }
    Some(Indreptare {
        id: String::from(p[0]),
        loc,
        era: String::from(p[2]),
        e: String::from(p[3]),
        fel: String::from(p[4]),
    })
}

/// Locurile cuvintelor (șiruri fără spațiu) în text, ca perechi de octeți [început, sfârșit).
pub fn cuvinte(t: &str) -> Vec<(usize, usize)> {
    let mut v = Vec::new();
    let mut start: Option<usize> = None;
    for (i, c) in t.char_indices() {
        if c.is_whitespace() {
            if let Some(s) = start.take() {
                v.push((s, i));
            }
        } else if start.is_none() {
            start = Some(i);
        }
    }
    if let Some(s) = start {
        v.push((s, t.len()));
    }
    v
}

pub fn numar_cuvinte(t: &str) -> usize {
    cuvinte(t).len()
}

#[derive(Debug, PartialEq, Eq)]
pub enum Nepotrivire {
    /// locul trece de capătul textului
    Afara,
    /// la locul scris nu stă „cum era”
    Altceva,
    /// două îndreptări pe aceleași cuvinte
    Suprapuse,
}

/// Pune îndreptările pe text, toate socotite pe locurile din textul citit (cum le-a numărat cititorul).
/// Întoarce textul nou și câte cuvinte din textul citit au fost atinse.
pub fn aplica(t: &str, ind: &[Indreptare]) -> Result<(String, usize), Nepotrivire> {
    let w = cuvinte(t);
    // (primul cuvânt, câte, ce se pune)
    let mut loc: Vec<(usize, usize, &str)> = Vec::new();
    for x in ind {
        let era: Vec<&str> = x.era.split_whitespace().collect();
        let k = x.loc - 1;
        if era.is_empty() || k + era.len() > w.len() {
            return Err(Nepotrivire::Afara);
        }
        for (j, e) in era.iter().enumerate() {
            let (a, b) = w[k + j];
            if &t[a..b] != *e {
                return Err(Nepotrivire::Altceva);
            }
        }
        loc.push((k, era.len(), x.e.as_str()));
    }
    loc.sort_by_key(|x| x.0);
    for p in loc.windows(2) {
        if p[0].0 + p[0].1 > p[1].0 {
            return Err(Nepotrivire::Suprapuse);
        }
    }
    let mut o = String::with_capacity(t.len());
    let mut poz = 0usize;
    let mut atinse = 0usize;
    for (k, n, nou) in &loc {
        let a = w[*k].0;
        let mut b = w[k + n - 1].1;
        if nou.is_empty() {
            // cuvânt scos (de ex. repetat): pleacă și spațiul de după, ca să nu rămână două spații
            let rest = &t[b..];
            let sp = rest.len() - rest.trim_start().len();
            b += sp;
        }
        o.push_str(&t[poz..a]);
        o.push_str(nou);
        poz = b;
        atinse += n;
    }
    o.push_str(&t[poz..]);
    Ok((o, atinse))
}

/// Peste 1 % din cuvinte atinse? (fără împărțire: atinse · 100 > cuvinte)
pub fn peste_unu_la_suta(atinse: usize, cuvinte: usize) -> bool {
    atinse * 100 > cuvinte
}

/// Î44 (b): textul scurt (sub 100 de cuvinte) cu o singură îndreptare peste 1 % rămâne, neîndreptat.
pub fn lasa_neindreptat(indreptari: usize, cuvinte: usize) -> bool {
    indreptari == 1 && cuvinte < 100
}

/// Rândul de rezumat pe care cititorul îl pune la sfârșitul feliei (`CITITOR.md`: „un rând de rezumat”): primul câmp
/// începe cu „REZUMAT” (oricum scris). Nu e un verdict și nu e un rând stricat.
pub fn e_rezumat(r: &str) -> bool {
    campuri(r).first().map(|c| mare(c).starts_with("REZUMAT")).unwrap_or(false)
}

/// Rândul de jurnal „(nicio îndreptare)” (cu sau fără id înainte): felia n-are îndreptări; nu e un rând stricat.
pub fn e_jurnal_gol(r: &str) -> bool {
    let p = campuri(r);
    if p.len() > 2 {
        return false;
    }
    let u = mare(p.last().copied().unwrap_or(""));
    let u = u.trim_matches(|c: char| c == '(' || c == ')' || c == '.' || c.is_whitespace());
    u == "NICIO ÎNDREPTARE" || u == "NICIO INDREPTARE"
}

/// FNV-1a pe 64 de biți (algoritmul public al lui Fowler, Noll și Vo), peste sămânță (8 octeți, little-endian) și id.
pub fn amprenta(saminta: u64, id: &str) -> u64 {
    let mut h: u64 = 0xcbf2_9ce4_8422_2325;
    for b in saminta.to_le_bytes().iter().chain(id.as_bytes()) {
        h ^= *b as u64;
        h = h.wrapping_mul(0x0000_0100_0000_01b3);
    }
    h
}

/// Alege partea B: `candidati` = (amprenta, cuvinte), în orice ordine. Întoarce indicii aleși (în `candidati`).
/// Ia în ordinea amprentei cât timp `(b + c) · 100 <= doza · (a + b + c)`; la primul care nu încape se oprește.
pub fn alege_b(a: usize, candidati: &[(u64, usize)], doza: usize) -> Vec<usize> {
    let mut ord: Vec<usize> = (0..candidati.len()).collect();
    ord.sort_by_key(|&i| (candidati[i].0, i));
    let mut b = 0usize;
    let mut ales = Vec::new();
    for i in ord {
        let c = candidati[i].1;
        if (b + c) * 100 <= doza * (a + b + c) {
            b += c;
            ales.push(i);
        } else {
            break;
        }
    }
    ales.sort();
    ales
}

/// Motivul pentru care un text a rămas afară (sau `None` dacă e candidat: partea A sau B).
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Loc {
    A,
    B,
    Afara(String),
}

/// Regulile 1–3 pentru un text: lista de examene, verdictul, sita.
pub fn loc(examen: bool, verdict: Option<&Verdict>, sita: Option<&str>) -> Loc {
    if examen {
        return Loc::Afara(String::from("EXAMEN"));
    }
    match verdict {
        None => Loc::Afara(String::from("NECITIT")),
        Some(Verdict::Pastrez) => Loc::A,
        Some(Verdict::Scot(c)) => Loc::Afara(alloc::format!("SCOT_{}", if c.is_empty() { "FARA_COD" } else { c })),
        Some(Verdict::Semn(c)) if c == "INTERN" => match sita {
            Some("TRECE") => Loc::B,
            Some(m) => Loc::Afara(alloc::format!("INTERN_SITA_{}", m)),
            None => Loc::Afara(String::from("INTERN_FARA_SITA")),
        },
        Some(Verdict::Semn(c)) if c == "NUME" => Loc::Afara(String::from("NUME_DE_RECITIT")),
        Some(Verdict::Semn(c)) => Loc::Afara(alloc::format!("SEMN_{}", if c.is_empty() { "FARA_COD" } else { c })),
    }
}
