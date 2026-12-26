//! `curata_texte`: regulile scrise ale crate-ului `curatare` (e25-note, `REGULI-CURATARE.md` §1 diacritice și codări,
//! §2 forma textului, §2b lipirea rândurilor de proză cu `--lipeste`) puse pe **fiecare text** dintr-un JSONL
//! (tura a nouăsprezecea, 25 dec 2026; raftul Wikisource RO, `rafturi/wikisource-ro.md` §7).
//! Programul adună numărătorile pe regulă, ca în rezumatul lui `curata`, pentru toată sursa; o singură regulă proprie,
//! oprită implicit (`--fara-note-goale`, 0.3.0, în `src/bin/curata_texte.rs`).
#![no_std]
extern crate alloc;
use alloc::collections::BTreeMap;
use alloc::string::String;
use curatare::Rezultat;

/// Semnele românești `ă â î ș ț ş ţ` (mari și mici) la mia de litere (`char::is_alphabetic`), rotunjit în jos.
pub fn semne_ro_la_mie(t: &str) -> usize {
    let (mut l, mut s) = (0usize, 0usize);
    for c in t.chars() {
        if c.is_alphabetic() {
            l += 1;
            if "ăâîșțşţĂÂÎȘȚŞŢ".contains(c) {
                s += 1;
            }
        }
    }
    if l == 0 { 0 } else { s * 1000 / l }
}

/// Regula `ALTA_LIMBA` (rafturile în română; `rafturi/wikisource-ro.md` §7): textul e scos dacă `curatare::limba`
/// spune `altceva` **și** are sub 10 semne românești la mia de litere. Pragul: la textele pe care `limba` le spune `ro`,
/// cel mai mic 1 % are 53 la mie (MĂSURAT pe Wikisource RO, 25 dec 2026); textele vechi în ortografia cu `ĭ ŭ ĕ`, pe care
/// `limba` le spune adesea `altceva`, au peste 10 și rămân.
pub fn alta_limba(limba: &str, semne_la_mie: usize) -> bool {
    limba == "altceva" && semne_la_mie < 10
}

/// Numărătorile pe toată sursa.
#[derive(Default, Debug)]
pub struct Numaratori {
    pub texte: usize,
    pub texte_schimbate: usize,
    pub caractere_intrare: usize,
    pub caractere_iesire: usize,
    /// regula → (câte schimbări, în câte texte)
    pub reguli: BTreeMap<&'static str, (usize, usize)>,
    /// motivul → câte locuri ambigue
    pub ambigue: BTreeMap<&'static str, usize>,
    pub semne_pierdute: usize,
    /// motivul → (texte, cuvinte) scoase (`ALTA_LIMBA`, `SCOS_DIN_LISTA`)
    pub afara: BTreeMap<&'static str, (usize, usize)>,
}

impl Numaratori {
    pub fn adauga(&mut self, r: &Rezultat) {
        self.texte += 1;
        if r.intrare != r.iesire {
            self.texte_schimbate += 1;
        }
        self.caractere_intrare += r.intrare.len();
        self.caractere_iesire += r.iesire.len();
        let mut aici: BTreeMap<&'static str, usize> = BTreeMap::new();
        for p in &r.pasi {
            for j in 0..p.sch.len() {
                *aici.entry(p.regula_sch(j)).or_insert(0) += 1;
            }
            for a in &p.amb {
                *self.ambigue.entry(a.motiv).or_insert(0) += 1;
            }
        }
        for (k, n) in aici {
            let e = self.reguli.entry(k).or_insert((0, 0));
            e.0 += n;
            e.1 += 1;
        }
        self.semne_pierdute += r.iesire.iter().filter(|&&c| c == '\u{FFFD}').count();
    }

    /// `numaratori.json` (doar numere, fără text).
    pub fn scoate(&mut self, motiv: &'static str, cuvinte: usize) {
        let e = self.afara.entry(motiv).or_insert((0, 0));
        e.0 += 1;
        e.1 += cuvinte;
    }

    pub fn json(&self, program: &str, lipire: bool, filtru: &str, sarite: usize) -> String {
        let mut o = String::from("{\n");
        o.push_str(&alloc::format!(
            "  \"program\": \"{}\",\n  \"lipire_randuri\": {},\n  \"filtru\": \"{}\",\n  \"texte_sarite_de_filtru\": {},\n  \"texte\": {},\n  \"texte_schimbate\": {},\n  \"caractere_intrare\": {},\n  \"caractere_iesire\": {},\n  \"semne_pierdute_U+FFFD\": {},\n",
            program, lipire, filtru, sarite, self.texte, self.texte_schimbate, self.caractere_intrare,
            self.caractere_iesire, self.semne_pierdute
        ));
        o.push_str("  \"reguli\": {");
        for (i, (k, (n, t))) in self.reguli.iter().enumerate() {
            o.push_str(if i == 0 { "\n" } else { ",\n" });
            o.push_str(&alloc::format!("    \"{}\": {{\"schimbari\": {}, \"texte\": {}}}", k, n, t));
        }
        o.push_str(if self.reguli.is_empty() { "},\n" } else { "\n  },\n" });
        o.push_str("  \"ambigue\": {");
        for (i, (k, n)) in self.ambigue.iter().enumerate() {
            o.push_str(if i == 0 { "\n" } else { ",\n" });
            o.push_str("    ");
            curatare::jurnal::sir_json(&mut o, k.chars());
            o.push_str(&alloc::format!(": {}", n));
        }
        o.push_str(if self.ambigue.is_empty() { "},\n" } else { "\n  },\n" });
        o.push_str("  \"afara\": {");
        for (i, (k, (t, c))) in self.afara.iter().enumerate() {
            o.push_str(if i == 0 { "\n" } else { ",\n" });
            o.push_str(&alloc::format!("    \"{}\": {{\"texte\": {}, \"cuvinte\": {}}}", k, t, c));
        }
        o.push_str(if self.afara.is_empty() { "}\n}\n" } else { "\n  }\n}\n" });
        o
    }
}
