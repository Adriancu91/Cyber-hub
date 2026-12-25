//! `curata_mic`: curăță cele trei arhive Wikimedia mici în română — Wikimanuale (`carti`), Wikivoyage (`calatorii`),
//! Wikiștiri (`stiri`) — după regulile scrise în `biblioteca/retete/wikimedia-ro-mic/RETETA.md` §4 (tura a
//! optsprezecea, 25 dec 2026). Aceleași reguli la fiecare rulare; programul **nu scrie niciun cuvânt nou**: doar scoate
//! rânduri și pagini, pune ș/ț cu virgulă în locul celor cu sedilă, pune la loc numele paginii acolo unde arhiva avea
//! șablonul numelui (`{{PAGENAME}}`) și, la știri, pune ca prim rând data scrisă de autori în pagină.
//!
//! Intrările pe pagină: textul desfăcut de `desface --plin --formule latex` (`pachet_kronos`), wikitext-ul aceleiași
//! pagini (`desface --wikitext`) și data ultimei revizii (din arhiva XML). Ordinea regulilor (primul motiv câștigă):
//! 1. `REVIZIE_DUPA_2022` — ultima revizie după 31 dec 2022 (Î17);
//! 2. doar la cărți: `GRUP_I17` (grupul despre custodie, divorț, CEDO — după numele cărții, categorii, „vs.” în titlu,
//!    cuvintele „custodi”, „alienare”, „alienării”, „cedo” în wikitext), `PAGINA_PROIECTULUI`, `COD_PIERDUT` (cărțile
//!    de LaTeX: desfacerea pierde codul), `DATE_PERSONALE` (lista din `DATE_PERSONALE`), `DEOPARTE_I45` (sfaturi
//!    medicale, numerologie, astrologie, poker — până hotărăște centrul);
//! 3. doar la știri: `PRELUARE_SETIMES` (Î16), `FARA_DATA` (Î5);
//! 4. curățarea rândurilor (`curata`), apoi la știri `MINORI_CONCURS` (Î16), `CONTACT` (adresă de e-mail sau telefon);
//! 5. `ALTA_LIMBA` (mai multe cuvinte mărunte englezești decât românești), `GAURI` (5 sau mai multe `[…]`),
//!    `SCURT` (sub 300 de litere în rânduri de cel puțin 6 cuvinte); `DUBLURA` o hotărăște programul de deasupra.
#![no_std]
extern crate alloc;
use alloc::collections::BTreeMap;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Proiect {
    Carti,
    Calatorii,
    Stiri,
}

impl Proiect {
    pub fn din(s: &str) -> Option<Proiect> {
        match s {
            "carti" => Some(Proiect::Carti),
            "calatorii" => Some(Proiect::Calatorii),
            "stiri" => Some(Proiect::Stiri),
            _ => None,
        }
    }
}

/// Numărătorile rândurilor scoase, pe reguli.
pub type Numar = BTreeMap<&'static str, u64>;

fn adauga(n: &mut Numar, k: &'static str) {
    *n.entry(k).or_insert(0) += 1;
}

pub const DATE_PERSONALE: &[&str] = &["Ion Cîrnaț"];
const GRUP: &[&str] = &["custodi", "divor", "alien", "minor", "copil", "cedo", "legii 272", "cod civil", "pensia de întreținere"];
const DEOPARTE: &[&str] = &[
    "medicină", "artroplastia", "primul ajutor", "psihologie clinică", "numerologie", "poker", "feng shui", "ba zi",
];
const SECT: &[&str] = &[
    "legături externe", "link-uri", "linkuri", "legături", "surse", "sursă", "sursa", "referințe", "note",
    "bibliografie", "vezi și", "vezi si", "vezi", "links", "legături web", "legături utile",
    "legături externe/linkuri web", "legături externe / referințe", "știri înrudite", "a se vedea și",
    "vezi de asemenea",
];
const RO: &[&str] = &["și", "în", "de", "la", "cu", "este", "pe", "care", "din", "nu", "o", "un", "se", "sunt", "sau", "mai", "ca", "pentru"];
const EN: &[&str] = &["the", "and", "of", "to", "is", "that", "for", "with", "are", "this", "it", "be", "by", "or", "as", "from"];
const LUNI: &[&str] = &[
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august", "septembrie", "octombrie",
    "noiembrie", "decembrie",
];
pub const GAURA: &str = "[…]";

fn w(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

fn mic(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    for c in s.chars() {
        for l in c.to_lowercase() {
            o.push(l);
        }
    }
    o
}

/// ş ţ Ş Ţ (cu sedilă) → ș ț Ș Ț (cu virgulă).
pub fn sedila(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            '\u{15f}' => '\u{219}',
            '\u{15e}' => '\u{218}',
            '\u{163}' => '\u{21b}',
            '\u{162}' => '\u{21a}',
            c => c,
        })
        .collect()
}

fn cuvinte(s: &str) -> usize {
    s.split_whitespace().count()
}

/// Titlurile de secțiune din wikitext (`== Nume ==`), cu nivelul (numărul cel mai mic de `=` de la cele două capete);
/// primul nivel găsit pentru un nume rămâne.
pub fn titluri(wt: &str) -> Vec<(String, usize)> {
    let mut m: Vec<(String, usize)> = Vec::new();
    for ln in wt.split('\n') {
        let l = ln.trim();
        let a = l.bytes().take_while(|&b| b == b'=').count();
        if a < 2 || a == l.len() || !l.ends_with('=') {
            continue;
        }
        let rest = &l[a..];
        let z = rest.bytes().rev().take_while(|&b| b == b'=').count();
        let nume = rest[..rest.len() - z].trim().trim_matches('\'').trim();
        if nume.is_empty() || m.iter().any(|(k, _)| k == nume) {
            continue;
        }
        m.push((String::from(nume), a.min(z)));
    }
    m
}

fn nivel(t: &[(String, usize)], s: &str) -> Option<usize> {
    t.iter().find(|(k, _)| k == s).map(|(_, v)| *v)
}

fn sari_ws(c: &[char], mut i: usize) -> usize {
    while i < c.len() && c[i].is_whitespace() {
        i += 1;
    }
    i
}

fn la(c: &[char], i: usize, s: &str) -> bool {
    let mut k = i;
    for x in s.chars() {
        if k >= c.len() || c[k] != x {
            return false;
        }
        k += 1;
    }
    true
}

/// Numele categoriilor din wikitext (`[[Categorie:X|…]]`, `[[categorie:X]]`, `[[Category:X]]`).
pub fn categorii(wt: &str) -> Vec<String> {
    let c: Vec<char> = wt.chars().collect();
    let mut o: Vec<String> = Vec::new();
    let mut i = 0;
    while i + 1 < c.len() {
        if !(c[i] == '[' && c[i + 1] == '[') {
            i += 1;
            continue;
        }
        let mut k = sari_ws(&c, i + 2);
        let mut ok = false;
        if k < c.len() && (c[k] == 'C' || c[k] == 'c') {
            if la(&c, k + 1, "ategorie") {
                k += 9;
                ok = true;
            } else if la(&c, k + 1, "ategory") {
                k += 8;
                ok = true;
            }
        }
        if ok {
            k = sari_ws(&c, k);
            if k < c.len() && c[k] == ':' {
                k = sari_ws(&c, k + 1);
                let s = k;
                while k < c.len() && c[k] != ']' && c[k] != '|' {
                    k += 1;
                }
                if k > s {
                    let v: String = c[s..k].iter().collect();
                    let v = String::from(v.trim());
                    if !o.contains(&v) {
                        o.push(v);
                    }
                    i = k;
                    continue;
                }
            }
        }
        i += 1;
    }
    o
}

/// `[[țintă|text]]` → `text`, `[[text]]` → `text`.
pub fn desfa_legaturi(s: &str) -> String {
    let c: Vec<char> = s.chars().collect();
    let mut o = String::new();
    let mut i = 0;
    while i < c.len() {
        if i + 1 < c.len() && c[i] == '[' && c[i + 1] == '[' {
            let mut k = i + 2;
            while k < c.len() && c[k] != ']' {
                k += 1;
            }
            if k + 1 < c.len() && c[k + 1] == ']' {
                let inn = &c[i + 2..k];
                let p = inn.iter().position(|&x| x == '|');
                let g: &[char] = match p {
                    Some(p) => &inn[p + 1..],
                    None => inn,
                };
                o.extend(g.iter());
                i = k + 2;
                continue;
            }
        }
        o.push(c[i]);
        i += 1;
    }
    o
}

fn are_an(v: &str) -> bool {
    let c: Vec<char> = v.chars().collect();
    for i in 0..c.len() {
        if i + 4 > c.len() {
            break;
        }
        let a = (c[i] == '1' && c[i + 1] == '9') || (c[i] == '2' && c[i + 1] == '0');
        if a && c[i + 2].is_ascii_digit() && c[i + 3].is_ascii_digit()
            && (i == 0 || !w(c[i - 1]))
            && (i + 4 == c.len() || !w(c[i + 4]))
        {
            return true;
        }
    }
    false
}

/// Data știrii, așa cum e scrisă de autori: întâi `{{byline|dată=…}}`, apoi o dată îngroșată (`'''…'''`) în primele
/// 600 de caractere. Întoarce (data, `true` dacă e din `byline`).
pub fn data_stire(wt: &str) -> Option<(String, bool)> {
    let c: Vec<char> = wt.chars().collect();
    let mut i = 0;
    while i + 1 < c.len() {
        if c[i] == '{' && c[i + 1] == '{' {
            let mut k = sari_ws(&c, i + 2);
            if k < c.len() && (c[k] == 'B' || c[k] == 'b') && la(&c, k + 1, "yline") {
                k = sari_ws(&c, k + 6);
                if k < c.len() && c[k] == '|' {
                    let s = k + 1;
                    let mut e = s;
                    while e < c.len() && c[e] != '}' {
                        e += 1;
                    }
                    if e + 1 < c.len() && c[e + 1] == '}' {
                        let inn: String = c[s..e].iter().collect();
                        for part in inn.split('|') {
                            let (kk, v) = match part.find('=') {
                                Some(p) => (&part[..p], &part[p + 1..]),
                                None => (part, ""),
                            };
                            if kk.trim() == "dată" {
                                let v = desfa_legaturi(v);
                                let v: Vec<&str> = v.split_whitespace().collect();
                                let v = v.join(" ");
                                if !v.is_empty() {
                                    return Some((v, true));
                                }
                            }
                        }
                        break;
                    }
                }
            }
        }
        i += 1;
    }
    let n = c.len().min(600);
    let c = &c[..n];
    let mut i = 0;
    while i + 3 <= n {
        if c[i] == '\'' && c[i + 1] == '\'' && c[i + 2] == '\'' {
            let s = i + 3;
            let mut e = s;
            while e < n && c[e] != '\'' && c[e] != '\n' {
                e += 1;
            }
            let l = e - s;
            if (4..=60).contains(&l) && e + 3 <= n && c[e] == '\'' && c[e + 1] == '\'' && c[e + 2] == '\'' {
                let v: String = c[s..e].iter().collect();
                let v = desfa_legaturi(&v);
                let v = String::from(v.trim());
                let vm = mic(&v);
                if LUNI.iter().any(|l| vm.contains(l)) && are_an(&v) {
                    return Some((v, false));
                }
                return None;
            }
        }
        i += 1;
    }
    None
}

fn interwiki(st: &str) -> bool {
    if cuvinte(st) > 8 {
        return false;
    }
    for p in ["http://", "https://"] {
        if let Some(r) = st.strip_prefix(p) {
            if !r.is_empty() && !r.chars().any(|c| c.is_whitespace()) {
                return true;
            }
        }
    }
    let c: Vec<char> = st.chars().collect();
    if c.is_empty() || !c[0].is_ascii_lowercase() {
        return false;
    }
    let mut k = 1;
    while k < c.len() && (c[k].is_ascii_lowercase() || c[k] == '-') {
        k += 1;
    }
    if k >= c.len() || c[k] != ':' {
        return false;
    }
    k += 1;
    if k >= c.len() || !c[k].is_ascii_uppercase() {
        return false;
    }
    k += 1;
    while k < c.len() && !c[k].is_whitespace() && c[k] != ':' {
        k += 1;
    }
    k < c.len() && c[k] == ':' && k + 1 < c.len() && !c[k + 1].is_whitespace()
}

fn litera_luna(c: char) -> bool {
    c.is_ascii_alphabetic() || "ăâîșțĂÂÎȘȚ".contains(c)
}

/// O semnătură la capătul rândului: „… 24 iun 2005 23:17 (UTC)”.
pub fn semnatura(st: &str) -> bool {
    let c: Vec<char> = st.chars().collect();
    let t: Vec<char> = " (UTC)".chars().collect();
    if c.len() < t.len() || c[c.len() - t.len()..] != t[..] {
        return false;
    }
    let mut k = c.len() - t.len(); // k = sfârșitul lui „HH:MM”
    let d = |i: usize| c[i].is_ascii_digit();
    if k < 5 || !(d(k - 1) && d(k - 2) && c[k - 3] == ':' && d(k - 4) && d(k - 5)) {
        return false;
    }
    k -= 5;
    if k < 1 || c[k - 1] != ' ' {
        return false;
    }
    k -= 1;
    if k < 4 || !(d(k - 1) && d(k - 2) && d(k - 3) && d(k - 4)) {
        return false;
    }
    k -= 4;
    if k < 1 || c[k - 1] != ' ' {
        return false;
    }
    k -= 1;
    if k >= 1 && c[k - 1] == '.' {
        k -= 1;
    }
    let e = k;
    while k >= 1 && litera_luna(c[k - 1]) {
        k -= 1;
    }
    if k == e || k < 2 || c[k - 1] != ' ' || !d(k - 2) {
        return false;
    }
    true
}

fn rest_legatura(st: &str) -> bool {
    match st.strip_suffix(']') {
        Some(r) => {
            let n = r.chars().count();
            (1..=40).contains(&n) && !r.contains('[') && !r.contains(']')
        }
        None => false,
    }
}

fn vezi_toate(st: &str) -> bool {
    let r = if let Some(r) = st.strip_prefix("...") {
        r
    } else if let Some(r) = st.strip_prefix('…') {
        r
    } else {
        return false;
    };
    let r = r.trim_start();
    let r = r.strip_prefix("vezi ").filter(|x| x.starts_with("toate")).unwrap_or(r);
    match r.strip_prefix("toate") {
        Some(x) => x.chars().next().map_or(true, |c| !w(c)),
        None => false,
    }
}

/// Curăță textul unei pagini (fără să scrie nimic nou). Întoarce textul și numărătorile pe reguli.
pub fn curata(p: Proiect, text: &str, wt: &str, titlu: &str) -> (String, Numar) {
    let mut n = Numar::new();
    let mut text = sedila(text);
    let cats: Vec<String> = categorii(wt).iter().map(|c| sedila(c)).collect();
    let tt: Vec<(String, usize)> = {
        let mut v: Vec<(String, usize)> = Vec::new();
        for (k, l) in titluri(wt) {
            let k = sedila(&k);
            // ca un dicționar: același nume după ș/ț → nivelul de mai târziu rămâne
            match v.iter_mut().find(|(a, _)| *a == k) {
                Some(x) => x.1 = l,
                None => v.push((k, l)),
            }
        }
        v
    };
    if wt.contains("{{PAGENAME}}") {
        let (a, rest) = match text.find('\n') {
            Some(i) => (&text[..i], &text[i..]),
            None => (&text[..], ""),
        };
        if a.contains(GAURA) {
            let t = String::from(a).replacen(GAURA, titlu, 1) + rest;
            text = t;
            adauga(&mut n, "pagename");
        }
    }
    let mut lines: Vec<&str> = Vec::new();
    for ln in text.split('\n') {
        let s = ln.trim_end();
        if !s.is_empty() && s.len() == s.trim_start().len() {
            let c = cats.iter().any(|c| c == s) || s.strip_prefix(GAURA).map_or(false, |r| cats.iter().any(|c| c == r));
            if c {
                adauga(&mut n, "categorie");
                continue;
            }
        }
        let st = s.trim();
        if interwiki(st) {
            adauga(&mut n, "interwiki");
            continue;
        }
        if !st.is_empty()
            && (st.starts_with('←') || st.starts_with("<<") || st.ends_with('→') || st.ends_with(">>") || st.ends_with('↑'))
        {
            adauga(&mut n, "nav");
            continue;
        }
        if semnatura(st) {
            adauga(&mut n, "semnatura");
            continue;
        }
        if st == GAURA {
            adauga(&mut n, "gaura_singura");
            continue;
        }
        if ["[Imagine:", "[Fișier:", "[File:", "[Image:"].iter().any(|x| st.starts_with(x)) {
            adauga(&mut n, "rest_imagine");
            continue;
        }
        if rest_legatura(st) {
            adauga(&mut n, "rest_legatura");
            continue;
        }
        if vezi_toate(st) {
            adauga(&mut n, "nav");
            continue;
        }
        if p == Proiect::Calatorii
            && (((st.contains('<') || st.contains('>')) && cuvinte(st) <= 15) || (st.starts_with('<') && st.ends_with('>')))
        {
            adauga(&mut n, "loc_gol_sablon");
            continue;
        }
        lines.push(ln);
    }
    // secțiunile de trimiteri (legături, referințe, „vezi și” …), până la un titlu de același nivel sau mai sus
    let mut out: Vec<&str> = Vec::new();
    let mut taie = 0usize;
    for ln in lines {
        let st = ln.trim();
        if let Some(l) = nivel(&tt, st) {
            if taie > 0 && l <= taie {
                taie = 0;
            }
            if taie == 0 {
                let k = mic(st);
                let k = k.trim_end_matches(':').trim();
                if SECT.contains(&k) {
                    taie = l;
                    adauga(&mut n, "sectiune_trimiteri");
                    continue;
                }
            }
        }
        if taie > 0 {
            continue;
        }
        out.push(ln);
    }
    // titlurile fără text sub ele și etichetele goale („Tel.:”), de la coadă spre cap
    let mut keep = alloc::vec![true; out.len()];
    let mut stare: isize = 0; // 0 = capăt, -1 = text, L > 0 = titlu de nivel L
    for i in (0..out.len()).rev() {
        let s = out[i].trim();
        if s.is_empty() {
            continue;
        }
        if let Some(l) = nivel(&tt, s) {
            let l = l as isize;
            if stare == -1 || (stare > 0 && stare > l) {
                stare = l;
            } else {
                keep[i] = false;
                adauga(&mut n, "titlu_gol");
            }
        } else if s.ends_with(':') && cuvinte(s) <= 3 {
            if stare != -1 {
                keep[i] = false;
                adauga(&mut n, "eticheta_goala");
            }
        } else {
            stare = -1;
        }
    }
    let mut t = String::new();
    let mut prima = true;
    for (l, k) in out.iter().zip(keep.iter()) {
        if *k {
            if !prima {
                t.push('\n');
            }
            t.push_str(l);
            prima = false;
        }
    }
    // cel mult un rând gol la rând; fără rânduri goale la capete
    let mut r = String::with_capacity(t.len());
    let mut nl = 0;
    for c in t.chars() {
        if c == '\n' {
            nl += 1;
            continue;
        }
        if nl > 0 {
            for _ in 0..nl.min(2) {
                r.push('\n');
            }
            nl = 0;
        }
        r.push(c);
    }
    let r = String::from(r.trim_start_matches('\n'));
    (r, n)
}

fn are_cuvant_la_inceput(t: &str, k: &str) -> bool {
    // \bk (început de cuvânt)
    let mut start = 0;
    while let Some(p) = t[start..].find(k) {
        let i = start + p;
        if t[..i].chars().next_back().map_or(true, |c| !w(c)) {
            return true;
        }
        start = i + k.len();
    }
    false
}

fn cuvant_intreg(t: &str, k: &str) -> bool {
    let mut start = 0;
    while let Some(p) = t[start..].find(k) {
        let i = start + p;
        let j = i + k.len();
        if t[..i].chars().next_back().map_or(true, |c| !w(c)) && t[j..].chars().next().map_or(true, |c| !w(c)) {
            return true;
        }
        start = i + k.len();
    }
    false
}

fn vs_in_titlu(t: &str) -> bool {
    let c: Vec<char> = t.chars().collect();
    for i in 0..c.len() {
        if i + 1 < c.len() && (c[i] == 'v' || c[i] == 'V') && (c[i + 1] == 's' || c[i + 1] == 'S') && (i == 0 || !w(c[i - 1])) {
            let mut k = i + 2;
            if k < c.len() && c[k].is_whitespace() {
                return true;
            }
            if k < c.len() && c[k] == '.' {
                k += 1;
                if k < c.len() && c[k].is_whitespace() {
                    return true;
                }
            }
        }
    }
    false
}

fn e_w_punct_minus(c: char) -> bool {
    w(c) || c == '.' || c == '-'
}

/// O adresă de e-mail (`x@y.z`) în text.
pub fn are_email(t: &str) -> bool {
    let c: Vec<char> = t.chars().collect();
    for i in 0..c.len() {
        if c[i] != '@' || i == 0 || !e_w_punct_minus(c[i - 1]) {
            continue;
        }
        let mut k = i + 1;
        while k < c.len() && (w(c[k]) || c[k] == '-') {
            k += 1;
        }
        if k > i + 1 && k + 1 < c.len() && c[k] == '.' && (w(c[k + 1]) || c[k + 1] == '.') {
            return true;
        }
    }
    false
}

/// Un număr de telefon românesc (`0` + 9–11 cifre, cu `-`, `.` sau spațiu între grupe) în text.
pub fn are_telefon(t: &str) -> bool {
    let c: Vec<char> = t.chars().collect();
    let cif = |i: usize, n: usize| i + n <= c.len() && c[i..i + n].iter().all(|x| x.is_ascii_digit());
    for i in 0..c.len() {
        if c[i] != '0' || (i > 0 && w(c[i - 1])) {
            continue;
        }
        for a in [2usize, 3] {
            if !cif(i + 1, a) {
                continue;
            }
            let p1 = i + 1 + a;
            for s1 in [0usize, 1] {
                if s1 == 1 && !(p1 < c.len() && "-. ".contains(c[p1])) {
                    continue;
                }
                let p2 = p1 + s1;
                if !cif(p2, 3) {
                    continue;
                }
                let p3 = p2 + 3;
                for s2 in [0usize, 1] {
                    if s2 == 1 && !(p3 < c.len() && "-. ".contains(c[p3])) {
                        continue;
                    }
                    let p4 = p3 + s2;
                    for b in [3usize, 4] {
                        if cif(p4, b) && (p4 + b == c.len() || !w(c[p4 + b])) {
                            return true;
                        }
                    }
                }
            }
        }
    }
    false
}

fn litere_bune(t: &str) -> usize {
    t.split('\n').filter(|l| cuvinte(l) >= 6).map(|l| l.chars().filter(|c| c.is_alphabetic()).count()).sum()
}

fn limba_engleza(t: &str) -> bool {
    let (mut ro, mut en) = (0usize, 0usize);
    for x in t.split_whitespace() {
        let x = x.trim_matches(|c| ".,;:!?()\"„”«»".contains(c));
        let x = mic(x);
        if RO.contains(&x.as_str()) {
            ro += 1;
        }
        if EN.contains(&x.as_str()) {
            en += 1;
        }
    }
    en > ro
}

/// O pagină a arhivei: id, titlu, textul desfăcut, wikitext-ul și data ultimei revizii (`AAAA-LL-ZZTHH:MM:SSZ`).
pub struct Pagina<'a> {
    pub id: &'a str,
    pub titlu: &'a str,
    pub text: &'a str,
    pub wt: &'a str,
    pub revizie: &'a str,
}

/// Judecă o pagină: `Ok(text curat)` sau `Err(motiv)`. `n` adună numărătorile curățării doar pentru paginile intrate;
/// `gaura_byline` se numără pentru fiecare știre care ajunge la pasul acela.
pub fn judeca(p: Proiect, g: &Pagina, n: &mut Numar) -> Result<String, &'static str> {
    if g.revizie > "2022-12-31T23:59:59Z" {
        return Err("REVIZIE_DUPA_2022");
    }
    if p == Proiect::Carti {
        let carte = mic(g.titlu.split('/').next().unwrap_or(""));
        let wl = mic(g.wt);
        if GRUP.iter().any(|k| carte.contains(k))
            || categorii(g.wt).iter().any(|c| {
                let c = mic(c);
                GRUP.iter().any(|k| c.contains(k))
            })
            || vs_in_titlu(g.titlu)
            || ["custodi", "alienare", "alienării"].iter().any(|k| wl.contains(k))
            || cuvant_intreg(&wl, "cedo")
        {
            return Err("GRUP_I17");
        }
        if carte.starts_with("pagina principală") {
            return Err("PAGINA_PROIECTULUI");
        }
        if carte.starts_with("latex") {
            return Err("COD_PIERDUT");
        }
        if DATE_PERSONALE.contains(&g.titlu) {
            return Err("DATE_PERSONALE");
        }
        if DEOPARTE.iter().any(|k| carte.starts_with(k)) {
            return Err("DEOPARTE_I45");
        }
    }
    let mut data: Option<(String, bool)> = None;
    if p == Proiect::Stiri {
        if mic(g.wt).contains("setimes") {
            return Err("PRELUARE_SETIMES");
        }
        data = data_stire(g.wt);
        if data.is_none() {
            return Err("FARA_DATA");
        }
    }
    let (mut text, nn) = curata(p, g.text, g.wt, g.titlu);
    if let Some((d, byline)) = data {
        let tl = mic(&text);
        if are_cuvant_la_inceput(&tl, "elev") && (tl.contains("olimpiad") || tl.contains("concurs")) {
            return Err("MINORI_CONCURS");
        }
        if are_email(&text) || are_telefon(&text) {
            return Err("CONTACT");
        }
        if byline {
            if let Some(r) = text.strip_prefix(GAURA) {
                text = String::from(r.trim_start_matches(' '));
                adauga(n, "gaura_byline");
            }
            if !text.starts_with(d.as_str()) {
                let mut t = d.clone();
                t.push_str("\n\n");
                t.push_str(&text);
                text = t;
            }
        }
    }
    if limba_engleza(&text) {
        return Err("ALTA_LIMBA");
    }
    if text.matches(GAURA).count() >= 5 {
        return Err("GAURI");
    }
    if litere_bune(&text) < 300 {
        return Err("SCURT");
    }
    for (k, v) in nn {
        *n.entry(k).or_insert(0) += v;
    }
    Ok(text)
}

/// Data ultimei revizii pe id de pagină, din arhiva XML desfăcută (rânduri `<page>`, primul `<id>`, `<timestamp>`).
pub struct Revizii {
    stare: u8,
    id: Option<String>,
    ts: Option<String>,
    pub date: BTreeMap<String, String>,
}

impl Revizii {
    pub fn nou() -> Revizii {
        Revizii { stare: 0, id: None, ts: None, date: BTreeMap::new() }
    }
    pub fn rand(&mut self, linie: &str) {
        let s = linie.trim();
        if s == "<page>" {
            self.stare = 1;
            self.id = None;
            self.ts = None;
        } else if self.stare == 1 && self.id.is_none() && s.starts_with("<id>") && s.len() >= 9 {
            self.id = Some(String::from(&s[4..s.len() - 5]));
        } else if self.stare >= 1 && s.starts_with("<timestamp>") && s.len() >= 23 {
            self.ts = Some(String::from(&s[11..s.len() - 12]));
        } else if s == "</page>" {
            if let (Some(i), Some(t)) = (self.id.take(), self.ts.take()) {
                self.date.insert(i, t);
            }
            self.stare = 0;
        }
    }
}
