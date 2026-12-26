//! `plin v6` (nota centrului 25 dec 22:01, eșantionul v4 al Laboratorului, felul „valoare / bucată dublată”):
//! **repetările exacte** din textul desfăcut.
//!
//! Cele mai multe „dublări” din eșantion sunt scrise așa în sursă (lista habitatelor siturilor Natura 2000 din Italia, cu
//! același nume de două ori; `{{ISBN|x}}` urmat de același ISBN scris de mână; aceeași categorie scrisă de două ori).
//! Desfacerea nu poate ști care copie e „cea bună”, dar o copie identică nu aduce nimic cititorului (și nici lui
//! Kronos), deci a doua copie iese. Trei reguli (din v8 două), fără să ghicească nimic (2 pe textul gata desfăcut, rând cu rând):
//!
//! 1. **Categoria scrisă de două ori** (`[[Category:X]]` și din nou `[[Categorie:X|cheie]]`): pagina afișează o categorie
//!    o singură dată, deci a doua legătură iese din wikitext, înaintea desfacerii. (Un rând identic cu cel de dinainte NU
//!    iese: în poezii, imnuri, liste de piese și tabele de episoade repetarea e adevărată — încercat și lăsat, 25 dec seara.)
//! 2. **Bucata lipită de ea însăși:** „S S” sau „SS” în același rând, unde S începe și se termină la margine de cuvânt,
//!    are cel puțin 12 litere și cifre și nu conține `|` (celulele de tabel nu se ating) → „S”.
//! 3. ~~Elementul repetat dintr-o enumerare~~ — **scoasă în v8** (nota centrului 26 dec 08:40, M-69): copiile identice din
//!    listele de habitate sunt, în sursă, două habitate **diferite** (unul e varianta prioritară, „(* …)”) cu același nume
//!    românesc, scris literă cu literă la fel; scoaterea lăsa lista mai scurtă decât numărul din frază („13 habitate”).
//!    Sursa nu spune care copie e de prisos, deci niciuna nu iese. Tot de atunci, S de la regula 2 nu trece peste „, ”.
//!
//! Fără `std`, fără dependențe. Regulile sunt ale noastre.

use alloc::string::String;
use alloc::vec::Vec;

/// Câte repetări a scos fiecare regulă.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Repetari {
    /// legăturile de categorie repetate scoase (regula 1)
    pub categorii: usize,
    /// v7: legăturile spre categorii de urmărire în engleză scoase ([`e_categorie_urmarire`])
    pub urmarire: usize,
    /// v9: legăturile spre categoriile ascunse scoase (toate, [`e_categorie_ascunsa`])
    pub ascunse: usize,
    pub lipite: usize,
    /// regula 3 (elementele repetate din enumerări): scoasă în v8, rămâne mereu 0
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
                // v8 (regresia habitatelor, nota centrului 26 dec 08:40): S nu trece peste granița dintre elementele unei
                // înșiruiri („…, X, X, …” sau „… fino-scandinave, Pajiști din … fino-scandinave, Pajiști …”): acolo
                // copia poate fi un element adevărat (două habitate diferite cu același nume românesc)
                if s1.contains(", ") || s1.ends_with(',') {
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

/// Regula 2 pe textul desfăcut (regula 1 e [`fara_categorii_dublate`], pe wikitext; regula 3 scoasă în v8).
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
        o.push_str(&fara_lipite(r, &mut st.lipite));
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
/// categorii, uneori chiar în fruntea articolului. Categoriile românești rămâneau toate în v7; din v9 ies și cele ascunse ([`e_categorie_ascunsa`], `../SEMNE.md` §10).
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
    let (mut m, mut a) = (0, 0);
    fara_categorii(w, n, &mut m, &mut a, false)
}

/// O categorie pe care pagina nu o arată (v9: lista din `plin_ascunse`, scrisă din paginile „Categorie:” ale arhivei).
pub fn e_categorie_ascunsa(nume: &str) -> bool {
    crate::plin_ascunse::ASCUNSE.binary_search(&nume).is_ok()
}

/// Regula 1 și (v7, dacă `urmarire`) categoriile de urmărire în engleză ([`e_categorie_urmarire`]), iar din v9 toate
/// categoriile ascunse ([`e_categorie_ascunsa`]): ies din wikitext, cu tot cu rândul lor dacă rămâne gol. `n` = dublate
/// scoase, `m` = de urmărire scoase, `a` = ascunse scoase (în afara celor de urmărire).
pub fn fara_categorii(w: &str, n: &mut usize, m: &mut usize, a_: &mut usize, urmarire: bool) -> String {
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
        let mut asc = false;
        if !interior.contains("[[") && !interior.trim_start().starts_with(':') {
            if let Some(p) = interior.find(':') {
                let pre: String = interior[..p].trim().chars().flat_map(|c| c.to_lowercase()).collect();
                if crate::wikitext::CATEGORII.contains(&pre.as_str()) {
                    let nume = nume_categorie(&interior[p + 1..]);
                    if urmarire && e_categorie_urmarire(&nume) {
                        scos = true;
                        urm = true;
                    } else if urmarire && e_categorie_ascunsa(&nume) {
                        scos = true;
                        asc = true;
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
            } else if asc {
                *a_ += 1;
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
