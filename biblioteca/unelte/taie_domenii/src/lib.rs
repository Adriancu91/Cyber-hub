//! `taie_domenii`: **tăierea** raftului „Wikipedia RO pe domenii” (C-219; rețeta `biblioteca/retete/wikipedia-ro-domenii/RETETA.md`
//! §10). Scrie exact articolele pe care `numara_domenii` 0.4.0 le numără la total cu regula 2b pornită (regulile 1–5 și 2b din
//! capul lui `numara_domenii/src/lib.rs`, același cod), **o singură dată fiecare**, cu lista domeniilor lui. **Textul rămâne
//! neschimbat** (cel al desfacerii v7); nu se alege nimic „după gust”.
//!
//! Regulile tăierii (aceleași la fiecare rulare):
//! - **R1** un articol intră dacă, după regulile 1–5 și 2b, are cel puțin un domeniu D01–D09 (domeniile `Dx-` nu se scriu: sunt
//!   doar numărate, ca la `numara_domenii`); `domenii` = doar domeniile D01–D09 ale lui, în ordinea din fișierul de domenii;
//! - **R2** textul cu semnul de gol `[…]` (pus de desfacerea plină) merge în `cu_goluri.jsonl`, nu în `articole.jsonl`: după
//!   `CITITOR.md` (25 dec 02:36) programul îi pune singur SEMN · `GAURA` și îl trece pe lista „de citit după”; nu se pierde, nu se
//!   amestecă;
//! - **R3** un rând: `id`, `title`, `domenii`, `cuvinte`, `ciot` (sub 100 de cuvinte), `in_w2`, `calitate` (semnul dat de oameni,
//!   regula 6), `goluri` (câte `[…]`), `text`; ordinea rândurilor = ordinea din `articole.jsonl`;
//! - **R4** `manifest.json`: pe fiecare fișier și pe fiecare domeniu, articole și cuvinte; totalul celor două fișiere trebuie să fie
//!   `total_reuniune` al lui `numara_domenii` (aceeași rulare, aceleași intrări), iar pe domeniu `articole` / `cuvinte` ale lui.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;
pub use numara_domenii::{cuvinte, json_sir, CIOT_CUVINTE};

/// Semnul de gol al desfacerii pline.
pub const GOL: &str = "[…]";

/// Câte semne de gol are textul (R2).
pub fn goluri(text: &str) -> u64 { text.matches(GOL).count() as u64 }

/// Domeniile care se scriu (R1): fără `Dx-`.
pub fn domenii_scrise(d: &[usize], nume: &[String]) -> Vec<usize> { d.iter().copied().filter(|i| !nume[*i].starts_with("Dx-")).collect() }

/// Un articol tăiat (R3).
pub struct Taiat<'a> { pub id: &'a str, pub titlu: &'a str, pub domenii: Vec<&'a str>, pub cuvinte: u64, pub in_w2: bool, pub calitate: bool, pub text: &'a str }

/// R3: rândul JSONL (fără `\n`).
pub fn linie(t: &Taiat) -> String {
    let mut o = String::from("{\"id\": ");
    o.push_str(&json_sir(t.id));
    o.push_str(", \"title\": ");
    o.push_str(&json_sir(t.titlu));
    o.push_str(", \"domenii\": [");
    for (k, d) in t.domenii.iter().enumerate() { if k > 0 { o.push_str(", "); } o.push_str(&json_sir(d)); }
    o.push_str(&alloc::format!("], \"cuvinte\": {}, \"ciot\": {}, \"in_w2\": {}, \"calitate\": {}, \"goluri\": {}, \"text\": ",
        t.cuvinte, t.cuvinte < CIOT_CUVINTE, t.in_w2, t.calitate, goluri(t.text)));
    o.push_str(&json_sir(t.text));
    o.push('}');
    o
}
