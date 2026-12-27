//! `plin v5` (nota centrului 25 dec 17:17, `../SEMNE.md` §6): tabelele **deschise sau închise de un șablon** și
//! **țara din steag**.
//!
//! - Câteva șabloane sunt bucăți de tabel: `{{S-start}}` scrie `{|`, `{{S-bef|…}}` / `{{S-ttl|…}}` / `{{S-aft|…}}` scriu
//!   celulele unui rând, `{{S-end}}` scrie `|}`; la fel tabelele comunelor franceze, ale siturilor RAN, ale medaliilor.
//!   Până la v4 ele dispăreau (erau pe rândul lor), iar rândurile scrise de mână între ele rămâneau ca marcaj („|-”,
//!   „| align=… |”). Acum corpul lor (luat ca date din paginile publice „Format:” ale arhivei, `plin_date.rs`) se pune
//!   în locul lor, cu parametrii puși la loc, după regulile publice ale analizorului: `{{{nume|implicit}}}`, `#if`,
//!   `#ifeq`, `#switch`, `{{!}}`. Apoi tabelul se desface ca orice tabel. Dacă după punere un tabel rămâne neînchis (sau
//!   apare un `|}` fără pereche), articolul rămâne ca la v4.
//! - `{{flagicon|X}}` singur într-o celulă: în locul steagului (care e o imagine) se scrie numele țării, adică textul
//!   alternativ al imaginii (`alt=` în pagina șablonului) — `alias` din „Country data X”. Lângă alt text, steagul dispare
//!   ca până acum (numele țării e de obicei chiar acolo: „{{flagicon|FRA}} [[Franța]]”).
//!
//! Fără `std`, fără dependențe. Codul e scris de noi după documentația publică a funcțiilor analizorului (MediaWiki,
//! „Help:Extension:ParserFunctions”, „Help:Templates”); paginile șabloanelor sunt doar date.

use alloc::string::String;
use alloc::vec::Vec;

use crate::plin::{bucati, nume, Fel};
use crate::plin_date::{PIESE, PIESE_ALIAS, RANDURI, TARI};

/// Cât de adânc punem piese în piese (`{{Cutie succesiune}}` → `{{s-bef}}` …).
const ADANC: usize = 4;

/// v17 (`../SEMNE.md` §18): piesele adăugate de v17; desfacerea „ca v16” (`pune_piese_v(…, false)`) nu le pune.
pub const PIESE_V17: &[&str] = &["Tabel cast", "Awards table", "Fb cl header", "Fb cl footer",
    "International goals collapsed header", "ÎnceputTabelRamsar", "Monarhi - table header", "Tabel standard",
    "Filmography table begin"];

/// Piesele v17 care la v16 erau „șabloane de rânduri” (corpul începe cu `|`): ca v16, ele țin articolul neatins.
const RANDURI_V16: &[&str] = &["Fb cl footer"];

fn piesa_v(n: &str, v17: bool) -> Option<&'static str> {
    if !v17 && PIESE_V17.contains(&tinta(n)) {
        return None;
    }
    piesa(n)
}

/// Corpul șablonului-piesă `n` (numele dat de [`nume`]), cu redirecționările.
pub fn piesa(n: &str) -> Option<&'static str> {
    let n = PIESE_ALIAS.iter().find(|(a, _)| *a == n).map_or(n, |x| x.1);
    PIESE.iter().find(|(a, _)| *a == n).map(|x| x.1)
}

/// Numele șablonului-piesă după redirecționări (`List of asteroids/header1` → `Lista planetelor minore/header1`).
fn tinta(n: &str) -> &str {
    PIESE_ALIAS.iter().find(|(a, _)| *a == n).map_or(n, |x| x.1)
}

/// Numele țării pentru cheia unui steag (`ROU`, `România`, `Iceland` …), după paginile „Country data …”.
pub fn tara(cheie: &str) -> Option<&'static str> {
    let k = nume(cheie);
    TARI.binary_search_by(|(a, _)| a.as_bytes().cmp(k.as_bytes())).ok().map(|i| TARI[i].1)
}

/// Sfârșitul construcției care începe la `i` (`{{…}}`, `{{{…}}}` sau `[[…]]`), ca să sărim peste ea la împărțire.
pub(crate) fn sfarsit(b: &[u8], i: usize) -> Option<usize> {
    if b[i..].starts_with(b"[[") {
        let mut d = 0usize;
        let mut k = i;
        while k + 1 < b.len() {
            if b[k..].starts_with(b"[[") {
                d += 1;
                k += 2;
            } else if b[k..].starts_with(b"]]") {
                d -= 1;
                k += 2;
                if d == 0 {
                    return Some(k);
                }
            } else {
                k += 1;
            }
        }
        return None;
    }
    // acoladele: `{{{` (parametru) sau `{{` (șablon), cu cele dinăuntru
    let mut stiva: Vec<u8> = Vec::new();
    let mut k = i;
    while k < b.len() {
        if b[k..].starts_with(b"{{{") && !b[k..].starts_with(b"{{{{{") {
            stiva.push(3);
            k += 3;
        } else if b[k..].starts_with(b"{{") {
            stiva.push(2);
            k += 2;
        } else if b[k..].starts_with(b"}}}") && stiva.last() == Some(&3) {
            stiva.pop();
            k += 3;
        } else if b[k..].starts_with(b"}}") && stiva.last() == Some(&2) {
            stiva.pop();
            k += 2;
        } else if b[k..].starts_with(b"}}") && stiva.last() == Some(&3) {
            // `}}` care închide un `{{` deschis ca `{{{` + `{`: rar; ne oprim
            return None;
        } else {
            k += 1;
        }
        if stiva.is_empty() {
            return Some(k);
        }
    }
    None
}

/// Împarte la `|` pe nivelul de sus (nu în `{{…}}`, `{{{…}}}`, `[[…]]`).
fn parti(s: &str) -> Vec<&str> {
    let b = s.as_bytes();
    let mut v = Vec::new();
    let mut ultim = 0;
    let mut i = 0;
    while i < b.len() {
        if b[i..].starts_with(b"{{") || b[i..].starts_with(b"[[") {
            match sfarsit(b, i) {
                Some(z) => {
                    i = z;
                    continue;
                }
                None => {
                    i += 2;
                    continue;
                }
            }
        }
        if b[i] == b'|' {
            v.push(&s[ultim..i]);
            ultim = i + 1;
        }
        i += 1;
    }
    v.push(&s[ultim..]);
    v
}

/// Parametrii dați unei piese: (nume, valoare). Cei fără nume primesc numele „1”, „2” …; valorile celor numiți se taie
/// de spații la capete (ca la MediaWiki), cele fără nume nu.
pub fn argumente(inner: &str) -> Vec<(String, String)> {
    let mut v = Vec::new();
    let mut k = 0;
    for x in parti(inner).into_iter().skip(1) {
        // `nume=valoare` dacă `=` e pe nivelul de sus (înaintea oricărei construcții)
        let mut eg = None;
        let b = x.as_bytes();
        let mut i = 0;
        while i < b.len() {
            if b[i..].starts_with(b"{{") || b[i..].starts_with(b"[[") {
                i = sfarsit(b, i).unwrap_or(b.len());
                continue;
            }
            if b[i] == b'=' {
                eg = Some(i);
                break;
            }
            i += 1;
        }
        match eg {
            Some(e) => v.push((String::from(x[..e].trim()), String::from(x[e + 1..].trim()))),
            None => {
                k += 1;
                v.push((alloc::format!("{}", k), String::from(x)));
            }
        }
    }
    v
}

fn valoare<'a>(args: &'a [(String, String)], n: &str) -> Option<&'a str> {
    args.iter().rev().find(|(a, _)| a == n).map(|x| x.1.as_str())
}

/// Pune parametrii în corpul unei piese și desface funcțiile `#if`, `#ifeq`, `#switch`; celelalte șabloane rămân (cu
/// parametrii lor puși), ca să le desfacă pasul obișnuit.
pub fn expandeaza(s: &str, args: &[(String, String)]) -> String {
    let b = s.as_bytes();
    let mut o = String::with_capacity(s.len());
    let mut ultim = 0;
    let mut i = 0;
    while i < b.len() {
        if !b[i..].starts_with(b"{{") {
            i += 1;
            continue;
        }
        let Some(z) = sfarsit(b, i) else {
            i += 2;
            continue;
        };
        o.push_str(&s[ultim..i]);
        ultim = z;
        let param = b[i..].starts_with(b"{{{") && !b[i..].starts_with(b"{{{{{");
        if param {
            let inner = &s[i + 3..z - 3];
            let p = parti(inner);
            let n = expandeaza(p[0], args);
            let n = n.trim();
            match valoare(args, n) {
                Some(v) => o.push_str(v),
                None if p.len() > 1 => {
                    let rest = &inner[p[0].len() + 1..];
                    o.push_str(&expandeaza(rest, args));
                }
                // fără valoare și fără implicit MediaWiki lasă `{{{nume}}}` literal; în piese stă în atribute
                // (`rowspan="{{{rows}}}"`), unde nu se vede: îl punem gol, ca atributele să rămână atribute
                None => {}
            }
        } else {
            let inner = &s[i + 2..z - 2];
            o.push_str(&functie(inner, args).unwrap_or_else(|| {
                // alt șablon: parametrii lui puși, el rămâne
                let p: Vec<String> = parti(inner).into_iter().map(|x| expandeaza(x, args)).collect();
                let j = p.join("|");
                if j == "!" {
                    String::from("|")
                } else {
                    alloc::format!("{{{{{}}}}}", j)
                }
            }));
        }
        i = z;
    }
    o.push_str(&s[ultim..]);
    o
}

/// `#if`, `#ifeq`, `#switch` (documentația publică a funcțiilor analizorului); `None` = altceva.
fn functie(inner: &str, args: &[(String, String)]) -> Option<String> {
    let t = inner.trim_start();
    let (fel, rest) = if let Some(r) = t.strip_prefix("#if:") {
        (0, r)
    } else if let Some(r) = t.strip_prefix("#ifeq:") {
        (1, r)
    } else if let Some(r) = t.strip_prefix("#switch:") {
        (2, r)
    } else {
        return None;
    };
    // `parti` taie după primul `|`; aici primul argument e chiar după `:`
    let mut p = parti(rest);
    let primul = p.remove(0);
    let e = |x: &str| String::from(expandeaza(x, args).trim());
    match fel {
        0 => {
            let test = e(primul);
            let r = if !test.is_empty() { p.first() } else { p.get(1) };
            Some(r.map(|x| e(x)).unwrap_or_default())
        }
        1 => {
            let a = e(primul);
            let bb = p.first().map(|x| e(x)).unwrap_or_default();
            let r = if a == bb { p.get(1) } else { p.get(2) };
            Some(r.map(|x| e(x)).unwrap_or_default())
        }
        _ => {
            let v = e(primul);
            let mut gasit = false;
            let mut implicit: Option<String> = None;
            let n = p.len();
            for (k, x) in p.iter().enumerate() {
                match egal_sus(x) {
                    Some(q) => {
                        let cheie = e(&x[..q]);
                        if gasit || cheie == v {
                            return Some(e(&x[q + 1..]));
                        }
                        if cheie == "#default" {
                            implicit = Some(e(&x[q + 1..]));
                        }
                    }
                    None => {
                        if k + 1 == n {
                            // ultimul fără `=`: valoarea implicită
                            if gasit {
                                return Some(e(x));
                            }
                            implicit.get_or_insert_with(|| e(x));
                        } else if e(x) == v {
                            gasit = true; // cade în valoarea următoare
                        }
                    }
                }
            }
            Some(implicit.unwrap_or_default())
        }
    }
}

/// Poziția primului `=` de pe nivelul de sus.
fn egal_sus(x: &str) -> Option<usize> {
    let b = x.as_bytes();
    let mut i = 0;
    while i < b.len() {
        if b[i..].starts_with(b"{{") || b[i..].starts_with(b"[[") {
            i = sfarsit(b, i).unwrap_or(b.len());
            continue;
        }
        if b[i] == b'=' {
            return Some(i);
        }
        i += 1;
    }
    None
}

/// v7 (eșantionul v4, „fără cap”: tabelele de rezultate ale sportivilor): piesele scrise după `{|` pe același rând.
const DUPA_DESCHIDERE: &[&str] = &["AchievementTable"];

/// Tabelul `t` (de la `{|`) începe cu `{| {{P|…}}`, cu P în [`DUPA_DESCHIDERE`]? → (începutul și sfârșitul lui `{{P}}`
/// în `t`, corpul pus).
fn piesa_dupa_deschidere(t: &str, v17: bool) -> Option<(usize, usize, String)> {
    let rest = &t[2..];
    let a = 2 + rest.len() - rest.trim_start_matches([' ', '\t']).len();
    let r = &t[a..];
    if !r.starts_with("{{") || r.starts_with("{{{") {
        return None;
    }
    let b0 = *bucati(r).first()?;
    if b0.a != 0 || b0.fel != Fel::Sablon {
        return None;
    }
    let inner = &r[2..b0.z - 2];
    let n_ = nume(inner);
    if !DUPA_DESCHIDERE.contains(&n_.as_str()) {
        return None;
    }
    let corp = piesa_v(&n_, v17)?;
    Some((a, a + b0.z, expandeaza(corp, &argumente(inner))))
}

fn la_inceput_de_rand(s: &str, i: usize) -> bool {
    s[..i].rsplit('\n').next().map_or(true, |r| r.trim().is_empty())
}

/// Câte tabele rămân neînchise și câte `|}` n-au pereche (pe nivelul de sus).
fn dezechilibru(s: &str) -> (usize, usize) {
    let mut deschise = 0;
    let b = s.as_bytes();
    let mut i = 0;
    while i < b.len() {
        if b[i..].starts_with(b"{|") && la_inceput_de_rand(s, i) {
            match bucati(&s[i..]).first() {
                Some(bu) if bu.a == 0 && bu.fel == Fel::Tabel => {
                    i += bu.z;
                    continue;
                }
                _ => deschise += 1,
            }
        }
        i += 1;
    }
    // `|}` la început de rând, în afara tabelelor închise
    let mut ultim = 0;
    let mut fara = 0;
    for bu in bucati(s) {
        fara += randuri_inchidere(&s[ultim..bu.a]);
        ultim = bu.z;
    }
    fara += randuri_inchidere(&s[ultim..]);
    (deschise, fara)
}

fn randuri_inchidere(s: &str) -> usize {
    s.split('\n').filter(|r| r.trim_start().starts_with("|}")).count()
}

/// Rezultatul punerii pieselor într-un articol.
#[derive(Debug, Default, Clone, Copy, PartialEq, Eq)]
pub struct Puse {
    /// câte șabloane-piesă s-au pus
    pub piese: usize,
    /// articolul avea piese, dar punerea lăsa tabele neînchise: a rămas ca la v4
    pub refuzat: bool,
    /// v17: câte dintre piesele puse sunt noi la v17 ([`PIESE_V17`])
    pub piese_v17: usize,
}

/// Pune piesele de tabel (doar cele aflate la început de rând). Întoarce textul (neschimbat, dacă nu e nicio piesă
/// sau dacă punerea ar strica echilibrul tabelelor).
pub fn pune_piese(s: &str) -> (String, Puse) {
    pune_piese_v(s, true)
}

/// Ca [`pune_piese`]; cu `v17 = false`, fără piesele lui v17 (ieșirea e cea de la v16).
pub fn pune_piese_v(s: &str, v17: bool) -> (String, Puse) {
    let mut noi = 0;
    let (o, n) = pune(s, 0, v17, &mut noi);
    if n == 0 {
        return (String::from(s), Puse::default());
    }
    let (d0, f0) = dezechilibru(s);
    let (d1, f1) = dezechilibru(&o);
    // un șablon care scrie rânduri de tabel, dar nu e printre piese (`{{ElementRAN|…}}`, echipele de handbal): fără el
    // tabelul ar ieși doar cu capul și cu golurile lui lipite de ultima celulă → articolul rămâne ca la v4
    if d1 > d0 || f1 > f0 || are_randuri_necunoscute(&o, v17) {
        return (String::from(s), Puse { piese: 0, refuzat: true, piese_v17: 0 });
    }
    (o, Puse { piese: n, refuzat: false, piese_v17: noi })
}

/// Are șabloane de rânduri de tabel (nepuse) la început de rând?
fn are_randuri_necunoscute(s: &str, v17: bool) -> bool {
    // și înăuntrul tabelelor: orice rând care începe cu `{{`
    s.split('\n').any(|r| {
        let r = r.trim_start();
        r.starts_with("{{") && !r.starts_with("{{{") && {
            let cap = r[2..].find(['|', '}', '\n']).map_or(r.len(), |k| k + 2);
            let n = nume(&r[2..cap]);
            RANDURI.binary_search_by(|a| a.as_bytes().cmp(n.as_bytes())).is_ok() || (!v17 && RANDURI_V16.contains(&tinta(&n)))
        }
    })
}

fn pune(s: &str, adanc: usize, v17: bool, noi: &mut usize) -> (String, usize) {
    let mut o = String::with_capacity(s.len());
    let mut ultim = 0;
    let mut n = 0;
    for bu in bucati(s) {
        if bu.fel == Fel::Tabel {
            // v7: o piesă care scrie atributele și capul tabelului stă chiar după `{|` (`{| {{AchievementTable|…}}`)
            if let Some((a, z, e)) = piesa_dupa_deschidere(&s[bu.a..bu.z], v17) {
                o.push_str(&s[ultim..bu.a + a]);
                o.push_str(&e);
                ultim = bu.a + z;
                n += 1;
            }
            continue;
        }
        if bu.fel != Fel::Sablon {
            continue;
        }
        let x = &s[bu.a..bu.z];
        if x.starts_with("{{{") || !la_inceput_de_rand(s, bu.a) {
            continue;
        }
        let inner = &x[2..x.len() - 2];
        let Some(corp) = piesa_v(&nume(inner), v17) else { continue };
        if PIESE_V17.contains(&tinta(&nume(inner))) {
            *noi += 1;
        }
        let args = argumente(inner);
        // v15 (`../SEMNE.md` §16): pagina-index a planetelor minore (`header1|main=yes`) e făcută doar din subpagini
        // transcluse (`{{:Lista planetelor minore/5001–5100}}`, articole separate în arhivă): rămâne ca la v14
        if tinta(&nume(inner)) == "Lista planetelor minore/header1" && args.iter().any(|(k, _)| k == "main") {
            continue;
        }
        let mut e = expandeaza(corp, &args);
        if adanc + 1 < ADANC {
            let (e2, k) = pune(&e, adanc + 1, v17, noi);
            n += k;
            e = e2;
        }
        o.push_str(&s[ultim..bu.a]);
        o.push_str(&e);
        ultim = bu.z;
        n += 1;
    }
    o.push_str(&s[ultim..]);
    (o, n)
}

/// `{{flagicon|X}}` (cu `&nbsp;` / spații în jur) singur în celulă → numele țării; altfel `None`.
pub fn steag_singur(cont: &str) -> Option<&'static str> {
    let t = cont.trim().trim_matches(|c: char| c.is_whitespace());
    let t = t.trim_start_matches("&nbsp;").trim_end_matches("&nbsp;").trim();
    if !t.starts_with("{{") || !t.ends_with("}}") {
        return None;
    }
    let bu = bucati(t);
    if bu.len() != 1 || bu[0].a != 0 || bu[0].z != t.len() || bu[0].fel != Fel::Sablon {
        return None;
    }
    let inner = &t[2..t.len() - 2];
    if !matches!(nume(inner).as_str(), "Flagicon" | "Flag icon" | "Steagicon") {
        return None;
    }
    let args = argumente(inner);
    tara(valoare(&args, "1")?.trim())
}

/// Rândurile de marcaj de tabel rămase singure în afara oricărui tabel (`|-`, `|}`, `{|` neînchis): se scot; câte.
pub fn fara_resturi_de_tabel(s: &str) -> (String, usize) {
    let mut n = 0;
    let mut tinute: Vec<&str> = Vec::new();
    for r in s.split('\n') {
        let t = r.trim();
        if t.starts_with("|-") || t == "|}" || t == "{|" {
            n += 1;
        } else {
            tinute.push(r);
        }
    }
    if n == 0 {
        return (String::from(s), 0);
    }
    (tinute.join("\n"), n)
}
