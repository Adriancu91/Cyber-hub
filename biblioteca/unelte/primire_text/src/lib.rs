//! `primire_text`: primirea textului scris de Adrian (raftul `adrian`) și de prietenii și testerii lui (raftul
//! `prieteni`) — nota centrului din 27 dec 2026, 02:11 și 02:17; forma textului: `biblioteca/FORMAT-TEXT-ADRIAN.md`;
//! rețeta: `biblioteca/retete/text-adrian/RETETA.md`. Rulează **doar pe calculatoarele lui Adrian** (TUF), lângă fișiere;
//! în hub ajung doar numerele (`numaratori.json`).
//!
//! Programul **nu schimbă niciun cuvânt**. Face doar îndreptările de codare și de așezare scrise mai jos (N1–N8),
//! aceleași la fiecare rulare, și spune pentru fiecare fișier „primit” sau „oprit” și de ce (primul motiv câștigă):
//! - `NUME` — numele nu e `<cod>-<tema>-<număr>.txt` (litere mici fără diacritice, cifre, liniuțe), sau codul nu e al
//!   raftului (`adrian` pe raftul `adrian`; pe raftul `prieteni`, un cod din lista voilor);
//! - `FARA_VOIE` — raftul `prieteni`: codul nu e în lista voilor scrisă de Adrian;
//! - `CODARE` — nu e UTF-8 sau are caractere de control (altele decât rândul nou și tabul);
//! - `FARA_TITLU` — prima linie goală, ori după titlu nu vine o linie goală și apoi text;
//! - `SCURT` — textul de sub titlu are sub [`MIN_CUVINTE`] cuvinte;
//! - `DUBLURA` — după îndreptări, același text la octet ca un fișier cu nume mai mic (rămâne cel dintâi);
//! - `LEGATURA` — o adresă de internet (`http://`, `https://`, `www.`): poate fi text copiat;
//! - `DATE_OAMENI` — e-mail, adresă IP, șir de 9+ cifre (telefon, CNP), cont bancar (IBAN), adresă de stradă cu număr;
//! - `NUME_OAMENI` — două cuvinte la rând cu literă mare (nume și prenume?), în afara titlului, dacă nu sunt amândouă
//!   pe lista de cuvinte lăsate.
//!
//! `LEGATURA`, `DATE_OAMENI` și `NUME_OAMENI` se ridică doar cu rândul `<nume> <amprentă>` scris de Adrian în lista
//! „lasă” (amprenta = primele 12 cifre hex ale SHA-256 al textului îndreptat: dacă schimbă textul, se verifică din nou).
//! Notele (fișierul intră, dar raportul i le arată lui Adrian): `DIALOG_STRAMB`, `FARA_DIACRITICE`, `PRESCURTARI`.
//!
//! Setul de validare (V1–V4, scrise înainte de orice text primit): fișiere întregi, după amprenta numelui, lista doar
//! crește, textele apropiate de unul din validare merg și ele la validare. Validarea nu se dă niciodată la învățare.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

/// Versiunea modului de fișiere, scrisă în `numaratori.json`. Rămâne „0.1.0”: pachetul 0.2.0 adaugă doar `primire_jsonl`, iar
/// modul de fișiere dă aceleași ieșiri (sumele M-81 rămân bune).
pub const VERSIUNE: &str = "primire_text 0.1.0";
/// `SCURT`: sub atâtea cuvinte sub titlu.
pub const MIN_CUVINTE: usize = 10;
/// V1: un fișier din `LA_ZECE` merge la validare.
pub const LA_ZECE: u64 = 10;
/// V3: cuvintele la rând dintr-o „șindrilă”.
pub const SINDRILA: usize = 8;
/// V3: peste atâtea procente din șindrilele unui fișier găsite în validare → și el la validare.
pub const PRAG_APROPIAT: usize = 20;
/// V4: de la atâtea fișiere primite, validarea are cel puțin unul.
pub const MIN_PENTRU_VALIDARE: usize = 10;
/// `FARA_DIACRITICE`: la cel puțin atâtea cuvinte, sub atâtea litere românești (ă â î ș ț) la mia de litere.
pub const DIACRITICE_CUVINTE: usize = 100;
pub const DIACRITICE_LA_MIE: usize = 10;
/// `PRESCURTARI`: prescurtări de mesaje (după litere mici, fără punctuație la capete).
pub const PRESCURTARI: [&str; 12] = ["pt", "ptr", "dc", "nush", "bn", "cf", "msj", "tb", "trb", "ms", "k", "pls"];
/// `DATE_OAMENI`: cuvintele de adresă după care, în cel mult 3 cuvinte, vine un cuvânt care începe cu o cifră.
pub const ADRESA: [&str; 8] = ["str.", "strada", "bd.", "bdul.", "bulevardul", "bl.", "ap.", "nr."];
/// `NUME_OAMENI`: cuvinte de legătură care, scrise cu literă mare la început de propoziție, nu fac un nume cu cuvântul
/// de după („La Marea Neagră”, „Apoi Maria”).
pub const LEGATURA_MARE: [&str; 52] = [
    "la", "în", "pe", "de", "cu", "din", "prin", "spre", "sub", "după", "despre", "pentru", "fără", "până", "lângă", "și",
    "dar", "iar", "sau", "apoi", "azi", "ieri", "mâine", "acolo", "aici", "când", "unde", "cum", "ce", "cine", "eu", "tu",
    "el", "ea", "noi", "voi", "ei", "ele", "un", "o", "nu", "da", "dacă", "atunci", "mereu", "poate", "doar", "chiar",
    "tot", "fiecare", "așa", "mai",
];

// ------------------------------------------------------------------------------------------------ numele

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Nume {
    pub cod: String,
    pub tema: String,
    pub numar: String,
}

/// `<cod>-<tema>-<număr>.txt`: cel puțin trei bucăți, toate din `a-z0-9`, numărul doar cifre (1–4), tema cu o literă.
pub fn citeste_nume(n: &str) -> Option<Nume> {
    let s = n.strip_suffix(".txt")?;
    let b: Vec<&str> = s.split('-').collect();
    if b.len() < 3 || b.iter().any(|x| x.is_empty() || !x.bytes().all(|c| c.is_ascii_lowercase() || c.is_ascii_digit())) {
        return None;
    }
    let numar = b[b.len() - 1];
    if numar.len() > 4 || !numar.bytes().all(|c| c.is_ascii_digit()) {
        return None;
    }
    let tema = b[1..b.len() - 1].join("-");
    if !tema.bytes().any(|c| c.is_ascii_lowercase()) || !b[0].bytes().any(|c| c.is_ascii_lowercase()) {
        return None;
    }
    Some(Nume { cod: String::from(b[0]), tema, numar: String::from(numar) })
}

// ------------------------------------------------------------------------------------------------ îndreptările N1–N8

/// Câte îndreptări de codare și de așezare s-au făcut (nu ating cuvintele).
#[derive(Debug, Default, Clone, Copy, PartialEq, Eq)]
pub struct Indreptari {
    /// N1: semnul BOM de la început.
    pub bom: usize,
    /// N2: `\r\n` sau `\r` → `\n`.
    pub cr: usize,
    /// N3: ş ţ Ş Ţ (sedilă) → ș ț Ș Ț (virgulă).
    pub sedile: usize,
    /// N3b: literă + semn combinat (U+0306, U+0302, U+0326, U+0327) → litera românească întreagă.
    pub combinate: usize,
    /// N4: tab, spațiu neîntrerupt, spații la capăt de rând și la început de rând, rânduri goale în plus.
    pub spatii: usize,
    /// N5: caractere nevăzute (U+200B, U+200C, U+200D, U+2060, U+FEFF în text, U+FE0F).
    pub nevazute: usize,
    /// N6: semne de aranjare la început de rând (`#`, `- `, `* `, `• `, `> `) și `**`, `__`.
    pub marcaj: usize,
    /// N7: emoji și semne-imagine (U+1F000–U+1FAFF, U+2600–U+27BF).
    pub emoji: usize,
}

impl Indreptari {
    pub fn aduna(&mut self, o: &Indreptari) {
        self.bom += o.bom;
        self.cr += o.cr;
        self.sedile += o.sedile;
        self.combinate += o.combinate;
        self.spatii += o.spatii;
        self.nevazute += o.nevazute;
        self.marcaj += o.marcaj;
        self.emoji += o.emoji;
    }
}

fn e_emoji(c: char) -> bool {
    let v = c as u32;
    (0x1F000..=0x1FAFF).contains(&v) || (0x2600..=0x27BF).contains(&v)
}

fn e_nevazut(c: char) -> bool {
    matches!(c as u32, 0x200B | 0x200C | 0x200D | 0x2060 | 0xFEFF | 0xFE0F)
}

/// N3b: litera de bază + semnul combinat → litera întreagă (doar literele românești).
fn compune(baza: char, semn: char) -> Option<char> {
    Some(match (baza, semn as u32) {
        ('a', 0x0306) => 'ă',
        ('A', 0x0306) => 'Ă',
        ('a', 0x0302) => 'â',
        ('A', 0x0302) => 'Â',
        ('i', 0x0302) => 'î',
        ('I', 0x0302) => 'Î',
        ('s', 0x0326) | ('s', 0x0327) => 'ș',
        ('S', 0x0326) | ('S', 0x0327) => 'Ș',
        ('t', 0x0326) | ('t', 0x0327) => 'ț',
        ('T', 0x0326) | ('T', 0x0327) => 'Ț',
        _ => return None,
    })
}

/// N6 pe un rând (deja fără spații la început): semnele de listă sau de titlu de la început.
fn fara_semn_de_inceput(r: &str) -> Option<&str> {
    let t = r.trim_start_matches('#');
    if t.len() < r.len() && t.starts_with(' ') {
        return Some(t.trim_start());
    }
    for p in ["- ", "* ", "• ", "> ", "– ", "— "] {
        if let Some(x) = r.strip_prefix(p) {
            // „– ” și „— ” la început sunt și linia de dialog din cărți: le lăsăm (sunt punctuație, nu marcaj)
            if p == "– " || p == "— " {
                return None;
            }
            return Some(x.trim_start());
        }
    }
    None
}

/// N1–N8 pe octeții unui fișier. `Err(())` = `CODARE`.
pub fn indreapta(octeti: &[u8]) -> Result<(String, Indreptari), ()> {
    let mut ind = Indreptari::default();
    let mut b = octeti;
    if b.starts_with(&[0xEF, 0xBB, 0xBF]) {
        b = &b[3..];
        ind.bom += 1;
    }
    let t = core::str::from_utf8(b).map_err(|_| ())?;
    // trecerea 1: caracter cu caracter
    let mut s = String::with_capacity(t.len());
    let mut it = t.chars().peekable();
    while let Some(c) = it.next() {
        let c = match c {
            '\r' => {
                ind.cr += 1;
                if it.peek() == Some(&'\n') {
                    it.next();
                }
                '\n'
            }
            '\n' => '\n',
            '\t' | '\u{00A0}' | '\u{202F}' => {
                ind.spatii += 1;
                ' '
            }
            'ş' => {
                ind.sedile += 1;
                'ș'
            }
            'Ş' => {
                ind.sedile += 1;
                'Ș'
            }
            'ţ' => {
                ind.sedile += 1;
                'ț'
            }
            'Ţ' => {
                ind.sedile += 1;
                'Ț'
            }
            c if e_nevazut(c) => {
                ind.nevazute += 1;
                continue;
            }
            c if e_emoji(c) => {
                ind.emoji += 1;
                continue;
            }
            c if (c as u32) < 0x20 || (0x7F..=0x9F).contains(&(c as u32)) => return Err(()),
            c => c,
        };
        if let Some(&u) = it.peek() {
            if let Some(l) = compune(c, u) {
                it.next();
                ind.combinate += 1;
                s.push(l);
                continue;
            }
        }
        s.push(c);
    }
    // trecerea 2: rând cu rând
    let mut o = String::with_capacity(s.len());
    let mut goale = 0usize;
    let mut inceput = true;
    // capătul obișnuit al fișierului (un singur `\n`) nu e o îndreptare
    let s = s.strip_suffix('\n').unwrap_or(&s);
    for r in s.split('\n') {
        let fara_dreapta = r.trim_end_matches(' ');
        if fara_dreapta.len() < r.len() {
            ind.spatii += 1;
        }
        let mut x = fara_dreapta.trim_start_matches(' ');
        if x.len() < fara_dreapta.len() {
            ind.spatii += 1;
        }
        if let Some(y) = fara_semn_de_inceput(x) {
            ind.marcaj += 1;
            x = y;
        }
        let mut rand = String::from(x);
        for p in ["**", "__"] {
            let n = rand.matches(p).count();
            if n > 0 {
                ind.marcaj += n;
                rand = rand.replace(p, "");
            }
        }
        if rand.is_empty() {
            if !inceput {
                goale += 1;
            } else {
                ind.spatii += 1;
            }
            continue;
        }
        if !inceput {
            if goale > 1 {
                ind.spatii += goale - 1;
            }
            o.push('\n');
            if goale > 0 {
                o.push('\n');
            }
        }
        goale = 0;
        inceput = false;
        o.push_str(&rand);
    }
    if goale > 0 {
        ind.spatii += goale;
    }
    if !o.is_empty() {
        o.push('\n');
    }
    Ok((o, ind))
}

// ------------------------------------------------------------------------------------------------ cuvintele

fn fara_punctuatie(w: &str) -> &str {
    w.trim_matches(|c: char| !c.is_alphanumeric())
}

fn mic(w: &str) -> String {
    let mut s = String::with_capacity(w.len());
    for c in w.chars() {
        for l in c.to_lowercase() {
            s.push(l);
        }
    }
    s
}

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

/// Titlul și corpul unui text îndreptat; `None` = `FARA_TITLU`.
pub fn titlu_corp(t: &str) -> Option<(&str, &str)> {
    let (titlu, rest) = t.split_once('\n')?;
    let corp = rest.strip_prefix('\n')?;
    if titlu.trim().is_empty() || corp.trim().is_empty() {
        return None;
    }
    Some((titlu, corp))
}

/// Textul care merge în JSONL și în numărători: tot textul îndreptat (implicit) sau, cu `--fara-titlu`, doar corpul
/// (fără titlu și fără linia goală de după el). Folosit la rafturile la care titlul nu e al autorului (de ex.
/// `prieteni-whatsapp`: „Conversație”, pus de centru; nota centrului din 30 dec 2026, 00:24).
pub fn text_de_scris<'a>(text: &'a str, corp: &'a str, fara_titlu: bool) -> &'a str {
    if fara_titlu {
        corp
    } else {
        text
    }
}

/// Paragrafele corpului (despărțite de o linie goală).
pub fn paragrafe(corp: &str) -> usize {
    corp.split("\n\n").filter(|p| !p.trim().is_empty()).count()
}

/// Perechile de dialog (`Întrebare: ` urmat pe rândul următor de `Răspuns: `) și rândurile de dialog fără pereche.
pub fn dialog(corp: &str) -> (usize, usize) {
    let r: Vec<&str> = corp.split('\n').collect();
    let (mut perechi, mut stramb) = (0usize, 0usize);
    let mut i = 0;
    while i < r.len() {
        if r[i].starts_with("Întrebare:") {
            if i + 1 < r.len() && r[i + 1].starts_with("Răspuns:") {
                perechi += 1;
                i += 2;
                continue;
            }
            stramb += 1;
        } else if r[i].starts_with("Răspuns:") {
            stramb += 1;
        }
        i += 1;
    }
    (perechi, stramb)
}

// ------------------------------------------------------------------------------------------------ opririle și notele

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Gasit {
    /// Rândul în textul îndreptat (de la 1; titlul e rândul 1).
    pub rand: usize,
    pub ce: String,
}

fn e_iban(w: &str) -> bool {
    let b = w.as_bytes();
    b.len() >= 15
        && b.len() <= 34
        && b[0].is_ascii_alphabetic()
        && b[1].is_ascii_alphabetic()
        && b[2].is_ascii_digit()
        && b[3].is_ascii_digit()
        && b.iter().all(|c| c.is_ascii_alphanumeric())
        && b.iter().filter(|c| c.is_ascii_digit()).count() >= 10
}

/// `LEGATURA`: rândurile cu adrese de internet.
pub fn legaturi(t: &str) -> Vec<Gasit> {
    let mut g = Vec::new();
    for (i, r) in t.split('\n').enumerate() {
        for w in r.split_whitespace() {
            let m = mic(w);
            if m.contains("http://") || m.contains("https://") || m.contains("www.") {
                g.push(Gasit { rand: i + 1, ce: String::from(w) });
            }
        }
    }
    g
}

/// `DATE_OAMENI`: regula 4 a sitei (`sita_intern::are_date_oameni`: e-mail, IPv4, 9+ cifre), IBAN, adresă de stradă.
pub fn date_oameni(t: &str) -> Vec<Gasit> {
    let mut g = Vec::new();
    for (i, r) in t.split('\n').enumerate() {
        if sita_intern::are_date_oameni(r) {
            g.push(Gasit { rand: i + 1, ce: String::from("e-mail, adresă IP sau număr lung (telefon, CNP)") });
            continue;
        }
        let w: Vec<&str> = r.split_whitespace().collect();
        if w.iter().any(|x| e_iban(fara_punctuatie(x))) {
            g.push(Gasit { rand: i + 1, ce: String::from("cont bancar (IBAN)") });
            continue;
        }
        for (k, x) in w.iter().enumerate() {
            let m = mic(x.trim_end_matches(|c: char| c == ',' || c == ';' || c == ':'));
            if ADRESA.contains(&m.as_str())
                && w[k + 1..w.len().min(k + 4)].iter().any(|y| y.chars().next().map(|c| c.is_ascii_digit()).unwrap_or(false))
            {
                g.push(Gasit { rand: i + 1, ce: String::from("adresă (stradă, bloc, apartament, număr)") });
                break;
            }
        }
    }
    g
}

/// Un cuvânt „cu literă mare”: prima literă mare, restul mici (cratima e voie), cel puțin 2 litere; fără punctuație
/// lipită la sfârșit (`sfarsit_curat`).
fn cu_majuscula(w: &str) -> Option<(&str, bool)> {
    let start = w.trim_start_matches(|c: char| matches!(c, '(' | '„' | '"' | '«' | '\''));
    let miez = start.trim_end_matches(|c: char| !c.is_alphanumeric());
    let sfarsit_curat = miez.len() == start.len();
    let mut ch = miez.chars();
    let p = ch.next()?;
    if !p.is_uppercase() {
        return None;
    }
    let rest: Vec<char> = ch.collect();
    if rest.is_empty() || !rest.iter().all(|c| c.is_lowercase() || *c == '-') || !rest.iter().any(|c| c.is_lowercase()) {
        return None;
    }
    Some((miez, sfarsit_curat))
}

/// `NUME_OAMENI`: două cuvinte cu literă mare la rând (fără punctuație între ele), în afara titlului (rândul 1),
/// sărite dacă primul e un cuvânt de legătură ([`LEGATURA_MARE`]) sau dacă amândouă sunt pe lista „cuvinte lăsate”
/// (comparate cu litere mici).
pub fn nume_oameni(t: &str, lasate: &[String]) -> Vec<Gasit> {
    let lasat = |w: &str| lasate.iter().any(|x| *x == mic(w));
    let mut g = Vec::new();
    for (i, r) in t.split('\n').enumerate().skip(1) {
        let w: Vec<&str> = r.split_whitespace().collect();
        for k in 1..w.len() {
            if let (Some((a, a_curat)), Some((b, _))) = (cu_majuscula(w[k - 1]), cu_majuscula(w[k])) {
                if a_curat && !LEGATURA_MARE.contains(&mic(a).as_str()) && !(lasat(a) && lasat(b)) {
                    let mut ce = String::from(a);
                    ce.push(' ');
                    ce.push_str(b);
                    g.push(Gasit { rand: i + 1, ce });
                }
            }
        }
    }
    g
}

/// `FARA_DIACRITICE`: literele românești la mia de litere (pentru texte de cel puțin [`DIACRITICE_CUVINTE`] cuvinte).
pub fn fara_diacritice(corp: &str) -> bool {
    if cuvinte(corp) < DIACRITICE_CUVINTE {
        return false;
    }
    let (mut litere, mut ro) = (0usize, 0usize);
    for c in corp.chars() {
        if c.is_alphabetic() {
            litere += 1;
            if matches!(c, 'ă' | 'â' | 'î' | 'ș' | 'ț' | 'Ă' | 'Â' | 'Î' | 'Ș' | 'Ț') {
                ro += 1;
            }
        }
    }
    litere > 0 && ro * 1000 < DIACRITICE_LA_MIE * litere
}

/// `PRESCURTARI`: câte cuvinte de pe listă.
pub fn prescurtari(corp: &str) -> usize {
    corp.split_whitespace().filter(|w| PRESCURTARI.contains(&mic(fara_punctuatie(w)).as_str())).count()
}

// ------------------------------------------------------------------------------------------------ amprentele

/// Primele 12 cifre hex ale SHA-256 al textului îndreptat (pentru lista „lasă”).
pub fn amprenta(text: &str) -> String {
    let h = pachet_kronos::sha256::sha256_hex(text.as_bytes());
    String::from(&h[..12])
}

/// V1: cheia unui fișier = primii 8 octeți ai SHA-256 al numelui (cu `.txt`), citiți ca număr (cel mai semnificativ primul).
pub fn cheie(nume: &str) -> u64 {
    let d = pachet_kronos::sha256::sha256(nume.as_bytes());
    let mut v = 0u64;
    for b in &d[..8] {
        v = (v << 8) | *b as u64;
    }
    v
}

/// V1: merge la validare după regulă?
pub fn la_validare(nume: &str) -> bool {
    cheie(nume) % LA_ZECE == 0
}

fn fnv(t: &str) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    for b in t.bytes() {
        h ^= b as u64;
        h = h.wrapping_mul(0x100000001b3);
    }
    h
}

/// V3: șindrilele de [`SINDRILA`] cuvinte (litere mici, fără punctuație la capete), ca amprente FNV-1a pe 64 de biți.
pub fn sindrile(t: &str) -> Vec<u64> {
    let w: Vec<String> = t.split_whitespace().map(|x| mic(fara_punctuatie(x))).filter(|x| !x.is_empty()).collect();
    let mut o = Vec::new();
    if w.len() < SINDRILA {
        if !w.is_empty() {
            o.push(fnv(&w.join(" ")));
        }
        return o;
    }
    for i in 0..=w.len() - SINDRILA {
        o.push(fnv(&w[i..i + SINDRILA].join(" ")));
    }
    o.sort_unstable();
    o.dedup();
    o
}

/// V3: procentul (întreg, în jos) de șindrile ale lui `a` aflate în mulțimea sortată `b`.
pub fn procent_comun(a: &[u64], b: &[u64]) -> usize {
    if a.is_empty() {
        return 0;
    }
    let n = a.iter().filter(|x| b.binary_search(x).is_ok()).count();
    n * 100 / a.len()
}

/// V1–V4 pe fișierele primite (`nume`, șindrile), în ordinea numelor. `vechi` = lista de validare de până acum (V2).
/// Întoarce, pentru fiecare fișier, de ce e la validare (`None` = la învățare).
pub fn alege_validare(fis: &[(String, Vec<u64>)], vechi: &[String]) -> Vec<Option<&'static str>> {
    let mut loc: Vec<Option<&'static str>> = fis
        .iter()
        .map(|(n, _)| {
            if vechi.iter().any(|v| v == n) {
                Some("V2_LISTA")
            } else if la_validare(n) {
                Some("V1_CHEIE")
            } else {
                None
            }
        })
        .collect();
    // V4: cel puțin unul, de la MIN_PENTRU_VALIDARE fișiere
    if fis.len() >= MIN_PENTRU_VALIDARE && loc.iter().all(|x| x.is_none()) {
        let mut best = 0usize;
        for i in 1..fis.len() {
            if cheie(&fis[i].0) < cheie(&fis[best].0) {
                best = i;
            }
        }
        loc[best] = Some("V4_MINIM");
    }
    // V3: apropiații, până nu se mai mișcă nimic
    loop {
        let mut multime: Vec<u64> = Vec::new();
        for (i, (_, s)) in fis.iter().enumerate() {
            if loc[i].is_some() {
                multime.extend_from_slice(s);
            }
        }
        multime.sort_unstable();
        multime.dedup();
        let mut mutat = false;
        for (i, (_, s)) in fis.iter().enumerate() {
            if loc[i].is_none() && procent_comun(s, &multime) > PRAG_APROPIAT {
                loc[i] = Some("V3_APROPIAT");
                mutat = true;
            }
        }
        if !mutat {
            break;
        }
    }
    loc
}

// ---- 0.2.0: modul JSONL pentru ieșirea `compara_chat` (raftul `chat-kronos`; rețeta `chat-kronos` v0.2, sesiunea
// `biblioteca`, 28 dec 2026). Aceleași trei căutări ca la fișiere (`LEGATURA`, `DATE_OAMENI`, `NUME_OAMENI`), pe
// întrebarea și pe răspunsul fiecărei perechi; nimic nu se schimbă în text.

/// Unde s-a găsit, într-o pereche.
pub fn parte(rand: usize) -> &'static str {
    if rand == 2 {
        "întrebarea"
    } else {
        "răspunsul"
    }
}

/// Motivele pentru care o pereche se oprește (în ordinea `LEGATURA`, `DATE_OAMENI`, `NUME_OAMENI`), fiecare cu ce s-a
/// găsit. Textul de căutat e „\n<întrebare>\n<răspuns>”: rândul 1 e gol (căutarea numelor sare titlul), rândul 2 e
/// întrebarea, rândul 3 răspunsul. Rândurile noi din interiorul unui răspuns sunt schimbate în spații doar pentru căutare.
pub fn verifica_pereche(intrebare: &str, raspuns: &str, lasate: &[String]) -> Vec<(&'static str, Gasit)> {
    let q: String = intrebare.chars().map(|c| if c == '\n' || c == '\r' { ' ' } else { c }).collect();
    let r: String = raspuns.chars().map(|c| if c == '\n' || c == '\r' { ' ' } else { c }).collect();
    let mut t = String::from("\n");
    t.push_str(&q);
    t.push('\n');
    t.push_str(&r);
    let mut o = Vec::new();
    for g in legaturi(&t) {
        o.push(("LEGATURA", g));
    }
    for g in date_oameni(&t) {
        o.push(("DATE_OAMENI", g));
    }
    for g in nume_oameni(&t, lasate) {
        o.push(("NUME_OAMENI", g));
    }
    o
}

/// Amprenta unei perechi pentru lista „lasă”: primele 12 cifre hex ale SHA-256 al „<întrebare>\n<răspuns>”.
pub fn amprenta_pereche(intrebare: &str, raspuns: &str) -> String {
    let mut t = String::from(intrebare);
    t.push('\n');
    t.push_str(raspuns);
    amprenta(&t)
}
