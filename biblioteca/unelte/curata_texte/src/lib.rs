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

/// Titlurile de navigare ale sitului care, rămase la sfârșitul textului fără nimic după ele (ori doar cu trimiteri
/// scurte), nu sunt text (`--fara-coada-wiki`, 0.4.0, 26 dec 2026; `rafturi/legi.md` §8).
pub const TITLURI_COADA: [&str; 7] =
    ["Vezi și", "Referințe", "Legături externe", "External Reference", "Note de subsol", "Note", "Anexe"];
/// Cât text pot avea, împreună, rândurile de după un titlu de navigare ca să fie socotite trimiteri.
pub const COADA_MAX_SEMNE: usize = 400;
/// Cel mult atâtea cuvinte are o trimitere (un rând de după „Vezi și”, o trimitere spre o anexă).
pub const TRIMITERE_MAX_CUVINTE: usize = 15;
/// Cel puțin atâtea rânduri are un cuprins lăsat la sfârșitul textului (pasul 1c).
pub const CUPRINS_MIN_RANDURI: usize = 10;

/// Un rând care doar trimite la o subpagină-anexă: începe cu „Anexa” sau are „/Anexa”, cel mult 15 cuvinte.
pub fn e_trimitere_anexa(r: &str) -> bool {
    let r = r.trim();
    (r.starts_with("Anexa") || r.contains("/Anexa")) && r.split_whitespace().count() <= TRIMITERE_MAX_CUVINTE
}

fn e_trimitere_scurta(r: &str) -> bool {
    let r = r.trim();
    r.split_whitespace().count() <= TRIMITERE_MAX_CUVINTE && !r.ends_with(['.', ';', ':', '!', '?'])
}

/// Octetul de la care se taie coada de navigare (textul rămâne `t[..i].trim_end()`), sau `None`.
/// Pași, repetați până nu se mai schimbă nimic: (1) șirul de la sfârșit format doar din trimiteri spre anexe;
/// (2) cel mai de sus titlu de navigare după care vin doar titluri de navigare și trimiteri scurte (sub 15 cuvinte,
/// fără punct la capăt), cel mult 400 de semne cu totul.
pub fn coada_wiki(t: &str) -> Option<usize> {
    let mut sfarsit = t.trim_end().len();
    let mut taiat = false;
    loop {
        let s = &t[..sfarsit];
        let mut randuri: alloc::vec::Vec<(usize, &str)> = alloc::vec::Vec::new();
        let mut p = 0;
        for r in s.split('\n') {
            randuri.push((p, r));
            p += r.len() + 1;
        }
        let mut nou: Option<usize> = None;
        // (1) trimiterile spre anexe de la sfârșit
        let mut j = randuri.len();
        while j > 0 && (randuri[j - 1].1.trim().is_empty() || e_trimitere_anexa(randuri[j - 1].1)) {
            j -= 1;
        }
        if j < randuri.len() && randuri[j..].iter().any(|(_, r)| e_trimitere_anexa(r)) {
            nou = Some(randuri[j].0);
        }
        // (1b) titlul unei anexe rămas fără anexă: „ANEXA n” la sfârșit, urmat de cel mult un rând scris doar cu majuscule
        if nou.is_none() {
            let nevide: alloc::vec::Vec<&(usize, &str)> = randuri.iter().filter(|(_, r)| !r.trim().is_empty()).collect();
            let k = nevide.len();
            let anexa = |r: &str| {
                let x = r.trim();
                (x.starts_with("ANEXA") || x.starts_with("Anexa")) && x.split_whitespace().count() <= TRIMITERE_MAX_CUVINTE
            };
            let majuscule = |r: &str| {
                let x = r.trim();
                x.split_whitespace().count() <= TRIMITERE_MAX_CUVINTE
                    && x.chars().any(|c| c.is_alphabetic())
                    && x.chars().filter(|c| c.is_alphabetic()).all(|c| c.is_uppercase())
            };
            if k >= 2 && anexa(nevide[k - 1].1) {
                nou = Some(nevide[k - 1].0);
            } else if k >= 3 && anexa(nevide[k - 2].1) && majuscule(nevide[k - 1].1) {
                nou = Some(nevide[k - 2].0);
            }
        }
        // (1c) cuprinsul de la sfârșit: cel puțin 10 rânduri scurte fără punct la capăt, de la un rând „Capitolul …” / „Titlul …” / „Secțiunea …” / „Partea …”
        if nou.is_none() {
            let mut j = randuri.len();
            while j > 0 && (randuri[j - 1].1.trim().is_empty() || e_trimitere_scurta(randuri[j - 1].1)) {
                j -= 1;
            }
            if let Some(c) = (j..randuri.len()).find(|&i| {
                let x = randuri[i].1.trim();
                x.starts_with("Capitolul ") || x.starts_with("Titlul ") || x.starts_with("Secțiunea ") || x.starts_with("Partea ")
            }) {
                if randuri[c..].iter().filter(|(_, r)| !r.trim().is_empty()).count() >= CUPRINS_MIN_RANDURI {
                    nou = Some(randuri[c].0);
                }
            }
        }
        // (2) titlurile de navigare
        if nou.is_none() {
            for i in 0..randuri.len() {
                if !TITLURI_COADA.contains(&randuri[i].1.trim()) {
                    continue;
                }
                let dupa = &randuri[i + 1..];
                let semne: usize = dupa.iter().map(|(_, r)| r.trim().chars().count()).sum();
                let bune = dupa.iter().all(|(_, r)| {
                    let x = r.trim();
                    x.is_empty() || TITLURI_COADA.contains(&x) || e_trimitere_scurta(x)
                });
                if bune && semne <= COADA_MAX_SEMNE {
                    nou = Some(randuri[i].0);
                    break;
                }
            }
        }
        match nou {
            Some(i) => {
                sfarsit = t[..i].trim_end().len();
                taiat = true;
            }
            None => break,
        }
    }
    if taiat { Some(sfarsit) } else { None }
}

/// Rândul de navigare de la început („Secțiunile documentului: …”): octetul de la care începe textul, sau `None`.
pub fn cap_wiki(t: &str) -> Option<usize> {
    let s = t.trim_start();
    if !s.starts_with("Secțiunile documentului:") {
        return None;
    }
    let dupa = s.find('\n').map(|p| p + 1).unwrap_or(s.len());
    let rest = &s[dupa..];
    Some(t.len() - rest.trim_start().len())
}

/// Restul listei de definiții wiki (`;Art. 1. : text`) rămas după desfacere: la început de rând, „Art. <număr>. :” →
/// „Art. <număr>. ” (doar când între „Art.” și „:” sunt numai cifre romane sau arabe, puncte și spații, iar chiar
/// înaintea lui „:” e un punct sau un spațiu — „Art. 3: …”, scris așa de autor, rămâne). `--def-wiki`
/// (0.4.0, 26 dec 2026; `rafturi/legi.md` §8). Întoarce textul nou și câte rânduri s-au schimbat.
pub fn def_wiki(t: &str) -> (String, usize) {
    let mut o = String::with_capacity(t.len());
    let mut n = 0;
    for (i, r) in t.split('\n').enumerate() {
        if i > 0 {
            o.push('\n');
        }
        let lead = r.len() - r.trim_start().len();
        let x = &r[lead..];
        let mut schimbat = false;
        if let Some(rest) = x.strip_prefix("Art.") {
            if let Some(p) = rest.find(':') {
                let mijloc = &rest[..p];
                let bun = (mijloc.ends_with('.') || mijloc.ends_with(' '))
                    && mijloc.trim().len() > 0
                    && mijloc.chars().all(|c| c.is_ascii_digit() || "IVXLC.".contains(c) || c == ' ')
                    && mijloc.chars().any(|c| c.is_ascii_digit() || "IVXLC".contains(c));
                if bun {
                    let dupa = rest[p + 1..].trim_start();
                    o.push_str(&r[..lead]);
                    o.push_str("Art.");
                    o.push_str(mijloc.trim_end());
                    if !dupa.is_empty() {
                        o.push(' ');
                        o.push_str(dupa);
                    }
                    schimbat = true;
                    n += 1;
                }
            }
        }
        if !schimbat {
            o.push_str(r);
        }
    }
    (o, n)
}

/// O îndreptare de mână (`--corecturi`, 0.5.0; `retete/legi-istorice/corecturi.tsv`, Î54 (1)(a)(i)): în textul cu `id`,
/// șirul `era` (care trebuie să apară **o singură dată**) devine `acum`.
#[derive(Debug, PartialEq, Eq, Clone)]
pub struct Corectura {
    pub id: String,
    pub era: String,
    pub acum: String,
}

fn desface_tsv(c: &str) -> Result<String, String> {
    let mut o = String::new();
    let mut it = c.chars();
    while let Some(x) = it.next() {
        if x != '\\' {
            o.push(x);
            continue;
        }
        match it.next() {
            Some('n') => o.push('\n'),
            Some('t') => o.push('\t'),
            Some('\\') => o.push('\\'),
            _ => return Err(String::from("„\\” urmat de altceva decât n, t sau \\")),
        }
    }
    Ok(o)
}

/// Citește fișierul de îndreptări: rânduri `id ⇥ era ⇥ acum` (`\n`, `\t`, `\\` scrise așa); rândurile goale și cele care
/// încep cu `#` se sar. Orice alt rând stricat → eroare (nu se sare nimic pe tăcute).
pub fn citeste_corecturi(s: &str) -> Result<alloc::vec::Vec<Corectura>, String> {
    let mut v = alloc::vec::Vec::new();
    for (k, r) in s.lines().enumerate() {
        if r.trim().is_empty() || r.starts_with('#') {
            continue;
        }
        let c: alloc::vec::Vec<&str> = r.split('\t').collect();
        if c.len() != 3 || c[0].is_empty() || c[1].is_empty() {
            return Err(alloc::format!("rândul {}: trebuie id ⇥ era ⇥ acum", k + 1));
        }
        let era = desface_tsv(c[1]).map_err(|e| alloc::format!("rândul {}: {}", k + 1, e))?;
        let acum = desface_tsv(c[2]).map_err(|e| alloc::format!("rândul {}: {}", k + 1, e))?;
        v.push(Corectura { id: String::from(c[0]), era, acum });
    }
    Ok(v)
}

/// Pune îndreptările unui text, în ordinea din fișier. Fiecare `era` trebuie să apară exact o dată în textul de atunci.
/// Întoarce textul nou și, pentru fiecare îndreptare, octetul unde a fost pusă.
pub fn aplica_corecturi(t: &str, c: &[&Corectura]) -> Result<(String, alloc::vec::Vec<usize>), String> {
    let mut s = String::from(t);
    let mut unde = alloc::vec::Vec::new();
    for x in c {
        let n = s.matches(x.era.as_str()).count();
        if n != 1 {
            return Err(alloc::format!("id {}: „{}” apare de {} ori (trebuie o dată)", x.id, x.era, n));
        }
        let i = s.find(x.era.as_str()).unwrap_or(0);
        s.replace_range(i..i + x.era.len(), &x.acum);
        unde.push(i);
    }
    Ok((s, unde))
}
