//! `plin v16` (`../SEMNE.md` §17): rândurile tabelelor de episoade și `<includeonly>`.
//!
//! - **`<includeonly>…</includeonly>`**: când pagina e citită direct, conținutul nu se vede (documentația publică a
//!   analizorului, „Transclusion”). Se scoate cu tot conținutul; o etichetă neînchisă rămâne neatinsă (ca la v15).
//! - **`{{Episode list|…}}`** (redirecționare spre „Format:Listă episoade”) scrie un rând de tabel în HTML: o celulă pentru
//!   fiecare parametru dat (chiar gol), într-o ordine fixă, și, dacă `ShortSummary` nu e gol, un rând cu rezumatul. Până la
//!   v15 rândul dispărea, iar tabelul ieșea doar cu capul. Acum, la început de rând și într-un tabel, apelul se scrie ca rând
//!   de tabel wiki, cu aceleași celule; tabelul se desface apoi ca orice tabel. `/sublist` trece parametrii mai departe
//!   (rezumatul îl ascunde doar pe pagina numită în `MainList`; desfacerea nu știe titlul paginii, deci îl scrie mereu).
//! - **`{{Episode table|…}}`** (redirecționare spre „Format:Tabel de episoade”, un modul): un tabel cu capul făcut din
//!   parametri și rândurile din `episodes=`. Se scrie ca tabel wiki: `{|`, capul, rândurile, `|}`.
//!
//! Ordinea celulelor și a coloanelor e luată din paginile publice ale arhivei (șablonul și modulul sunt doar date: ce
//! celule apar și cu ce nume); codul e scris de noi. Fără `std`, fără dependențe.

use alloc::string::String;

use crate::plin::nume;
use crate::plin_piese::{argumente, sfarsit};
use crate::wikitext::mic;

/// Numărătorile pasului.
#[derive(Debug, Default, Clone, Copy, PartialEq, Eq)]
pub struct Episoade {
    /// bucăți `<includeonly>…</includeonly>` scoase
    pub includeonly: usize,
    /// `<includeonly>` fără `</includeonly>`: lăsate
    pub includeonly_neinchise: usize,
    /// rânduri de episod scrise
    pub randuri: usize,
    /// … din care cu rândul de rezumat
    pub rezumate: usize,
    /// tabele `{{Episode table}}` scrise
    pub tabele: usize,
    /// apeluri `Episode list` lăsate (în afara unui tabel)
    pub lasate: usize,
}

const RAND: &[&str] = &["Episode list", "Episode List", "Listă episoade", "Lista episoade", "Episode list/sublist"];
const TABEL: &[&str] = &["Episode table", "Tabel de episoade"];

/// Celulele rândului, în ordinea din „Format:Listă episoade”; titlul (`None`) e mereu acolo.
const CELULE: &[Option<&str>] = &[
    Some("EpisodeNumber"),
    Some("EpisodeNumber2"),
    None,
    Some("Aux1"),
    Some("DirectedBy"),
    Some("WrittenBy"),
    Some("Aux2"),
    Some("Aux3"),
    Some("OriginalAirDate"),
    Some("AltDate"),
    Some("ProdCode"),
    Some("Viewers"),
    Some("Aux4"),
];

fn val<'a>(a: &'a [(String, String)], n: &str) -> Option<&'a str> {
    a.iter().rev().find(|(k, _)| k == n).map(|x| x.1.as_str())
}

/// Scoate `<includeonly>…</includeonly>` (litere mici sau mari, cu alb înainte de `>`).
pub fn fara_includeonly(t: &str, st: &mut Episoade) -> String {
    let m = mic(t);
    const A: &[u8] = b"<includeonly";
    const Z: &[u8] = b"</includeonly";
    if !m.windows(A.len()).any(|w| w == A) {
        return String::from(t);
    }
    // sfârșitul etichetei care începe la `k` cu numele `e` (`>` după alb), dacă e etichetă
    let eticheta = |k: usize, e: &[u8]| -> Option<usize> {
        if !m[k..].starts_with(e) {
            return None;
        }
        let mut z = k + e.len();
        while z < m.len() && matches!(m[z], b' ' | b'\t') {
            z += 1;
        }
        (m.get(z) == Some(&b'>')).then_some(z + 1)
    };
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    let mut k = 0;
    while k < m.len() {
        if let Some(z0) = eticheta(k, A) {
            let mut j = z0;
            let mut inchis = None;
            while j < m.len() {
                if let Some(z1) = eticheta(j, Z) {
                    inchis = Some(z1);
                    break;
                }
                j += 1;
            }
            match inchis {
                Some(z1) => {
                    o.push_str(&t[i..k]);
                    st.includeonly += 1;
                    i = z1;
                    k = z1;
                }
                None => {
                    st.includeonly_neinchise += 1;
                    k = z0;
                }
            }
            continue;
        }
        k += 1;
    }
    o.push_str(&t[i..]);
    o
}

/// Rândul de tabel wiki pentru un apel `Episode list` (fără `|-` dinainte, adăugat de cel care cheamă).
fn rand(a: &[(String, String)], st: &mut Episoade) -> String {
    let mut o = String::from("|-\n");
    for c in CELULE {
        match c {
            Some(n) => {
                if let Some(v) = val(a, n) {
                    // numărul episodului e capul rândului (`<th scope="row">`)
                    o.push_str(if *n == "EpisodeNumber" { "! " } else { "| " });
                    o.push_str(v);
                    o.push('\n');
                }
            }
            None => {
                let t = val(a, "Title").unwrap_or("");
                let alt = val(a, "AltTitle").unwrap_or("");
                o.push_str("| ");
                if !t.is_empty() {
                    o.push('„');
                    o.push_str(t);
                    o.push('”');
                }
                o.push_str(val(a, "RTitle").unwrap_or(""));
                if !alt.is_empty() {
                    o.push_str(" <br />„");
                    o.push_str(alt);
                    o.push('”');
                }
                o.push_str(val(a, "RAltTitle").unwrap_or(""));
                o.push('\n');
            }
        }
    }
    st.randuri += 1;
    let rez = val(a, "ShortSummary").unwrap_or("");
    if !rez.trim().is_empty() {
        o.push_str("|-\n| ");
        o.push_str(rez.trim());
        o.push('\n');
        st.rezumate += 1;
    }
    o
}

/// Coloanele lui `{{Episode table}}`, din „Modul:Tabel de episoade” al arhivei: (parametrul, numele din rând, numele
/// implicit al coloanei; `None` = se socotește). Ordinea e a modulului.
const COLOANE: &[(&str, &str, Option<&str>)] = &[
    ("overall", "EpisodeNumber", None),
    ("season", "EpisodeNumber2", Some("Nr. în<br />sezon")),
    ("series", "EpisodeNumber2Series", Some("Nr. în<br />serie")),
    ("title", "Title", Some("Titlu")),
    ("aux1", "Aux1", Some("")),
    ("director", "DirectedBy", Some("Regizat de")),
    ("writer", "WrittenBy", Some("Scris de")),
    ("aux2", "Aux2", Some("")),
    ("aux3", "Aux3", Some("")),
    ("airdate", "OriginalAirDate", None),
    ("altdate", "AltDate", Some("")),
    ("prodcode", "ProdCode", Some("Cod de<br />producție")),
    ("viewers", "Viewers", None),
    ("aux4", "Aux4", Some("")),
];

/// Parametrul `p` sau, în lipsa lui, `q`, cu sufixul `suf` (dat, chiar gol, contează: în modul un șir gol e „adevărat”).
fn par<'a>(a: &'a [(String, String)], p: &str, q: &str, suf: &str) -> Option<&'a str> {
    let mut x = String::from(p);
    x.push_str(suf);
    let mut y = String::from(q);
    y.push_str(suf);
    val(a, &x).or_else(|| val(a, &y))
}

/// Capul și corpul unui `{{Episode table|…}}`, ca tabel wiki.
fn tabel(a: &[(String, String)], st: &mut Episoade) -> String {
    let mut o = String::from("{| class=\"wikitable\"\n");
    if let Some(c) = val(a, "caption") {
        o.push_str("|+ ");
        o.push_str(c);
        o.push('\n');
    }
    o.push_str("|-\n");
    let mut sezon = false;
    for (p, q, implicit) in COLOANE {
        if par(a, p, q, "").is_none() || (*p == "series" && sezon) {
            continue;
        }
        if *p == "season" {
            sezon = true;
        }
        let socotit;
        let numec = match (par(a, p, q, "T"), implicit) {
            (Some(x), _) => x,
            (None, Some(x)) => x,
            (None, None) => {
                socotit = match *p {
                    "overall" => {
                        let alte = ["season", "series", "EpisodeNumber2", "EpisodeNumber2Series", "forceoverall"];
                        if alte.iter().any(|k| val(a, k).is_some()) { String::from("Nr. în<br />serial") } else { String::from("Nr.") }
                    }
                    "airdate" => String::from(if val(a, "released").is_some() { "Data lansării" } else { "Data difuzării" }),
                    _ => {
                        let tara = val(a, "country").filter(|x| !x.is_empty());
                        let mut v = String::new();
                        if let Some(t) = tara {
                            v.push_str(t);
                        }
                        v.push_str(if tara.is_some() { " telespectatori" } else { " Telespectatori" });
                        match val(a, "viewers_type") {
                            None => v.push_str("<br />(milioane)"),
                            Some("") => {}
                            Some(x) => {
                                v.push_str("<br />(");
                                v.push_str(x);
                                v.push(')');
                            }
                        }
                        v
                    }
                };
                socotit.as_str()
            }
        };
        o.push_str("! ");
        o.push_str(numec.trim());
        if let Some(r) = par(a, p, q, "R") {
            o.push_str(r);
        }
        o.push('\n');
    }
    let ep = val(a, "episodes").unwrap_or("");
    o.push_str(&episoade(ep.trim(), st, true));
    o.push_str("\n|}");
    st.tabele += 1;
    o
}

fn la_inceput_de_rand(s: &str, i: usize) -> bool {
    s[..i].rsplit('\n').next().map_or(true, |r| r.trim().is_empty())
}

/// Câte tabele sunt deschise la poziția `i` (`{|` / `|}` la început de rând, înainte de `i`).
fn adancime(s: &str, de: usize, pana: usize, d: &mut usize) {
    for r in s[de..pana].split('\n') {
        let r = r.trim_start();
        if r.starts_with("{|") {
            *d += 1;
        } else if r.starts_with("|}") {
            *d = d.saturating_sub(1);
        }
    }
}

/// Pune rândurile de episod și tabelele de episoade (`in_tabel`: textul e deja corpul unui tabel).
pub fn episoade(s: &str, st: &mut Episoade, in_tabel: bool) -> String {
    let b = s.as_bytes();
    let mut o = String::with_capacity(s.len());
    let mut ultim = 0;
    let mut d = 0usize;
    let mut vazut = 0;
    let mut i = 0;
    while i + 1 < b.len() {
        if !(b[i] == b'{' && b[i + 1] == b'{') || b[i..].starts_with(b"{{{") {
            i += 1;
            continue;
        }
        let Some(z) = sfarsit(b, i) else {
            i += 2;
            continue;
        };
        let inner = &s[i + 2..z - 2];
        let n = nume(inner);
        // rândul și tabelul sunt HTML scris de șablon / modul și pot sta oriunde pe rând (`}}{{Episode list|…}}`,
        // `{{clear}}{{Episode table|…}}`); marcajul wiki pus în locul lor cere început de rând
        let inceput = la_inceput_de_rand(s, i);
        let fel_rand = RAND.contains(&n.as_str());
        let fel_tabel = TABEL.contains(&n.as_str());
        if !fel_rand && !fel_tabel {
            i += 2;
            continue;
        }
        adancime(s, vazut, i, &mut d);
        vazut = i;
        let a = argumente(inner);
        let e = if fel_tabel {
            tabel(&a, st)
        } else if in_tabel || d > 0 {
            rand(&a, st)
        } else {
            st.lasate += 1;
            i = z;
            continue;
        };
        o.push_str(&s[ultim..i]);
        // șablonul scrie HTML (`<tr>`, `<table>`), care nu cere început de rând: `}}{{Episode list|…}}` sunt două rânduri
        if !inceput {
            o.push('\n');
        }
        // rândul scris se termină cu `\n`; ce urmează apelului (de obicei `\n`) nu se dublează
        let e = if fel_rand && s[z..].starts_with('\n') { e.trim_end_matches('\n') } else { e.as_str() };
        o.push_str(e);
        if fel_tabel && !s[z..].starts_with('\n') && z < s.len() {
            o.push('\n');
        }
        ultim = z;
        i = z;
    }
    o.push_str(&s[ultim..]);
    o
}

/// Pasul întreg: `<includeonly>` scos, apoi rândurile și tabelele de episoade.
pub fn pune_episoade(s: &str, st: &mut Episoade) -> String {
    let t = fara_includeonly(s, st);
    let m = mic(&t);
    if !m.windows(6).any(|w| w == b"episod" || w == b"episoa") {
        return t;
    }
    episoade(&t, st, false)
}

