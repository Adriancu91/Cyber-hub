//! `proiect_wiki`: paginile de **politici, îndrumări, eseuri, suplimente și ajutor** ale Wikipediei în română (spațiile
//! „Wikipedia:” = 4 și „Ajutor:” = 12) din arhiva `rowiki-…-pages-articles`, după regulile PW0–PW9 scrise în
//! `biblioteca/retete/wikipedia-ro-proiect/RETETA.md` (sesiunea `biblioteca`, 29 dec 2026), aceleași la fiecare rulare.
//! Programul **nu scrie niciun cuvânt nou**: alege pagini, scoate rânduri, pune ș/ț cu virgulă în locul celor cu sedilă
//! (`pachet_kronos::curatare::normalizeaza`). Desfacerea wikitext-ului e a lui `pachet_kronos::plin` (nu o schimbăm).
//!
//! Ordinea (primul motiv câștigă):
//! - PW0 `SPATIU` (alt spațiu decât 4 / 12), `REDIRECT`;
//! - PW1 `TITLU` (paginile de discuții, de vot, de cereri, arhivele: lista [`TITLURI_AFARA`]);
//! - PW2 `SEMNATA` (orice urmă de semnătură sau de nume de utilizator în wikitext: [`semnata`]) — pagina întreagă afară;
//! - PW3 `INVECHIT` / `PROPUNERE` / `UMOR` (șabloanele și categoriile din [`AFARA_SABLOANE`], [`AFARA_CATEGORII`]);
//! - PW4 `FARA_MARCAJ` (în spațiul 4, pagina nu are niciun semn de politică / îndrumare / eseu / supliment / ajutor);
//! - PW5 curățarea: (b, v0.2) secțiunile de legături / note scoase din wikitext ([`fara_sectiuni`]); desfacerea;
//!   rândurile ([`curata`]); (c, v0.2) adresele web ([`fara_adrese`]);
//! - PW6 `CONTACT` (adresă de e-mail sau șir de telefon în textul rămas);
//! - PW7 `ALTA_LIMBA` (mai multe cuvinte mărunte englezești decât românești), (b, v0.2) `FARA_DIACRITICE`;
//! - PW8 (v0.2) `MARCAJ` (peste [`MAX_MARCAJ`] semne la 1.000 de caractere), `SCURT` (sub [`MIN_CUVINTE`] cuvinte);
//!   `GAURA` (orice `[…]`): **deoparte**, nu pe raft (`gauri.jsonl`);
//! - PW9 `DUBLURA` (același text ca o pagină de dinainte; o hotărăște programul).
//! v0.2 (29 dec, după proba 1 = 25 / 35): PW2b, PW5b, PW5c, PW7b, PW8 noi; „GAURI ≥ 5” înlocuit de `GAURA` deoparte.
//! v0.3 (29 dec, după proba 2 = 27 / 34): PW3b `LICENTA` (lista [`SCOASE_LICENTA`]) și PW8b `GOL_ASCUNS`
//! ([`gol_ascuns`]: pagina merge deoparte, ca la `GAURA`).
#![no_std]
extern crate alloc;
use alloc::collections::BTreeMap;
use alloc::string::String;
use alloc::vec::Vec;

pub type Numar = BTreeMap<&'static str, u64>;

fn adauga(n: &mut Numar, k: &'static str, c: u64) {
    *n.entry(k).or_insert(0) += c;
}

/// Felul paginii păstrate (după semnul ei).
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Fel {
    Politica,
    Indrumare,
    Eseu,
    Supliment,
    Ajutor,
}

impl Fel {
    pub fn nume(self) -> &'static str {
        match self {
            Fel::Politica => "politica",
            Fel::Indrumare => "indrumare",
            Fel::Eseu => "eseu",
            Fel::Supliment => "supliment",
            Fel::Ajutor => "ajutor",
        }
    }
}

/// PW1: începuturile de titlu (după „Wikipedia:”) care se scot: discuții, voturi, cereri, candidaturi, jurnale, arhive
/// de discuții (oameni care semnează), plus Cafeneaua și Oracolul (luate deja pe raftul discuțiilor).
pub const TITLURI_AFARA: &[&str] = &[
    "Pagini de șters", "Pagini de recuperat", "Cafenea", "Oracol", "Candidați", "Candidaturi", "Propuneri",
    "Reevaluări", "Reevaluare", "Nominalizări", "Afișierul", "Cereri", "Sondaj", "Destituiri", "Reclamații",
    "Checkuser", "Schimbarea numelui de utilizator", "Welcome log", "Raport", "Vot", "Alegeri", "Arbitraj",
    "Mediere", "Sfatul Bătrânilor", "Concurs", "Pariu", "Întâlniri", "Comunicate de presă", "Căsuțe de utilizator",
    "Administratori", "Birocrați", "Roboți/Cereri", "Bot/Cereri", "Vandalism", "Unde întreb", "Ajutor nou-venit",
];

/// PW3: șabloanele care scot pagina (inactivă, propunere neadoptată, glumă).
pub const AFARA_SABLOANE: &[(&str, &str)] = &[
    ("Pagină învechită", "INVECHIT"), ("Historical", "INVECHIT"), ("Inactiv", "INVECHIT"),
    ("Propunere", "PROPUNERE"), ("Proposed", "PROPUNERE"), ("Umor", "UMOR"), ("Humor", "UMOR"),
];
/// PW3: categoriile care scot pagina.
pub const AFARA_CATEGORII: &[(&str, &str)] = &[
    ("Pagini învechite", "INVECHIT"), ("Propuneri Wikipedia", "PROPUNERE"),
    ("Propuneri pentru îndrumări Wikipedia", "PROPUNERE"), ("Propuneri pentru politici Wikipedia", "PROPUNERE"),
    ("Umor Wikipedia", "UMOR"),
];

/// v0.3 (PW3b): paginile scoase pentru licență, cu id-ul paginii și motivul (citit de mine în pagină, proba 2).
pub const SCOASE_LICENTA: &[(&str, &str)] = &[
    // „Wikipedia:Alfabetul fonetic românesc”: pagina spune că e copia unui tabel (și a unei note) dintr-un dicționar
    // cu drepturi de autor (ediția 2005); licența paginii nu acoperă textul copiat.
    ("839573", "copia unui tabel dintr-un dicționar cu drepturi"),
];

/// PW4: semnele unei pagini păstrate — șabloanele (numele de la `{{`) și categoriile puse de mână, cu felul lor.
/// Numele șabloanelor sunt cele din arhivă (`Format:Politica Wikipedia`, `Format:Îndrumare`, `Format:Eseu`,
/// `Format:Eseu ghid`, `Format:Supliment`) și redirecționările lor găsite în arhivă (`Policy`, `Guideline`).
pub const SEMNE_SABLOANE: &[(&str, Fel)] = &[
    ("Politica Wikipedia", Fel::Politica), ("Policy", Fel::Politica),
    ("Îndrumare", Fel::Indrumare), ("Guideline", Fel::Indrumare),
    ("Eseu", Fel::Eseu), ("Eseu ghid", Fel::Eseu), ("Supliment", Fel::Supliment),
];
pub const SEMNE_CATEGORII: &[(&str, Fel)] = &[
    ("Politica oficială Wikipedia", Fel::Politica), ("Îndrumări Wikipedia", Fel::Indrumare),
    ("Îndrumări de stil Wikipedia", Fel::Indrumare), ("Wikipedia:Eseuri", Fel::Eseu),
    ("Wikipedia:Eseuri ghid", Fel::Eseu), ("Suplimente politici și îndrumări Wikipedia", Fel::Supliment),
    ("Ajutor Wikipedia", Fel::Ajutor), ("Wikipedia cum-se-face", Fel::Ajutor),
];

/// PW8: cel mai mic număr de cuvinte al unei pagini păstrate.
pub const MIN_CUVINTE: usize = 80;

/// Numele unui șablon sau al unei categorii, adus la o formă de comparat: `_` → spațiu, spațiile strânse, prima literă
/// mică, ș/ț cu virgulă. 0.3.1: spațiul de nedespărțire (U+00A0) și celelalte spații Unicode → spațiu; semnele
/// invizibile de direcție (U+200E, U+200F) și de lățime zero (U+200B–U+200D, U+FEFF) se scot (proba 3: „Vezi și” cu
/// U+00A0 și o categorie terminată în U+200E nu erau recunoscute — o greșeală de program, regula rămâne aceeași).
pub fn forma(s: &str) -> String {
    let mut o = String::new();
    let mut sp = false;
    for c in s.trim().chars() {
        if matches!(c, '\u{200B}' | '\u{200C}' | '\u{200D}' | '\u{200E}' | '\u{200F}' | '\u{FEFF}') {
            continue;
        }
        let c = match c {
            '_' => ' ',
            x if x.is_whitespace() => ' ',
            'ş' => 'ș',
            'ţ' => 'ț',
            'Ş' => 'Ș',
            'Ţ' => 'Ț',
            x => x,
        };
        if c == ' ' {
            sp = true;
            continue;
        }
        if sp && !o.is_empty() {
            o.push(' ');
        }
        sp = false;
        if o.is_empty() {
            for l in c.to_lowercase() {
                o.push(l);
            }
        } else {
            o.push(c);
        }
    }
    o
}

/// Numele șabloanelor folosite în wikitext (`{{Nume|…}}`, `{{Format:Nume}}`), fără cele care încep cu `#` sau `{`.
pub fn sabloane(w: &str) -> Vec<String> {
    let mut v = Vec::new();
    let b = w.as_bytes();
    let mut i = 0;
    while i + 1 < b.len() {
        if b[i] == b'{' && b[i + 1] == b'{' {
            let mut j = i + 2;
            while j < b.len() && b[j] == b'{' {
                j += 1;
            }
            let st = j;
            while j < b.len() && !matches!(b[j], b'|' | b'}' | b'\n' | b'{') {
                j += 1;
            }
            if let Some(n) = w.get(st..j) {
                let n = n.trim();
                let n = n.strip_prefix("Format:").or_else(|| n.strip_prefix("Template:")).unwrap_or(n);
                if !n.is_empty() && !n.starts_with('#') {
                    v.push(forma(n));
                }
            }
            i = j;
        } else {
            i += 1;
        }
    }
    v
}

/// Categoriile puse în wikitext (`[[Categorie:Nume|cheie]]`, `[[Category:Nume]]`).
pub fn categorii(w: &str) -> Vec<String> {
    let mut v = Vec::new();
    for pre in ["[[Categorie:", "[[Category:", "[[categorie:", "[[category:"] {
        let mut r = w;
        while let Some(k) = r.find(pre) {
            r = &r[k + pre.len()..];
            let f = r.find(|c| c == '|' || c == ']' || c == '\n').unwrap_or(r.len());
            v.push(forma(&r[..f]));
        }
    }
    v
}

fn are(lista: &[String], nume: &str) -> bool {
    let f = forma(nume);
    lista.iter().any(|x| *x == f)
}

/// PW2: orice urmă de semnătură sau de nume de utilizator: legătură spre o pagină de utilizator sau spre contribuțiile
/// cuiva, șabloanele de chemare a unui utilizator, ora unei semnături („12:34 (EET)”).
pub fn semnata(w: &str) -> bool {
    const LEG: &[&str] = &[
        "utilizator:", "utilizatoare:", "user:", "discuție utilizator:", "discuţie utilizator:", "user talk:",
        "discuție utilizatoare:", "special:contribuții/", "special:contribuţii/", "special:contributions/",
    ];
    let mic = w.to_lowercase();
    let mut r = mic.as_str();
    while let Some(k) = r.find("[[") {
        r = &r[k + 2..];
        let mut t = r.trim_start_matches(|c| c == ':' || c == ' ');
        // v0.2 (PW2b): legăturile spre alt proiect / altă limbă (`[[en:User:…]]`, `[[:m:User:…]]`)
        for _ in 0..2 {
            if let Some(k) = t.find(':') {
                let pre = &t[..k];
                if (pre.len() >= 1 && pre.len() <= 3 && pre.chars().all(|c| c.is_ascii_lowercase())) || pre == "meta" || pre == "wikt" || pre == "commons" {
                    if !LEG.iter().any(|p| t.starts_with(p)) {
                        t = t[k + 1..].trim_start_matches(|c| c == ':' || c == ' ');
                    }
                }
            }
        }
        if LEG.iter().any(|p| t.starts_with(p)) {
            return true;
        }
    }
    let sab = sabloane(w);
    const CHEMARI: &[&str] = &["u", "ping", "re", "reply to", "utilizator", "user", "nesemnat", "unsigned", "semnătură"];
    if CHEMARI.iter().any(|c| are(&sab, c)) {
        return true;
    }
    for z in [" (EET)", " (EEST)", " (UTC)", " (CET)", " (CEST)"] {
        let mut r = w;
        while let Some(k) = r.find(z) {
            let ina = &r.as_bytes()[..k];
            let n = ina.len();
            if n >= 5 && ina[n - 3] == b':' && ina[n - 1].is_ascii_digit() && ina[n - 2].is_ascii_digit()
                && ina[n - 4].is_ascii_digit()
            {
                return true;
            }
            r = &r[k + z.len()..];
        }
    }
    false
}

/// PW0–PW4 pe wikitext: felul paginii sau motivul scoaterii.
pub fn judeca_wikitext(titlu: &str, ns: &str, redirect: bool, w: &str) -> Result<Fel, &'static str> {
    if ns != "4" && ns != "12" {
        return Err("SPATIU");
    }
    if redirect || w.trim_start().to_lowercase().starts_with("#redirect") {
        return Err("REDIRECT");
    }
    if ns == "4" {
        let r = titlu.strip_prefix("Wikipedia:").unwrap_or(titlu);
        let r = forma(r);
        if TITLURI_AFARA.iter().any(|p| r.starts_with(forma(p).as_str())) {
            return Err("TITLU");
        }
    }
    if titlu.contains("/Arhiv") || titlu.contains("/arhiv") {
        return Err("TITLU");
    }
    if semnata(w) {
        return Err("SEMNATA");
    }
    // PW3b (v0.3) se aplică după id, în program: vezi [`scoasa_licenta`].
    let sab = sabloane(w);
    let cat = categorii(w);
    for (n, m) in AFARA_SABLOANE {
        if are(&sab, n) {
            return Err(m);
        }
    }
    for (n, m) in AFARA_CATEGORII {
        if are(&cat, n) {
            return Err(m);
        }
    }
    if ns == "12" {
        return Ok(Fel::Ajutor);
    }
    for (n, f) in SEMNE_SABLOANE {
        if are(&sab, n) {
            return Ok(*f);
        }
    }
    for (n, f) in SEMNE_CATEGORII {
        if are(&cat, n) {
            return Ok(*f);
        }
    }
    Err("FARA_MARCAJ")
}

fn cuvinte(s: &str) -> usize {
    s.split_whitespace().filter(|w| w.chars().any(|c| c.is_alphabetic())).count()
}

/// O „comandă rapidă” (`WP:NPOV`, `WP:PDVN`, `AJ:X`): un cuvânt cu două-trei litere mari, `:` și litere mari / cifre.
fn scurtatura(w: &str) -> bool {
    let w = w.trim_matches(|c: char| c == ',' || c == ';' || c == '.' || c == '(' || c == ')');
    match w.split_once(':') {
        Some((a, b)) => {
            matches!(a, "WP" | "W" | "AJ" | "H" | "Wikipedia" | "Ajutor" | "WT" | "MOS")
                && !b.is_empty()
                && b.chars().all(|c| c.is_uppercase() || c.is_ascii_digit() || c == '-' || c == '/' || c == '#')
        }
        None => false,
    }
}

/// PW5: curățarea rândurilor textului desfăcut (după `normalizeaza`): scoate rândurile care sunt doar comenzi rapide,
/// rândurile cu `[…]` și sub 4 cuvinte, rândurile casetelor de sus („Această pagină este…” ale șabloanelor rămase în
/// text), rândurile goale de la capete. Întoarce textul și numărătorile pe regulă.
pub fn curata(t: &str, n: &mut Numar) -> String {
    let mut o: Vec<&str> = Vec::new();
    for r in t.split('\n') {
        let rr = r.trim();
        if rr.is_empty() {
            if !o.is_empty() && !o.last().map(|x| x.is_empty()).unwrap_or(true) {
                o.push("");
            }
            continue;
        }
        let ws: Vec<&str> = rr.split_whitespace().collect();
        if ws.iter().all(|w| scurtatura(w) || *w == "Scurtătură:" || *w == "Scurtături:" || *w == "Prescurtare:"
            || *w == "Prescurtări:" || *w == "Comandă" || *w == "rapidă:" || *w == "Comenzi" || *w == "rapide:")
        {
            adauga(n, "rand_scurtaturi", 1);
            continue;
        }
        if rr.contains("[…]") && cuvinte(rr) < 4 {
            adauga(n, "rand_gaura", 1);
            continue;
        }
        o.push(rr);
    }
    while o.last().map(|x| x.is_empty()).unwrap_or(false) {
        o.pop();
    }
    let mut s = String::new();
    for (i, r) in o.iter().enumerate() {
        if i > 0 {
            s.push('\n');
        }
        s.push_str(r);
    }
    s
}

fn contact(t: &str) -> bool {
    // e-mail: litere@litere.litere
    for (k, _) in t.match_indices('@') {
        let a = t[..k].chars().rev().take_while(|c| c.is_alphanumeric() || *c == '.' || *c == '_' || *c == '-').count();
        let d = &t[k + 1..];
        let b: String = d.chars().take_while(|c| c.is_alphanumeric() || *c == '.' || *c == '-').collect();
        if a > 0 && b.contains('.') && !b.ends_with('.') {
            return true;
        }
    }
    // telefon: 9 sau mai multe cifre, cu cel mult un semn (spațiu . - /) între ele, sau +40 / 07 urmat de cifre
    let v: Vec<char> = t.chars().collect();
    let mut i = 0;
    while i < v.len() {
        if v[i].is_ascii_digit() || (v[i] == '+' && v.get(i + 1).map(|c| c.is_ascii_digit()).unwrap_or(false)) {
            let mut j = i;
            let mut cif = 0;
            let mut sep = 0;
            while j < v.len() {
                if v[j].is_ascii_digit() {
                    cif += 1;
                    sep = 0;
                } else if (v[j] == ' ' || v[j] == '.' || v[j] == '-' || v[j] == '/') && sep == 0 && cif > 0 {
                    sep = 1;
                } else if v[j] == '+' && j == i {
                } else {
                    break;
                }
                j += 1;
            }
            let bucata: String = v[i..j].iter().collect();
            let are_sep = bucata.trim().contains(|c| c == ' ' || c == '-' || c == '/');
            if cif >= 9 && (are_sep || bucata.starts_with("+4") || bucata.starts_with("07")) {
                return true;
            }
            i = j.max(i + 1);
        } else {
            i += 1;
        }
    }
    false
}

const EN: &[&str] = &["the", "of", "and", "to", "is", "in", "that", "for", "with", "this", "you", "are", "be", "it", "not", "on", "as", "or"];
const RO: &[&str] = &["și", "de", "la", "în", "că", "pe", "cu", "nu", "este", "sau", "un", "o", "se", "care", "din", "pentru", "mai", "sunt"];

/// v0.2 (PW5b): secțiunile scoase din wikitext înainte de desfacere (liste de legături, note, surse), de la titlul lor
/// până la următorul titlu de același nivel sau mai sus. Rândurile `[[Categorie:…]]` din ele rămân (forma W2).
pub const SECTIUNI_AFARA: &[&str] = &[
    "vezi și", "vezi si", "vezi", "legături externe", "legături", "linkuri externe", "linkuri utile", "link-uri externe",
    "mai multe informații", "note", "referințe", "bibliografie", "surse", "resurse externe",
];

fn titlu_sectiune(r: &str) -> Option<(usize, String)> {
    let t = r.trim_end();
    if !t.starts_with("==") {
        return None;
    }
    let st = t.chars().take_while(|c| *c == '=').count();
    let dr = t.chars().rev().take_while(|c| *c == '=').count();
    if dr < 2 || t.len() <= st + dr {
        return None;
    }
    let niv = st.min(dr);
    let interior = &t[niv..t.len() - niv];
    Some((niv, forma(interior.trim().trim_matches('\'').trim())))
}

/// PW5b: wikitext-ul fără secțiunile din [`SECTIUNI_AFARA`]; al doilea număr = câte secțiuni scoase.
pub fn fara_sectiuni(w: &str) -> (String, u64) {
    let mut o = String::with_capacity(w.len());
    let mut taie: Option<usize> = None;
    let mut n = 0u64;
    for r in w.split_inclusive('\n') {
        if let Some((niv, nume)) = titlu_sectiune(r) {
            if let Some(t) = taie {
                if niv <= t {
                    taie = None;
                }
            }
            if taie.is_none() && SECTIUNI_AFARA.iter().any(|x| forma(x) == nume) {
                taie = Some(niv);
                n += 1;
                continue;
            }
        }
        if taie.is_some() {
            let rr = r.trim_start();
            if rr.starts_with("[[Categorie:") || rr.starts_with("[[Category:") {
                o.push_str(r);
            }
            continue;
        }
        o.push_str(r);
    }
    (o, n)
}

/// v0.2 (PW5c): adresele web (`http://…`, `https://…`, `www.…`, până la primul spațiu) scoase din text; rândurile rămase
/// sub 3 cuvinte se scot. Întoarce textul, câte adrese și câte rânduri.
pub fn fara_adrese(t: &str) -> (String, u64, u64) {
    let (mut na, mut nr) = (0u64, 0u64);
    let mut o: Vec<String> = Vec::new();
    for r in t.split('\n') {
        if !(r.contains("http://") || r.contains("https://") || r.contains("www.")) {
            o.push(String::from(r));
            continue;
        }
        let mut s = String::new();
        let mut rest = r;
        loop {
            let k = ["http://", "https://", "www."].iter().filter_map(|p| rest.find(p)).min();
            match k {
                None => {
                    s.push_str(rest);
                    break;
                }
                Some(k) => {
                    s.push_str(&rest[..k]);
                    let f = rest[k..].find(|c: char| c.is_whitespace()).map(|x| k + x).unwrap_or(rest.len());
                    rest = &rest[f..];
                    na += 1;
                }
            }
        }
        let s = String::from(s.trim_end());
        if cuvinte(&s) < 3 {
            nr += 1;
            continue;
        }
        o.push(s);
    }
    let mut s = String::new();
    for (i, r) in o.iter().enumerate() {
        if i > 0 {
            s.push('\n');
        }
        s.push_str(r);
    }
    (s, na, nr)
}

/// Semnele de marcaj rămase la 1.000 de caractere (`{{ }} [[ ]] < > =`).
pub fn marcaj_la_mie(t: &str) -> f64 {
    let n = t.chars().count();
    if n == 0 {
        return 0.0;
    }
    let m: usize = ["{{", "}}", "[[", "]]", "<", ">", "="].iter().map(|x| t.matches(x).count()).sum();
    1000.0 * m as f64 / n as f64
}

/// Procentul literelor cu diacritice românești (ă â î ș ț) din toate literele.
pub fn diacritice_la_suta(t: &str) -> f64 {
    let (mut l, mut d) = (0usize, 0usize);
    for c in t.chars() {
        if c.is_alphabetic() {
            l += 1;
            if "ăâîșțĂÂÎȘȚ".contains(c) {
                d += 1;
            }
        }
    }
    if l == 0 { 0.0 } else { 100.0 * d as f64 / l as f64 }
}

/// PW6: marcajul peste care pagina se scoate (`MARCAJ`): mai mult de 8 semne la 1.000 de caractere.
pub const MAX_MARCAJ: f64 = 8.0;
/// PW7b: sub 2 % litere cu diacritice → `FARA_DIACRITICE` (textul scris fără ă î ș ț).
pub const MIN_DIACRITICE: f64 = 2.0;

/// PW6–PW8 pe textul curățat (v0.2). `GAURA` (orice `[…]` rămas) nu e aici: textul nu se aruncă, merge deoparte
/// (`gauri.jsonl`, „de citit după”, ca la `wiki_nou` și `CITITOR.md`) — o hotărăște programul.
pub fn judeca_text(t: &str) -> Result<(), &'static str> {
    if contact(t) {
        return Err("CONTACT");
    }
    let (mut en, mut ro) = (0usize, 0usize);
    for w in t.split(|c: char| !c.is_alphabetic()) {
        if w.is_empty() {
            continue;
        }
        let m = w.to_lowercase();
        if EN.contains(&m.as_str()) {
            en += 1;
        }
        if RO.contains(&m.as_str()) {
            ro += 1;
        }
    }
    if en > ro {
        return Err("ALTA_LIMBA");
    }
    if diacritice_la_suta(t) < MIN_DIACRITICE {
        return Err("FARA_DIACRITICE");
    }
    if marcaj_la_mie(t) > MAX_MARCAJ {
        return Err("MARCAJ");
    }
    if cuvinte(t) < MIN_CUVINTE {
        return Err("SCURT");
    }
    Ok(())
}

/// PW3b: pagina e pe lista [`SCOASE_LICENTA`].
pub fn scoasa_licenta(id: &str) -> bool {
    SCOASE_LICENTA.iter().any(|(i, _)| *i == id)
}

/// PW8b (v0.3) `GOL_ASCUNS`: în wikitext, un rând care se termină în „:” și al cărui rând următor (după semnele de
/// listă `* # : ;`) începe cu un șablon, o imagine, o galerie sau un tabel — exemplul anunțat se pierde la desfacere
/// fără să lase `[…]` („Această casetă arată astfel:” și apoi nimic). Șabloanele care doar scriu numele unui șablon
/// (`{{f|…}}`, `{{tl|…}}`, `{{tlx|…}}`) nu se socotesc: desfacerea le scrie.
pub fn gol_ascuns(w: &str) -> bool {
    let r: Vec<&str> = w.split('\n').map(|x| x.trim()).collect();
    for i in 0..r.len() {
        if !r[i].ends_with(':') {
            continue;
        }
        let mut j = i + 1;
        while j < r.len() && r[j].is_empty() {
            j += 1;
        }
        if j >= r.len() {
            continue;
        }
        let n = r[j].trim_start_matches(|c| c == '*' || c == '#' || c == ':' || c == ';' || c == ' ');
        let mic = n.to_lowercase();
        if mic.starts_with("{{f|") || mic.starts_with("{{tl|") || mic.starts_with("{{tlx|") {
            continue;
        }
        if n.starts_with("{{") || n.starts_with("{|") || mic.starts_with("<gallery")
            || ["[[fișier:", "[[file:", "[[imagine:", "[[image:"].iter().any(|p| mic.starts_with(p))
        {
            return true;
        }
    }
    false
}

/// Textul are o gaură lăsată de desfacere (`[…]`).
pub fn are_gaura(t: &str) -> bool {
    t.contains("[…]")
}

pub fn numar_cuvinte(t: &str) -> usize {
    cuvinte(t)
}
