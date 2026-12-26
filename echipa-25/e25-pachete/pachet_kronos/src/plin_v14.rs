//! `plin v14` (`../SEMNE.md` §14.4 și §15): conținutul pe care pagina nu-l arată. O etichetă HTML al cărei `style` spune
//! `display:none` (cheile de sortare din tabele, resturile uneltei de traducere) sau `visibility:hidden` (semne puse doar
//! ca să alinieze coloana) nu se vede deloc pe pagină: în textul simplu ar ieși lângă textul văzut („335 335 î.Hr.”,
//! „Chaeronea Bătălia de la Cheroneea”). Regulă scrisă de noi după felul public în care CSS ascunde un element (proprietățile
//! `display` și `visibility`). Doar desfacerea plină o folosește; desfacerea veche rămâne la octet.
use alloc::string::String;
use alloc::vec::Vec;

use crate::wikitext::{capat_eticheta, e_deschidere, mic};

/// Etichetele cercetate. La cele din rând închiderea trebuie să fie pe același rând (altfel nu ating nimic: o etichetă
/// neînchisă nu poate ascunde un tabel întreg); `div` poate ține mai multe rânduri.
const IN_RAND: &[&str] = &["span", "sup", "sub", "small", "font"];
const BLOC: &[&str] = &["div"];

/// Numărătorile lui v14.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Ascunse {
    /// etichete ascunse scoase cu tot conținutul
    pub scoase: usize,
    /// dintre ele, `visibility:hidden`
    pub invizibile: usize,
    /// etichete ascunse lăsate cum erau (neînchise pe rând / deloc): conținutul rămâne, ca înainte de v14
    pub refuzate: usize,
}

/// `style` (sau tot atributul, fără albi, cu litere mici) spune că elementul nu se vede? Întoarce `Some(true)` pentru
/// `visibility:hidden`, `Some(false)` pentru `display:none`.
fn ascuns(atribute: &[u8]) -> Option<bool> {
    let a: Vec<u8> = atribute.iter().filter(|c| !c.is_ascii_whitespace()).copied().collect();
    let are = |ac: &[u8]| a.windows(ac.len()).any(|w| w == ac);
    if !are(b"style=") {
        return None;
    }
    if are(b"display:none") {
        Some(false)
    } else if are(b"visibility:hidden") {
        Some(true)
    } else {
        None
    }
}

/// Capătul (după `>`) al lui `</nume>` care închide eticheta deschisă înainte de `de_la`, cu imbricare pe același nume.
/// `in_rand`: un `\n` înaintea închiderii = refuz.
fn inchiderea(m: &[u8], nume: &[u8], de_la: usize, in_rand: bool) -> Option<usize> {
    let mut adanc = 1usize;
    let mut i = de_la;
    while i < m.len() {
        match m[i] {
            b'\n' if in_rand => return None,
            b'<' => {
                if m.get(i + 1) == Some(&b'/') && m.len() >= i + 2 + nume.len() && &m[i + 2..i + 2 + nume.len()] == nume {
                    let mut k = i + 2 + nume.len();
                    while k < m.len() && matches!(m[k], b' ' | b'\t') {
                        k += 1;
                    }
                    if k < m.len() && m[k] == b'>' {
                        adanc -= 1;
                        if adanc == 0 {
                            return Some(k + 1);
                        }
                        i = k + 1;
                        continue;
                    }
                } else if e_deschidere(m, i, nume) {
                    if let Some((z, singura)) = capat_eticheta(m, i) {
                        if !singura {
                            adanc += 1;
                        }
                        i = z;
                        continue;
                    }
                }
            }
            _ => {}
        }
        i += 1;
    }
    None
}

/// Scoate etichetele ascunse cu tot conținutul. Albul rămas nu se dublează: după un alb, după `|` / `!` (început de
/// celulă) sau la început de rând, albul de după bucata scoasă nu se mai scrie.
pub fn fara_ascunse(t: &str, n: &mut Ascunse) -> String {
    if !t.contains("none") && !t.contains("hidden") && !t.contains("NONE") && !t.contains("HIDDEN") {
        return String::from(t);
    }
    let b = t.as_bytes();
    let m = mic(t);
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    let mut k = 0;
    while k < b.len() {
        if b[k] != b'<' {
            k += 1;
            continue;
        }
        let nume = IN_RAND.iter().map(|x| (*x, true)).chain(BLOC.iter().map(|x| (*x, false))).find(|(x, _)| e_deschidere(&m, k, x.as_bytes()));
        let Some((nume, in_rand)) = nume else {
            k += 1;
            continue;
        };
        let Some((z, singura)) = capat_eticheta(&m, k) else {
            k += 1;
            continue;
        };
        let Some(vizibil) = ascuns(&m[k + 1 + nume.len()..z]) else {
            k = z;
            continue;
        };
        let capat = if singura { Some(z) } else { inchiderea(&m, nume.as_bytes(), z, in_rand) };
        let Some(capat) = capat else {
            n.refuzate += 1;
            k = z;
            continue;
        };
        o.push_str(&t[i..k]);
        n.scoase += 1;
        if vizibil {
            n.invizibile += 1;
        }
        let mut j = capat;
        if o.is_empty() || o.ends_with([' ', '\t', '\n', '|', '!']) {
            while j < b.len() && matches!(b[j], b' ' | b'\t') {
                j += 1;
            }
        }
        // „X <ascuns>.” → „X.”, nu „X .”
        if o.ends_with(' ') && j < b.len() && matches!(b[j], b'.' | b',' | b';' | b':' | b')') {
            o.pop();
        }
        i = j;
        k = j;
    }
    o.push_str(&t[i..]);
    o
}
