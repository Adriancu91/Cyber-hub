//! `curatare` — curățarea textelor pentru biblioteca lui Kronos, **prin program, după reguli scrise**
//! (`REGULI-CURATARE.md`), aceleași la fiecare rulare: §1 diacritice și codări, §2 forma textului. Fiecare corectură intră în
//! jurnal (`jurnal.rs`, formatul în `JURNAL-CORECTURI.md`), cu locul, cum era, cum e și regula; ce nu e sigur nu se
//! schimbă și intră în lista cazurilor ambigue.
//!
//! `no_std + alloc`, fără dependențe. Programul `curata` (cu `std`) e doar pentru disc. Scris de noi (e25-note) după
//! standarde publice (UTF-8: RFC 3629; tabelele de codare: fișierele de potrivire Unicode, prin `unelte/gen_tabele_cod.py`).

#![cfg_attr(not(test), no_std)]

extern crate alloc;

pub mod cod;
pub mod diacritice;
pub mod dubluri;
pub mod forma;
pub mod jurnal;
pub mod limba;
pub mod litere;
pub mod sita;
pub mod tabele_cod;
pub mod tabele_limba;

use alloc::string::String;
use alloc::vec::Vec;

/// O schimbare într-un pas: `lung` semne de la `poz` (în textul de la intrarea pasului) devin `nou`.
#[derive(Clone, Debug, PartialEq)]
pub struct Schimbare {
    pub poz: usize,
    pub lung: usize,
    pub nou: Vec<char>,
}

/// Un loc lăsat neschimbat pentru că regula nu e sigură acolo.
#[derive(Clone, Debug, PartialEq)]
pub struct Ambiguu {
    pub poz: usize,
    pub lung: usize,
    pub motiv: &'static str,
}

/// Un pas: textul de la intrare, schimbările (în ordine, fără suprapuneri) și locurile ambigue.
#[derive(Clone, Debug)]
pub struct Pas {
    pub nr: u32,
    pub regula: &'static str,
    pub text: Vec<char>,
    pub sch: Vec<Schimbare>,
    pub amb: Vec<Ambiguu>,
    /// Regula fiecărei schimbări, când pasul are mai multe (`forma.despartire*`); gol = `regula`.
    pub reg: Vec<&'static str>,
}

impl Pas {
    pub fn nou(nr: u32, regula: &'static str, text: &[char]) -> Pas {
        Pas { nr, regula, text: text.to_vec(), sch: Vec::new(), amb: Vec::new(), reg: Vec::new() }
    }
    /// Regula schimbării `k`.
    pub fn regula_sch(&self, k: usize) -> &'static str {
        if self.reg.is_empty() { self.regula } else { self.reg[k] }
    }
    /// Textul de la ieșirea pasului.
    pub fn aplica(&self) -> Vec<char> {
        let mut out = Vec::with_capacity(self.text.len());
        let mut i = 0;
        for s in &self.sch {
            out.extend_from_slice(&self.text[i..s.poz]);
            out.extend_from_slice(&s.nou);
            i = s.poz + s.lung;
        }
        out.extend_from_slice(&self.text[i..]);
        out
    }
}

/// Regulile, în ordinea din rezumat.
pub const REGULI: [&str; 17] = [
    "cod.bom",
    "cod.utf8_citit_cp1252",
    "cod.c1_citit_latin1",
    "cod.latin2_citit_latin1",
    "diacritice.compunere",
    "diacritice.tilda",
    "diacritice.sedila",
    "forma.capat_rand",
    "forma.spatii_speciale",
    "forma.antete",
    "forma.despartire",
    "forma.despartire_cratima",
    "forma.despartire_fara_dovada",
    "forma.lipite",
    "forma.spatii_capat",
    "forma.spatii_multiple",
    "forma.linii_goale",
];

/// Ce părți rulează (implicit amândouă).
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Optiuni {
    /// §1: diacritice și codări.
    pub diacritice: bool,
    /// §2: forma textului.
    pub forma: bool,
    /// §2b (pasul 18): lipirea rândurilor de proză; implicit nu (`curata … --lipeste`).
    pub lipire: bool,
}

impl Default for Optiuni {
    fn default() -> Self {
        Optiuni { diacritice: true, forma: true, lipire: false }
    }
}

/// Rezultatul curățării: textul și pașii (din care se scriu jurnalul, cazurile ambigue și rezumatul).
pub struct Rezultat {
    pub intrare: Vec<char>,
    pub iesire: Vec<char>,
    pub pasi: Vec<Pas>,
}

impl Rezultat {
    pub fn text(&self) -> String {
        self.iesire.iter().collect()
    }
    pub fn jurnal(&self) -> String {
        jurnal::jurnal(&self.pasi)
    }
    pub fn ambigue(&self) -> String {
        jurnal::ambigue(&self.pasi)
    }
    pub fn rezumat(&self) -> String {
        jurnal::rezumat(&self.intrare, &self.iesire, &self.pasi)
    }
}

/// Curăță un text după toate regulile (§1 diacritice și codări, apoi §2 forma), în ordinea din `REGULI-CURATARE.md`.
pub fn curata(text: &str) -> Rezultat {
    curata_cu(text, Optiuni::default())
}

/// Curăță un text doar cu părțile cerute.
pub fn curata_cu(text: &str, o: Optiuni) -> Rezultat {
    let intrare: Vec<char> = text.chars().collect();
    let mut t = intrare.clone();
    let mut pasi: Vec<Pas> = Vec::new();
    let fa = |p: Pas, t: &mut Vec<char>, pasi: &mut Vec<Pas>| {
        *t = p.aplica();
        pasi.push(p);
    };
    if o.diacritice {
        fa(cod::pas_bom(&t), &mut t, &mut pasi);
        for it in 0..3u32 {
            let mut p = cod::pas_utf8(&t, 2 + it);
            let gol = p.sch.is_empty();
            if !(gol || it == 2) {
                p.amb.clear();
            }
            fa(p, &mut t, &mut pasi);
            if gol {
                break;
            }
        }
        fa(cod::pas_c1(&t), &mut t, &mut pasi);
        fa(cod::pas_latin2(&t), &mut t, &mut pasi);
        fa(diacritice::pas_compunere(&t), &mut t, &mut pasi);
        fa(diacritice::pas_tilda(&t), &mut t, &mut pasi);
        fa(diacritice::pas_sedila(&t), &mut t, &mut pasi);
    }
    if o.forma {
        for f in forma::PASI {
            let p = f(&t);
            fa(p, &mut t, &mut pasi);
        }
    }
    if o.lipire {
        fa(forma::pas_lipire(&t), &mut t, &mut pasi);
    }
    Rezultat { intrare, iesire: t, pasi }
}
