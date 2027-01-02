//! `perechi_ro`: perechi `Întrebare` / `Răspuns` așezate de un program din text scris de oameni (comanda C-220; Î101, „da”
//! al centrului 2 ian 10:01). Rețeta: `biblioteca/retete/perechi-ro/RETETA.md`. **Răspunsul e mereu textul omului,
//! neschimbat** (doar scoaterile scrise mai jos); întrebarea e replica dinainte (teatru) sau un tipar fix de 2–3 cuvinte în
//! jurul unui nume luat din sursă (definiții, proverbe), numărat separat (`cuvinte_tipar`). Versiunea 0.1 doar număra;
//! **0.2 și scrie perechile** (regulile S1–S4, la sfârșitul fișierului), doar cu `--scrie`; fără opțiunile noi numerele sunt cele din 0.1, la octet (afară de versiune).
//!
//! **Definiții (D1–D6)**, pe un articol desfăcut (`text`) cu titlul lui:
//! - D5 (întâi): titlul începe cu „Listă de” / „Lista ” → `LISTA`; fraza are „se poate referi la” → `DEZAMBIG`; fraza are
//!   gaura desfacerii `[…]` → `GOL`;
//! - D1 fraza = începutul primului rând nevid, până la primul „.” urmat de spațiu și de literă mare (nu după o literă
//!   singură — inițiale — și nu după prescurtările din `PRESCURTARI`); fără asemenea punct, tot rândul, dacă se termină cu „.”;
//! - D2 fraza începe cu titlul fără paranteza de la sfârșit („Fizica (știință)” → „Fizica”), la fel scris, urmat de un semn
//!   care nu e literă sau cifră;
//! - D3 după titlu: cel mult o paranteză `( … )` sau o apoziție `, … ,` de cel mult 12 cuvinte, apoi „este ” sau „sunt ”
//!   (nu „a fost”: biografiile oamenilor morți ies);
//! - D4 fraza are 6–60 de cuvinte și se termină cu „.”;
//! - D6 întrebarea: „Ce este X?” / „Ce sunt X?” (X = titlul fără paranteză); răspunsul = fraza, neschimbată.
//!
//! **Proverbe (P1–P4)**, pe un rând al ieșirii `proverbe` (`pagina`, `text`, `explicatie`):
//! P1 `pagina` = „Proverbe românești”; P2 explicația nu e goală; P3 fără `[…]` în proverb sau în explicație;
//! P4 întrebarea „Ce înseamnă proverbul «P»?” (P = proverbul, fără un singur „.” de la sfârșit); răspunsul = explicația.
//!
//! **Teatru (T1–T7)**, pe textul unei piese (raftul B3, Wikisource RO), rând cu rând:
//! - T1 **rândul de scenă** (`Scena`, `Actul`, `Act `, `Tabloul`, `Partea `, `Aceiași` …, sau un rând fără litere mici cu
//!   virgulă — lista personajelor) închide scena: perechile nu trec peste el;
//! - T2 **rândul de vorbitor**: tot ce e înaintea primului `:` sau `(` (ori tot rândul) e un nume — cuvinte doar din litere
//!   mari și `-` `.` `,` `'` `’` `[` `]` `—` `–`, cu „și” / „cu” primite între două cuvinte („ZOE și TIPĂTESCU”), cel puțin
//!   2 litere, nu doar cifre romane, nu un cuvânt din `NU_NUME`. După nume: `:` și replica pe același rând, o didascalie
//!   `( … )` și apoi `:` sau nimic, ori nimic (numele singur pe rând, replica pe rândurile de dedesubt);
//! - T3 celelalte rânduri se lipesc la replica în curs (rândurile de dinaintea primului vorbitor din scenă: `necuprins`);
//! - T4 din replică se scot numele și **didascaliile** (tot ce e între paranteze rotunde, și pe mai multe rânduri), apoi la
//!   început `:` și o linie de dialog (`—` `–` `-`); spațiile rămase duble din scoatere devin unul, rândurile goale ies;
//!   cuvintele rămân neschimbate; o replică rămasă goală (doar didascalie) nu se ia;
//! - T5 două replici la rând ale aceluiași vorbitor se unesc;
//! - T6 **perechile**, fără suprapunere, în aceeași scenă: replica i și i+1, vorbitori diferiți, fiecare de 1–80 de
//!   cuvinte → o pereche și se trece la i+2; altfel la i+1. `cu_semn` = întrebarea se termină cu „?” (numărat, ca Kronos să poată lua doar acelea);
//! - T7 **acoperirea** piesei = 1 − cuvinte necuprinse / cuvintele piesei; sub 80 % piesa iese întreagă (așezare neprinsă).
//! Cuvinte = bucăți despărțite de spații albe, ca în celelalte rețete.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;
pub use numara_domenii::{cuvinte, json_sir};

/// Prescurtările după care un „.” nu închide fraza (D1).
pub const PRESCURTARI: &[&str] = &["Sf", "St", "Dr", "Prof", "nr", "Nr", "art", "Art", "sec", "cca", "Jr", "Sr", "d", "î", "n", "lb", "ed", "vol", "pag", "gen", "lt", "col", "mr", "cpt", "Mt", "Mr", "Gr", "Pr"];
/// Cuvintele scrise cu litere mari care nu sunt nume de vorbitor (T2).
pub const NU_NUME: &[&str] = &["SFÂRȘIT", "SFÂRŞIT", "SFÎRȘIT", "SFÎRŞIT", "CORTINA", "PERSOANELE", "PERSONAJELE", "PERSOANE", "PERSONAJE", "DECORUL", "FINE", "END", "NOTE", "NOTA", "NOTĂ"];
/// Începuturile unui rând de scenă (T1), comparate fără deosebire de litere mari / mici.
pub const SCENA: &[&str] = &["scena", "scenă", "actul", "act ", "tabloul", "partea ", "aceiași", "aceiaşi", "aceleași", "aceleaşi", "aceiaș", "aceiaş"];

// ——— definiții ———

/// Motivul pentru care un articol nu dă o pereche de definiție.
#[derive(Debug, PartialEq, Eq, Clone, Copy)]
pub enum Motiv { Lista, Dezambig, Gol, FaraFraza, NuIncepeCuTitlul, FaraEsteSunt, Lungime }
impl Motiv {
    pub const TOATE: [Motiv; 7] = [Motiv::Lista, Motiv::Dezambig, Motiv::Gol, Motiv::FaraFraza, Motiv::NuIncepeCuTitlul, Motiv::FaraEsteSunt, Motiv::Lungime];
    pub fn nume(self) -> &'static str {
        match self { Motiv::Lista => "LISTA", Motiv::Dezambig => "DEZAMBIG", Motiv::Gol => "GOL", Motiv::FaraFraza => "FARA_FRAZA",
            Motiv::NuIncepeCuTitlul => "NU_INCEPE_CU_TITLUL", Motiv::FaraEsteSunt => "FARA_ESTE_SUNT", Motiv::Lungime => "LUNGIME" }
    }
    pub fn index(self) -> usize { Motiv::TOATE.iter().position(|m| *m == self).unwrap_or(0) }
}

/// O pereche: întrebarea, răspunsul și câte cuvinte din întrebare sunt ale tiparului (nu ale sursei).
#[derive(Debug, PartialEq, Eq, Clone)]
pub struct Pereche { pub intrebare: String, pub raspuns: String, pub cuvinte_tipar: u64 }

/// Titlul fără paranteza de la sfârșit: „Fizica (știință)” → „Fizica”.
pub fn titlu_scurt(t: &str) -> &str {
    let t = t.trim();
    if t.ends_with(')') {
        if let Some(i) = t.rfind(" (") { return t[..i].trim_end(); }
    }
    t
}

fn e_spatiu(c: char) -> bool { c == ' ' || c == '\u{a0}' }

/// D1: prima frază a primului rând nevid.
pub fn prima_fraza(text: &str) -> Option<&str> {
    let r = text.split('\n').map(|x| x.trim()).find(|x| !x.is_empty())?;
    let cs: Vec<(usize, char)> = r.char_indices().collect();
    for k in 0..cs.len() {
        if cs[k].1 != '.' { continue; }
        let mut j = k + 1;
        if j >= cs.len() || !e_spatiu(cs[j].1) { continue; }
        while j < cs.len() && e_spatiu(cs[j].1) { j += 1; }
        if j >= cs.len() || !cs[j].1.is_uppercase() { continue; }
        // cuvântul dinaintea punctului
        let mut s = k;
        while s > 0 && cs[s - 1].1.is_alphabetic() { s -= 1; }
        let cuv = &r[cs[s].0..cs[k].0];
        if cuv.chars().count() == 1 || PRESCURTARI.contains(&cuv) { continue; }
        return Some(&r[..cs[k].0 + 1]);
    }
    if r.ends_with('.') { Some(r) } else { None }
}

/// Sfârșitul parantezei care începe la `r[0]` (indicele lui `)`), cu imbricare.
fn paranteza(r: &str) -> Option<usize> {
    let mut d = 0i32;
    for (i, c) in r.char_indices() {
        if c == '(' { d += 1; } else if c == ')' { d -= 1; if d == 0 { return Some(i); } }
    }
    None
}

/// Prima virgulă din afara parantezelor.
fn virgula(r: &str) -> Option<usize> {
    let mut d = 0i32;
    for (i, c) in r.char_indices() {
        match c { '(' => d += 1, ')' => d -= 1, ',' if d <= 0 => return Some(i), _ => {} }
    }
    None
}

/// D2–D3: după titlu, cel mult o paranteză sau o apoziție (≤ 12 cuvinte; virgula dintr-o paranteză nu închide apoziția),
/// apoi „este ” / „sunt ”. Cu `ambele` (doar numărat, D3b, nu intră): o paranteză **și** apoi o apoziție.
pub fn dupa_titlu_cu(fraza: &str, titlu: &str, ambele: bool) -> Result<&'static str, Motiv> {
    if titlu.is_empty() || !fraza.starts_with(titlu) { return Err(Motiv::NuIncepeCuTitlul); }
    let mut r = &fraza[titlu.len()..];
    if let Some(c) = r.chars().next() { if c.is_alphanumeric() { return Err(Motiv::NuIncepeCuTitlul); } }
    r = r.trim_start_matches(e_spatiu);
    let mut paranteza_luata = false;
    if r.starts_with('(') {
        let sf = paranteza(r).ok_or(Motiv::FaraEsteSunt)?;
        if cuvinte(&r[1..sf]) > 12 { return Err(Motiv::FaraEsteSunt); }
        r = r[sf + 1..].trim_start_matches(e_spatiu);
        paranteza_luata = true;
    }
    if !paranteza_luata || ambele {
        if let Some(rest) = r.strip_prefix(',') {
            let sf = virgula(rest).ok_or(Motiv::FaraEsteSunt)?;
            if cuvinte(&rest[..sf]) > 12 { return Err(Motiv::FaraEsteSunt); }
            r = rest[sf + 1..].trim_start_matches(e_spatiu);
        }
    }
    if r.starts_with("este ") { Ok("este") } else if r.starts_with("sunt ") { Ok("sunt") } else { Err(Motiv::FaraEsteSunt) }
}

/// D2–D3 cum sunt aprobate (Î101): o paranteză sau o apoziție.
pub fn dupa_titlu(fraza: &str, titlu: &str) -> Result<&'static str, Motiv> { dupa_titlu_cu(fraza, titlu, false) }

/// Titlul fără precizarea de după virgulă („Mlăceni, Vâlcea” → „Mlăceni”), pentru D2b (doar numărat, nu intră).
pub fn titlu_fara_virgula(t: &str) -> Option<&str> { t.find(", ").map(|i| &t[..i]).filter(|x| !x.is_empty()) }

/// Ce ar aduce în plus două lărgiri ale regulilor, **doar numărate** (hotărârea e a centrului):
/// D2b = titlul fără precizarea de după virgulă; D3b = o paranteză și apoi o apoziție. Întoarce (d2b, d3b).
pub fn largiri(titlu: &str, text: &str) -> (bool, bool) {
    let t = titlu.trim();
    let Some(f) = prima_fraza(text) else { return (false, false) };
    if t.starts_with("Listă de") || t.starts_with("Lista ") || f.contains("se poate referi la") || f.contains("[…]") { return (false, false); }
    let n = cuvinte(f);
    if !(6..=60).contains(&n) || !f.ends_with('.') { return (false, false); }
    let x = titlu_scurt(t);
    match dupa_titlu(f, x) {
        Ok(_) => (false, false),
        Err(Motiv::NuIncepeCuTitlul) => {
            let d2b = titlu_fara_virgula(x).map(|y| dupa_titlu_cu(f, y, true).is_ok()).unwrap_or(false);
            (d2b, false)
        }
        Err(_) => (false, dupa_titlu_cu(f, x, true).is_ok()),
    }
}

/// D1–D6 pe un articol: perechea sau motivul.
pub fn definitie(titlu: &str, text: &str) -> Result<Pereche, Motiv> {
    let t = titlu.trim();
    if t.starts_with("Listă de") || t.starts_with("Lista ") { return Err(Motiv::Lista); }
    let f = prima_fraza(text).ok_or(Motiv::FaraFraza)?;
    if f.contains("se poate referi la") { return Err(Motiv::Dezambig); }
    if f.contains("[…]") { return Err(Motiv::Gol); }
    let x = titlu_scurt(t);
    let verb = dupa_titlu(f, x)?;
    let n = cuvinte(f);
    if !(6..=60).contains(&n) || !f.ends_with('.') { return Err(Motiv::Lungime); }
    let mut q = String::from("Ce ");
    q.push_str(verb);
    q.push(' ');
    q.push_str(x);
    q.push('?');
    Ok(Pereche { intrebare: q, raspuns: String::from(f), cuvinte_tipar: 2 })
}

// ——— proverbe ———

/// Pagina din care se iau proverbele (P1; Î3).
pub const PAGINA_PROVERBE: &str = "Proverbe românești";

/// P1–P4 pe un proverb: perechea, sau `None`.
pub fn proverb(pagina: &str, text: &str, explicatie: &str) -> Option<Pereche> {
    if pagina.trim() != PAGINA_PROVERBE { return None; }
    let (p, e) = (text.trim(), explicatie.trim());
    if p.is_empty() || e.is_empty() || p.contains("[…]") || e.contains("[…]") { return None; }
    let p = p.strip_suffix('.').filter(|x| !x.ends_with('.')).unwrap_or(p);
    let mut q = String::from("Ce înseamnă proverbul «");
    q.push_str(p);
    q.push_str("»?");
    Some(Pereche { intrebare: q, raspuns: String::from(e), cuvinte_tipar: 3 })
}

// ——— teatru ———

/// Felul unui rând de piesă (T1–T3).
#[derive(Debug, PartialEq, Eq, Clone)]
pub enum Rand<'a> {
    Gol,
    Scena,
    /// numele vorbitorului și restul rândului după nume (cu didascalia și `:`), poate gol
    Vorbitor(&'a str, &'a str),
    Text(&'a str),
}

fn e_litera_nume(c: char) -> bool { c.is_uppercase() || matches!(c, '-' | '.' | ',' | '\'' | '’' | '[' | ']' | '—' | '–') }

/// Cuvintele mici primite între două nume („ZOE și TIPĂTESCU”).
pub const LEGATURI: &[&str] = &["și", "şi", "cu"];

fn doar_romane(s: &str) -> bool { s.chars().filter(|c| c.is_alphabetic()).all(|c| matches!(c, 'I' | 'V' | 'X' | 'L' | 'C')) }

fn e_numar_de_scena(w: &str) -> bool {
    let w = w.trim_end_matches(|c: char| c == '.' || c == ':' || c == '-' || c == '–' || c == '—');
    !w.is_empty() && (w.chars().all(|c| c.is_ascii_digit()) || doar_romane(w) && w.chars().all(|c| c.is_alphabetic())
        || matches!(w, "întâi" | "întîi" | "ÎNTÂI" | "ÎNTÎI" | "al" | "AL" | "a" | "A" | "unic" | "UNIC"))
}

fn e_scena(l: &str) -> bool {
    let mic: String = l.chars().flat_map(|c| c.to_lowercase()).collect();
    for s in SCENA {
        if let Some(rest) = mic.strip_prefix(s) {
            if s.starts_with("ace") { return true; }
            let rest = rest.trim_start();
            // „Scena VII”, „Actul întâi”, „Tabloul 2”, „Scena” singur; nu „Scena asta …” dintr-o replică
            let primul = l.chars().count() - rest.chars().count();
            let w: String = l.chars().skip(primul).take_while(|c| !c.is_whitespace()).collect();
            return rest.is_empty() || e_numar_de_scena(&w);
        }
    }
    // lista personajelor unei scene: „PERUZEANU, IULIA, FIFINA” (fără litere mici, fără „:”)
    !l.contains(':') && l.contains(',') && l.chars().any(|c| c.is_alphabetic()) && !l.chars().any(|c| c.is_lowercase())
}

/// T1–T3: felul rândului.
pub fn fel_rand(l: &str) -> Rand<'_> {
    let l = l.trim_matches(|c: char| c.is_whitespace());
    if l.is_empty() { return Rand::Gol; }
    if e_scena(l) { return Rand::Scena; }
    // numele = tot ce e înainte de primul „:” sau „(” (sau tot rândul), doar cuvinte cu litere mari și legături
    let sf = l.find(|c: char| c == ':' || c == '(').unwrap_or(l.len());
    let (cap, rest) = (l[..sf].trim_end(), &l[sf..]);
    let cuv: Vec<&str> = cap.split_whitespace().collect();
    let bune = !cuv.is_empty() && cuv.iter().enumerate().all(|(k, w)| {
        w.chars().all(e_litera_nume) || k > 0 && k + 1 < cuv.len() && LEGATURI.contains(w)
    });
    let nume = cap.trim_matches(|c: char| c.is_whitespace() || matches!(c, '-' | '.' | '—' | '–'));
    let litere = nume.chars().filter(|c| c.is_alphabetic()).count();
    if bune && litere >= 2 && !doar_romane(nume) && !NU_NUME.contains(&nume) {
        return Rand::Vorbitor(nume, rest);
    }
    Rand::Text(l)
}

/// T4: replica fără didascalii, fără `:` și linia de dialog de la început; spațiile duble din scoatere → unul.
pub fn curata_replica(brut: &str) -> String {
    let mut fara = String::with_capacity(brut.len());
    let mut d = 0i32;
    for c in brut.chars() {
        if c == '(' { d += 1; continue; }
        if c == ')' && d > 0 { d -= 1; continue; }
        if d == 0 { fara.push(c); }
    }
    let mut o = String::with_capacity(fara.len());
    for l in fara.split('\n') {
        let mut r = String::new();
        let mut sp = false;
        for c in l.chars() {
            if c == ' ' || c == '\t' { if !r.is_empty() { sp = true; } continue; }
            if sp { r.push(' '); sp = false; }
            r.push(c);
        }
        // un spațiu lăsat înaintea semnelor de după o didascalie scoasă: „bine (râde) .” → „bine .” rămâne cum e
        if r.is_empty() { continue; }
        if !o.is_empty() { o.push('\n'); }
        o.push_str(&r);
    }
    let mut s: &str = o.trim_start();
    if let Some(x) = s.strip_prefix(':') { s = x.trim_start(); }
    for dl in ["— ", "– ", "- ", "—", "–"] {
        if let Some(x) = s.strip_prefix(dl) { s = x.trim_start(); break; }
    }
    String::from(s.trim_end())
}

/// O replică (după T4–T5) și scena ei.
#[derive(Debug, PartialEq, Eq, Clone)]
pub struct Replica { pub vorbitor: String, pub text: String, pub scena: u32 }

/// Numerele unei piese.
#[derive(Debug, Default, PartialEq, Eq, Clone)]
pub struct Piesa { pub cuvinte: u64, pub necuprins: u64, pub replici: u64, pub replici_lungi: u64, pub didascalii: u64, pub scene: u32 }
impl Piesa {
    /// Acoperirea în miimi (T7).
    pub fn acoperire_miimi(&self) -> u64 { if self.cuvinte == 0 { 0 } else { 1000 - self.necuprins * 1000 / self.cuvinte } }
}

/// T1–T5: replicile unei piese și numerele ei.
pub fn replici(text: &str) -> (Vec<Replica>, Piesa) {
    let mut p = Piesa { cuvinte: cuvinte(text), ..Piesa::default() };
    let mut out: Vec<Replica> = Vec::new();
    let mut cur: Option<(String, String)> = None;
    let mut scena = 0u32;
    let inchide = |cur: &mut Option<(String, String)>, out: &mut Vec<Replica>, p: &mut Piesa, scena: u32| {
        if let Some((v, b)) = cur.take() {
            p.didascalii += b.matches('(').count() as u64;
            let t = curata_replica(&b);
            if t.is_empty() { return; }
            if let Some(u) = out.last_mut() {
                if u.vorbitor == v && u.scena == scena { u.text.push('\n'); u.text.push_str(&t); return; }
            }
            out.push(Replica { vorbitor: v, text: t, scena });
        }
    };
    for l in text.split('\n') {
        match fel_rand(l) {
            Rand::Gol => {}
            Rand::Scena => { inchide(&mut cur, &mut out, &mut p, scena); scena += 1; p.necuprins += cuvinte(l); }
            Rand::Vorbitor(n, rest) => {
                inchide(&mut cur, &mut out, &mut p, scena);
                cur = Some((String::from(n), String::from(rest)));
            }
            Rand::Text(t) => match cur.as_mut() {
                Some((_, b)) => { b.push('\n'); b.push_str(t); }
                None => p.necuprins += cuvinte(t),
            },
        }
    }
    inchide(&mut cur, &mut out, &mut p, scena);
    p.scene = scena + 1;
    p.replici = out.len() as u64;
    p.replici_lungi = out.iter().filter(|r| cuvinte(&r.text) > 80).count() as u64;
    (out, p)
}

/// T6: perechile (indicii replicilor), fără suprapunere, în aceeași scenă.
pub fn perechi_teatru(r: &[Replica]) -> Vec<(usize, usize)> {
    let mut o = Vec::new();
    let mut i = 0;
    let bun = |x: &Replica| { let n = cuvinte(&x.text); (1..=80).contains(&n) };
    while i + 1 < r.len() {
        if r[i].scena == r[i + 1].scena && r[i].vorbitor != r[i + 1].vorbitor && bun(&r[i]) && bun(&r[i + 1]) {
            o.push((i, i + 1));
            i += 2;
        } else {
            i += 1;
        }
    }
    o
}

/// Pragul de acoperire (T7), în miimi.
pub const ACOPERIRE_MINIMA: u64 = 800;

// ——— scrierea perechilor (0.2.0; nota centrului 2 ian 16:03) ———
//
// **S1** fiecare pereche are un id fix, din sursă: definiții `d:<id articol>`, proverbe `p:<rândul din proverbe.jsonl,
// numărat de la 1>`, teatru `t:<id piesă>:<a câta pereche din piesă, de la 1>`; oricine îl poate reface din aceleași intrări.
// **S2** un rând JSONL pe pereche, cu cheile în ordinea: `id`, `parte`, `sursa`, [`domenii`], `intrebare`, `raspuns`,
// `cuvinte_tipar`, [`cu_semn`]; textul e cel al perechii, neschimbat (aceleași reguli ca la numărare).
// **S3** lista de scos a proverbelor (`rand⇥cod`, dată de cititorul Laboratorului): rândurile din listă nu se scriu și nu se
// numără la total; se numără pe cod (`scoase_din_lista`). Un cod dat cu `--pastreaza-cod` rămâne (hotărârea centrului).
// **S4** proba pentru citit: în fiecare parte, cele `n` perechi scrise cu rangul cel mai mic, rangul = SHA-256(`sămânța⇥id`)
// în hex (ca regula 7 din `numara_domenii`): alegerea nu depinde de ordinea din fișier și se poate reface.

/// S1: id-ul unei perechi de definiție.
pub fn id_definitie(articol: &str) -> String { let mut s = String::from("d:"); s.push_str(articol); s }
/// S1: id-ul unei perechi de proverb (rândul din fișier, de la 1).
pub fn id_proverb(rand: u64) -> String { alloc::format!("p:{rand}") }
/// S1: id-ul unei perechi de teatru (a câta din piesă, de la 1).
pub fn id_teatru(piesa: &str, k: usize) -> String { alloc::format!("t:{piesa}:{k}") }

/// O pereche de scris (S2).
#[derive(Debug, PartialEq, Eq, Clone)]
pub struct Scrisa { pub id: String, pub parte: &'static str, pub sursa: String, pub domenii: Vec<String>, pub pereche: Pereche, pub cu_semn: Option<bool> }

/// S2: rândul JSONL al unei perechi (fără `\n` la sfârșit).
pub fn linie_jsonl(s: &Scrisa) -> String {
    let mut o = String::from("{\"id\": ");
    o.push_str(&json_sir(&s.id));
    o.push_str(", \"parte\": ");
    o.push_str(&json_sir(s.parte));
    o.push_str(", \"sursa\": ");
    o.push_str(&json_sir(&s.sursa));
    if !s.domenii.is_empty() {
        o.push_str(", \"domenii\": [");
        for (k, d) in s.domenii.iter().enumerate() { if k > 0 { o.push_str(", "); } o.push_str(&json_sir(d)); }
        o.push(']');
    }
    o.push_str(", \"intrebare\": ");
    o.push_str(&json_sir(&s.pereche.intrebare));
    o.push_str(", \"raspuns\": ");
    o.push_str(&json_sir(&s.pereche.raspuns));
    o.push_str(&alloc::format!(", \"cuvinte_tipar\": {}", s.pereche.cuvinte_tipar));
    if let Some(c) = s.cu_semn { o.push_str(if c { ", \"cu_semn\": true" } else { ", \"cu_semn\": false" }); }
    o.push('}');
    o
}

/// S3: lista de scos a proverbelor: rânduri `rand⇥cod`; `#` = comentariu; antetul (`rand⇥cod`) și rândurile stricate sar.
pub fn citeste_scoase(t: &str) -> Vec<(u64, String)> {
    let mut o = Vec::new();
    for l in t.lines() {
        let l = l.trim_end_matches('\r');
        if l.trim().is_empty() || l.starts_with('#') { continue; }
        let mut c = l.split('\t');
        let (Some(r), Some(cod)) = (c.next(), c.next()) else { continue };
        if let Ok(n) = r.trim().parse::<u64>() { o.push((n, String::from(cod.trim()))); }
    }
    o
}

/// S4: indicii celor `n` id-uri cu rangul cel mai mic, în ordinea rangului.
pub fn alege_proba(saminta: &str, ids: &[String], n: usize) -> Vec<usize> {
    let mut r: Vec<(String, usize)> = ids.iter().enumerate().map(|(i, id)| (numara_domenii::rang(saminta, id), i)).collect();
    r.sort();
    r.into_iter().take(n).map(|x| x.1).collect()
}
