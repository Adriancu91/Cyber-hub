//! `plin v17` (`../SEMNE.md` §18): rândurile cu `||` rămase. Tabelele care nu se desfăceau, fiindcă desfacerea nu le
//! vedea ca tabele:
//!
//! - **(a) acoladele fără pereche.** Analizorul caută perechea unei runde de `}` doar la runda de `{` de pe vârful stivei:
//!   din cele găsite ia 3 (parametru) dacă are cel puțin 3 de o parte și de alta, altfel 2 (șablon); acoladele care rămân
//!   din rundă (o acoladă din `{{{X|c}}`) și tot ce rămâne deschis la sfârșitul paginii se afișează ca litere
//!   (documentația publică a analizorului, „Preprocessor”, „Help:Templates”). Un șablon neînchis din sursă
//!   (`{{nts|11.675 ||`) ținea deschisă stiva desfacerii până la sfârșitul articolului, iar tabelul din jur nu mai era
//!   găsit. Acum aceste acolade se scriu cu un semn privat ([`ACOLADA`]) înaintea pieselor și se pun la loc (`{`) după
//!   șabloane: tabelul se vede, iar în afara tabelelor textul rămâne ca la v16. Într-o celulă, `| {{nts|11.675` are
//!   înaintea primei bare doar litere fără `[[`: analizorul le ia drept atribute (nevalide, deci nu se văd) și arată
//!   `11.675`; la fel aici (`plin::celula`).
//! - **(c) tabelele neînchise.** Analizorul închide la sfârșitul paginii un tabel rămas deschis. Aici tabelul se închide
//!   după ultimul rând de tabel (`|…`, `!…`) dinaintea primului titlu de secțiune (un rând care începe cu `==`, în afara
//!   șabloanelor) sau a următorului `{|`, altfel dinaintea sfârșitului: titlul și textul de după ultimul rând nu intră în
//!   tabel. Dacă după (a), piese și (c) un tabel ar fi văzut, dar refuzat de desfacere (un tabel înăuntru: ar ieși cu totul),
//!   articolul rămâne la octet ca la v16 (`plin::desface_plin_opt`, `Acolade::inapoi`).
//! - (b) piesele noi (`Tabel cast`, `Awards table` …) sunt doar date, în `plin_date.rs`.
//!
//! Fără `std`, fără dependențe; cod scris de noi după documentația publică a analizorului.
use alloc::string::String;
use alloc::vec::Vec;

use crate::plin::{bucati, la_inceput_de_rand};

/// Semnul privat pentru o acoladă `{` pe care analizorul o arată ca literă (fără pereche).
pub const ACOLADA: char = '\u{F0131}';

/// Ce a făcut v17 într-un articol.
#[derive(Debug, Default, Clone, Copy, PartialEq, Eq)]
pub struct Acolade {
    /// acolade `{` fără pereche, făcute litere (dintr-o rundă de cel puțin 2)
    pub litere: usize,
    /// tabele `{|` fără pereche închise de v17
    pub tabele_inchise: usize,
    /// piesele noi ale lui v17 puse (`plin_piese::PIESE_V17`)
    pub piese_v17: usize,
    /// articolul a rămas la octet ca la v16 (v17 ar fi făcut vizibil un tabel pe care nu-l poate scrie în rânduri)
    pub inapoi: bool,
}

/// (a) Acoladele `{` din rundele de cel puțin două pe care analizorul nu le împerechează → [`ACOLADA`].
pub fn acolade_litera(t: &str, st: &mut Acolade) -> String {
    let b = t.as_bytes();
    if !t.contains("{{") {
        return String::from(t);
    }
    // stiva rundelor deschise: (începutul rundei, câte acolade mai are)
    let mut stiva: Vec<(usize, usize)> = Vec::new();
    // pozițiile de la care încep acoladele-literă, cu câte sunt
    let mut litere: Vec<(usize, usize)> = Vec::new();
    let mut i = 0;
    while i < b.len() {
        match b[i] {
            b'{' => {
                let mut j = i;
                while j < b.len() && b[j] == b'{' {
                    j += 1;
                }
                if j - i >= 2 {
                    stiva.push((i, j - i));
                }
                i = j;
            }
            b'}' => {
                let mut j = i;
                while j < b.len() && b[j] == b'}' {
                    j += 1;
                }
                let mut m = j - i;
                while m >= 2 {
                    let Some(v) = stiva.last_mut() else { break };
                    let k = if v.1.min(m) >= 3 { 3 } else { 2 };
                    v.1 -= k;
                    m -= k;
                    if v.1 < 2 {
                        if v.1 == 1 {
                            litere.push((v.0, 1));
                        }
                        stiva.pop();
                    }
                }
                i = j;
            }
            _ => i += 1,
        }
    }
    for (a, n) in stiva {
        litere.push((a, n));
    }
    if litere.is_empty() {
        return String::from(t);
    }
    litere.sort();
    let mut o = String::with_capacity(t.len() + 4 * litere.len());
    let mut ultim = 0;
    for (a, n) in litere {
        o.push_str(&t[ultim..a]);
        for _ in 0..n {
            o.push(ACOLADA);
        }
        st.litere += n;
        ultim = a + n;
    }
    o.push_str(&t[ultim..]);
    o
}

/// [`ACOLADA`] → `{` (după șabloane).
pub fn acolade_la_loc(t: &str) -> String {
    if !t.contains(ACOLADA) {
        return String::from(t);
    }
    t.replace(ACOLADA, "{")
}

/// (c) Un `{|` la început de rând, în afara oricărei bucăți (deci fără pereche), primește `|}` după ultimul lui rând de
/// tabel dinaintea primului titlu de secțiune (în afara bucăților) sau a următorului `{|`. Doar dacă nu se pierde text:
/// un rând de text (nu de tabel) aflat după `{|` sau după `|-`, înaintea oricărei celule, ar fi scos de desfacerea
/// tabelului; atunci tabelul rămâne neînchis, ca la v16. Se repetă cât mai sunt (cel mult 64).
pub fn inchide_tabele(t: &str, st: &mut Acolade) -> String {
    if !t.contains("{|") {
        return String::from(t);
    }
    let mut s = String::from(t);
    // `{|` lăsate neînchise (ar pierde text): nu le mai luăm
    let mut lasate: Vec<usize> = Vec::new();
    for _ in 0..64 {
        let bu = bucati(&s);
        let b = s.as_bytes();
        let acoperit = |i: usize| bu.iter().any(|x| x.a <= i && i < x.z);
        // primul `{|` fără pereche
        let mut deschis = None;
        let mut k = 0;
        while let Some(p) = s[k..].find("{|") {
            let i = k + p;
            if la_inceput_de_rand(b, i) && !acoperit(i) && !lasate.contains(&i) {
                deschis = Some(i);
                break;
            }
            k = i + 2;
        }
        let Some(i) = deschis else { break };
        let urmator = |r: usize| match s[r..].find('\n') {
            Some(x) => r + x + 1,
            None => s.len(),
        };
        // tabelul se închide după ultimul rând de tabel (`|…`, `!…`) dinaintea titlului: textul scris după el nu intră
        // în tabel (pe pagină, ce stă într-un tabel în afara celulelor e arătat deasupra lui; aici rămâne după tabel)
        let mut z = urmator(i);
        let mut r = z;
        while r < s.len() {
            if s[r..].starts_with("==") && !acoperit(r) {
                break;
            }
            let rt = s[r..].trim_start_matches([' ', '\t']);
            // un alt tabel care începe aici: cel neînchis se oprește înaintea lui
            if rt.starts_with("{|") && la_inceput_de_rand(b, r) {
                break;
            }
            if (rt.starts_with('|') && !rt.starts_with("|}")) || rt.starts_with('!') {
                // sfârșitul rândului logic: un șablon început pe rând (`| <poem>{{Lang|it|…` pe mai multe rânduri) îl
                // ține până la capătul lui
                let mut e = urmator(r);
                while let Some(x) = bu.iter().find(|x| x.a < e && e < x.z) {
                    e = urmator(x.z);
                }
                z = e;
                r = e;
                continue;
            }
            r = urmator(r);
        }
        if tabel_pierde(&s[i..z]) {
            lasate.push(i);
            continue;
        }
        let mut o = String::with_capacity(s.len() + 4);
        o.push_str(&s[..z]);
        if !o.ends_with('\n') {
            o.push('\n');
        }
        o.push_str("|}\n");
        o.push_str(&s[z..]);
        st.tabele_inchise += 1;
        s = o;
    }
    s
}

/// Bucata `t` (de la `{|`, fără `|}`): are un rând de text în afara celulelor (după `{|` sau `|-`, înaintea oricărei
/// celule), pe care desfacerea tabelului l-ar scoate? Rândurile care încep într-o bucată (șablon pe mai multe rânduri
/// dintr-o celulă) nu se numără.
fn tabel_pierde(t: &str) -> bool {
    let bu = bucati(t);
    let acoperit = |i: usize| bu.iter().any(|x| x.a < i && i < x.z);
    let mut in_celula = false;
    let mut poz = 0;
    for (k, r) in t.split('\n').enumerate() {
        let inceput = poz;
        poz += r.len() + 1;
        if k == 0 {
            continue;
        }
        let q = r.trim_start_matches([' ', '\t']);
        if q.starts_with("|-") {
            in_celula = false;
        } else if q.starts_with('|') || q.starts_with('!') {
            in_celula = true;
        } else if !q.trim().is_empty() && !acoperit(inceput) && !in_celula {
            return true;
        }
    }
    false
}
