//! `biti_item` — tot ce e în jurul modelului la „biții pe item” (veriga 6 din `NOTARE-IN-OS.md`; pasul 7 din
//! `examene/r4/EXAMEN/README.md` și pasul 3 / 4 din README-urile celor patru examene noi): citirea `itemi.jsonl`,
//! alcătuirea șirului de simboluri (`prompt` în față, biți doar pe `raspuns`), tăierea din stânga la context, adunarea
//! biților și scrierea `biti.jsonl` (`{"id": …, "biti": …, "octeti": …}`, câte un rând pe item, în ordinea itemilor).
//!
//! Modelul intră printr-o singură trăsătură, [`Model`]: tokenizatorul lui și o funcție „simboluri → −ln p al fiecărui
//! simbol următor”. Sesiunea OS are de legat doar trecerea prin motor. Regula (vezi `BITI-PE-ITEM.md`, cu ce nu e limpede):
//! - `a = codifica(raspuns)`, `p = codifica(prompt)` (codificate separat, ca `simboluri_notate` din `unelte/examen_ec1.py`
//!   al lui Kronos), șirul = `p + a`;
//! - dacă `a` are mai mult de `context` simboluri: refuz (ca `ValueError` din `simboluri_notate`); răspunsul nu se taie;
//! - fereastra = ultimele `context + 1` simboluri (promptul se taie din stânga); modelul vede fereastra fără ultimul simbol
//!   și dă câte un `−ln p` pentru fiecare simbol de la al doilea încolo;
//! - biții = suma (de la stânga la dreapta) a ultimelor `min(len(a), len(fereastră) − 1)` valori, împărțită la `ln 2`;
//! - octeții = lungimea UTF-8 a lui `raspuns`, **neschimbat** (așa îi cere `noteaza.py` al lui R4 și al examenelor noi).
//!
//! `no_std + alloc`, fără dependențe în afara lui `note_r4` (JSON-ul ca Python și `repr(float)`).

#![cfg_attr(not(test), no_std)]

extern crate alloc;

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

use note_r4::json::{citeste_jsonl, V};
use note_r4::pyfmt::{repr_float, scrie_text};

/// Modelul, dat din afară (motorul, în OS; un model de probă, în teste).
pub trait Model {
    /// Tokenizatorul modelului: textul → simbolurile.
    fn codifica(&self, text: &str) -> Vec<u32>;
    /// Contextul modelului (câte simboluri vede deodată; 512 la Kronos azi).
    fn context(&self) -> usize;
    /// Pentru fereastra `s` (cel mult `context + 1` simboluri): `r[i] = −ln p(s[i + 1] | s[0..=i])`, pentru
    /// `i = 0 … s.len() − 2` (deci `s.len() − 1` valori, în nats). Modelul vede doar fereastra, cu pozițiile de la 0.
    fn nats(&self, s: &[u32]) -> Vec<f64>;
}

/// De ce nu iese `biti.jsonl`.
#[derive(Debug, Clone, PartialEq)]
pub enum Eroare {
    /// `itemi.jsonl` nu se citește (UTF-8 / JSON) sau un rând nu are `id` / `prompt` / `raspuns` ca text.
    Itemi(String),
    /// Un item nu se poate nota după regulă (răspunsul peste context, gol, sau nimic de notat).
    Item(String),
    /// Modelul a dat alt număr de valori decât `len(fereastră) − 1`, sau o valoare care nu e număr finit ≥ 0.
    Model(String),
}

/// Ce se notează la un item: fereastra dată modelului și câte simboluri de la coadă sunt ale răspunsului.
#[derive(Debug, Clone, PartialEq)]
pub struct Fereastra {
    pub simboluri: Vec<u32>,
    pub notate: usize,
}

/// Fereastra unui item (fără model: doar tokenizatorul și contextul).
pub fn fereastra(m: &dyn Model, id: &str, prompt: &str, raspuns: &str) -> Result<Fereastra, Eroare> {
    if raspuns.is_empty() {
        return Err(Eroare::Item(format!("{}: răspunsul e gol", id)));
    }
    let a = m.codifica(raspuns);
    let ctx = m.context();
    if a.len() > ctx {
        return Err(Eroare::Item(format!("{}: răspunsul are {} simboluri, peste context", id, a.len())));
    }
    let mut ids = m.codifica(prompt);
    ids.extend_from_slice(&a);
    let start = ids.len().saturating_sub(ctx + 1);
    let w: Vec<u32> = ids[start..].to_vec();
    if w.len() < 2 || a.is_empty() {
        return Err(Eroare::Item(format!("{}: niciun simbol de notat", id)));
    }
    let notate = a.len().min(w.len() - 1);
    Ok(Fereastra { simboluri: w, notate })
}

/// Biții răspunsului unui item și octeții lui.
pub fn biti_item(m: &dyn Model, id: &str, prompt: &str, raspuns: &str) -> Result<(f64, usize), Eroare> {
    let f = fereastra(m, id, prompt, raspuns)?;
    let r = m.nats(&f.simboluri);
    if r.len() + 1 != f.simboluri.len() {
        return Err(Eroare::Model(format!("{}: modelul a dat {} valori, aștept {}", id, r.len(), f.simboluri.len() - 1)));
    }
    let mut s = 0.0f64;
    for &x in &r[r.len() - f.notate..] {
        if !(x.is_finite() && x >= 0.0) {
            return Err(Eroare::Model(format!("{}: modelul a dat o valoare nevalidă", id)));
        }
        s += x;
    }
    Ok((s / core::f64::consts::LN_2, raspuns.len()))
}

fn camp<'a>(r: &'a V, k: &str, nr: usize) -> Result<&'a str, Eroare> {
    match r.cheie(k) {
        Ok(V::Text(s)) => Ok(s),
        _ => Err(Eroare::Itemi(format!("rândul {}: lipsește „{}” (text)", nr, k))),
    }
}

/// Un rând din `biti.jsonl`: `json.dumps({"id": …, "biti": …, "octeti": …}, ensure_ascii=False)`.
pub fn rand(id: &str, biti: f64, octeti: usize) -> String {
    let mut o = String::from("{\"id\": ");
    scrie_text(id, &mut o);
    o.push_str(", \"biti\": ");
    o.push_str(&repr_float(biti));
    o.push_str(&format!(", \"octeti\": {}}}\n", octeti));
    o
}

/// `itemi.jsonl` (octeți) → `biti.jsonl` (text), cu modelul dat.
pub fn biti_jsonl(itemi: &[u8], m: &dyn Model) -> Result<String, Eroare> {
    let randuri = citeste_jsonl(itemi).map_err(|e| Eroare::Itemi(e.mesaj()))?;
    let mut o = String::new();
    for (k, r) in randuri.iter().enumerate() {
        let id = camp(r, "id", k + 1)?;
        let prompt = camp(r, "prompt", k + 1)?;
        let raspuns = camp(r, "raspuns", k + 1)?;
        let (b, n) = biti_item(m, id, prompt, raspuns)?;
        o.push_str(&rand(id, b, n));
    }
    Ok(o)
}
