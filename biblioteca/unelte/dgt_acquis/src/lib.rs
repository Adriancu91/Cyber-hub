//! `dgt_acquis`: actele UE în română din DGT-Acquis, pachetul „paragraph level in column-file format” (`biblioteca/rafturi/legi.md`
//! §10; Î9, Î55). Pagina sursei: un fișier pe limbă, un paragraf pe rând, rândul gol unde limba lipsește; `data.a1.txt` dă pe
//! fiecare rând numele fișierului de unde vine paragraful. Programul nu schimbă niciun cuvânt: doar reface documentele și
//! alege, după regulile scrise, primul motiv câștigă:
//! - DA0: cele două coloane au același număr de rânduri (altfel eroare, nu se scrie nimic pe jumătate);
//! - DA1: un document = rândurile la rând cu același nume în `a1`; un nume care revine după altul se numără (`reluate`) și dă
//!   un document separat, cu `~2`, `~3` … după nume;
//! - DA2: rândurile românești goale (doar spații) nu intră; un document fără niciun rând românesc nu se scrie (`fara_ro`);
//! - DA3: `SCURT` — sub `MIN_CUVINTE` cuvinte;
//! - DA4: `PERSOANE` (doar cu opțiunea) — actul are un tipar de listă de persoane (`TIPARE_PERSOANE`), căutat după litere mici
//!   și cu „ş ţ” (sedilă) aduse la „ș ț” (virgulă) doar pentru căutare.
//!
//! Din 0.2.0 (după prima rulare pe date, 27 dec 2026; Î55 (3 a)–(3 c), aprobate de centru 27 dec 07:06), tot primul motiv câștigă,
//! în ordinea: `SERIE`, `CUPRINS`, `SCURT`, `PERSOANE`, `NU_E_PROZA_RO`, `DUBLURA`:
//! - DA5: `SERIE` (doar cu `--serii`) — seria din nume (`l`, `c`, `ce`, `ca`: partea dinaintea primei liniuțe) nu e în listă;
//! - DA6: `CUPRINS` — numele se termină în `-toc` (cuprinsul unui număr al Jurnalului Oficial, nu un act);
//! - DA7: `NU_E_PROZA_RO` — sub 12 % din cuvinte sunt din `CUVINTE_LEGATURA` (cuvinte tăiate doar la spații, litere mici, ş ţ → ș ț):
//!   acte lăsate în altă limbă sau doar liste și tabele (nume de specii, coduri vamale); pragul ales după numărătoarea din 27 dec;
//! - DA8: `DUBLURA` — același text, octet cu octet, ca un document scris mai înainte (amprenta FNV-1a pe 64 de biți a textului).
//!
//! Și o îndreptare de așezare, înaintea motivelor (singura care atinge textul; niciun cuvânt nu se pierde):
//! - DA9: `TITLU_DUBLU` — primul paragraf e titlul întreg al actului, repetat apoi pe 1–8 rânduri („Regulamentul … al Comisiei” /
//!   „din …” / „privind …”). Dacă primul paragraf, cu spațiile strânse (și cel neîntrerupt U+00A0) și cu litere mici, e la fel cu
//!   următoarele 1–8 paragrafe lipite cu un spațiu, primul paragraf se scoate. Titlul rămâne o dată, în forma de pe rânduri.
//! - DA10: `LIPIT` — titlul unui articol lipit de primul cuvânt al textului („Intrarea în vigoarePrezentul regulament…”,
//!   „DefinițiiÎn sensul…”): unde 3 litere mici românești (a–z, ă â î ș ț ş ţ) sunt urmate direct de un cuvânt din lista de
//!   începuturi (o majusculă și numai litere mici, apoi un spațiu sau sfârșitul paragrafului), se pune un capăt de paragraf
//!   între ele. Lista = `INCEPUTURI` + cuvintele care deschid cel puțin `PRAG_INCEPUT` paragrafe în documentele rulării (prima
//!   trecere, după DA9, în seriile alese). Numele de firme lipite („…Chrysler”) nu deschid paragrafe și rămân. Nicio literă nu
//!   se schimbă.
//! - DA11: `FORMULE_ALTE_LIMBI` — la acordurile încheiate de UE, formula de încheiere și de semnare („Întocmit la Bruxelles…”,
//!   „Pentru Comunitatea Europeană”) e scrisă în toate cele 20–23 de limbi una sub alta. Un paragraf iese dacă: are cel mult
//!   `MAX_CUV_FORMULA` cuvinte, nu are nicio literă ă â î ș ț ş ţ (mare sau mică) și niciun cuvânt din `CUVINTE_RO`, iar în cele
//!   `FEREASTRA` paragrafe dinainte și de după (el inclus) sunt cel puțin `MIN_FORMULE` paragrafe la fel de scurte, fără
//!   românește, care conțin un semn din `SEMNE_FORMULA`. Rândurile românești ale formulei rămân.
//! - DA12: `VIRGULA` — literele cu sedilă ş ţ Ş Ţ devin ș ț Ș Ț (aceeași literă, codarea corectă; sursa le amestecă). Prima
//!   îndreptare, înaintea tuturor celorlalte.
//! - DA13: `APROAPE_DUBLURA` (motiv, după `DUBLURA`) — același act-șablon publicat iar și iar, cu alte cifre și alte date („de
//!   stabilire a valorilor forfetare de import…”): cheia = paragrafele fără ultimele două (semnătura; doar dacă sunt peste 4),
//!   cuvânt cu cuvânt, fără cifre și fără numele lunilor; a doua apariție a aceleiași chei iese. Prima rămâne.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub const VERSIUNE: &str = "dgt_acquis 0.2.0";
/// DA7: cuvintele de legătură ale românei (aceeași listă în martor).
pub const CUVINTE_LEGATURA: [&str; 22] = [
    "și", "de", "la", "în", "a", "al", "ale", "din", "cu", "pentru", "privind", "sau", "care", "este", "se", "prin", "pe",
    "sunt", "nu", "fi", "o", "un",
];
/// DA7: pragul, în procente.
pub const PRAG_PROZA: usize = 12;

/// Seria și anul din nume (`l-2007-129-01003702` → `("l", 2007)`); anul 0 dacă nu se poate citi.
pub fn serie_an(id: &str) -> (&str, u32) {
    let mut p = id.split('-');
    let s = p.next().unwrap_or("");
    let a = p.next().and_then(|x| x.parse().ok()).unwrap_or(0);
    (s, a)
}

/// DA7: e proză românească? (cel puțin `PRAG_PROZA` % cuvinte de legătură)
pub fn e_proza_ro(text: &str) -> bool {
    let c = pentru_cautare(text);
    let (mut n, mut l) = (0usize, 0usize);
    for w in c.split_whitespace() {
        n += 1;
        if CUVINTE_LEGATURA.contains(&w) {
            l += 1;
        }
    }
    n > 0 && l * 100 >= PRAG_PROZA * n
}

/// DA10: cuvintele cu care începe de obicei textul unui articol (numărate pe date, 27 dec 2026); intră mereu în listă.
pub const INCEPUTURI: [&str; 10] = [
    "Prezentul", "Prezenta", "Prezentele", "În", "Statele", "Regulamentul", "Decizia", "Directiva", "Comisia", "Consiliul",
];
/// DA10: un cuvânt intră în lista de începuturi dacă deschide cel puțin atâtea paragrafe în documentele rulării.
pub const PRAG_INCEPUT: usize = 50;

fn mica_ro(c: char) -> bool {
    c.is_ascii_lowercase() || matches!(c, 'ă' | 'â' | 'î' | 'ș' | 'ț' | 'ş' | 'ţ')
}

fn mare_ro(c: char) -> bool {
    c.is_ascii_uppercase() || matches!(c, 'Ă' | 'Â' | 'Î' | 'Ș' | 'Ț' | 'Ş' | 'Ţ')
}

/// DA10: o majusculă urmată numai de litere mici românești (cel puțin una).
pub fn e_cuvant_titlu(w: &str) -> bool {
    let mut c = w.chars();
    match c.next() {
        Some(x) if mare_ro(x) => {}
        _ => return false,
    }
    let mut n = 0;
    for x in c {
        if !mica_ro(x) {
            return false;
        }
        n += 1;
    }
    n > 0
}

/// DA10, prima trecere: primul cuvânt al paragrafului, dacă e de forma `e_cuvant_titlu`.
pub fn cuvant_de_inceput(par: &str) -> Option<&str> {
    par.split_whitespace().next().filter(|w| e_cuvant_titlu(w))
}

/// DA10: lista de începuturi din numărătoarea primei treceri (sortată, fără dubluri), plus `INCEPUTURI`.
pub fn lista_inceputuri(numarate: &[(String, usize)]) -> Vec<String> {
    let mut v: Vec<String> = numarate.iter().filter(|(_, k)| *k >= PRAG_INCEPUT).map(|(w, _)| w.clone()).collect();
    for w in INCEPUTURI.iter() {
        v.push(String::from(*w));
    }
    v.sort();
    v.dedup();
    v
}

/// DA10: desparte titlurile lipite; `lista` sortată (din `lista_inceputuri`). Întoarce câte capete de paragraf a pus.
pub fn desparte_lipite(p: &mut Vec<String>, lista: &[String]) -> usize {
    let mut n = 0;
    let mut nou: Vec<String> = Vec::with_capacity(p.len());
    for par in p.iter() {
        let c: Vec<(usize, char)> = par.char_indices().collect();
        let mut start = 0usize;
        for i in 3..c.len() {
            if !(mare_ro(c[i].1) && mica_ro(c[i - 3].1) && mica_ro(c[i - 2].1) && mica_ro(c[i - 1].1)) {
                continue;
            }
            let mut j = i + 1;
            while j < c.len() && mica_ro(c[j].1) {
                j += 1;
            }
            if j == i + 1 || (j < c.len() && !c[j].1.is_whitespace()) {
                continue;
            }
            let fin = if j < c.len() { c[j].0 } else { par.len() };
            let w = &par[c[i].0..fin];
            if lista.binary_search_by(|x| x.as_str().cmp(w)).is_ok() {
                nou.push(String::from(&par[start..c[i].0]));
                start = c[i].0;
                n += 1;
            }
        }
        nou.push(String::from(&par[start..]));
    }
    *p = nou;
    n
}

/// DA11: cuvinte care, în formulele de semnare, apar doar în română (nu „la”, „de”, „a”, comune cu alte limbi), plus
/// cuvintele de titlu fără diacritice („Articolul 11”, „Adoptat la…”), ca să nu iasă rândurile românești scurte.
pub const CUVINTE_RO: [&str; 29] = [
    "și", "în", "pentru", "privind", "care", "este", "sunt", "sau", "prin", "din", "ale", "cu", "pe", "unui", "unei", "al",
    "articolul", "adoptat", "adoptată", "stimate", "anexa", "partea", "capitolul", "titlul", "punctul", "tabelul", "nota",
    "apendicele", "domnule",
];
/// DA11: semnele formulelor de încheiere și de semnare în celelalte limbi ale UE (căutate în litere mici).
pub const SEMNE_FORMULA: [&str; 44] = [
    "por la ", "por el ", "за ", "za ", "for the ", "for det ", "for kongeriget", "für die ", "für den ", "für das ", "για ",
    "pour la ", "pour le ", "per la ", "per il ", "voor de ", "voor het ", "w imieniu", "pela ", "pelo ", "thar ceann",
    "għall-", "nimel", "vārdā", "vardu", "részéről", "puolesta", "vägnar", "hecho en ", "udfærdiget i ", "geschehen zu ",
    "done at ", "fait à ", "fatto a ", "gedaan te ", "feito em ", "som skedde i ", "tehty ", "kelt ", "magħmul ",
    "sporządzono w ", "съставено в ", "έγινε στ", "arna dhéanamh",
];
pub const MAX_CUV_FORMULA: usize = 30;
pub const FEREASTRA: usize = 12;
pub const MIN_FORMULE: usize = 10;

fn fara_romana(par: &str) -> bool {
    if par.chars().any(|c| matches!(c, 'ă' | 'â' | 'î' | 'ș' | 'ț' | 'ş' | 'ţ' | 'Ă' | 'Â' | 'Î' | 'Ș' | 'Ț' | 'Ş' | 'Ţ')) {
        return false;
    }
    let c = pentru_cautare(par);
    let mut n = 0;
    for w in c.split_whitespace() {
        n += 1;
        if CUVINTE_RO.contains(&w) {
            return false;
        }
    }
    n > 0 && n <= MAX_CUV_FORMULA
}

/// DA11: scoate formulele în alte limbi; întoarce (paragrafe scoase, cuvinte scoase).
pub fn scoate_formule(p: &mut Vec<String>) -> (usize, usize) {
    let candidat: Vec<bool> = p.iter().map(|x| fara_romana(x)).collect();
    let semn: Vec<bool> = p
        .iter()
        .zip(candidat.iter())
        .map(|(x, c)| {
            *c && {
                let l = pentru_cautare(x);
                SEMNE_FORMULA.iter().any(|s| l.contains(s))
            }
        })
        .collect();
    let mut iese = alloc::vec![false; p.len()];
    for i in 0..p.len() {
        if !candidat[i] {
            continue;
        }
        let a = i.saturating_sub(FEREASTRA);
        let b = (i + FEREASTRA + 1).min(p.len());
        if semn[a..b].iter().filter(|x| **x).count() >= MIN_FORMULE {
            iese[i] = true;
        }
    }
    let (mut np, mut nc) = (0, 0);
    let mut nou = Vec::with_capacity(p.len());
    for (x, e) in p.drain(..).zip(iese.iter()) {
        if *e {
            np += 1;
            nc += cuvinte(&x);
        } else {
            nou.push(x);
        }
    }
    *p = nou;
    (np, nc)
}

fn pentru_titlu(t: &str) -> String {
    let mut o = String::new();
    for w in t.split(|c: char| c.is_whitespace()).filter(|w| !w.is_empty()) {
        if !o.is_empty() {
            o.push(' ');
        }
        o.push_str(w);
    }
    o.to_lowercase()
}

/// DA9: scoate primul paragraf dacă repetă titlul de pe rândurile următoare; întoarce `true` dacă l-a scos.
pub fn scoate_titlu_dublu(p: &mut Vec<String>) -> bool {
    if p.len() < 2 {
        return false;
    }
    let a = pentru_titlu(&p[0]);
    let mut lipit = String::new();
    for k in 1..p.len().min(9) {
        if k > 1 {
            lipit.push(' ');
        }
        lipit.push_str(&p[k]);
        if pentru_titlu(&lipit) == a {
            p.remove(0);
            return true;
        }
    }
    false
}

/// DA12: sedilă → virgulă; întoarce câte litere a schimbat.
pub fn virgula(p: &mut Vec<String>) -> usize {
    let mut n = 0;
    for par in p.iter_mut() {
        if !par.chars().any(|c| matches!(c, 'ş' | 'ţ' | 'Ş' | 'Ţ')) {
            continue;
        }
        let mut o = String::with_capacity(par.len());
        for c in par.chars() {
            o.push(match c {
                'ş' => {
                    n += 1;
                    'ș'
                }
                'ţ' => {
                    n += 1;
                    'ț'
                }
                'Ş' => {
                    n += 1;
                    'Ș'
                }
                'Ţ' => {
                    n += 1;
                    'Ț'
                }
                x => x,
            });
        }
        *par = o;
    }
    n
}

/// DA13: numele lunilor (scoase din cheie).
pub const LUNI: [&str; 12] = [
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august", "septembrie", "octombrie", "noiembrie",
    "decembrie",
];

/// DA13: cheia actului-șablon.
pub fn cheie_sablon(p: &[String]) -> String {
    let n = if p.len() > 4 { p.len() - 2 } else { p.len() };
    let mut k = String::new();
    for (i, par) in p[..n].iter().enumerate() {
        if i > 0 {
            k.push('\n');
        }
        let mut prim = true;
        for t in par.split_whitespace() {
            let t2: String = t.chars().filter(|c| !c.is_ascii_digit()).collect();
            let t3 = t2.trim_matches(|c: char| matches!(c, ',' | '.' | ';' | ':' | '(' | ')'));
            if t2.is_empty() || LUNI.contains(&t3) {
                continue;
            }
            if !prim {
                k.push(' ');
            }
            k.push_str(&t2);
            prim = false;
        }
    }
    k
}

/// DA8: amprenta FNV-1a pe 64 de biți.
pub fn amprenta(t: &str) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    for b in t.as_bytes() {
        h ^= *b as u64;
        h = h.wrapping_mul(0x100000001b3);
    }
    h
}

/// DA5–DA8 împreună cu DA3–DA4, în ordinea scrisă sus. `serii` gol = toate seriile. `vazute` (sortat) primește amprenta
/// textelor care trec, ca a doua apariție să iasă `DUBLURA`.
pub fn motiv_v2(
    id: &str,
    text: &str,
    persoane: bool,
    serii: &[String],
    vazute: &mut Vec<u64>,
) -> Option<(&'static str, Option<&'static str>)> {
    motiv_v3(id, text, None, persoane, serii, vazute, &mut Vec::new())
}

/// Ca `motiv_v2`, plus DA13 când se dă cheia șablonului (`sabloane` sortat primește cheile documentelor care trec).
pub fn motiv_v3(
    id: &str,
    text: &str,
    cheie: Option<&str>,
    persoane: bool,
    serii: &[String],
    vazute: &mut Vec<u64>,
    sabloane: &mut Vec<u64>,
) -> Option<(&'static str, Option<&'static str>)> {
    let (s, _) = serie_an(id);
    if !serii.is_empty() && !serii.iter().any(|x| x.as_str() == s) {
        return Some(("SERIE", None));
    }
    if id.ends_with("-toc") {
        return Some(("CUPRINS", None));
    }
    if let Some(m) = motiv_afara(text, persoane) {
        return Some(m);
    }
    if !e_proza_ro(text) {
        return Some(("NU_E_PROZA_RO", None));
    }
    let h = amprenta(text);
    let iv = match vazute.binary_search(&h) {
        Ok(_) => return Some(("DUBLURA", None)),
        Err(i) => i,
    };
    if let Some(k) = cheie {
        let hk = amprenta(k);
        match sabloane.binary_search(&hk) {
            Ok(_) => return Some(("APROAPE_DUBLURA", None)),
            Err(j) => sabloane.insert(j, hk),
        }
    }
    vazute.insert(iv, h);
    None
}
pub const MIN_CUVINTE: usize = 100;
/// Tiparele DA4 (Î55 (3 b), propunere): sancțiunile dau data și locul nașterii și pașaportul; numirile dau nume.
pub const TIPARE_PERSOANE: [&str; 8] = [
    "data nașterii",
    "data nasterii",
    "locul nașterii",
    "locul nasterii",
    "pașaport",
    "pasaport",
    "privind numirea",
    "de numire a",
];

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

/// Textul pentru căutarea tiparelor (nu se scrie nicăieri): litere mici, `ş ţ` → `ș ț`.
pub fn pentru_cautare(t: &str) -> String {
    let mut o = String::with_capacity(t.len());
    for c in t.chars() {
        for m in c.to_lowercase() {
            o.push(match m {
                'ş' => 'ș',
                'ţ' => 'ț',
                x => x,
            });
        }
    }
    o
}

/// DA3–DA4: motivul pentru care documentul iese (și tiparul găsit, la DA4), sau `None`.
pub fn motiv_afara(text: &str, persoane: bool) -> Option<(&'static str, Option<&'static str>)> {
    if cuvinte(text) < MIN_CUVINTE {
        return Some(("SCURT", None));
    }
    if persoane {
        let c = pentru_cautare(text);
        if let Some(p) = TIPARE_PERSOANE.iter().find(|p| c.contains(**p)) {
            return Some(("PERSOANE", Some(*p)));
        }
    }
    None
}

#[derive(Debug, PartialEq, Eq)]
pub struct Document {
    pub id: String,
    pub paragrafe: Vec<String>,
}

impl Document {
    pub fn text(&self) -> String {
        let mut t = String::new();
        for (i, p) in self.paragrafe.iter().enumerate() {
            if i > 0 {
                t.push('\n');
            }
            t.push_str(p);
        }
        t
    }
}

/// DA1–DA2, pe flux: se dau rândurile pe rând (`a1`, `ro`); întoarce documentul încheiat când se schimbă numele.
#[derive(Default)]
pub struct Grupare {
    /// (numele din `a1`, id-ul scris, paragrafele românești)
    curent: Option<(String, String, Vec<String>)>,
    /// numele deja începute, sortate, cu de câte ori au început (căutare binară)
    vazute: Vec<(String, usize)>,
    pub reluate: usize,
    pub fara_ro: usize,
    pub randuri_goale: usize,
}

impl Grupare {
    fn incheie(&mut self) -> Option<Document> {
        let (_, id, p) = self.curent.take()?;
        if p.is_empty() {
            self.fara_ro += 1;
            None
        } else {
            Some(Document { id, paragrafe: p })
        }
    }

    fn id_nou(&mut self, a1: &str) -> String {
        match self.vazute.binary_search_by(|(v, _)| v.as_str().cmp(a1)) {
            Ok(i) => {
                self.vazute[i].1 += 1;
                self.reluate += 1;
                alloc::format!("{}~{}", a1, self.vazute[i].1)
            }
            Err(i) => {
                self.vazute.insert(i, (String::from(a1), 1));
                String::from(a1)
            }
        }
    }

    pub fn rand(&mut self, a1: &str, ro: &str) -> Option<Document> {
        let a1 = a1.trim_end_matches('\r');
        let ro = ro.trim_end_matches('\r');
        let acelasi = matches!(&self.curent, Some((n, _, _)) if n.as_str() == a1);
        let mut gata = None;
        if !acelasi {
            gata = self.incheie();
            let id = self.id_nou(a1);
            self.curent = Some((String::from(a1), id, Vec::new()));
        }
        if ro.trim().is_empty() {
            self.randuri_goale += 1;
        } else if let Some((_, _, p)) = self.curent.as_mut() {
            p.push(String::from(ro));
        }
        gata
    }

    pub fn sfarsit(&mut self) -> Option<Document> {
        self.incheie()
    }
}
