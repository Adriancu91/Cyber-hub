//! `biblia_veche`: raftul „religie, limbă veche” (Î19; `rafturi/religie-veche.md`), tura a douăzeci și treia, 26 dec 2026.
//!
//! O singură regulă de text, aceeași la fiecare rulare: [`fara_rezumate`]. În paginile Wikisource ale Bibliei de la
//! București (1688), după fiecare titlu `CAP <n>` vine un rând-rezumat al capitolului, **adăugat de editorii paginii**
//! (nota paginii-cuprins: titlurile capitolelor sunt preluate din Biblia din 1914). Rândul acela nu e textul din 1688, așa
//! că iese. Un paragraf e „rezumat” doar dacă: (1) vine imediat după un paragraf care e exact `CAP` + spațiu + cifre,
//! (2) nu e verset — nu începe cu o cifră și nici cu `[` (versetele puse între paranteze, de ex. `[1.↟]`), (3) se termină
//! cu `.`, `?` sau `!` (așa rămân literele ebraice din Plângeri, `Alef`) și (4) are cel mult 300 de caractere (cel mai lung
//! rezumat are 294, MĂSURAT; primul verset din Esthir, fără număr după ce iese semnul `[1.↟]`, are 379). Cu (3) și (4)
//! regula e stabilă: a doua trecere nu mai scoate nimic (MĂSURAT pe toată Biblia). Titlurile `PSALMUL <n>` **nu** se ating: după ele vine inscripția
//! psalmului, care e în textul din 1688. Paragrafele sunt despărțite de `\n\n`; restul textului rămâne la octet.
//!
//! A doua regulă, de marcaj: [`fara_sageti`] scoate semnele de trimitere `[<cifre>.↟]` (legături de pagină ale editorilor,
//! rămase ca text după desfacere: Esdras, Esdra, Esthir, Neemia) și un spațiu de lângă ele, ca să nu rămână spații duble.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

/// `CAP` + un spațiu + doar cifre (după tăierea spațiilor de la capete).
pub fn e_titlu_cap(p: &str) -> bool {
    let p = p.trim();
    match p.strip_prefix("CAP ") {
        Some(n) => !n.is_empty() && n.bytes().all(|b| b.is_ascii_digit()),
        None => false,
    }
}

/// Paragraful e verset: începe cu o cifră sau cu `[` (după spațiile de la început).
pub fn e_verset(p: &str) -> bool {
    let p = p.trim_start();
    p.starts_with('[') || p.bytes().next().map_or(false, |b| b.is_ascii_digit())
}

/// Paragraful arată ca un rezumat: cel mult 300 de caractere și se termină ca o propoziție (`.`, `?`, `!`; și un singur
/// cuvânt, de ex. „Moisi.”).
pub fn e_propozitie(p: &str) -> bool {
    let p = p.trim();
    p.chars().count() <= 300 && (p.ends_with('.') || p.ends_with('?') || p.ends_with('!'))
}

/// Ce a scos [`fara_rezumate`]: câte paragrafe și câte cuvinte (despărțite de spații).
#[derive(Debug, Default, PartialEq, Clone, Copy)]
pub struct Scoase {
    pub paragrafe: usize,
    pub cuvinte: usize,
    pub titluri_cap: usize,
}

/// Textul fără rezumatele de capitol (regula din capul fișierului).
pub fn fara_rezumate(t: &str) -> (String, Scoase) {
    let par: Vec<&str> = t.split("\n\n").collect();
    let mut s = Scoase::default();
    let mut tine: Vec<&str> = Vec::with_capacity(par.len());
    let mut dupa_cap = false;
    for p in par {
        if dupa_cap && !e_verset(p) && !e_titlu_cap(p) && e_propozitie(p) {
            s.paragrafe += 1;
            s.cuvinte += p.split_whitespace().count();
            dupa_cap = false;
            continue;
        }
        if e_titlu_cap(p) {
            s.titluri_cap += 1;
            dupa_cap = true;
        } else if !p.trim().is_empty() {
            dupa_cap = false;
        }
        tine.push(p);
    }
    let mut o = String::with_capacity(t.len());
    for (i, p) in tine.iter().enumerate() {
        if i > 0 {
            o.push_str("\n\n");
        }
        o.push_str(p);
    }
    (o, s)
}

/// Scoate semnele `[<cifre>.↟]` (regula a doua din capul fișierului). Întoarce textul și câte semne a scos.
/// Dacă semnul are spațiu și înainte (sau e la început de rând) și după, spațiul de după iese și el.
pub fn fara_sageti(t: &str) -> (String, usize) {
    let b = t.as_bytes();
    let mut o = String::with_capacity(t.len());
    let (mut i, mut n, mut de_la) = (0usize, 0usize, 0usize);
    while i < b.len() {
        if b[i] == b'[' {
            let mut j = i + 1;
            while j < b.len() && b[j].is_ascii_digit() {
                j += 1;
            }
            let sageata = "↟]".as_bytes();
            if j > i + 1 && j < b.len() && b[j] == b'.' && b[j + 1..].starts_with(sageata) {
                let mut k = j + 1 + sageata.len();
                o.push_str(&t[de_la..i]);
                let inainte_gol = o.is_empty() || o.ends_with(' ') || o.ends_with('\n');
                if inainte_gol && k < b.len() && b[k] == b' ' {
                    k += 1;
                }
                n += 1;
                i = k;
                de_la = k;
                continue;
            }
        }
        i += 1;
    }
    o.push_str(&t[de_la..]);
    (o, n)
}
