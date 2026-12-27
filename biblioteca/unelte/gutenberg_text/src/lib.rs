//! `gutenberg_text`: cititorul cărților vechi în text simplu → paragrafe curate (pasul B8, 25 dec 2026).
//!
//! Pentru cărțile din domeniul public transcrise de voluntari în fișiere text (forma Project Gutenberg: un antet și o
//! licență a site-ului în jurul cărții, rânduri rupte la ~70 de semne, paragrafe despărțite de un rând gol). Regulile,
//! scrise în `biblioteca/rafturi/rationament-fapte.md` §4, sunt aceleași la fiecare rulare:
//! - **G0** codarea: UTF-8 (fără BOM); dacă nu e UTF-8 valid, Latin-1; `\r\n` → `\n`;
//! - **G1** rămâne doar cartea: între semnul de început (`*** START OF …`, sau sfârșitul „SMALL PRINT” din fișierele
//!   vechi) și semnul de sfârșit (`*** END OF …`, `End of Project Gutenberg …`); fără semne, cartea iese întreagă —
//!   licența site-ului cere să nu rămână nicio trimitere la numele lui;
//! - **G2** ies blocurile vechilor voluntari și ale site-ului (cine a transcris, cum s-a scanat, notele transcriitorului,
//!   adrese): sunt scrise azi, de alți oameni decât autorul, și au nume;
//! - **G3** rândurile unui paragraf se lipesc cu un spațiu (cuvântul cu `-` la capăt de rând se lipește fără spațiu);
//!   un bloc cu toate rândurile împinse spre dreapta (versuri, citate) își păstrează rândurile;
//! - **G4** tabelele (rânduri cu coloane despărțite de 3+ spații, sau desenate din `|`, `+`, `-`) ies;
//! - **G5** semnele de scriere înclinată `_…_` se scot (cuvântul rămâne);
//! - **G6** rândurile-despărțitoare (`* * *`, `-----`) ies;
//! - **G7** `[Illustration…]` iese întreg; `[Footnote N: …]` rămâne ca paragraf, fără eticheta „Footnote N:”;
//!   semnele de notă lipite de un cuvânt (`word[12]`, `word[A]`) se scot;
//! - **G8** cuprinsurile și indicii (blocuri de 3+ rânduri, cel puțin jumătate terminate într-un număr de pagină) ies;
//! - **G9** un paragraf care a mai apărut întocmai (în aceeași carte sau într-o carte dinainte, în ordinea dată) iese;
//!   o carte cu peste jumătate din cuvinte în paragrafe ieșite așa e o dublură (altă ediție) și iese întreagă (în program);
//!   **G9b**: la fel o carte cu peste jumătate din amprente ([`amprente`], câte 5 cuvinte la rând) văzute într-o carte
//!   dinainte (aceeași operă în altă ediție sau tăiată altfel în volume);
//! - **G10** o carte cu prea puține cuvinte iese întreagă (în program; de ex. fișierele care spun doar „textul nu se poate
//!   da în forma aceasta”);
//! - **G11** spațiile multiple dintr-un rând de proză se strâng într-unul;
//! - **G0b** ghilimelele fișierelor foarte vechi (` ``…'' `) devin `"`; **G7d** nota scrisă `[12] text` la început de
//!   bloc rămâne fără etichetă;
//! - **G7e** paragraful cu transliterarea transcriitorului (`[Greek: …]`) iese; **G7c (b)** și semnul ` [12]` cu spațiu
//!   înainte; **G7d'** eticheta `66.]` la început de bloc; **G7f** paranteza rămasă de la o notă ruptă în două blocuri;
//! - **G7g** notele de pe margine `[Sidenote: …]` devin paragrafe scurte (titlurile autorului), fără paranteză;
//!   `[Figure…]` și `[Picture…]` ies ca desenele;
//! - **G8c** de la titlul indicelui de la sfârșit (`INDEX`) până la capăt, totul iese; **G15** paragrafele scurte care
//!   nu sunt text (rânduri de cuprins sau de indice, un număr singur, „By G. Name”, o bucată începută cu literă mică) ies;
//! - **G16** (`--g16`, oprită implicit): titlul gol al unei liste de desene și trimiterile de bibliografie scurte ies;
//! - **G17** (`--g17`, oprită implicit; proba treptelor 6 și 7 din 27 dec): (a) semnele de scriere îngroșată `+…+` și
//!   `~…~` se scot (cuvântul rămâne); (b) blocul-listă cu rânduri scurte care încep cu un număr (lista desenelor, a
//!   paginilor) iese; (c) reclamele editurii (șiruri de cel puțin 3 paragrafe cu preț, format `8vo` sau „By NUME”) ies,
//!   iar în a doua jumătate a cărții un astfel de șir taie tot până la capăt (catalogul editurii); (d) paragraful cu o
//!   adresă de e-mail sau „Transcribed from …” (nota unui voluntar) iese; (e) semnele de pagină `{123}` se scot;
//!   (f) trimiterile scurte la planșe (`(Plate XVII.)`, `pl. 70`) și notele de bibliografie de la sfârșit (`[79]Bulletin …`)
//!   ies; (g) paragraful cu multe cuvinte franceze (cărțile vechi de conversație în două limbi) iese, iar cartea în care
//!   ele au cel puțin un sfert din cuvinte iese întreagă;
//! - **G14** semnele de pagină ale fișierelor vechi (`<p 37>`) ies, cu lipirea cuvântului rupt în jurul lor;
//! - **G12** paragraful care anunță un tabel sau un desen scos (se termină în `:` sau fără semn de sfârșit) iese;
//! - **G13** paragraful care trimite la un desen (`the diagram`, `in the illustration`; **G13b** „Diagram” cu literă
//!   mare, numele unui desen al cărții) iese: desenele nu sunt în text; **G13n** (`--g13-strans`, în probă) e varianta
//!   strânsă: fără `drawing`, iar `illustration` / `picture` doar când trimit limpede la o pagină.
//! Nimic nu se rescrie: textul autorului trece doar prin scoaterea marcajului. Scris de noi, după forma publică a
//! fișierelor (descrisă în chiar fișierele lor); fără cod luat de altundeva.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

/// Numărătorile unei rulări (pe o carte sau adunate).
#[derive(Default, Clone, Debug, PartialEq)]
pub struct Num {
    pub fara_semne: usize,
    pub blocuri: usize,
    pub g2_voluntari: usize,
    pub g4_tabele: usize,
    pub g6_despartitoare: usize,
    pub g7_ilustratii: usize,
    pub g7_note: usize,
    pub g7_semne_nota: usize,
    pub g8_cuprins_index: usize,
    pub g3_versuri: usize,
    pub g9_dubluri: usize,
    pub g0_ghilimele_vechi: usize,
    pub g12_anunta_desen: usize,
    pub g13_trimite_la_desen: usize,
    pub g7e_transliterari: usize,
    pub g14_semne_pagina: usize,
    pub g7g_note_margine: usize,
    pub g8c_indice_final: usize,
    pub g15_scurte: usize,
    pub g16_resturi: usize,
    pub g17_marcaj: usize,
    pub g17_liste: usize,
    pub g17_reclame: usize,
    pub g17_voluntari: usize,
    pub g17_trimiteri: usize,
    pub g17_franceza: usize,
    pub g17_carti_franceza: usize,
}

impl Num {
    pub fn aduna(&mut self, o: &Num) {
        self.fara_semne += o.fara_semne; self.blocuri += o.blocuri; self.g2_voluntari += o.g2_voluntari;
        self.g4_tabele += o.g4_tabele; self.g6_despartitoare += o.g6_despartitoare;
        self.g7_ilustratii += o.g7_ilustratii; self.g7_note += o.g7_note; self.g7_semne_nota += o.g7_semne_nota;
        self.g8_cuprins_index += o.g8_cuprins_index; self.g3_versuri += o.g3_versuri; self.g9_dubluri += o.g9_dubluri;
        self.g0_ghilimele_vechi += o.g0_ghilimele_vechi; self.g12_anunta_desen += o.g12_anunta_desen;
        self.g13_trimite_la_desen += o.g13_trimite_la_desen;
        self.g7e_transliterari += o.g7e_transliterari; self.g14_semne_pagina += o.g14_semne_pagina;
        self.g7g_note_margine += o.g7g_note_margine;
        self.g8c_indice_final += o.g8c_indice_final; self.g15_scurte += o.g15_scurte; self.g16_resturi += o.g16_resturi;
        self.g17_marcaj += o.g17_marcaj; self.g17_liste += o.g17_liste; self.g17_reclame += o.g17_reclame; self.g17_voluntari += o.g17_voluntari; self.g17_trimiteri += o.g17_trimiteri; self.g17_franceza += o.g17_franceza; self.g17_carti_franceza += o.g17_carti_franceza;
    }
}

/// G0: octeți → text.
pub fn decodeaza(b: &[u8]) -> String {
    let b = if b.starts_with(&[0xEF, 0xBB, 0xBF]) { &b[3..] } else { b };
    let s = match core::str::from_utf8(b) {
        Ok(s) => String::from(s),
        Err(_) => b.iter().map(|&c| c as char).collect(),
    };
    s.replace("\r\n", "\n").replace('\r', "\n")
}

fn mic(s: &str) -> String { s.to_lowercase() }

fn e_inceput(l: &str) -> bool {
    let m = mic(l);
    (m.contains("*** start of") || m.contains("***start of")) && m.contains("gutenberg")
}
fn e_sfarsit(l: &str) -> bool {
    let m = mic(l);
    let t = m.trim_start();
    ((t.starts_with("*** end of") || t.starts_with("***end of")) && m.contains("gutenberg"))
        || t.starts_with("end of project gutenberg") || t.starts_with("end of the project gutenberg")
        || t.starts_with("end of this project gutenberg")
}

/// G1: doar rândurile cărții. `None` dacă lipsește semnul de început sau de sfârșit.
pub fn corp(text: &str) -> Option<Vec<&str>> {
    let r: Vec<&str> = text.split('\n').collect();
    let mut start = None;
    let mut i = 0;
    while i < r.len() {
        if e_inceput(r[i]) {
            // semnul se poate rupe pe două rânduri: se termină la rândul care închide cu „***”
            let mut j = i;
            while j < r.len() && !r[j].trim_end().ends_with("***") && j < i + 3 { j += 1; }
            start = Some(j + 1);
            break;
        }
        if r[i].contains("*END*THE SMALL PRINT") { start = Some(i + 1); break; }
        i += 1;
    }
    let s = start?;
    let mut e = None;
    for k in s..r.len() {
        if e_sfarsit(r[k]) { e = Some(k); break; }
    }
    let e = e?;
    Some(r[s..e].to_vec())
}

const VOLUNTARI: &[&str] = &[
    "gutenberg", "produced by", "prepared by", "distributed proofread", "pgdp", "internet archive", "transcriber",
    "scanned by", "ocr software", "etext", "e-text", "html version", "@@@", "www.", "http:", "https:", "ftp ",
    "encodes", "online distributed",
];

/// G2: blocul vechilor voluntari / al site-ului.
pub fn e_voluntari(b: &str) -> bool {
    let m = mic(b);
    VOLUNTARI.iter().any(|v| m.contains(v))
}

/// G6: rând-despărțitor.
pub fn e_despartitor(b: &str) -> bool {
    let t = b.trim();
    !t.is_empty() && t.chars().all(|c| matches!(c, '*' | '-' | '_' | '=' | '~' | '.' | ' ' | '\n'))
}

/// G4: tabel.
pub fn e_tabel(b: &str) -> bool {
    let r: Vec<&str> = b.lines().filter(|l| !l.trim().is_empty()).collect();
    if r.is_empty() { return false; }
    let desen = r.iter().filter(|l| l.trim().starts_with('|') || l.trim().starts_with('+') || l.contains("-+-")).count();
    if desen * 2 >= r.len() && r.len() >= 2 { return true; }
    if r.len() < 2 { return false; }
    let col = r.iter().filter(|l| { let t = l.trim(); t.contains("   ") }).count();
    col * 2 >= r.len()
}

fn termina_cu_numar(l: &str) -> bool {
    let t = l.trim_end().trim_end_matches(|c| c == '.' || c == ',' || c == ')' || c == ']' || c == ';');
    t.chars().last().map(|c| c.is_ascii_digit()).unwrap_or(false)
}

/// G8: cuprins sau indice.
pub fn e_cuprins(b: &str) -> bool {
    let r: Vec<&str> = b.lines().filter(|l| !l.trim().is_empty()).collect();
    if r.len() < 3 { return false; }
    let n = r.iter().filter(|l| termina_cu_numar(l)).count();
    n * 2 >= r.len()
}

/// G7 (a): scoate `[Illustration…]` (cu paranteze echilibrate, pe mai multe rânduri). Întoarce textul și câte.
pub fn scoate_ilustratii(t: &str) -> (String, usize) {
    let mut o = String::new();
    let mut n = 0;
    let mut rest = t;
    loop {
        let p = ["[Illustration", "[Figure", "[Picture"].iter().filter_map(|x| rest.find(x)).min();
        let p = match p { Some(p) => p, None => { o.push_str(rest); break; } };
        o.push_str(&rest[..p]);
        let mut adanc = 0i32;
        let mut sf = rest.len();
        for (k, c) in rest[p..].char_indices() {
            if c == '[' { adanc += 1; }
            if c == ']' { adanc -= 1; if adanc == 0 { sf = p + k + 1; break; } }
        }
        n += 1;
        o.push_str("\n\n\u{1}\n\n");
        rest = &rest[sf..];
    }
    (o, n)
}

/// G7g: notele de pe margine ale autorului (`[Sidenote: Five steps]`) devin paragrafe scurte, fără paranteză (sunt
/// titlurile lui de pe margine); se scot din mijlocul paragrafului în care au căzut.
pub fn note_margine(t: &str) -> (String, usize) {
    let mut o = String::new();
    let mut n = 0;
    let mut rest = t;
    while let Some(p) = rest.find("[Sidenote:") {
        let d = match rest[p..].find(']') { Some(d) => p + d, None => break };
        let interior = rest[p + 10..d].split_whitespace().collect::<Vec<_>>().join(" ");
        o.push_str(rest[..p].trim_end_matches(' '));
        o.push_str("\n\n"); o.push_str(&interior); o.push_str("\n\n");
        n += 1;
        rest = rest[d + 1..].trim_start_matches(|c| c == ' ' || c == '\n');
    }
    o.push_str(rest);
    (o, n)
}

/// G7 (b): eticheta notei: `[Footnote 3: text]` → `text`. Întoarce `Some(text)` dacă blocul e o notă.
pub fn nota(b: &str) -> Option<String> {
    let t = b.trim();
    // G7d: nota scrisă `[12] text` sau `[A] text` la începutul blocului
    if let Some(r) = t.strip_prefix('[') {
        if let Some(d) = r.find(']') {
            let et = &r[..d];
            let bun = (!et.is_empty() && et.len() <= 4 && et.chars().all(|c| c.is_ascii_digit()))
                || (et.len() == 1 && et.chars().all(|c| c.is_ascii_uppercase()));
            if bun && r[d + 1..].starts_with(' ') { return Some(String::from(r[d + 1..].trim())); }
        }
    }
    // G7d': eticheta `66.] text` la început de bloc
    {
        let cif: usize = t.chars().take_while(|c| c.is_ascii_digit()).count();
        if cif > 0 && cif <= 4 && t[cif..].starts_with(".] ") { return Some(String::from(t[cif + 3..].trim())); }
    }
    let m = t.strip_prefix("[Footnote")?;
    let d = m.find(':')?;
    if d > 12 { return None; }
    let interior = m[d + 1..].trim();
    let interior = interior.strip_suffix(']').unwrap_or(interior);
    Some(String::from(interior.trim()))
}

/// G7 (c): semnele de notă lipite de un cuvânt sau de un semn: `word[12]`, `word.[A]`. Întoarce textul și câte.
pub fn scoate_semne_nota(t: &str) -> (String, usize) {
    let c: Vec<char> = t.chars().collect();
    let mut o = String::new();
    let mut n = 0;
    let mut i = 0;
    while i < c.len() {
        let dupa_spatiu = i > 0 && c[i - 1] == ' ';
        if dupa_spatiu {
            // G7c (b): ` [12]` urmat de spațiu, semn sau sfârșit — tot semn de notă
            let mut j = i + 1;
            while j < c.len() && j - i <= 4 && c[j].is_ascii_digit() { j += 1; }
            if j > i + 1 && j < c.len() && c[j] == ']' && (j + 1 == c.len() || c[j + 1] == ' ' || c[j + 1] == '\n' || ".,;:".contains(c[j + 1])) {
                o.pop(); n += 1; i = j + 1; continue;
            }
        }
        if c[i] == '[' && i > 0 && !c[i - 1].is_whitespace() {
            let mut j = i + 1;
            while j < c.len() && j - i <= 4 && c[j].is_ascii_digit() { j += 1; }
            let cifre = j > i + 1;
            let litera = !cifre && i + 2 < c.len() && c[i + 1].is_ascii_uppercase() && c[i + 2] == ']';
            if litera { j = i + 2; }
            if (cifre || litera) && j < c.len() && c[j] == ']' { n += 1; i = j + 1; continue; }
        }
        o.push(c[i]);
        i += 1;
    }
    (o, n)
}

/// G5: semnele `_` (scriere înclinată) ies; un șir de 2+ `_` rămâne (e un loc gol de completat).
pub fn scoate_inclinat(t: &str) -> String {
    let c: Vec<char> = t.chars().collect();
    let mut o = String::new();
    for i in 0..c.len() {
        if c[i] == '_' {
            let vecin = (i > 0 && c[i - 1] == '_') || (i + 1 < c.len() && c[i + 1] == '_');
            if !vecin { continue; }
        }
        o.push(c[i]);
    }
    o
}

/// G3 + G11: lipește rândurile unui paragraf. Întoarce (text, e_vers).
pub fn lipeste(b: &str) -> (String, bool) {
    let r: Vec<&str> = b.lines().filter(|l| !l.trim().is_empty()).collect();
    let vers = r.len() >= 2 && r.iter().all(|l| l.starts_with("  "));
    if vers {
        let v: Vec<String> = r.iter().map(|l| strange(l.trim())).collect();
        return (v.join("\n"), true);
    }
    let mut o = String::new();
    for l in r {
        let l = l.trim();
        if o.is_empty() { o.push_str(l); continue; }
        let prec_cratima = o.ends_with('-') && !o.ends_with("--")
            && o.chars().rev().nth(1).map(|c| c.is_alphabetic()).unwrap_or(false);
        if !prec_cratima { o.push(' '); }
        o.push_str(l);
    }
    (strange(&o), false)
}

fn strange(s: &str) -> String {
    let mut o = String::new();
    let mut sp = false;
    for c in s.chars() {
        if c == ' ' || c == '\t' { if !sp { o.push(' '); } sp = true; } else { o.push(c); sp = false; }
    }
    String::from(o.trim())
}

pub fn cuvinte(s: &str) -> usize { s.split_whitespace().count() }

/// G9b: amprentele unei cărți — câte un număr (FNV-1a pe 64 de biți) pentru fiecare 5 cuvinte la rând (doar literele,
/// mici). Două ediții ale aceleiași cărți au peste 90 % din amprente comune; două cărți diferite, sub 2 %.
pub fn amprente(t: &str) -> Vec<u64> {
    let mut w: Vec<String> = Vec::new();
    let mut cur = String::new();
    for c in t.chars() {
        if c.is_alphabetic() { for m in c.to_lowercase() { cur.push(m); } }
        else if !cur.is_empty() { w.push(core::mem::take(&mut cur)); }
    }
    if !cur.is_empty() { w.push(cur); }
    let mut o = Vec::new();
    if w.len() < 5 { return o; }
    for i in 0..=w.len() - 5 {
        let mut h: u64 = 0xcbf29ce484222325;
        for x in &w[i..i + 5] {
            for b in x.bytes().chain(core::iter::once(b' ')) { h ^= b as u64; h = h.wrapping_mul(0x100000001b3); }
        }
        o.push(h);
    }
    o
}

/// G7e: transliterarea transcriitorului în locul literelor grecești / ebraice (`[Greek: …]`): paragraful iese.
pub fn transliterare(p: &str) -> bool {
    ["[Greek:", "[Hebrew:", "[Arabic:", "[Sanskrit:"].iter().any(|x| p.contains(x))
}

/// G14: semnele de pagină ale fișierelor vechi (`<p 37>`), cu lipirea cuvântului rupt (`or-<p 37> ganization`).
pub fn scoate_semne_pagina(t: &str) -> (String, usize) {
    let mut o = String::new();
    let mut n = 0;
    let mut rest = t;
    while let Some(p) = rest.find("<p ") {
        let dupa = &rest[p + 3..];
        let cif = dupa.chars().take_while(|c| c.is_ascii_digit()).count();
        // semnul e `<p 37>`; în câteva locuri lipsește `>` (`<p 229 ` urmat de spațiu)
        let inchis = dupa[cif..].starts_with('>');
        if cif == 0 || !(inchis || dupa[cif..].starts_with(' ')) { o.push_str(&rest[..p + 3]); rest = dupa; continue; }
        let mut inainte = rest[..p].trim_end_matches(|c| c == ' ' || c == '\n');
        let mut dupa = dupa[cif + 1..].trim_start();
        let rupt = inainte.ends_with('-') && inainte[..inainte.len() - 1].chars().last().map(|c| c.is_alphabetic()).unwrap_or(false)
            && dupa.chars().next().map(|c| c.is_lowercase()).unwrap_or(false);
        if rupt { inainte = &inainte[..inainte.len() - 1]; } else if !dupa.is_empty() && !inainte.is_empty() {
            o.push_str(inainte); o.push(' '); n += 1; rest = dupa; continue;
        }
        let _ = &mut dupa;
        o.push_str(inainte);
        n += 1;
        rest = dupa;
    }
    o.push_str(rest);
    (o, n)
}

/// G7f: parantezele rămase de la o notă ruptă în două blocuri (`… text.]` fără `[`; `[text …` fără `]`).
pub fn paranteze_rupte(p: &str) -> String {
    let mut s = String::from(p);
    if s.ends_with(']') && !s.contains('[') { s.pop(); }
    if s.starts_with('[') && !s.contains(']') { s.remove(0); }
    s
}

/// G8c: titlul indicelui de la sfârșit (`INDEX`, `GENERAL INDEX`, `INDEX OF NAMES`): de acolo până la capăt, totul iese.
pub fn titlu_indice(b: &str) -> bool {
    let t = b.trim().trim_end_matches('.');
    let m = t.to_uppercase();
    t == m && (m == "INDEX" || m == "GENERAL INDEX" || m.starts_with("INDEX OF ") || m == "ALPHABETICAL INDEX")
}

/// G15: paragraful scurt (sub 25 de cuvinte) care nu e text: un rând de cuprins sau de indice (se termină într-un număr
/// sau are „see …”), doar un număr, semnătura cuiva care a trimis o ghicitoare („By G. Name”), sau o bucată începută cu
/// literă mică (rămasă după un desen scos).
pub fn scurt_fara_text(p: &str) -> bool {
    let c = cuvinte(p);
    if c >= 25 { return false; }
    let t = p.trim();
    if t.chars().all(|x| x.is_ascii_digit() || matches!(x, '.' | ',' | ' ' | '-' | ')' | '(')) { return true; }
    if c <= 12 && termina_cu_numar(t) && !t.ends_with('.') { return true; }
    if c <= 12 && p.lines().any(|l| { let l = l.trim_start(); l.starts_with("see ") || l.starts_with("See ") }) && t.contains(';') { return true; }
    if c <= 5 && t.starts_with("By ") { return true; }
    if t.chars().next().map(|x| x.is_lowercase()).unwrap_or(false) { return true; }
    false
}

/// G12: paragraful care anunță ceva ce urmează (se termină în `:` sau fără semn de sfârșit de propoziție).
pub fn anunta(p: &str) -> bool {
    match p.trim_end().chars().last() {
        None => false,
        Some(c) => !matches!(c, '.' | '!' | '?' | '"' | '\'' | '”' | '’' | ')' | ']' | '»'),
    }
}

const DESEN: &[&str] = &["diagram", "diagrams", "illustration", "illustrations", "sketch", "sketches", "drawing", "drawings", "picture", "pictures"];
const ARATA: &[&str] = &["the", "this", "these", "our", "accompanying", "annexed", "above", "below", "following", "former", "preceding", "next", "in", "see"];

/// G13: paragraful care trimite la un desen (`the diagram`, `in the illustration`, `accompanying sketch`): fără desen
/// nu se înțelege; desenele nu sunt în text.
pub fn trimite_la_desen(p: &str) -> bool {
    let w: Vec<String> = p.split(|c: char| !c.is_alphabetic()).filter(|x| !x.is_empty()).map(|x| x.to_lowercase()).collect();
    for i in 1..w.len() {
        if DESEN.contains(&w[i].as_str()) && ARATA.contains(&w[i - 1].as_str()) { return true; }
    }
    // G13b: „Diagram” scris cu literă mare, ca nume al unui desen al cărții („the Biliteral Diagram”)
    p.split(|c: char| !c.is_alphabetic()).any(|x| x == "Diagram" || x == "Diagrams")
}

const DESEN_TARE: &[&str] = &["diagram", "diagrams", "sketch", "sketches"];
const DESEN_SLAB: &[&str] = &["illustration", "illustrations", "picture", "pictures"];
const ARATA_DET: &[&str] = &["the", "this", "these", "our", "accompanying", "annexed", "above", "below", "following", "former", "preceding", "next"];
const ARATA_INAINTE: &[&str] = &["in", "see", "by", "from", "on"];
const ARATA_VERB: &[&str] = &["shows", "show", "shown", "represents", "represent", "represented", "illustrates", "depicts", "depicted", "gives"];

/// **G13n** (varianta strânsă, după proba din 25 dec 04:40, Î38 b): ca G13, dar
/// - `drawing(s)` nu mai e desen (în cărțile acestea e mai ales „tragerea” unei bile sau a unui bilet);
/// - `illustration(s)` și `picture(s)` sunt desen doar când trimit limpede la o pagină: „in / see / by / from / on
///   the illustration”, „see illustration”, „the picture shows”; „the picture of the world”, „the illustrations which
///   have been given” (pildele) rămân;
/// - cuvintele se despart și la cifre („in 10,000 drawings” nu mai e „in drawings”);
/// - `diagram(s)` și `sketch(es)`, ca și G13b, rămân ca la G13.
pub fn trimite_la_desen_strans(p: &str) -> bool {
    let w: Vec<String> = p.split(|c: char| !c.is_alphanumeric()).filter(|x| !x.is_empty()).map(|x| x.to_lowercase()).collect();
    for i in 1..w.len() {
        let c = w[i].as_str(); let a = w[i - 1].as_str();
        if DESEN_TARE.contains(&c) && ARATA.contains(&a) { return true; }
        if DESEN_SLAB.contains(&c) {
            if a == "see" { return true; }
            if ARATA_DET.contains(&a) {
                let inainte = if i >= 2 { w[i - 2].as_str() } else { "" };
                let dupa = if i + 1 < w.len() { w[i + 1].as_str() } else { "" };
                if ARATA_VERB.contains(&dupa) { return true; }
                if ARATA_INAINTE.contains(&inainte) && dupa != "of" { return true; }
            }
        }
    }
    p.split(|c: char| !c.is_alphabetic()).any(|x| x == "Diagram" || x == "Diagrams")
}

const TITLURI_GOALE: &[&str] = &["ILLUSTRATIONS", "LIST OF ILLUSTRATIONS", "ILLUSTRATION", "LIST OF PLATES", "PLATES", "FRONTISPIECE", "FULL-PAGE ILLUSTRATIONS", "ILLUSTRATIONS IN COLOUR", "ILLUSTRATIONS IN COLOR"];

/// **G16** (`--g16`, oprită implicit; proba din 25 dec 08:45, `rafturi/gutenberg-en.md` §5 B): paragraful scurt (sub 25
/// de cuvinte) rămas fără conținut după scoaterea listelor:
/// - (a) titlul unei liste de desene, singur (`ILLUSTRATIONS`, `LIST OF PLATES`; cu sau fără punct);
/// - (b) o trimitere de bibliografie: are `p.` / `pp.` urmat de o cifră și cel puțin trei cuvinte terminate în punct
///   (`Vol.`, `II.`, `435.`), iar niciun cuvânt de peste 3 litere scris doar cu litere mici nu e verb de legătură
///   (`is`, `was`, `are`, `were`, `has`, `have`, `had`) — o propoziție adevărată cu „p. 12” rămâne.
pub fn g16_rest(p: &str) -> bool {
    if cuvinte(p) >= 25 { return false; }
    let t = p.trim().trim_end_matches('.').trim_end_matches(':');
    if TITLURI_GOALE.contains(&t) { return true; }
    let w: Vec<&str> = p.split_whitespace().collect();
    let mut pag = false;
    for i in 0..w.len() {
        if (w[i] == "p." || w[i] == "pp." || w[i] == "P." || w[i] == "Pp.") && i + 1 < w.len() && w[i + 1].chars().next().map(|c| c.is_ascii_digit()).unwrap_or(false) { pag = true; }
    }
    if !pag { return false; }
    let puncte = w.iter().filter(|x| x.ends_with('.')).count();
    let verb = w.iter().any(|x| { let y = x.trim_matches(|c: char| !c.is_alphabetic()); matches!(y, "is" | "was" | "are" | "were" | "has" | "have" | "had") });
    puncte >= 3 && !verb
}

/// **G17a**: scoate semnele `+…+` și `~…~` (îngroșat, litere mici-mari) din fișierele vechi. Perechea se scoate doar
/// când semnul de deschidere stă la început de cuvânt (după început, spațiu, `(` sau ghilimele) și e urmat de o literă
/// sau cifră, iar cel de închidere vine după o literă, cifră sau `.` și e urmat de sfârșit, spațiu sau punctuație; între
/// ele cel mult 8 cuvinte și niciun alt semn la fel — `2+2`, `a + b` și `~ 5` rămân. Întoarce textul și câte perechi.
pub fn g17_marcaj(p: &str) -> (String, usize) {
    let c: Vec<char> = p.chars().collect();
    let mut o = String::new(); let mut i = 0; let mut n = 0;
    while i < c.len() {
        let m = c[i];
        if (m == '+' || m == '~') && (i == 0 || c[i - 1].is_whitespace() || matches!(c[i - 1], '(' | '"' | '“' | '\'' | '‘' | '[')) && i + 1 < c.len() && c[i + 1].is_alphanumeric() {
            let mut j = i + 1; let mut gasit = None;
            while j < c.len() && c[j] != '\n' {
                if c[j] == m { gasit = Some(j); break; }
                j += 1;
            }
            if let Some(j) = gasit {
                let inainte = c[j - 1];
                let dupa = if j + 1 < c.len() { c[j + 1] } else { ' ' };
                let interior: String = c[i + 1..j].iter().collect();
                if (inainte.is_alphanumeric() || inainte == '.') && (dupa.is_whitespace() || matches!(dupa, '.' | ',' | ';' | ':' | ')' | '!' | '?' | '"' | '”' | '\'' | '’' | ']' | '-' | '—'))
                    && interior.split_whitespace().count() <= 8 {
                    o.push_str(&interior); n += 1; i = j + 1; continue;
                }
            }
        }
        o.push(m); i += 1;
    }
    (o, n)
}

/// **G17b**: blocul (încă nelipit) e o listă numerotată: cel puțin 5 rânduri, iar cel puțin 7 din 10 încep cu un număr
/// urmat de spațiu, virgulă sau punct și au cel mult 12 cuvinte (lista desenelor, a portretelor, a paginilor).
pub fn g17_lista(b: &str) -> bool {
    let r: Vec<&str> = b.lines().map(|l| l.trim()).filter(|l| !l.is_empty()).collect();
    if r.len() < 5 { return false; }
    let nr = r.iter().filter(|l| {
        let k = l.chars().take_while(|c| c.is_ascii_digit()).count();
        k > 0 && l[k..].chars().next().map(|c| c == ' ' || c == ',' || c == '.').unwrap_or(false) && cuvinte(l) <= 12
    }).count();
    nr * 10 >= r.len() * 7
}

fn e_bani(w: &str) -> bool {
    let x = w.trim_matches(|c: char| matches!(c, ',' | ';' | ')' | '(' | '.'));
    let k = x.chars().take_while(|c| c.is_ascii_digit()).count();
    (x.starts_with('$') && x.len() > 1 && x[1..].chars().next().map(|c| c.is_ascii_digit()).unwrap_or(false))
        || (k > 0 && matches!(&x[k..], "s" | "d" | "s." | "d." | "/-" | "/"))
}

/// **G17c**, felul paragrafului: 2 = reclamă sigură (preț, format de tipar, „By NUME” scurt), 1 = poate fi din reclamă
/// (titlu scris tot cu majuscule, părere de ziar scurtă terminată în `--Nume.`), 0 = text.
pub fn g17_fel_reclama(p: &str) -> u8 {
    let w: Vec<&str> = p.split_whitespace().collect();
    let n = w.len();
    if n == 0 { return 0; }
    let pret = w.iter().enumerate().any(|(i, x)| { let y = x.trim_matches(|c: char| !c.is_alphabetic()); (y == "Price" || y == "price" || y == "PRICE") && w[i + 1..].iter().take(3).any(|z| e_bani(z)) });
    let format = w.iter().any(|x| { let y = x.trim_matches(|c: char| matches!(c, ',' | ';' | '.' | ')' | '(')); matches!(y, "8vo" | "12mo" | "16mo" | "18mo" | "24mo" | "32mo" | "4to" | "Folio" | "fcap" | "Fcap") });
    let by_nume = n <= 30 && w.iter().enumerate().any(|(i, x)| (*x == "By" || *x == "BY") && i + 1 < n && {
        let y = w[i + 1].trim_matches(|c: char| !c.is_alphabetic());
        y.chars().count() >= 2 && y.chars().all(|c| c.is_uppercase()) && y != "I" });
    let autorul = n <= 40 && (p.contains("By the Author of") || p.contains("BY THE AUTHOR OF") || p.contains("By the author of"));
    if (pret && n <= 60) || (format && n <= 60) || by_nume || autorul { return 2; }
    let litere: Vec<char> = p.chars().filter(|c| c.is_alphabetic()).collect();
    let mari = litere.iter().filter(|c| c.is_uppercase()).count();
    if n <= 40 && litere.len() >= 6 && mari * 10 >= litere.len() * 9 { return 1; }
    let t = p.trim_end();
    if n <= 80 && t.ends_with('.') {
        if let Some(k) = t.rfind("--").or_else(|| t.rfind('—')) {
            let coada = t[k..].trim_start_matches('-').trim_start_matches('—').trim_end_matches('.');
            if !coada.is_empty() && coada.split_whitespace().count() <= 4 && coada.chars().next().map(|c| c.is_uppercase()).unwrap_or(false) { return 1; }
        }
    }
    0
}

/// **G17c**: șirurile de paragrafe de reclamă (fel 1 sau 2, unul după altul) cu cel puțin 3 paragrafe de fel 2 ies
/// întregi; un astfel de șir care începe în a doua jumătate a cărții (socotită în cuvinte) e catalogul editurii și
/// iese cu tot ce urmează după el. Întoarce paragrafele rămase și câte au ieșit.
pub fn g17_reclame(ps: Vec<String>) -> (Vec<String>, usize) {
    let f: Vec<u8> = ps.iter().map(|p| g17_fel_reclama(p)).collect();
    // câte cuvinte are cartea înaintea fiecărui paragraf (locul în carte se socotește în cuvinte, nu în paragrafe)
    let mut inainte = Vec::with_capacity(ps.len()); let mut total = 0usize;
    for p in &ps { inainte.push(total); total += cuvinte(p); }
    let mut afara = alloc::vec![false; ps.len()];
    let mut i = 0;
    while i < ps.len() {
        if f[i] == 0 { i += 1; continue; }
        let mut j = i; let mut sigure = 0;
        while j < ps.len() && f[j] > 0 { if f[j] == 2 { sigure += 1; } j += 1; }
        if sigure >= 3 {
            // în a doua jumătate a cărții, un astfel de șir e începutul catalogului editurii: iese tot până la capăt
            let pana = if 2 * inainte[i] >= total { ps.len() } else { j };
            for k in i..pana { afara[k] = true; }
            if pana == ps.len() { break; }
        }
        i = j;
    }
    let n = afara.iter().filter(|x| **x).count();
    (ps.into_iter().zip(afara).filter(|(_, a)| !*a).map(|(p, _)| p).collect(), n)
}

/// **G17d**: paragraful cu o adresă de e-mail (`nume@loc.ro`) sau care începe cu „Transcribed from” / „This etext was”
/// (nota unui voluntar, cu numele lui) iese: date despre oameni, scrise azi.
pub fn g17_voluntar(p: &str) -> bool {
    let t = p.trim_start();
    if t.starts_with("Transcribed from") || t.starts_with("This etext was") || t.starts_with("This eBook was") { return true; }
    p.split_whitespace().any(|w| {
        let w = w.trim_matches(|c: char| matches!(c, '(' | ')' | '<' | '>' | ',' | ';' | '.' | '[' | ']' | '"'));
        match w.find('@') { Some(k) => k > 0 && w[k + 1..].contains('.') && w[k + 1..].chars().next().map(|c| c.is_alphanumeric()).unwrap_or(false), None => false }
    })
}

/// **G17e**: scoate semnele de pagină `{123}` (cifre între acolade) din text.
pub fn g17_pagini(p: &str) -> (String, usize) {
    let c: Vec<char> = p.chars().collect();
    let mut o = String::new(); let mut i = 0; let mut n = 0;
    while i < c.len() {
        if c[i] == '{' {
            let mut j = i + 1;
            while j < c.len() && c[j].is_ascii_digit() { j += 1; }
            if j > i + 1 && j < c.len() && c[j] == '}' { n += 1; i = j + 1; continue; }
        }
        o.push(c[i]); i += 1;
    }
    (o, n)
}

fn e_roman_sau_cifra(w: &str) -> bool {
    let w = w.trim_matches(|c: char| matches!(c, '.' | ')' | '(' | ',' | ':'));
    !w.is_empty() && (w.chars().all(|c| c.is_ascii_digit()) || w.chars().all(|c| matches!(c, 'I' | 'V' | 'X' | 'L' | 'C')))
}

/// **G17f**: (1) paragraful care e doar trimiterea la o planșă (`(Plate XVII.)`, `PLATE XVII.`, `Plate 3`); (2) trimiterea
/// scurtă de bibliografie cu `pl.` + cifră (ca G16 cu `p.`: cel puțin trei cuvinte terminate în punct, niciun verb de
/// legătură); (3) nota de la sfârșit lipită de numărul ei (`[79]Bulletin …`), sub 40 de cuvinte, fără verb de legătură.
pub fn g17_trimitere(p: &str) -> bool {
    let w: Vec<&str> = p.split_whitespace().collect();
    if w.is_empty() { return false; }
    let verb = w.iter().any(|x| { let y = x.trim_matches(|c: char| !c.is_alphabetic()); matches!(y, "is" | "was" | "are" | "were" | "has" | "have" | "had") });
    let w0 = w[0].trim_start_matches('(');
    if w.len() <= 3 && (w0 == "Plate" || w0 == "PLATE" || w0 == "Plates" || w0 == "PLATES") && w.len() >= 2 && e_roman_sau_cifra(w[1]) { return true; }
    if w.len() < 25 && !verb {
        let pl = (0..w.len()).any(|i| (w[i] == "pl." || w[i] == "Pl." || w[i] == "pls.") && i + 1 < w.len() && w[i + 1].chars().next().map(|c| c.is_ascii_digit()).unwrap_or(false));
        if pl && w.iter().filter(|x| x.ends_with('.')).count() >= 3 { return true; }
    }
    let t = p.trim_start();
    if t.starts_with('[') && w.len() < 40 && !verb {
        let k = t[1..].chars().take_while(|c| c.is_ascii_digit()).count();
        if k > 0 && t[1 + k..].starts_with(']') && t[2 + k..].chars().next().map(|c| !c.is_whitespace()).unwrap_or(false) { return true; }
    }
    false
}

const FRANCEZE: &[&str] = &["le", "la", "les", "de", "du", "des", "et", "est", "il", "ils", "ne", "que", "qui", "en", "ung", "une", "un", "pour", "sont", "au", "aux", "je", "vous", "nous", "estoit", "sur", "dans", "avec", "ou", "mais", "pas", "ce", "cette", "sa", "ses"];

/// **G17g**: paragraful de cel puțin 15 cuvinte în care cel puțin 12 % din cuvinte sunt cuvinte mărunte franceze
/// (`le`, `et`, `est`, `qui` …) iese: cărțile vechi de conversație în două limbi, citatele lungi în franceză.
pub fn g17_franceza(p: &str) -> bool {
    let w: Vec<String> = p.split_whitespace().map(|x| x.trim_matches(|c: char| !c.is_alphabetic()).to_lowercase()).filter(|x| !x.is_empty()).collect();
    if w.len() < 15 { return false; }
    let f = w.iter().filter(|x| FRANCEZE.contains(&x.as_str())).count();
    f * 100 >= w.len() * 12
}

/// O carte întreagă → paragrafele păstrate (fără G9, care se face peste toate cărțile, în program).
pub fn carte(text: &str) -> (Vec<String>, Num) { carte_cu(text, false) }

/// Ca [`carte`]; `g13_strans` = varianta G13n în locul lui G13.
pub fn carte_cu(text: &str, g13_strans: bool) -> (Vec<String>, Num) { carte_cu2(text, g13_strans, false) }

/// Ca [`carte_cu`]; `g16` = și regula G16 (oprită implicit).
pub fn carte_cu2(text: &str, g13_strans: bool, g16: bool) -> (Vec<String>, Num) { carte_cu3(text, g13_strans, g16, false) }

/// Ca [`carte_cu2`]; `g17` = și regula G17 (oprită implicit).
pub fn carte_cu3(text: &str, g13_strans: bool, g16: bool, g17: bool) -> (Vec<String>, Num) {
    let mut n = Num::default();
    let r = match corp(text) { Some(r) => r, None => { n.fara_semne = 1; return (Vec::new(), n); } };
    let mut tot = r.join("\n");
    // G0b: ghilimelele fișierelor foarte vechi (``…'') → "
    if tot.contains("``") {
        n.g0_ghilimele_vechi = tot.matches("``").count();
        tot = tot.replace("``", "\"").replace("''", "\"");
    }
    let (tot, il) = scoate_ilustratii(&tot);
    n.g7_ilustratii = il;
    let (tot, sn) = note_margine(&tot);
    n.g7g_note_margine = sn;
    let mut out = Vec::new();
    let mut in_nota_voluntar = false;
    // `ultim_pus`: paragraful de dinainte a intrat chiar acum (pentru G12)
    let mut ultim_pus = false;
    let mut in_indice = false;
    let mut fr_cuv = 0usize;
    for b in tot.split("\n\n") {
        if b.trim().is_empty() { continue; }
        let t = b.trim();
        let scos_desen = t == "\u{1}" || (!in_nota_voluntar && !e_voluntari(b) && !e_despartitor(b) && (e_tabel(b) || e_cuprins(b)));
        if scos_desen && ultim_pus && out.last().map(|p: &String| anunta(p)).unwrap_or(false) {
            out.pop(); n.g12_anunta_desen += 1;
        }
        ultim_pus = false;
        if t == "\u{1}" { continue; }
        n.blocuri += 1;
        if in_indice { n.g8c_indice_final += 1; continue; }
        if titlu_indice(b) { in_indice = true; n.g8c_indice_final += 1; continue; }
        // nota transcriitorului între paranteze, pe mai multe blocuri
        if in_nota_voluntar { n.g2_voluntari += 1; if t.ends_with(']') { in_nota_voluntar = false; } continue; }
        if e_voluntari(b) {
            n.g2_voluntari += 1;
            if t.starts_with('[') && !t.ends_with(']') { in_nota_voluntar = true; }
            continue;
        }
        if e_despartitor(b) { n.g6_despartitoare += 1; continue; }
        if e_tabel(b) { n.g4_tabele += 1; continue; }
        if e_cuprins(b) { n.g8_cuprins_index += 1; continue; }
        if g17 && g17_lista(b) { n.g17_liste += 1; continue; }
        let b2 = match nota(b) { Some(x) => { n.g7_note += 1; x } None => String::from(b) };
        let (b3, sn) = scoate_semne_nota(&b2);
        n.g7_semne_nota += sn;
        let (b3, sp) = scoate_semne_pagina(&b3);
        n.g14_semne_pagina += sp;
        let b4 = scoate_inclinat(&b3);
        let (p, vers) = lipeste(&b4);
        let p = if g17 { let (q, k) = g17_marcaj(&p); n.g17_marcaj += k; let (q, k) = g17_pagini(&q); n.g14_semne_pagina += k; String::from(q.trim()) } else { p };
        let p = paranteze_rupte(&p);
        if transliterare(&p) { n.g7e_transliterari += 1; continue; }
        if vers { n.g3_versuri += 1; }
        if !p.is_empty() && (if g13_strans { trimite_la_desen_strans(&p) } else { trimite_la_desen(&p) }) { n.g13_trimite_la_desen += 1; continue; }
        if !p.is_empty() && scurt_fara_text(&p) { n.g15_scurte += 1; continue; }
        if g16 && !p.is_empty() && g16_rest(&p) { n.g16_resturi += 1; continue; }
        if g17 && !p.is_empty() && g17_voluntar(&p) { n.g17_voluntari += 1; continue; }
        if g17 && !p.is_empty() && g17_trimitere(&p) { n.g17_trimiteri += 1; continue; }
        if g17 && !p.is_empty() && g17_franceza(&p) { n.g17_franceza += 1; fr_cuv += cuvinte(&p); continue; }
        if !p.is_empty() { out.push(p); ultim_pus = true; }
    }
    if g17 {
        // G17g pe carte: dacă paragrafele franceze au cel puțin un sfert din cuvinte, cartea e în două limbi și iese întreagă
        let ramase: usize = out.iter().map(|p| cuvinte(p)).sum();
        if fr_cuv > 0 && fr_cuv * 4 >= fr_cuv + ramase { n.g17_carti_franceza = 1; return (Vec::new(), n); }
        let (o, k) = g17_reclame(out); n.g17_reclame = k; return (o, n);
    }
    (out, n)
}

/// Ghilimelele JSON pentru un șir.
pub fn json_sir(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"),
            '\r' => o.push_str("\\r"), '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => o.push_str(&alloc::format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
