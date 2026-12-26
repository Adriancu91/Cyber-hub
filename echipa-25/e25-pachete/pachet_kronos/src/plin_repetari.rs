//! `plin v6` (nota centrului 25 dec 22:01, eșantionul v4 al Laboratorului, felul „valoare / bucată dublată”):
//! **repetările exacte** din textul desfăcut.
//!
//! Cele mai multe „dublări” din eșantion sunt scrise așa în sursă (lista habitatelor siturilor Natura 2000 din Italia, cu
//! același nume de două ori; `{{ISBN|x}}` urmat de același ISBN scris de mână; aceeași categorie scrisă de două ori).
//! Desfacerea nu poate ști care copie e „cea bună”, dar o copie identică nu aduce nimic cititorului (și nici lui
//! Kronos), deci a doua copie iese. Trei reguli, fără să ghicească nimic (2 și 3 pe textul gata desfăcut, rând cu rând):
//!
//! 1. **Categoria scrisă de două ori** (`[[Category:X]]` și din nou `[[Categorie:X|cheie]]`): pagina afișează o categorie
//!    o singură dată, deci a doua legătură iese din wikitext, înaintea desfacerii. (Un rând identic cu cel de dinainte NU
//!    iese: în poezii, imnuri, liste de piese și tabele de episoade repetarea e adevărată — încercat și lăsat, 25 dec seara.)
//! 2. **Bucata lipită de ea însăși:** „S S” sau „SS” în același rând, unde S începe și se termină la margine de cuvânt,
//!    are cel puțin 12 litere și cifre și nu conține `|` (celulele de tabel nu se ating) → „S”.
//! 3. **Elementul repetat dintr-o enumerare:** într-un rând, părțile despărțite de „, ” în afara parantezelor; o parte de
//!    cel puțin 4 cuvinte și 25 de litere, identică cu o parte de mai devreme din aceeași frază, iese cu tot cu „, ”
//!    dinaintea ei. (Numărul scris în frază, „9 habitate”, rămâne cum e în sursă.)
//!
//! Fără `std`, fără dependențe. Regulile sunt ale noastre.

use alloc::string::String;
use alloc::vec;
use alloc::vec::Vec;

/// Câte repetări a scos fiecare regulă.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Repetari {
    /// legăturile de categorie repetate scoase (regula 1)
    pub categorii: usize,
    /// v7: legăturile spre categorii de urmărire în engleză scoase ([`e_categorie_urmarire`])
    pub urmarire: usize,
    pub lipite: usize,
    pub enumerari: usize,
}

fn semnificative(s: &str) -> usize {
    s.chars().filter(|c| c.is_alphanumeric()).count()
}

fn e_cuvant(c: char) -> bool {
    c.is_alphanumeric()
}

fn alb(c: char) -> char {
    if c == '\u{a0}' || c == '\u{202f}' { ' ' } else { c }
}

/// Dacă la `pj` începe o copie a lui `s1` (albul socotit la fel), sfârșitul ei.
fn copie(s: &str, pj: usize, s1: &str) -> Option<usize> {
    let mut it = s[pj..].char_indices();
    for a in s1.chars() {
        let (_, b) = it.next()?;
        if alb(a) != alb(b) {
            return None;
        }
    }
    Some(match it.next() {
        Some((k, _)) => pj + k,
        None => s.len(),
    })
}

/// O bucată care poate fi o copie de prisos: cu o cifră și cel puțin două cuvinte („ISBN 978-…”, „ISSN 0027-7126”), sau
/// cu cel puțin patru cuvinte diferite. Altfel nu: denumirile de subspecii („Anas platyrhynchos platyrhynchos”), numele
/// („Strategius Apio Strategius Apio”) și înșiruirile de rudenie („tatălui mamei tatălui mamei”) se repetă cu adevărat
/// (încercat fără prag pe arhivă, 25 dec seara, și găsit așa).
fn destul(s1: &str) -> bool {
    let w: Vec<&str> = s1.split(|c: char| c.is_whitespace()).filter(|x| !x.is_empty()).collect();
    if s1.chars().any(|c| c.is_ascii_digit()) && w.len() >= 2 {
        return true;
    }
    let mut d: Vec<&str> = w.clone();
    d.sort();
    d.dedup();
    d.len() >= 4
}

/// Regula 2 pe un rând: prima bucată „S S” / „SS” găsită (de la stânga), scoasă; se repetă până nu mai e niciuna.
fn fara_lipite(r: &str, n: &mut usize) -> String {
    let mut s = String::from(r);
    'din_nou: loop {
        let b: Vec<(usize, char)> = s.char_indices().collect();
        let m = b.len();
        for i in 0..m {
            let (pi, ci) = b[i];
            // S începe la margine de cuvânt, cu o literă sau cifră
            if !e_cuvant(ci) || (i > 0 && e_cuvant(b[i - 1].1)) {
                continue;
            }
            // candidații: locurile mai la dreapta unde începe din nou același caracter
            for j in (i + 1)..m {
                let (pj, cj) = b[j];
                if cj == '|' || pj - pi > 600 {
                    break; // S nu trece peste o celulă de tabel și nu e mai lungă de ~600 de octeți
                }
                if cj != ci {
                    continue;
                }
                // proba ieftină întâi: primii 4 octeți ai celor două copii (albul de nedespărțire e rar acolo)
                let by = s.as_bytes();
                if pj + 4 > by.len() || by[pi..pi + 4] != by[pj..pj + 4] {
                    continue;
                }
                // copia a doua începe la j; S = s[pi..pj] fără spațiul de la sfârșit (dacă e unul singur)
                let mut sfarsit_s = pj;
                let lipit;
                if j > i && b[j - 1].1 == ' ' {
                    sfarsit_s = b[j - 1].0;
                    lipit = false;
                } else {
                    lipit = true;
                }
                let s1 = &s[pi..sfarsit_s];
                if s1.is_empty() || s1.ends_with(' ') || semnificative(s1) < 12 || !destul(s1) {
                    continue;
                }
                // „SS” lipit („…67-0ISBN 978…”): a doua copie începe chiar după S, fără spațiu; se acceptă
                let _ = lipit;
                let ultim = s1.chars().next_back().unwrap();
                // a doua copie: aceleași caractere, spațiul obișnuit și cel de nedespărțire socotite la fel
                let pz = match copie(&s, pj, s1) {
                    Some(z) => z,
                    None => continue,
                };
                // a doua copie se termină la margine de cuvânt
                let mut dupa = s[pz..].chars();
                if let Some(d) = dupa.next() {
                    if e_cuvant(d) && e_cuvant(ultim) {
                        continue;
                    }
                    // nici cratimă / apostrof lipite de un cuvânt („… de locotenent-major”: a doua copie e alt cuvânt)
                    if matches!(d, '-' | '‑' | '\'' | '’') && dupa.next().is_some_and(e_cuvant) {
                        continue;
                    }
                }
                let mut t = String::with_capacity(s.len());
                t.push_str(&s[..sfarsit_s]);
                t.push_str(&s[pz..]);
                s = t;
                *n += 1;
                continue 'din_nou;
            }
        }
        return s;
    }
}

/// Părțile unui rând despărțite de „, ” în afara parantezelor: (început, sfârșit) în octeți.
fn parti(r: &str) -> Vec<(usize, usize)> {
    let mut v = Vec::new();
    let mut ad = 0i32;
    let mut de_la = 0;
    let b = r.as_bytes();
    let mut k = 0;
    while k < b.len() {
        match b[k] {
            b'(' | b'[' => ad += 1,
            b')' | b']' => ad -= 1,
            b',' if ad <= 0 && k + 1 < b.len() && b[k + 1] == b' ' => {
                v.push((de_la, k));
                de_la = k + 2;
                k += 2;
                continue;
            }
            _ => {}
        }
        k += 1;
    }
    v.push((de_la, b.len()));
    v
}

/// Elementul unei părți: în prima parte, ce vine după ultimul „: ”; în orice parte, fără punctul de la sfârșit de frază.
fn element(p: &str, prima: bool) -> &str {
    let mut e = p;
    if prima {
        if let Some(k) = e.rfind(": ") {
            e = &e[k + 2..];
        }
    }
    let e = e.trim();
    // sfârșit de frază în parte: „X. Alta frază” → X (enumerarea s-a terminat)
    match e.find(". ") {
        Some(k) => &e[..k],
        None => e.strip_suffix('.').unwrap_or(e),
    }
}

fn cuvinte(s: &str) -> usize {
    s.split_whitespace().count()
}

/// Regula 3 pe un rând. O enumerare începe în partea cu „: ” (elementul e ce vine după) și se termină la partea cu
/// sfârșitul frazei („. ” sau „.” la capăt). Se scoate un element doar dacă enumerarea are cel puțin 4 elemente, **toate**
/// de cel puțin 3 cuvinte (altfel e o înșiruire de perechi, de ex. „premiul X, Ana Pop, premiul X, Ion Pop”, unde
/// repetarea e adevărată), iar elementul repetat are cel puțin 4 cuvinte și 25 de litere.
fn fara_enumerari(r: &str, n: &mut usize) -> String {
    if r.contains(" | ") {
        return String::from(r); // rândurile de tabel nu se ating
    }
    let p = parti(r);
    if p.len() < 4 {
        return String::from(r);
    }
    let mut scoase: Vec<usize> = Vec::new();
    let mut k = 0;
    while k < p.len() {
        let (a, z) = p[k];
        if !r[a..z].contains(": ") {
            k += 1;
            continue;
        }
        // enumerarea: k, k+1, … până la partea cu sfârșitul frazei (inclusiv)
        let mut idx = vec![k];
        let mut el = vec![element(&r[a..z], true)];
        let mut j = k + 1;
        let dupa = &r[a..z][r[a..z].rfind(": ").map_or(0, |q| q + 2)..];
        let mut gata = element_sfarsit(dupa);
        while !gata && j < p.len() {
            let (a2, z2) = p[j];
            if r[a2..z2].contains(": ") {
                break;
            }
            idx.push(j);
            el.push(element(&r[a2..z2], false));
            gata = element_sfarsit(&r[a2..z2]);
            j += 1;
        }
        if el.len() >= 4 && el.iter().all(|e| cuvinte(e) >= 3) {
            for q in 1..el.len() {
                let e = el[q];
                let rest = r[p[idx[q]].0..p[idx[q]].1].trim();
                if cuvinte(e) >= 4 && semnificative(e) >= 25 && el[..q].contains(&e)
                    && (rest == e || rest.strip_suffix('.') == Some(e))
                {
                    scoase.push(idx[q]);
                }
            }
        }
        k = j.max(k + 1);
    }
    if scoase.is_empty() {
        return String::from(r);
    }
    let mut o = String::with_capacity(r.len());
    for (k, &(a, z)) in p.iter().enumerate() {
        if scoase.contains(&k) {
            *n += 1;
            // dacă partea scoasă era ultima și se termina cu „.”, punctul rămâne
            if k + 1 == p.len() && r[a..z].trim_end().ends_with('.') && !o.ends_with('.') {
                o.push('.');
            }
            continue;
        }
        if k > 0 {
            o.push_str(", ");
        }
        o.push_str(&r[a..z]);
    }
    o
}

/// Partea încheie fraza: are „. ” în ea sau se termină cu „.”.
fn element_sfarsit(parte: &str) -> bool {
    let t = parte.trim_end();
    t.contains(". ") || t.ends_with('.')
}

/// Regulile 2 și 3 pe textul desfăcut (regula 1 e [`fara_categorii_dublate`], pe wikitext).
pub fn fara_repetari(text: &str) -> (String, Repetari) {
    let mut st = Repetari::default();
    let mut o = String::with_capacity(text.len());
    for (k, r) in text.split('\n').enumerate() {
        // rândurile cu goluri sau cu semnele formulelor / codului nu se ating (numărul și ordinea golurilor rămân)
        let neatins = r.contains(crate::plin::GOL) || r.chars().any(|c| ('\u{E000}'..='\u{F8FF}').contains(&c));
        if k > 0 {
            o.push('\n');
        }
        if neatins || r.contains(" | ") {
            o.push_str(r);
            continue;
        }
        let x = fara_lipite(r, &mut st.lipite);
        o.push_str(&fara_enumerari(&x, &mut st.enumerari));
    }
    (o, st)
}

/// Numele unei categorii, cum îl compară pagina: fără cheia de ordonare, `_` = spațiu, spațiile strânse, prima literă mare.
fn nume_categorie(x: &str) -> String {
    let x = x.split('|').next().unwrap_or("").replace('_', " ");
    let x: Vec<&str> = x.split_whitespace().collect();
    let x = x.join(" ");
    let mut c = x.chars();
    match c.next() {
        Some(p) => p.to_uppercase().chain(c).collect(),
        None => String::new(),
    }
}

/// v7 (lista „altele” din eșantionul v4, M-68: „șablon englezesc”): începuturile numelor categoriilor de urmărire în
/// engleză aduse cu articolele traduse (`[[Category:Articles with hCards]]`). În arhiva 20261201 (numărat de noi, spațiul
/// 14): 620 de legături în 502 articole; 444 spre categorii pe care ro le are marcate ascunse (pagina nu le arată), 152
/// spre categorii fără pagină, 24 spre pagini fără semnul de ascunsă. Desfacerea le scria ca text englezesc printre
/// categorii, uneori chiar în fruntea articolului. Categoriile românești rămân toate (și cele ascunse: `../SEMNE.md` §8).
pub const CATEGORII_URMARIRE: &[&str] = &[
    "Articles ", "All articles", "All Wikipedia articles", "Pages ", "CS1 ", "CS1:", "Webarchive template",
    "Infobox mapframe", "Short description", "Wikipedia articles", "Use dmy dates", "Use mdy dates",
    "Official website", "Commons category link", "Coordinates on Wikidata", "Living people",
];

/// E numele unei categorii de urmărire în engleză ([`CATEGORII_URMARIRE`])?
pub fn e_categorie_urmarire(nume: &str) -> bool {
    CATEGORII_URMARIRE.iter().any(|p| nume.starts_with(p))
}

/// Regula 1: a doua (a treia …) legătură spre aceeași categorie iese din wikitext, cu tot cu rândul ei dacă rămâne gol.
pub fn fara_categorii_dublate(w: &str, n: &mut usize) -> String {
    let mut m = 0;
    fara_categorii(w, n, &mut m, false)
}

/// Regula 1 și (v7, dacă `urmarire`) categoriile de urmărire în engleză ([`e_categorie_urmarire`]): ies din wikitext,
/// cu tot cu rândul lor dacă rămâne gol. `n` = dublate scoase, `m` = de urmărire scoase.
pub fn fara_categorii(w: &str, n: &mut usize, m: &mut usize, urmarire: bool) -> String {
    if !w.contains("[[") {
        return String::from(w);
    }
    let mut vazute: Vec<String> = Vec::new();
    let mut o = String::with_capacity(w.len());
    let mut i = 0;
    let b = w.as_bytes();
    while let Some(k) = w[i..].find("[[") {
        let a = i + k;
        let Some(z) = w[a..].find("]]").map(|z| a + z + 2) else { break };
        let interior = &w[a + 2..z - 2];
        let mut scos = false;
        let mut urm = false;
        if !interior.contains("[[") && !interior.trim_start().starts_with(':') {
            if let Some(p) = interior.find(':') {
                let pre: String = interior[..p].trim().chars().flat_map(|c| c.to_lowercase()).collect();
                if crate::wikitext::CATEGORII.contains(&pre.as_str()) {
                    let nume = nume_categorie(&interior[p + 1..]);
                    if urmarire && e_categorie_urmarire(&nume) {
                        scos = true;
                        urm = true;
                    } else if vazute.contains(&nume) {
                        scos = true;
                    } else {
                        vazute.push(nume);
                    }
                }
            }
        }
        if scos {
            if urm {
                *m += 1;
            } else {
                *n += 1;
            }
            o.push_str(&w[i..a]);
            // rândul rămas gol (legătura era singură pe rând) iese cu totul
            let inceput_rand = o.rfind('\n').map_or(0, |q| q + 1);
            let sfarsit_rand = z == b.len() || b[z] == b'\n';
            if sfarsit_rand && o[inceput_rand..].trim().is_empty() {
                o.truncate(inceput_rand);
                i = if z < b.len() { z + 1 } else { z };
                continue;
            }
            i = z;
        } else {
            o.push_str(&w[i..z]);
            i = z;
        }
    }
    o.push_str(&w[i..]);
    o
}
