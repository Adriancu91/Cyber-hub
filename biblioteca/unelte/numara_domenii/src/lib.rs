//! `numara_domenii`: câte articole și câte cuvinte are Wikipedia RO pe fiecare domeniu al comenzii C-219
//! (româna de calitate pe domenii), din rafturile pasului B2 (`raft` din `e25-pachete`, fișierul `rafturi.tsv`).
//! Rețeta: `biblioteca/retete/wikipedia-ro-domenii/RETETA.md`. Doar numără: nu scrie niciun text și nu alege nimic.
//!
//! Regulile (aceleași la fiecare rulare; primul motiv găsit câștigă, pe articol):
//! 1. `AFARA_AUTOMAT` — raftul sau semnul `AFARA-automat` (articol făcut de un program, Î13): afară de peste tot;
//! 2. `IN_VIATA` — semnul `SEMN-in-viata` (articol despre un om în viață): afară de peste tot (date despre oameni);
//! 3. `PREA_SCURT` — textul desfăcut are sub 300 de caractere (același prag ca `wiki_nou`);
//! 4. `FARA_DOMENIU` — niciunul dintre rafturile articolului nu e în fișierul de domenii;
//! 5. altfel articolul se numără la **fiecare** domeniu al rafturilor lui (o dată pe domeniu) și **o singură dată** la
//!    total („reuniunea”); lângă fiecare număr: câte sunt și în W2 (id-ul în `w2_id_titlu.tsv`) și câte sunt noi, și
//!    câte sunt cioturi (sub 100 de cuvinte; se numără, nu se scot). Domeniile al căror nume începe cu `Dx-` (rafturi
//!    apropiate, numărate doar ca să se vadă) **nu** intră în total; un articol doar pe `Dx-` e numărat la `DOAR_DX`.
//! 6. (0.2.0, doar dacă se dau `--categorii` și `--calitate`) **semnul de calitate dat de oameni:** articolele numărate
//!    la regula 5 care au una din categoriile listei (de ex. „Articole de calitate”, „Articole bune”, puse de comunitate
//!    după o votare) se numără și separat, pe domeniu (`calitate`, `cuvinte_calitate`). Nu scoate și nu alege nimic.
//! 7. (0.3.0, doar cu `--proba-saminta`) **proba la întâmplare pentru citit** (rețeta §8): în fiecare grup cerut
//!    (un domeniu, doar cioturile lui, sau `TOTAL` = reuniunea fără `Dx-`) se iau cele `n` articole numărate la regula 5 cu **rangul cel mai mic**, unde
//!    rangul = SHA-256(`sămânța⇥id`) în hex. Alegerea nu depinde de ordinea din fișier și oricine o poate reface din
//!    sămânță și id-uri. Nu schimbă nicio numărătoare.
//! 2b. (0.4.0, doar cu `--in-viata-nasteri` și `--categorii`; după proba Î88: 6 din 30 de biografii D08 erau despre oameni în
//!    viață fără semnul `SEMN-in-viata`) **om care poate fi în viață**, pe articolele care ar ajunge la regula 5: nicio
//!    categorie „Decese …”, iar anul nașterii — din categoria „Nașteri în AAAA” sau, fără ea, din paranteza „(n. …)” a primului
//!    paragraf — e `AN_IN_VIATA` (1926) sau după, și paranteza nu are „d.” / „†” → numărat la `IN_VIATA` (afară de peste tot) și
//!    separat la `in_viata_nascut`, pe domeniu. Fără opțiune, numerele sunt cele de până acum, la octet.
//! Cuvinte = bucăți despărțite de spații albe (`char::is_whitespace`), ca în celelalte rețete.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;
pub mod sha;
pub use sha::sha256_hex;

/// Pragul de caractere sub care un text e `PREA_SCURT` (regula 3).
pub const MINIM_CARACTERE: usize = 300;
/// Sub atâtea cuvinte un articol e „ciot” (numărat separat, nu scos).
pub const CIOT_CUVINTE: u64 = 100;

/// Fișierul de domenii: `raft⇥domeniu`, câte unul pe rând; `#` = comentariu; rânduri goale ignorate.
pub fn citeste_domenii(t: &str) -> Vec<(String, String)> {
    let mut o = Vec::new();
    for l in t.lines() {
        let l = l.trim_end_matches('\r');
        if l.trim().is_empty() || l.starts_with('#') { continue; }
        let mut p = l.split('\t');
        if let (Some(r), Some(d)) = (p.next(), p.next()) {
            let (r, d) = (r.trim(), d.trim());
            if !r.is_empty() && !d.is_empty() { o.push((String::from(r), String::from(d))); }
        }
    }
    o
}

/// Lista ordonată a domeniilor (în ordinea primei apariții în fișier).
pub fn nume_domenii(dom: &[(String, String)]) -> Vec<String> {
    let mut o: Vec<String> = Vec::new();
    for (_, d) in dom { if !o.iter().any(|x| x == d) { o.push(d.clone()); } }
    o
}

/// Un rând din `rafturi.tsv`: `id⇥titlu⇥raft1,raft2⇥semn1,semn2` (coloana a patra poate lipsi).
pub struct RandRaft { pub id: String, pub rafturi: Vec<String>, pub semne: Vec<String> }

pub fn rand_raft(l: &str) -> Option<RandRaft> {
    let l = l.trim_end_matches('\r');
    let mut p = l.split('\t');
    let id = p.next()?.trim();
    if id.is_empty() { return None; }
    let _titlu = p.next()?;
    let lista = |s: Option<&str>| -> Vec<String> {
        s.unwrap_or("").split(',').map(|x| x.trim()).filter(|x| !x.is_empty()).map(String::from).collect()
    };
    let rafturi = lista(p.next());
    let semne = lista(p.next());
    Some(RandRaft { id: String::from(id), rafturi, semne })
}

/// Motivul de scoatere (regulile 1–4) sau lista indicilor de domeniu (regula 5) pentru un articol.
#[derive(Debug, PartialEq, Eq, Clone)]
pub enum Loc { AfaraAutomat, InViata, PreaScurt, FaraDomeniu, Domenii(Vec<usize>) }

pub fn loc(r: &RandRaft, caractere: usize, dom: &[(String, String)], nume: &[String]) -> Loc {
    let are = |x: &str| r.rafturi.iter().any(|y| y == x) || r.semne.iter().any(|y| y == x);
    if are("AFARA-automat") { return Loc::AfaraAutomat; }
    if are("SEMN-in-viata") { return Loc::InViata; }
    if caractere < MINIM_CARACTERE { return Loc::PreaScurt; }
    let mut d: Vec<usize> = Vec::new();
    for raft in &r.rafturi {
        for (rr, dd) in dom {
            if rr == raft {
                if let Some(i) = nume.iter().position(|n| n == dd) { if !d.contains(&i) { d.push(i); } }
            }
        }
    }
    if d.is_empty() { return Loc::FaraDomeniu; }
    d.sort_unstable();
    Loc::Domenii(d)
}

/// Cuvintele unui text (bucăți despărțite de spații albe).
pub fn cuvinte(t: &str) -> u64 { t.split(char::is_whitespace).filter(|w| !w.is_empty()).count() as u64 }

/// O valoare JSON de pe primul nivel al unui rând: șir, listă de șiruri sau altceva (număr, `true`…, ca text).
#[derive(Debug, PartialEq, Eq, Clone)]
pub enum Val { Sir(String), Lista(Vec<String>), Alt(String) }

/// Câmpurile de pe primul nivel ale unui rând JSONL (`{"id": "...", "title": "...", "text": "...", "categorii": [...]}`),
/// cu șirurile decodate după standardul JSON (RFC 8259: `\"` `\\` `\/` `\b` `\f` `\n` `\r` `\t` `\uXXXX`, perechi
/// surogat). Listele pot avea doar șiruri. `None` dacă rândul nu e un astfel de obiect.
pub fn campuri(l: &str) -> Option<Vec<(String, Val)>> {
    let b = l.as_bytes();
    let mut i = sari(b, 0);
    if b.get(i) != Some(&b'{') { return None; }
    i += 1;
    let mut o = Vec::new();
    loop {
        i = sari(b, i);
        match b.get(i) { Some(b'}') => break, Some(b',') => { i += 1; continue; } Some(b'"') => {}, _ => return None }
        let (cheie, j) = sir(l, i)?;
        i = sari(b, j);
        if b.get(i) != Some(&b':') { return None; }
        i = sari(b, i + 1);
        let (val, j) = match b.get(i) {
            Some(b'"') => { let (v, j) = sir(l, i)?; (Val::Sir(v), j) }
            Some(b'[') => {
                let mut v = Vec::new();
                let mut k = i + 1;
                loop {
                    k = sari(b, k);
                    match b.get(k) {
                        Some(b']') => { k += 1; break }
                        Some(b',') => { k += 1; }
                        Some(b'"') => { let (x, kk) = sir(l, k)?; v.push(x); k = kk; }
                        _ => return None,
                    }
                }
                (Val::Lista(v), k)
            }
            _ => {
                let mut k = i;
                while k < b.len() && !matches!(b[k], b',' | b'}' | b' ' | b'\t' | b'\n' | b'\r') { k += 1; }
                if k == i { return None; }
                (Val::Alt(String::from(&l[i..k])), k)
            }
        };
        i = j;
        o.push((cheie, val));
    }
    Some(o)
}

fn camp_text(c: &[(String, Val)], n: &str) -> Option<String> {
    c.iter().find(|(k, _)| k == n).and_then(|(_, v)| match v { Val::Sir(s) | Val::Alt(s) => Some(s.clone()), _ => None })
}

/// `id` și `text` dintr-un rând al lui `articole.jsonl`; `id` poate fi și număr.
pub fn id_si_text(l: &str) -> Option<(String, String)> {
    let c = campuri(l)?;
    Some((camp_text(&c, "id")?, camp_text(&c, "text")?))
}

/// `id` și toate categoriile (`categorii` + `din_formate`) dintr-un rând al lui `categorii.jsonl`; `_` → spațiu.
pub fn id_si_categorii(l: &str) -> Option<(String, Vec<String>)> {
    let c = campuri(l)?;
    let id = camp_text(&c, "id")?;
    let mut v = Vec::new();
    for (k, x) in &c {
        if k == "categorii" || k == "din_formate" {
            if let Val::Lista(xs) = x { for s in xs { v.push(s.replace('_', " ")); } }
        }
    }
    Some((id, v))
}

/// Semnul de calitate dat de oameni (regula 6): articolul are una din categoriile din listă (comparate cu `_` → spațiu).
pub fn are_calitate(cat: &[String], lista: &[String]) -> bool {
    cat.iter().any(|c| lista.iter().any(|x| x.replace('_', " ") == *c))
}

fn sari(b: &[u8], mut i: usize) -> usize { while i < b.len() && matches!(b[i], b' ' | b'\t' | b'\n' | b'\r') { i += 1; } i }

fn hex4(s: &str) -> Option<u32> { if s.len() < 4 { return None; } u32::from_str_radix(s.get(..4)?, 16).ok() }

/// Un șir JSON care începe la `i` (pe ghilimele); întoarce șirul decodat și poziția de după ghilimeaua de închidere.
fn sir(l: &str, i: usize) -> Option<(String, usize)> {
    let mut o = String::new();
    let mut r = l.get(i + 1..)?;
    let mut poz = i + 1;
    loop {
        let k = r.find(|c| c == '"' || c == '\\')?;
        o.push_str(&r[..k]);
        let c = r.as_bytes()[k];
        if c == b'"' { return Some((o, poz + k + 1)); }
        let e = *r.as_bytes().get(k + 1)?;
        let mut lung = 2;
        match e {
            b'"' => o.push('"'), b'\\' => o.push('\\'), b'/' => o.push('/'), b'b' => o.push('\u{8}'),
            b'f' => o.push('\u{c}'), b'n' => o.push('\n'), b'r' => o.push('\r'), b't' => o.push('\t'),
            b'u' => {
                let a = hex4(r.get(k + 2..)?)?;
                lung = 6;
                if (0xD800..0xDC00).contains(&a) && r.get(k + 6..k + 8) == Some("\\u") {
                    let z = hex4(r.get(k + 8..)?)?;
                    if (0xDC00..0xE000).contains(&z) {
                        o.push(char::from_u32(0x10000 + ((a - 0xD800) << 10) + (z - 0xDC00)).unwrap_or('\u{FFFD}'));
                        lung = 12;
                    } else { o.push('\u{FFFD}'); }
                } else { o.push(char::from_u32(a).unwrap_or('\u{FFFD}')); }
            }
            _ => return None,
        }
        r = &r[k + lung..];
        poz += k + lung;
    }
}

/// Anul de la care un om născut, fără semn de moarte, poate fi în viață (regula 2b; cei 100 de ani de la §8e).
pub const AN_IN_VIATA: u32 = 1926;

/// Din categoriile unui articol (regula 2b): cel mai mare an din „Nașteri în AAAA” și dacă are o categorie „Decese …”.
pub fn semne_nastere(cat: &[String]) -> (Option<u32>, bool) {
    let mut an: Option<u32> = None;
    let mut decese = false;
    for c in cat {
        let c = c.trim();
        if c.starts_with("Decese") { decese = true; }
        if let Some(r) = c.strip_prefix("Nașteri în ") {
            if (3..=4).contains(&r.len()) && r.bytes().all(|b| b.is_ascii_digit()) {
                if let Ok(a) = r.parse::<u32>() { an = Some(an.map_or(a, |x: u32| x.max(a))); }
            }
        }
    }
    (an, decese)
}

/// Din primul rând nevid al textului (regula 2b): paranteza care începe cu „(n.”: primul an de 4 cifre din ea și dacă are
/// semnul morții („d.” ca vorbă, sau „†”). `None` dacă rândul n-are o asemenea paranteză.
pub fn nastere_din_text(text: &str) -> Option<(Option<u32>, bool)> {
    let r = text.split('\n').map(|x| x.trim()).find(|x| !x.is_empty())?;
    let i = r.find("(n.")?;
    let p = &r[i + 1..];
    let sf = p.find(')').unwrap_or(p.len());
    let p = &p[..sf];
    let mut an = None;
    for w in p.split(|c: char| !c.is_ascii_digit()) {
        if w.len() == 4 { an = w.parse::<u32>().ok(); break; }
    }
    let b = p.as_bytes();
    let mut moarte = p.contains('†');
    for (k, _) in p.match_indices("d.") {
        let inainte = if k == 0 { b' ' } else { b[k - 1] };
        if matches!(inainte, b' ' | b';' | b',' | b'(') || p[..k].ends_with('–') || p[..k].ends_with('—') { moarte = true; }
    }
    Some((an, moarte))
}

/// Regula 2b: articolul poate fi despre un om în viață (vezi capul fișierului).
pub fn poate_in_viata(cat: (Option<u32>, bool), text: &str) -> bool {
    let (an_cat, decese) = cat;
    if decese { return false; }
    let din_text = nastere_din_text(text);
    if din_text.map(|x| x.1).unwrap_or(false) { return false; }
    let an = an_cat.or_else(|| din_text.and_then(|x| x.0));
    matches!(an, Some(a) if a >= AN_IN_VIATA)
}

/// Numerele unui domeniu (sau ale totalului).
#[derive(Default, Clone, Debug, PartialEq, Eq)]
pub struct Numere { pub articole: u64, pub cuvinte: u64, pub articole_w2: u64, pub cuvinte_w2: u64, pub cioturi: u64, pub cuvinte_cioturi: u64, pub calitate: u64, pub cuvinte_calitate: u64 }

impl Numere {
    pub fn adauga(&mut self, cuv: u64, in_w2: bool, calit: bool) {
        self.articole += 1; self.cuvinte += cuv;
        if calit { self.calitate += 1; self.cuvinte_calitate += cuv; }
        if in_w2 { self.articole_w2 += 1; self.cuvinte_w2 += cuv; }
        if cuv < CIOT_CUVINTE { self.cioturi += 1; self.cuvinte_cioturi += cuv; }
    }
    pub fn json(&self) -> String {
        alloc::format!("{{\"articole\": {}, \"cuvinte\": {}, \"articole_w2\": {}, \"cuvinte_w2\": {}, \"articole_noi\": {}, \"cuvinte_noi\": {}, \"cioturi\": {}, \"cuvinte_cioturi\": {}, \"calitate\": {}, \"cuvinte_calitate\": {}}}",
            self.articole, self.cuvinte, self.articole_w2, self.cuvinte_w2, self.articole - self.articole_w2, self.cuvinte - self.cuvinte_w2, self.cioturi, self.cuvinte_cioturi, self.calitate, self.cuvinte_calitate)
    }
}

/// Socoteala întreagă: un `Numere` pe domeniu, totalul (reuniunea) și motivele de scoatere.
#[derive(Default, Clone, Debug)]
pub struct Socoteala {
    pub pe_domeniu: Vec<Numere>, pub total: Numere,
    pub afara_automat: u64, pub in_viata: u64, pub prea_scurt: u64, pub fara_domeniu: u64,
    pub fara_rand_raft: u64, pub randuri_stricate: u64, pub citite: u64, pub doar_dx: u64,
    pub la_total: Vec<bool>,
}

impl Socoteala {
    pub fn noua(nume: &[String]) -> Self {
        Socoteala { pe_domeniu: alloc::vec![Numere::default(); nume.len()], la_total: nume.iter().map(|n| !n.starts_with("Dx-")).collect(), ..Default::default() }
    }
    pub fn pune(&mut self, l: &Loc, cuv: u64, in_w2: bool, calit: bool) {
        match l {
            Loc::AfaraAutomat => self.afara_automat += 1,
            Loc::InViata => self.in_viata += 1,
            Loc::PreaScurt => self.prea_scurt += 1,
            Loc::FaraDomeniu => self.fara_domeniu += 1,
            Loc::Domenii(d) => {
                for &i in d { self.pe_domeniu[i].adauga(cuv, in_w2, calit); }
                if d.iter().any(|&i| self.la_total[i]) { self.total.adauga(cuv, in_w2, calit); } else { self.doar_dx += 1; }
            }
        }
    }
    pub fn json(&self, nume: &[String], antet: &str) -> String {
        let mut o = String::from("{\n");
        o.push_str(antet);
        o.push_str(&alloc::format!("  \"citite\": {},\n  \"randuri_stricate\": {},\n  \"fara_rand_raft\": {},\n  \"AFARA_AUTOMAT\": {},\n  \"IN_VIATA\": {},\n  \"PREA_SCURT\": {},\n  \"FARA_DOMENIU\": {},\n  \"DOAR_DX\": {},\n  \"pe_domeniu\": {{\n",
            self.citite, self.randuri_stricate, self.fara_rand_raft, self.afara_automat, self.in_viata, self.prea_scurt, self.fara_domeniu, self.doar_dx));
        for (i, n) in nume.iter().enumerate() {
            o.push_str(&alloc::format!("    \"{}\": {}{}\n", n, self.pe_domeniu[i].json(), if i + 1 < nume.len() { "," } else { "" }));
        }
        o.push_str(&alloc::format!("  }},\n  \"total_reuniune\": {}\n}}\n", self.total.json()));
        o
    }
}

// ------------------------------------------------------------------------------------------------ proba (0.3.0)

/// Un grup al probei: indicele domeniului și dacă se iau doar cioturile lui (sub `CIOT_CUVINTE` cuvinte).
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Grup { pub nume: String, pub domenii: Vec<usize>, pub doar_cioturi: bool }

/// `D04-...:ciot`, `D08-biografii` sau `TOTAL` (orice domeniu care intră în total, adică fără `Dx-`) → grupul;
/// `None` dacă domeniul nu e în fișierul de domenii.
pub fn grup(spec: &str, nume: &[String]) -> Option<Grup> {
    let (d, ciot) = match spec.strip_suffix(":ciot") { Some(d) => (d, true), None => (spec, false) };
    let domenii: Vec<usize> = if d == "TOTAL" {
        (0..nume.len()).filter(|&i| !nume[i].starts_with("Dx-")).collect()
    } else {
        alloc::vec![nume.iter().position(|n| n == d)?]
    };
    Some(Grup { nume: String::from(spec), domenii, doar_cioturi: ciot })
}

/// Rangul unui articol în probă: SHA-256(`sămânța⇥id`), 64 de cifre hex (comparate ca șiruri = ca numere).
pub fn rang(saminta: &str, id: &str) -> String {
    let mut b = String::from(saminta);
    b.push('\t');
    b.push_str(id);
    sha256_hex(b.as_bytes())
}

/// Un articol ales: rangul, id-ul, cuvintele, dacă e în W2, dacă are semnul de calitate, SHA-256 al textului, textul.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Ales { pub rang: String, pub id: String, pub cuvinte: u64, pub w2: bool, pub calitate: bool, pub sha256: String, pub text: String }

/// Proba: pentru fiecare grup, cele `n` articole cu rangul cel mai mic și câte articole avea grupul în total.
#[derive(Debug, Clone)]
pub struct Proba { pub n: usize, pub grupe: Vec<Grup>, pub alese: Vec<Vec<Ales>>, pub din: Vec<u64> }

impl Proba {
    pub fn noua(n: usize, grupe: Vec<Grup>) -> Self {
        let k = grupe.len();
        Proba { n, grupe, alese: alloc::vec![Vec::new(); k], din: alloc::vec![0; k] }
    }
    /// Se cheamă pentru fiecare articol; ține doar ce intră în probă (textul doar pentru cele ținute).
    pub fn pune(&mut self, saminta: &str, l: &Loc, id: &str, text: &str, cuv: u64, w2: bool, calit: bool) {
        let Loc::Domenii(d) = l else { return };
        let mut r: Option<String> = None;
        for (gi, g) in self.grupe.iter().enumerate() {
            if !g.domenii.iter().any(|x| d.contains(x)) || (g.doar_cioturi && cuv >= CIOT_CUVINTE) { continue; }
            self.din[gi] += 1;
            let rr = r.get_or_insert_with(|| rang(saminta, id)).clone();
            let v = &mut self.alese[gi];
            if v.len() >= self.n && v.last().map(|x| x.rang <= rr).unwrap_or(false) { continue; }
            let poz = v.iter().position(|x| x.rang > rr).unwrap_or(v.len());
            v.insert(poz, Ales { rang: rr, id: String::from(id), cuvinte: cuv, w2, calitate: calit, sha256: sha256_hex(text.as_bytes()), text: String::from(text) });
            if v.len() > self.n { v.pop(); }
        }
    }
    /// `proba_ids.tsv` (pentru hub: fără text, fără titlu): `grup⇥nr⇥id⇥cuvinte⇥w2⇥calitate⇥sha256_text`.
    pub fn tsv(&self, saminta: &str) -> String {
        let mut o = alloc::format!("# proba numara_domenii, samanta {}, n {}\n", saminta, self.n);
        for (gi, g) in self.grupe.iter().enumerate() {
            o.push_str(&alloc::format!("# grup {}: {} alese din {}\n", g.nume, self.alese[gi].len(), self.din[gi]));
        }
        o.push_str("grup\tnr\tid\tcuvinte\tw2\tcalitate\tsha256_text\n");
        for (gi, g) in self.grupe.iter().enumerate() {
            for (k, a) in self.alese[gi].iter().enumerate() {
                o.push_str(&alloc::format!("{}\t{}\t{}\t{}\t{}\t{}\t{}\n", g.nume, k + 1, a.id, a.cuvinte, a.w2 as u8, a.calitate as u8, a.sha256));
            }
        }
        o
    }
    /// `proba.jsonl` (rămâne pe TUF, lângă date): un rând pe articol ales, cu textul, pentru cititor.
    pub fn jsonl(&self) -> String {
        let mut o = String::new();
        for (gi, g) in self.grupe.iter().enumerate() {
            for (k, a) in self.alese[gi].iter().enumerate() {
                o.push_str(&alloc::format!("{{\"grup\": {}, \"nr\": {}, \"id\": {}, \"cuvinte\": {}, \"w2\": {}, \"calitate\": {}, \"sha256\": \"{}\", \"text\": {}}}\n",
                    json_sir(&g.nume), k + 1, json_sir(&a.id), a.cuvinte, a.w2, a.calitate, a.sha256, json_sir(&a.text)));
            }
        }
        o
    }
}

/// Un șir scris ca JSON (RFC 8259): ghilimele, `\\`, caracterele de control ca `\n` `\t` sau `\u00XX`.
pub fn json_sir(s: &str) -> String {
    let mut o = String::with_capacity(s.len() + 2);
    o.push('"');
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"), '\r' => o.push_str("\\r"), '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => o.push_str(&alloc::format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
