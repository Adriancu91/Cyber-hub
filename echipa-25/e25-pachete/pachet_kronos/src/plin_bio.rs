//! `plin v9` (nota centrului 26 dec 07:07, punctul 1, răspunsul la `../SEMNE.md` §8.4): `{{Date biografice}}` /
//! `{{dbio}}` și `{{este}}` din **categoriile paginii înseși**, nu din Wikidata.
//!
//! Pagina ia datele vieții și „este” / „a fost” din Wikidata; în arhivă nu avem Wikidata, deci desfacerea lăsa `[…]`
//! („Nume ([…]) […] un …”, 71.369 + 31.582 de locuri). Singurul semn din pagină sunt categoriile ei: „Nașteri în 1998”,
//! „Nașteri pe 10 iulie”, „Decese în 2023”, „Decese pe 31 iulie”. Regulile (cele trei condiții ale centrului):
//!
//! 1. Doar categoriile scrise în pagină (`[[Categorie:…]]`), nimic din afară.
//! 2. `{{dbio}}` se scrie doar când datele sunt **toate**: ziua și anul nașterii (parametrul 1 al paginii, dacă e scris,
//!    altfel din categorii) și, dacă pagina are o categorie „Decese …” sau parametrul 3, ziua și anul morții. Forma e cea
//!    pe care o afișează pagina: „n. 10 iulie 1998”, „n. 1 iunie 1918, București – d. 10 septembrie 2007”; locurile doar
//!    când le scrie pagina (parametrii 2 și 4), fiindcă altfel vin tot din Wikidata. Când lipsește o dată, șablonul iese
//!    și, dacă stătea singur între paranteze, paranteza iese cu el (nu rămâne „([…])”).
//! 3. `{{este}}` → „a fost” doar cu o categorie „Decese …”, altfel „este”.
//!
//! Cu `q=` (alt element Wikidata) șablonul rămâne necunoscut, ca înainte (`[…]`). Fără `std`, fără dependențe; regulile
//! sunt ale noastre, scrise după ce afișează paginile publice „Format:Date biografice” și „Format:Este” (și modulele lor).

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

/// Ce a făcut pasul pe un articol.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Biografii {
    /// `{{dbio}}` scrise cu datele (din parametri și / sau din categorii)
    pub dbio_puse: usize,
    /// `{{dbio}}` scoase fiindcă lipsea o dată; câte dintre ele cu paranteza lor
    pub dbio_scoase: usize,
    pub paranteze_scoase: usize,
    /// `{{este}}` puse: „este” / „a fost”
    pub este: usize,
    pub a_fost: usize,
}

const LUNI: &[&str] = &[
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august", "septembrie", "octombrie",
    "noiembrie", "decembrie",
];

/// Ce spun categoriile paginii despre viața omului.
#[derive(Default)]
struct Date {
    nastere_an: Option<String>,
    nastere_zi: Option<String>,
    mort: bool,
    deces_an: Option<String>,
    deces_zi: Option<String>,
}

fn normal(x: &str) -> String {
    let x = x.split('|').next().unwrap_or("").replace('_', " ");
    let v: Vec<&str> = x.split_whitespace().collect();
    let x = v.join(" ");
    let mut c = x.chars();
    match c.next() {
        Some(p) => p.to_uppercase().chain(c).collect(),
        None => String::new(),
    }
}

/// „10 iulie”, „1 iunie” (ziua 1–31 și o lună).
fn zi_luna(x: &str) -> Option<String> {
    let (z, l) = x.split_once(' ')?;
    let n: u32 = z.parse().ok()?;
    ((1..=31).contains(&n) && !z.starts_with('0') && LUNI.contains(&l)).then(|| format!("{} {}", n, l))
}

/// Un an scris doar cu cifre (1–4), fără zero în față.
fn an(x: &str) -> Option<String> {
    (!x.is_empty() && x.len() <= 4 && !x.starts_with('0') && x.bytes().all(|b| b.is_ascii_digit())).then(|| String::from(x))
}

/// Numele categoriilor scrise în wikitext (`[[Categorie:X|cheie]]`, `[[Category:X]]`), în ordine.
fn categorii(w: &str) -> Vec<String> {
    let mut v = Vec::new();
    let mut i = 0;
    while let Some(k) = w[i..].find("[[") {
        let a = i + k + 2;
        let Some(z) = w[a..].find("]]").map(|z| a + z) else { break };
        let x = &w[a..z];
        i = z + 2;
        if x.contains("[[") || x.trim_start().starts_with(':') {
            continue;
        }
        if let Some(p) = x.find(':') {
            let pre: String = x[..p].trim().chars().flat_map(|c| c.to_lowercase()).collect();
            if crate::wikitext::CATEGORII.contains(&pre.as_str()) {
                v.push(normal(&x[p + 1..]));
            }
        }
    }
    v
}

fn date_din(w: &str) -> Date {
    let mut d = Date::default();
    for c in categorii(w) {
        if let Some(x) = c.strip_prefix("Nașteri în ") {
            d.nastere_an = d.nastere_an.or_else(|| an(x));
        } else if let Some(x) = c.strip_prefix("Nașteri pe ") {
            d.nastere_zi = d.nastere_zi.or_else(|| zi_luna(x));
        } else if let Some(x) = c.strip_prefix("Decese în ") {
            d.mort = true;
            d.deces_an = d.deces_an.or_else(|| an(x));
        } else if let Some(x) = c.strip_prefix("Decese pe ") {
            d.mort = true;
            d.deces_zi = d.deces_zi.or_else(|| zi_luna(x));
        }
    }
    d
}

fn e_dbio(n: &str) -> bool {
    matches!(n, "Date biografice" | "Dbio" | "Informații biografice")
}

fn param(p: &crate::plin::Parametri, k: usize) -> Option<String> {
    p.n(k).map(|x| String::from(x.trim())).filter(|x| !x.is_empty())
}

/// Textul lui `{{dbio}}` (wikitext, desfăcut mai departe) sau `None` dacă lipsește o dată.
fn dbio(p: &crate::plin::Parametri, d: &Date) -> Option<String> {
    let din_cat = |zi: &Option<String>, an: &Option<String>| match (zi, an) {
        (Some(z), Some(a)) => Some(format!("{} {}", z, a)),
        _ => None,
    };
    let n = param(p, 1).or_else(|| din_cat(&d.nastere_zi, &d.nastere_an))?;
    let mut o = format!("n. {}", n);
    if let Some(l) = param(p, 2) {
        o.push_str(", ");
        o.push_str(&l);
    }
    let deces = match param(p, 3) {
        Some(x) => Some(x),
        None if d.mort => Some(din_cat(&d.deces_zi, &d.deces_an)?),
        None => None,
    };
    if let Some(x) = deces {
        o.push_str("\u{a0}– d. ");
        o.push_str(&x);
        if let Some(l) = param(p, 4) {
            o.push_str(", ");
            o.push_str(&l);
        }
    }
    Some(o)
}

/// Spațiile și trimiterile (`<ref …>…</ref>`, `<ref …/>`) de la începutul lui `s` sărite: trimiterile datelor ies cu ele.
fn sari_ref(s: &str) -> &str {
    let mut r = s.trim_start_matches([' ', '\u{a0}']);
    while r.starts_with("<ref") {
        let Some(k) = r.find('>') else { break };
        let rest = if r[..k].ends_with('/') {
            &r[k + 1..]
        } else {
            match r.find("</ref>") {
                Some(z) => &r[z + 6..],
                None => break,
            }
        };
        r = rest.trim_start_matches([' ', '\u{a0}']);
    }
    r
}

/// Pasul pe wikitext (înaintea desfacerii): `{{dbio}}` / `{{este}}` de pe nivelul de sus puse sau scoase.
pub fn biografii(w: &str, st: &mut Biografii) -> String {
    if !w.contains("{{") {
        return String::from(w);
    }
    let buc = crate::plin::bucati(w);
    let tinta: Vec<_> = buc
        .iter()
        .filter(|b| b.fel == crate::plin::Fel::Sablon && !w[b.a..].starts_with("{{{"))
        .filter(|b| {
            let n = crate::plin::nume(&w[b.a + 2..b.z - 2]);
            e_dbio(&n) || n == "Este"
        })
        .copied()
        .collect();
    if tinta.is_empty() {
        return String::from(w);
    }
    let d = date_din(w);
    let mut o = String::with_capacity(w.len());
    let mut ultim = 0;
    for b in tinta {
        let inner = &w[b.a + 2..b.z - 2];
        let p = crate::plin::Parametri::din(inner);
        if p.numit("q").is_some_and(|x| !x.trim().is_empty()) {
            continue; // alt element Wikidata: rămâne cum era (necunoscut)
        }
        let n = crate::plin::nume(inner);
        if n == "Este" {
            o.push_str(&w[ultim..b.a]);
            st.este += 1;
            if d.mort {
                st.a_fost += 1;
                o.push_str("a fost");
            } else {
                o.push_str("este");
            }
            ultim = b.z;
            continue;
        }
        match dbio(&p, &d) {
            Some(t) => {
                o.push_str(&w[ultim..b.a]);
                o.push_str(&t);
                st.dbio_puse += 1;
                ultim = b.z;
            }
            None => {
                st.dbio_scoase += 1;
                // singur între paranteze („Nume ({{dbio}}) este”): paranteza iese, cu spațiul dinaintea ei
                let ina = w[ultim..b.a].trim_end_matches([' ', '\u{a0}']);
                let dupa = sari_ref(&w[b.z..]);
                // pentru despărțitor: fără apostrofurile îngroșării dinaintea lui („Ruz;''' {{dbio}})”)
                let ina_t = ina.trim_end_matches(['\'', ' ', '\u{a0}']);
                if ina.ends_with('(') && dupa.starts_with(')') {
                    let st_par = ultim + ina.len() - 1;
                    let pre = w[ultim..st_par].trim_end_matches(' ');
                    o.push_str(pre);
                    ultim = w.len() - dupa.len() + 1;
                    st.paranteze_scoase += 1;
                } else if dupa.starts_with(')') && ina_t.ends_with([',', ';']) {
                    // ultimul dintr-o paranteză („(născut X, {{dbio}})”): iese și despărțitorul dinaintea lui
                    o.push_str(ina_t[..ina_t.len() - 1].trim_end_matches([' ', '\u{a0}']));
                    o.push_str(ina[ina_t.len()..].trim_matches([' ', '\u{a0}']));
                    ultim = w.len() - dupa.len();
                } else if ina.ends_with('(') && (dupa.starts_with(',') || dupa.starts_with(';')) {
                    // primul dintr-o paranteză („({{dbio}}; pseudonim X)”): iese și despărțitorul de după el
                    o.push_str(ina);
                    ultim = w.len() - dupa[1..].trim_start_matches([' ', '\u{a0}']).len();
                } else {
                    // doar șablonul; spațiile din jurul lui se strâng într-unul
                    let seg = &w[ultim..b.a];
                    o.push_str(seg);
                    ultim = if seg.ends_with(' ') { w.len() - w[b.z..].trim_start_matches(' ').len() } else { b.z };
                }
            }
        }
    }
    o.push_str(&w[ultim..]);
    o
}
