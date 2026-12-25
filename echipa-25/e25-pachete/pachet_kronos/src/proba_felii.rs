//! Proba de 40 de felii din textul W2 (runda 18, partea a doua, `../RAMASE.md` §7): textele, în ordine, se taie în felii
//! de cel puțin `tinta` cuvinte (texte întregi, niciodată rupte, ca feliile Laboratorului din `biblioteca/CITITOR.md`), apoi
//! se trag `k` felii cu generatorul lui Python (`random.Random(samanta).sample(range(n), k)`), ca oricine să poată
//! verifica tragerea și cu Python.
//!
//! Fără `std`, fără dependențe.

use alloc::vec::Vec;

use crate::pyrandom::PyRandom;

/// Ce scrie programul `proba_w2` în manifest.
pub const REGULI: &str = "pachet_kronos::proba_felii v1 (RAMASE.md §7, reguli scrise de e25-pachete)";

/// Felia `i` = textele `[inceput, sfarsit)`. O felie se închide la primul text cu care ajunge la `tinta` cuvinte; ultima
/// felie poate fi mai mică. Fără texte: nicio felie.
pub fn taie(cuvinte: &[usize], tinta: usize) -> Vec<(usize, usize)> {
    let mut v = Vec::new();
    let (mut st, mut s) = (0usize, 0usize);
    for (i, &c) in cuvinte.iter().enumerate() {
        s += c;
        if s >= tinta.max(1) {
            v.push((st, i + 1));
            st = i + 1;
            s = 0;
        }
    }
    if st < cuvinte.len() {
        v.push((st, cuvinte.len()));
    }
    v
}

/// Numerele (de la 0) ale feliilor trase, **în ordinea tragerii** (ca `random.Random(samanta).sample(range(n), k)`).
pub fn trage(n: u64, k: u64, samanta: i128) -> Result<Vec<u64>, alloc::string::String> {
    PyRandom::new(samanta).sample(n, k)
}
