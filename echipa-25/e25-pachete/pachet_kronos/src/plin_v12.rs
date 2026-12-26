//! `plin v12` (cele 14 texte necercetate din `../SEMNE.md` §12.2, lista Laboratorului M-70): trei pași mici ai desfacerii
//! pline, scriși de noi după felul în care MediaWiki afișează pagina (documentația publică: un rând nou singur nu rupe
//! paragraful; `<br>` e o trecere la rând; `<sup>` e scris mai sus). Doar desfacerea plină îi folosește.
use alloc::string::String;
use alloc::vec::Vec;

/// Unitățile (și funcțiile) după care o cifră scrisă mai sus e exponent, nu semn de notă: `dam<sup>2</sup>`,
/// `sin<sup>2</sup>`. Cele scurte (`x<sup>2</sup>`, `km<sup>2</sup>`, `mc<sup>2</sup>`) nu se ating oricum (cuvânt de cel puțin 3 litere).
const UNITATI: &[&str] = &[
    "km", "cm", "mm", "dm", "dam", "hm", "nm", "µm", "μm", "ft", "yd", "mi", "in", "kg", "sin", "cos", "tg", "tan", "ctg",
    "cot", "sec", "log", "ln", "lg", "sh", "ch", "th", "Km", "KM", "CM", "MM", "mp", "metri", "metru", "mile", "rad", "mol",
    // a patra rulare (arhiva, „Milă pătrată”: `1 milă<sup>2</sup>`): și unitățile scrise cu numele lor
    "milă", "picior", "picioare", "inch", "inci", "țol", "țoli", "yard", "yarzi", "leghe", "metro", "metros",
];

/// (b) `<sup>N</sup>` cu 1–2 cifre lipit după un cuvânt de cel puțin 3 litere care nu e unitate (și eticheta unei
/// legături `[[…]]`, judecată la fel, sau ghilimele) e semnul unei note de sub tabel / de la sfârșit („CA Oradea<sup>1</sup>”): pe pagină
/// stă mai sus, în textul simplu s-ar lipi de cuvânt („CA Oradea1”). Se scoate. Exponenții rămân: după cifre
/// (`10<sup>6</sup>`), după o literă singură, după unități.
pub fn fara_note_sus(t: &str, scoase: &mut usize) -> String {
    if !t.contains("<sup>") {
        return String::from(t);
    }
    let b = t.as_bytes();
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    while let Some(k) = t[i..].find("<sup>").map(|k| k + i) {
        let dupa = k + 5;
        let cifre = b[dupa..].iter().take_while(|c| c.is_ascii_digit()).count();
        let ok = (1..=2).contains(&cifre)
            && t[dupa + cifre..].starts_with("</sup>")
            && !b.get(dupa + cifre + 6).is_some_and(|c| c.is_ascii_alphanumeric())
            && e_semn_de_nota(&t[..k]);
        if ok {
            o.push_str(&t[i..k]);
            i = dupa + cifre + 6;
            *scoase += 1;
        } else {
            o.push_str(&t[i..dupa]);
            i = dupa;
        }
    }
    o.push_str(&t[i..]);
    o
}

/// Ce e chiar înaintea lui `<sup>` arată a sfârșit de cuvânt / de nume (nu cifră, nu literă singură, nu unitate)?
fn e_semn_de_nota(inainte: &str) -> bool {
    // apostrofurile de formatare (`'''X'''<sup>1</sup>`) nu contează
    let mut s = inainte.trim_end_matches('\'');
    if s.ends_with('”') || s.ends_with('"') || s.ends_with('»') {
        return true;
    }
    // după o legătură contează eticheta ei (`[[Clubul X|CS Lunca]]` ca „CS Lunca”; `[[kilometru pătrat|km]]` e unitate).
    // După `)` nu: `(3.n)<sup>2</sup>` e exponent (prima rulare pe arhivă îl scotea, Icosidodecaedru)
    if let Some(fara) = s.strip_suffix("]]") {
        match fara.rfind("[[") {
            Some(k) => {
                let interior = &fara[k + 2..];
                s = match interior.rfind('|') {
                    Some(b) => &interior[b + 1..],
                    None => interior,
                };
                s = s.trim_end_matches('\'');
            }
            None => return false,
        }
    }
    let cuvant: String = {
        let mut v: Vec<char> = s.chars().rev().take_while(|c| c.is_alphabetic()).collect();
        v.reverse();
        v.into_iter().collect()
    };
    // cel puțin 3 litere: `mc<sup>2</sup>` (E = mc²) și celelalte produse de două litere sunt exponenți (prima formă, cu 2
    // litere, îl scotea într-un fir de discuție)
    let n = cuvant.chars().count();
    if n < 3 {
        return false;
    }
    // un cuvânt doar cu majuscule e o siglă cu ediția ei (`DOOM<sup>2</sup>`, a doua ediție), nu un nume cu notă
    if !cuvant.chars().any(|c| c.is_lowercase()) {
        return false;
    }
    // un cuvânt lipit de o cifră sau de o altă literă scrisă mai jos/sus (`H2O`, `m/s`) nu e un nume
    let inainte_cuvant = s[..s.len() - cuvant.len()].chars().next_back();
    if inainte_cuvant.is_some_and(|c| c.is_ascii_digit() || c == '/' || c == '·' || c == '>') {
        return false;
    }
    !UNITATI.contains(&cuvant.as_str())
}

/// (a) `<br>` (`<br/>`, `<br />`) din textul obișnuit (tabelele îl desfac singure, înainte) → un spațiu, doar între
/// două semne care nu sunt albe: „Bál<br>int<br>már<br>ton” → „Bál int már ton” (pe pagină: rânduri, nu cuvinte lipite).
pub fn br_spatiu(t: &str, puse: &mut usize) -> String {
    let mic = t.to_ascii_lowercase();
    if !mic.contains("<br") {
        return String::from(t);
    }
    let b = t.as_bytes();
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    while let Some(k) = mic[i..].find("<br").map(|k| k + i) {
        let Some(z) = capat_br(b, k) else {
            o.push_str(&t[i..k + 3]);
            i = k + 3;
            continue;
        };
        o.push_str(&t[i..k]);
        let alb_inainte = o.chars().next_back().is_none_or(|c| c.is_whitespace());
        let alb_dupa = t[z..].chars().next().is_none_or(|c| c.is_whitespace()) || mic[z..].starts_with("<br");
        if !alb_inainte && !alb_dupa {
            o.push(' ');
            *puse += 1;
        }
        i = z;
    }
    o.push_str(&t[i..]);
    o
}

/// Capătul unei etichete `<br>`, `<br/>`, `<br />`, `<br clear="all">` care începe la `k`.
fn capat_br(b: &[u8], k: usize) -> Option<usize> {
    match b.get(k + 3) {
        Some(b'>') => return Some(k + 4),
        Some(b'/' | b' ' | b'\t') => {}
        _ => return None,
    }
    let z = b[k..].iter().position(|&c| c == b'>')? + k;
    if b[k + 1..z].contains(&b'<') || b[k + 1..z].contains(&b'\n') {
        return None;
    }
    Some(z + 1)
}

/// Rândul (fără alb la capete) are doar legături spre fișiere / imagini (`[[Fișier:…]]`, oricâte, cu legături înăuntru)?
fn doar_fisiere(r: &str) -> bool {
    let r = r.trim();
    if !r.starts_with("[[") {
        return false;
    }
    let b = r.as_bytes();
    let mut i = 0;
    while i < b.len() {
        if b[i] == b' ' || b[i] == b'\t' {
            i += 1;
            continue;
        }
        if !r[i..].starts_with("[[") {
            return false;
        }
        let pre: String = r[i + 2..].chars().take_while(|&c| c != ':' && c != '|' && c != ']').collect();
        let mic: String = pre.trim().chars().flat_map(|c| c.to_lowercase()).collect();
        if !crate::wikitext::FARA_TEXT.contains(&mic.as_str()) || !r[i + 2 + pre.len()..].starts_with(':') {
            return false;
        }
        // capătul legăturii, cu parantezele din ea numărate
        let mut adanc = 0usize;
        let mut j = i;
        let mut gata = None;
        while j + 1 < b.len() {
            if b[j] == b'[' && b[j + 1] == b'[' {
                adanc += 1;
                j += 2;
            } else if b[j] == b']' && b[j + 1] == b']' {
                adanc -= 1;
                j += 2;
                if adanc == 0 {
                    gata = Some(j);
                    break;
                }
            } else {
                j += 1;
            }
        }
        match gata {
            Some(z) => i = z,
            None => return false,
        }
    }
    true
}

/// Un rând de text obișnuit (nu titlu, listă, tabel, șablon pe rândul lui, rând gol)?
fn rand_de_text(r: &str) -> bool {
    let t = r.trim();
    !t.is_empty()
        && !matches!(t.as_bytes()[0], b'=' | b'*' | b'#' | b':' | b';' | b'|' | b'!' | b'{' | b'}' | b'<')
        && !t.starts_with("----")
        && !doar_fisiere(t)
}

/// Rândul fără notele (`<ref>…</ref>`, `<ref …/>`) și șabloanele (`{{sfn|…}}`) de la coadă: semnul de sfârșit de frază e
/// înaintea lor („… în 1933.<ref>…</ref>” e o frază încheiată).
fn fara_note_la_coada(r: &str) -> &str {
    let mut s = r.trim_end();
    loop {
        let mic = s.to_ascii_lowercase();
        if mic.ends_with("</ref>") || (mic.ends_with("/>") && mic.rfind("<ref").is_some_and(|k| !mic[k..].contains('>') || mic[k..].find('>') == Some(mic.len() - k - 1))) {
            match mic.rfind("<ref") {
                Some(k) => s = s[..k].trim_end(),
                None => return s,
            }
        } else if s.ends_with("}}") {
            let b = s.as_bytes();
            let mut adanc = 0usize;
            let mut j = b.len();
            let mut inceput = None;
            while j >= 2 {
                if b[j - 2] == b'}' && b[j - 1] == b'}' {
                    adanc += 1;
                    j -= 2;
                } else if b[j - 2] == b'{' && b[j - 1] == b'{' {
                    adanc -= 1;
                    j -= 2;
                    if adanc == 0 {
                        inceput = Some(j);
                        break;
                    }
                } else {
                    j -= 1;
                }
            }
            match inceput {
                Some(k) => s = s[..k].trim_end(),
                None => return s,
            }
        } else {
            return s;
        }
    }
}

/// (c) Un rând care are doar legături spre fișiere, între două rânduri de text ale aceluiași paragraf (primul fără semn
/// de sfârșit de frază), în afara șabloanelor și a tabelelor: pe pagină imaginea plutește, iar paragraful rămâne întreg;
/// în textul simplu rândul gol rămas în locul ei îl rupea în două („Mai” / „multe femei …”). Rândul se scoate.
pub fn fara_randuri_de_fisier(t: &str, scoase: &mut usize) -> String {
    if !t.contains("[[") {
        return String::from(t);
    }
    let randuri: Vec<&str> = t.split('\n').collect();
    let mut tine = alloc::vec![true; randuri.len()];
    let mut n = 0;
    let mut sablon: isize = 0;
    let mut tabel: isize = 0;
    for k in 0..randuri.len() {
        let r = randuri[k];
        let rt = r.trim_start();
        if sablon <= 0
            && tabel <= 0
            && k > 0
            && k + 1 < randuri.len()
            && doar_fisiere(r)
            && rand_de_text(randuri[k - 1])
            && tine[k - 1]
            && rand_de_text(randuri[k + 1])
            && !fara_note_la_coada(randuri[k - 1]).ends_with(['.', '!', '?', ':', ';', '…'])
        {
            tine[k] = false;
            n += 1;
            continue;
        }
        if rt.starts_with("{|") {
            tabel += 1;
        } else if rt.starts_with("|}") {
            tabel -= 1;
        }
        sablon += r.matches("{{").count() as isize - r.matches("}}").count() as isize;
        if sablon < 0 {
            sablon = 0;
        }
    }
    if n == 0 {
        return String::from(t);
    }
    *scoase += n;
    let pastrate: Vec<&str> = randuri.iter().zip(&tine).filter(|x| *x.1).map(|x| *x.0).collect();
    pastrate.join("\n")
}
