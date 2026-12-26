//! `plin v15` (`../SEMNE.md` §16): listele planetelor minore. Pagina „Lista planetelor minore/1901–2000” își deschide
//! tabelul cu `<noinclude>{{List of minor planets/header1}}</noinclude>` și îl închide cu `{{…/Helper|19}}`. Șabloanele
//! sunt acum piese de tabel (`plin_date`, din paginile arhivei), dar `{|` venit din șablon ar sta după `<noinclude>`, nu
//! la început de rând. Când o pagină e citită direct, `<noinclude>` și `<onlyinclude>` nu schimbă nimic din ce se vede
//! (documentația publică a analizorului, „Transclusion”): etichetele se scot aici, înaintea șabloanelor, conținutul
//! rămâne. Doar desfacerea plină; desfacerea veche le scoate, ca înainte, abia la sfârșit.
use alloc::string::String;

use crate::wikitext::mic;

const ETICHETE: &[&[u8]] = &[b"noinclude", b"onlyinclude"];

/// Scoate etichetele `<noinclude>`, `</noinclude>`, `<onlyinclude>`, `</onlyinclude>` (litere mici sau mari, cu alb
/// înainte de `>`); numără câte.
pub fn fara_etichete_includere(t: &str, scoase: &mut usize) -> String {
    let m = mic(t);
    let gasit = |ac: &[u8]| m.windows(ac.len()).any(|w| w == ac);
    if !ETICHETE.iter().any(|e| gasit(e)) {
        return String::from(t);
    }
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    let mut k = 0;
    while k < m.len() {
        if m[k] == b'<' {
            let j = k + 1 + (m.get(k + 1) == Some(&b'/')) as usize;
            if let Some(e) = ETICHETE.iter().find(|e| m[j..].starts_with(e)) {
                let mut z = j + e.len();
                while z < m.len() && matches!(m[z], b' ' | b'\t') {
                    z += 1;
                }
                if m.get(z) == Some(&b'>') {
                    o.push_str(&t[i..k]);
                    *scoase += 1;
                    i = z + 1;
                    k = z + 1;
                    continue;
                }
            }
        }
        k += 1;
    }
    o.push_str(&t[i..]);
    o
}
