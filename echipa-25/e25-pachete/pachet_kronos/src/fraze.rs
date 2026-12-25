//! „Doar ce s-a schimbat” (runda 18, partea a doua, `../RAMASE.md` §5): pentru un text citit deja (forma veche) și
//! același text desfăcut din nou (`desface --plin`), frazele **noi sau schimbate**, cu o frază de context înainte și după,
//! ca cititorul să citească doar atât și să spună dacă verdictul vechi rămâne.
//!
//! Pașii, toți scriși de noi:
//! 1. amândouă textele trec prin aceeași curățare ca la `wiki_nou` (`strip` + `normalizeaza`), ca o deosebire venită doar
//!    din curățare să nu apară ca schimbare;
//! 2. textul se desparte în **fraze** ([`desparte`]): un rând de tabel (cu ` | `) e o frază; un rând de text se taie după
//!    `.` / `!` / `?` / `…` urmate de spațiu și de o literă mare, o cifră sau o ghilimea, afară de prescurtările din
//!    [`PRESCURTARI`] și de inițiale („I. L. Caragiale”);
//! 3. cel mai lung șir comun de fraze ([`lcs`], pe biți, ca în algoritmul public al lui Allison și Dix / Hyyrö); tot ce e
//!    în afara lui e „nou” (în textul nou) sau „scos” (doar în cel vechi);
//! 4. în fiecare bucată dintre două fraze comune, o frază nouă care are cel puțin jumătate din cuvintele unei fraze scoase
//!    e „schimbată” (perechea lor); în ea, fiecare șir de cuvinte adăugat (care nu e doar `[…]`) e o **valoare pusă**.
//! 5. (v2, nota centrului 25 dec 19:41) înaintea pasului 4, o bucată cu fraze vechi și noi în care **doar** s-au adăugat
//!    șiruri scurte (cel mult `valori_max` cuvinte fiecare) sau s-a schimbat albul ([`doar_valori`]) nu se mai dă la citit:
//!    fiecare șir adăugat intră în lista „valoare pusă” ([`Valoare`]: valoarea + 5 cuvinte de o parte și de alta, cu
//!    semnele pentru verificarea cu programul: dublat, rest de marcaj, fără litere, gol marcat, gol scos).
//!
//! Fără `std`, fără dependențe.

use alloc::collections::BTreeMap;
use alloc::string::String;
use alloc::vec;
use alloc::vec::Vec;

use crate::curatare::normalizeaza;
use crate::plin::{CELULE, GOL};
use crate::text_py::strip;

/// Ce scrie programul `fraze_noi` în sumar.
pub const REGULI: &str = "pachet_kronos::fraze v2 (RAMASE.md §5, §9; reguli scrise de e25-pachete)";

/// Câte cuvinte de context are o valoare din listă, de fiecare parte.
pub const CONTEXT_VALOARE: usize = 5;

/// Câte cuvinte poate avea cel mult un șir adăugat ca să fie „valoare pusă” (implicitul programului; 0 = ca la v1).
pub const VALORI_MAX: usize = 10;

/// Cuvintele după care un punct nu încheie fraza (scrise cu literă mică, fără punct).
pub const PRESCURTARI: &[&str] = &[
    "nr", "ex", "dl", "dna", "dră", "dr", "prof", "conf", "lect", "ing", "st", "sf", "sfânt", "art", "alin", "lit", "pag",
    "p", "pp", "vol", "cap", "cca", "aprox", "str", "bd", "bld", "jud", "mun", "com", "sat", "gen", "lt", "col", "cpt",
    "mr", "mrs", "sec", "id", "ibid", "cf", "vs", "lat", "gr", "engl", "fr", "germ", "it", "rus", "magh", "pl", "sg",
    "ed", "trad", "coord", "înv", "reg", "pop", "fam", "ord", "subord", "sp", "var", "nom", "syn", "hr", "e.n", "î.e.n",
    "î.hr", "d.hr", "a.c", "lb", "max", "min", "ș.a", "s.a", "sk", "ș.u", "km", "mil", "mld", "tel", "fig", "tab",
];

/// O frază din text.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Fraza {
    pub text: String,
    /// rând venit dintr-un tabel (celulele despărțite de ` | `)
    pub tabel: bool,
    /// începe un rând nou în text (pentru afișare)
    pub rand_nou: bool,
}

fn e_mare(c: char) -> bool {
    c.is_uppercase() || c.is_ascii_digit() || matches!(c, '„' | '"' | '«' | '“' | '(' | '[' | '\'' | '‘' | '—' | '–' | '-')
}

/// Cuvântul (fără punct) dinaintea poziției `fin` (exclusiv), cu literă mică.
fn cuvant_inainte(r: &[char], fin: usize) -> String {
    let mut i = fin;
    while i > 0 && !r[i - 1].is_whitespace() && !matches!(r[i - 1], '(' | '„' | '"' | '«') {
        i -= 1;
    }
    r[i..fin].iter().flat_map(|c| c.to_lowercase()).collect()
}

/// Fraza se încheie la `r[k]` (un semn de încheiere)?
fn se_incheie(r: &[char], k: usize) -> Option<usize> {
    // semnele de încheiere și ce le urmează (ghilimele, paranteze de închidere)
    let mut j = k + 1;
    while j < r.len() && matches!(r[j], '.' | '!' | '?' | '…') {
        j += 1;
    }
    while j < r.len() && matches!(r[j], '"' | '”' | '»' | ')' | '\'' | '’' | ']') {
        j += 1;
    }
    if j >= r.len() || !r[j].is_whitespace() {
        return None;
    }
    let mut u = j;
    while u < r.len() && r[u].is_whitespace() {
        u += 1;
    }
    if u >= r.len() || !e_mare(r[u]) {
        return None;
    }
    if r[k] == '.' {
        let c = cuvant_inainte(r, k);
        // inițială („I.”, „C.A.”) sau prescurtare
        let fara: Vec<char> = c.chars().filter(|&x| x != '.').collect();
        if fara.len() == 1 && fara[0].is_alphabetic() {
            return None;
        }
        if PRESCURTARI.contains(&c.as_str()) {
            return None;
        }
        // „d.Hr.”, „î.e.n.” scrise cu majuscule
        let c2: String = c.chars().collect();
        if c2.contains('.') && c2.chars().filter(|x| x.is_alphabetic()).count() <= 4 {
            return None;
        }
    }
    Some(j)
}

/// Desparte un text (deja curățat) în fraze, în ordine.
pub fn desparte(text: &str) -> Vec<Fraza> {
    let mut v = Vec::new();
    for rand in text.split('\n') {
        let rand = rand.trim();
        if rand.is_empty() {
            continue;
        }
        if rand.contains(CELULE) {
            v.push(Fraza { text: String::from(rand), tabel: true, rand_nou: true });
            continue;
        }
        let r: Vec<char> = rand.chars().collect();
        let mut st = 0usize;
        let mut prima = true;
        let mut k = 0usize;
        while k < r.len() {
            if matches!(r[k], '.' | '!' | '?' | '…') {
                if let Some(j) = se_incheie(&r, k) {
                    let f: String = r[st..j].iter().collect();
                    let f = String::from(f.trim());
                    if !f.is_empty() {
                        v.push(Fraza { text: f, tabel: false, rand_nou: prima });
                        prima = false;
                    }
                    st = j;
                    k = j;
                    continue;
                }
            }
            k += 1;
        }
        let f: String = r[st..].iter().collect();
        let f = String::from(f.trim());
        if !f.is_empty() {
            v.push(Fraza { text: f, tabel: false, rand_nou: prima });
        }
    }
    v
}

/// Cuvintele unui text (despărțite de spații), ca `len(text.split())`.
pub fn cuvinte(s: &str) -> usize {
    s.split_whitespace().count()
}

/// Cel mai lung șir comun dintre `a` și `b` (numere de simbol): perechile `(i, j)` cu `a[i] == b[j]`, în ordine.
/// Pe biți (o linie de `a.len()` biți pentru fiecare element al lui `b`), ca algoritmul public Allison–Dix / Hyyrö;
/// memoria e `b.len() × a.len() / 8` octeți. Dacă ar trece de `max_octeti`, se întoarce `None`.
pub fn lcs(a: &[u32], b: &[u32], max_octeti: usize) -> Option<Vec<(usize, usize)>> {
    let n = a.len();
    let m = b.len();
    if n == 0 || m == 0 {
        return Some(Vec::new());
    }
    let w = (n + 63) / 64;
    if w.saturating_mul(m).saturating_mul(8) > max_octeti {
        return None;
    }
    // potrivirile fiecărui simbol din a
    let mut potr: BTreeMap<u32, Vec<u64>> = BTreeMap::new();
    for (i, &s) in a.iter().enumerate() {
        potr.entry(s).or_insert_with(|| vec![0u64; w])[i / 64] |= 1u64 << (i % 64);
    }
    let gol = vec![0u64; w];
    // V: bitul i = 1 înseamnă „nicio creștere la i”; începe cu toți 1
    let mut linii: Vec<u64> = Vec::with_capacity(w * (m + 1));
    let mut v = vec![!0u64; w];
    if n % 64 != 0 {
        v[w - 1] = (1u64 << (n % 64)) - 1;
    }
    let masca_sus = v[w - 1];
    linii.extend_from_slice(&v);
    for &s in b {
        let mm = potr.get(&s).unwrap_or(&gol);
        // V' = (V + (V & M)) | (V & !M), cu transport între cuvinte
        let mut transport = 0u64;
        for t in 0..w {
            let u = v[t] & mm[t];
            let (s1, c1) = v[t].overflowing_add(u);
            let (s2, c2) = s1.overflowing_add(transport);
            transport = (c1 as u64) | (c2 as u64);
            v[t] = s2 | (v[t] & !mm[t]);
        }
        v[w - 1] &= masca_sus;
        linii.extend_from_slice(&v);
    }
    // L[j][i] = zerourile din primii i biți ai liniei j
    let lung = |j: usize, i: usize| -> usize {
        let l = &linii[j * w..(j + 1) * w];
        let mut z = 0usize;
        let plin = i / 64;
        for t in 0..plin {
            z += (!l[t]).count_ones() as usize;
        }
        if i % 64 != 0 {
            let m = (1u64 << (i % 64)) - 1;
            z += ((!l[plin]) & m).count_ones() as usize;
        }
        z
    };
    let mut rez = Vec::new();
    let (mut i, mut j) = (n, m);
    let mut l_ij = lung(j, i);
    while i > 0 && j > 0 && l_ij > 0 {
        if a[i - 1] == b[j - 1] {
            let d = lung(j - 1, i - 1);
            if d + 1 == l_ij {
                rez.push((i - 1, j - 1));
                i -= 1;
                j -= 1;
                l_ij = d;
                continue;
            }
        }
        let sus = lung(j - 1, i);
        if sus == l_ij {
            j -= 1;
        } else {
            i -= 1;
            l_ij = lung(j, i);
        }
    }
    rez.reverse();
    Some(rez)
}

/// Când tabelul pe biți ar fi prea mare: potrivire lacomă în ordine (fiecare frază nouă caută prima apariție a ei în
/// textul vechi după ultima potrivire, dar nu mai departe de `fereastra` fraze).
fn lacom(a: &[u32], b: &[u32], fereastra: usize) -> Vec<(usize, usize)> {
    let mut unde: BTreeMap<u32, Vec<usize>> = BTreeMap::new();
    for (i, &s) in a.iter().enumerate() {
        unde.entry(s).or_default().push(i);
    }
    let mut rez = Vec::new();
    let mut dupa = 0usize;
    for (j, s) in b.iter().enumerate() {
        if let Some(l) = unde.get(s) {
            let p = l.partition_point(|&x| x < dupa);
            if p < l.len() && l[p] - dupa <= fereastra {
                rez.push((l[p], j));
                dupa = l[p] + 1;
            }
        }
    }
    rez
}

/// Felul unei fraze în textul de citit.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Semn {
    /// frază comună, arătată ca context
    Context,
    /// frază nouă (`+`)
    Noua,
    /// frază schimbată (`~`): are o pereche scoasă din textul vechi
    Schimbata,
    /// frază scoasă (`-`): era doar în textul vechi
    Scoasa,
    /// fraze comune sărite (`…`)
    Sarit,
}

impl Semn {
    pub fn semn(self) -> &'static str {
        match self {
            Semn::Context => " ",
            Semn::Noua => "+",
            Semn::Schimbata => "~",
            Semn::Scoasa => "-",
            Semn::Sarit => "…",
        }
    }
}

/// Numărătorile unui text.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Numaratori {
    pub fraze_vechi: usize,
    pub fraze_noi_tot: usize,
    /// fraze noi (fără pereche), dintre care din tabele
    pub noi: usize,
    pub noi_din_tabel: usize,
    /// fraze schimbate și valorile puse în ele
    pub schimbate: usize,
    pub valori_puse: usize,
    /// fraze doar în textul vechi
    pub scoase: usize,
    /// `[…]` în frazele noi / schimbate și în tot textul nou
    pub goluri_aratate: usize,
    pub goluri_text: usize,
    /// cuvintele de citit (tot ce e arătat, cu contextul) și ale textului nou întreg
    pub cuvinte_de_citit: usize,
    pub cuvinte_text: usize,
    /// s-a folosit potrivirea lacomă (text prea lung pentru tabelul pe biți)
    pub lacom: bool,
    /// (v2) fraze noi care nu se citesc: doar valori puse / alb schimbat; intrările din listă; cuvintele listei
    pub fraze_doar_valori: usize,
    pub fraze_doar_alb: usize,
    pub valori_lista: usize,
    pub cuvinte_lista: usize,
    /// (v2) semnele intrărilor din listă
    pub semn_dublat: usize,
    pub semn_marcaj: usize,
    pub semn_fara_litere: usize,
    pub gol_marcat: usize,
    pub gol_scos: usize,
    /// (v2) de unde vin cuvintele de citit: context, fraze noi de text, rânduri de tabel noi, fraze schimbate, fraze scoase
    pub cuv_context: usize,
    pub cuv_noi_text: usize,
    pub cuv_noi_tabel: usize,
    pub cuv_schimbate: usize,
    pub cuv_scoase: usize,
    /// (v2) fraze vechi regăsite întocmai în textul nou (în cel mai lung șir comun)
    pub fraze_vechi_comune: usize,
}

/// Rezultatul pentru un text: rândurile de citit (semnul și fraza) și numărătorile.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Diferente {
    pub randuri: Vec<(Semn, String)>,
    /// (v2) lista „valoare pusă”
    pub valori: Vec<Valoare>,
    pub n: Numaratori,
}

/// Felul unei intrări din lista „valoare pusă”.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum FelValoare {
    /// un șir adăugat (o valoare în locul unui gol tăcut sau al unui `[…]`)
    Pusa,
    /// s-a adăugat doar `[…]` (golul e acum marcat)
    GolMarcat,
    /// un `[…]` vechi a dispărut fără nimic în loc
    GolScos,
}

impl FelValoare {
    pub fn nume(self) -> &'static str {
        match self {
            FelValoare::Pusa => "pusa",
            FelValoare::GolMarcat => "gol_marcat",
            FelValoare::GolScos => "gol_scos",
        }
    }
}

/// O intrare din lista „valoare pusă”.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Valoare {
    pub fel: FelValoare,
    /// cele cel mult 5 cuvinte dinainte, valoarea, cele cel mult 5 de după (din textul nou)
    pub stanga: String,
    pub valoare: String,
    pub dreapta: String,
    /// valoarea repetă cuvintele de lângă ea („în în”, „1.234 1.234”)
    pub dublat: bool,
    /// valoarea are rest de marcaj (`{{`, `}}`, `[[`, `]]`, `|`, `=`, `<`, `>`, `''`)
    pub marcaj: bool,
    /// valoarea n-are nicio literă sau cifră
    pub fara_litere: bool,
    /// a luat locul unui `[…]` vechi
    pub in_gol: bool,
    /// a luat locul unui semn vechi fără litere (de ex. virgula rămasă de la golul tăcut)
    pub inlocuit: bool,
}

impl Valoare {
    /// Semnele, despărțite de virgulă („-” dacă nu e niciunul).
    pub fn semne(&self) -> String {
        let mut v: Vec<&str> = Vec::new();
        if self.in_gol {
            v.push("in_gol");
        }
        if self.inlocuit {
            v.push("inlocuit");
        }
        if self.dublat {
            v.push("dublat");
        }
        if self.marcaj {
            v.push("marcaj");
        }
        if self.fara_litere {
            v.push("fara_litere");
        }
        if v.is_empty() { String::from("-") } else { v.join(",") }
    }
}

/// Semnele unui text pentru potrivirea „doar valori”: cuvintele (litere / cifre la rând), `[…]` întreg și fiecare alt
/// semn în parte; albul nu contează. Fiecare cu locul lui (octeți) în text.
fn semne_text(s: &str) -> Vec<(usize, usize)> {
    let mut v = Vec::new();
    let mut it = s.char_indices().peekable();
    while let Some((i, c)) = it.next() {
        if c.is_whitespace() {
            continue;
        }
        if s[i..].starts_with(GOL) {
            let fin = i + GOL.len();
            while let Some(&(k, _)) = it.peek() {
                if k < fin { it.next(); } else { break; }
            }
            v.push((i, fin));
            continue;
        }
        if c.is_alphanumeric() {
            let mut fin = i + c.len_utf8();
            while let Some(&(k, d)) = it.peek() {
                if d.is_alphanumeric() { fin = k + d.len_utf8(); it.next(); } else { break; }
            }
            v.push((i, fin));
            continue;
        }
        v.push((i, i + c.len_utf8()));
    }
    v
}

fn cheie_cuvant(w: &str) -> String {
    w.chars().filter(|c| c.is_alphanumeric()).flat_map(|c| c.to_lowercase()).collect()
}

/// Ultimele / primele `k` cuvinte (despărțite de alb) dintr-un text.
fn ultimele(s: &str, k: usize) -> String {
    let v: Vec<&str> = s.split_whitespace().collect();
    v[v.len().saturating_sub(k)..].join(" ")
}

fn primele(s: &str, k: usize) -> String {
    let v: Vec<&str> = s.split_whitespace().collect();
    v[..k.min(v.len())].join(" ")
}

fn are_marcaj(s: &str) -> bool {
    ["{{", "}}", "[[", "]]", "|", "=", "<", ">", "''"].iter().any(|m| s.contains(m))
}

/// (v2) O bucată de fraze vechi `vechi` → fraze noi `noi` e „doar valori puse / alb”? Dacă da, intrările din listă
/// (goală = doar albul s-a schimbat). `inainte` / `dupa`: textul frazelor vecine (pentru context). Dacă nu, `None`.
pub fn doar_valori(vechi: &[&str], noi: &[&str], inainte: &str, dupa: &str, valori_max: usize) -> Option<Vec<Valoare>> {
    if vechi.is_empty() || noi.is_empty() || valori_max == 0 {
        return None;
    }
    // textele unite (frazele despărțite de un spațiu) și unde începe fiecare frază nouă
    let tv = vechi.join(" ");
    let mut tn = String::new();
    let mut start_fraza = Vec::with_capacity(noi.len());
    for (k, f) in noi.iter().enumerate() {
        if k > 0 {
            tn.push(' ');
        }
        start_fraza.push(tn.len());
        tn.push_str(f);
    }
    let sv = semne_text(&tv);
    let sn = semne_text(&tn);
    let mut h: BTreeMap<&str, u32> = BTreeMap::new();
    let mut a = Vec::with_capacity(sv.len());
    for &(x, y) in &sv {
        let k = h.len() as u32;
        a.push(*h.entry(&tv[x..y]).or_insert(k));
    }
    let mut b = Vec::with_capacity(sn.len());
    for &(x, y) in &sn {
        let k = h.len() as u32;
        b.push(*h.entry(&tn[x..y]).or_insert(k));
    }
    let comun = lcs(&a, &b, 64 << 20)?;
    // toate semnele vechi regăsite, afară de `[…]`
    let mut vechi_ok = vec![false; a.len()];
    let mut nou_ok = vec![false; b.len()];
    for &(i, j) in &comun {
        vechi_ok[i] = true;
        nou_ok[j] = true;
    }
    // un semn vechi pierdut e voie doar dacă e `[…]` sau un semn fără litere (se cere apoi un șir adăugat chiar în locul lui)
    for (i, &ok) in vechi_ok.iter().enumerate() {
        let t = &tv[sv[i].0..sv[i].1];
        if !ok && t != GOL && t.chars().any(|c| c.is_alphanumeric()) {
            return None;
        }
    }
    // fiecare frază nouă păstrează cel puțin un cuvânt vechi
    let fraza_semn = |p: usize| start_fraza.partition_point(|&s| s <= p) - 1;
    let mut fraza_are = vec![false; noi.len()];
    for (j, &ok) in nou_ok.iter().enumerate() {
        if ok && tn[sn[j].0..sn[j].1].chars().any(|c| c.is_alphanumeric()) {
            fraza_are[fraza_semn(sn[j].0)] = true;
        }
    }
    if fraza_are.iter().any(|x| !x) {
        return None;
    }
    // golurile vechi rămase fără pereche: după care semn nou ar fi stat (indicele primului semn nou de după)
    let mut goluri_vechi: Vec<usize> = Vec::new();
    let mut semne_pierdute: Vec<usize> = Vec::new();
    {
        let mut ultim_j = 0usize; // primul semn nou după ultima pereche
        let mut c = 0usize;
        for i in 0..a.len() {
            while c < comun.len() && comun[c].0 < i {
                c += 1;
            }
            if c < comun.len() && comun[c].0 == i {
                ultim_j = comun[c].1 + 1;
                continue;
            }
            if !vechi_ok[i] {
                if &tv[sv[i].0..sv[i].1] == GOL {
                    goluri_vechi.push(ultim_j);
                } else {
                    semne_pierdute.push(ultim_j);
                }
            }
        }
    }
    // șirurile adăugate (tăiate la granița frazelor)
    let mut rez = Vec::new();
    let mut folosit_gol = vec![false; goluri_vechi.len()];
    let mut folosit_semn = vec![false; semne_pierdute.len()];
    let mut j = 0usize;
    while j < b.len() {
        if nou_ok[j] {
            j += 1;
            continue;
        }
        let st = j;
        let f = fraza_semn(sn[j].0);
        while j < b.len() && !nou_ok[j] && fraza_semn(sn[j].0) == f {
            j += 1;
        }
        let (x, y) = (sn[st].0, sn[j - 1].1);
        let val = &tn[x..y];
        if val.split_whitespace().count() > valori_max {
            return None;
        }
        // a luat locul unui gol vechi: golul stătea chiar la începutul șirului
        let mut in_gol = false;
        for (g, &p) in goluri_vechi.iter().enumerate() {
            if !folosit_gol[g] && p >= st && p <= j {
                folosit_gol[g] = true;
                in_gol = true;
                break;
            }
        }
        let mut inlocuit = false;
        for (g, &p) in semne_pierdute.iter().enumerate() {
            if !folosit_semn[g] && p >= st && p <= j {
                folosit_semn[g] = true;
                inlocuit = true;
            }
        }
        let stanga_t = alloc::format!("{} {}", inainte, &tn[..x]);
        let dreapta_t = alloc::format!("{} {}", &tn[y..], dupa);
        let stanga = ultimele(&stanga_t, CONTEXT_VALOARE);
        let dreapta = primele(&dreapta_t, CONTEXT_VALOARE);
        let fel = if sn[st..j].iter().all(|&(p, q)| &tn[p..q] == GOL) { FelValoare::GolMarcat } else { FelValoare::Pusa };
        // dublat: aceleași cuvinte (fără semne, cu literă mică) chiar înainte sau chiar după
        let kv: Vec<String> = val.split_whitespace().map(cheie_cuvant).filter(|w| !w.is_empty()).collect();
        let dublat = !kv.is_empty() && {
            let st_w: Vec<String> = stanga_t.split_whitespace().map(cheie_cuvant).filter(|w| !w.is_empty()).collect();
            let dr_w: Vec<String> = dreapta_t.split_whitespace().map(cheie_cuvant).filter(|w| !w.is_empty()).collect();
            let n = kv.len();
            (st_w.len() >= n && st_w[st_w.len() - n..] == kv[..]) || (dr_w.len() >= n && dr_w[..n] == kv[..])
        };
        rez.push(Valoare {
            fel,
            stanga,
            valoare: String::from(val),
            dreapta,
            dublat,
            marcaj: are_marcaj(val),
            fara_litere: !val.chars().any(|c| c.is_alphanumeric()) && fel == FelValoare::Pusa,
            in_gol,
            inlocuit,
        });
    }
    if folosit_semn.iter().any(|x| !x) {
        return None;
    }
    // golurile vechi care n-au primit nimic
    for (g, &p) in goluri_vechi.iter().enumerate() {
        if folosit_gol[g] {
            continue;
        }
        let poz = if p < sn.len() { sn[p].0 } else { tn.len() };
        let stanga_t = alloc::format!("{} {}", inainte, &tn[..poz]);
        let dreapta_t = alloc::format!("{} {}", &tn[poz..], dupa);
        rez.push(Valoare {
            fel: FelValoare::GolScos,
            stanga: ultimele(&stanga_t, CONTEXT_VALOARE),
            valoare: String::new(),
            dreapta: primele(&dreapta_t, CONTEXT_VALOARE),
            dublat: false,
            marcaj: false,
            fara_litere: false,
            in_gol: true,
            inlocuit: false,
        });
    }
    Some(rez)
}

fn simboluri<'a>(v: &'a [Fraza], harta: &mut BTreeMap<&'a str, u32>) -> Vec<u32> {
    v.iter()
        .map(|f| {
            let k = harta.len() as u32;
            *harta.entry(f.text.as_str()).or_insert(k)
        })
        .collect()
}

fn cuvinte_mici(s: &str) -> Vec<String> {
    s.split_whitespace().map(|w| w.chars().filter(|c| c.is_alphanumeric()).flat_map(|c| c.to_lowercase()).collect::<String>())
        .filter(|w| !w.is_empty())
        .collect()
}

/// Câte din cuvintele lui `vechi` sunt în `nou` (ca mulțime cu repetiții), din câte.
fn acoperire(vechi: &[String], nou: &[String]) -> (usize, usize) {
    let mut m: BTreeMap<&str, usize> = BTreeMap::new();
    for w in nou {
        *m.entry(w.as_str()).or_default() += 1;
    }
    let mut c = 0;
    for w in vechi {
        if let Some(x) = m.get_mut(w.as_str()) {
            if *x > 0 {
                *x -= 1;
                c += 1;
            }
        }
    }
    (c, vechi.len())
}

/// Câte șiruri de cuvinte are `nou` în plus față de `vechi` (cuvintele întregi, cu semne), fără șirurile care sunt
/// doar `[…]`.
pub fn valori_puse(vechi: &str, nou: &str) -> usize {
    let a: Vec<&str> = vechi.split_whitespace().collect();
    let b: Vec<&str> = nou.split_whitespace().collect();
    fn cheie<'x>(x: &'x str) -> &'x str {
        // cuvântul fără semnele de la capete, ca „15.904,8” să se potrivească și cu „15.904,8,”
        let t = x.trim_matches(|c: char| !c.is_alphanumeric() && c != '…');
        if t.is_empty() { x } else { t }
    }
    let mut h: BTreeMap<&str, u32> = BTreeMap::new();
    let mut sa = Vec::with_capacity(a.len());
    for x in &a {
        let k = h.len() as u32;
        sa.push(*h.entry(cheie(x)).or_insert(k));
    }
    let mut sb = Vec::with_capacity(b.len());
    for x in &b {
        let k = h.len() as u32;
        sb.push(*h.entry(cheie(x)).or_insert(k));
    }
    let comun = lcs(&sa, &sb, 1 << 24).unwrap_or_else(|| lacom(&sa, &sb, usize::MAX));
    let mut in_comun = vec![false; b.len()];
    for &(_, j) in &comun {
        in_comun[j] = true;
    }
    let mut n = 0;
    let mut j = 0;
    while j < b.len() {
        if in_comun[j] {
            j += 1;
            continue;
        }
        let st = j;
        while j < b.len() && !in_comun[j] {
            j += 1;
        }
        let doar_gol = b[st..j].iter().all(|w| w.trim_matches(|c: char| !c.is_alphanumeric() && c != '…') == "…"
            || w.contains(GOL) && w.chars().filter(|c| c.is_alphanumeric()).count() == 0);
        if !doar_gol {
            n += 1;
        }
    }
    n
}

/// Curățarea comună (ca la `wiki_nou`).
pub fn curata(text: &str) -> String {
    normalizeaza(strip(text)).0
}

/// Frazele noi sau schimbate din `nou` față de `vechi`, cu `context` fraze comune înainte și după fiecare bucată, ca la
/// v1 (fără lista „valoare pusă”). Textele se curăță aici ([`curata`]).
pub fn diferente(vechi: &str, nou: &str, context: usize) -> Diferente {
    diferente_cu(vechi, nou, context, 0)
}

/// Ca [`diferente`], cu lista „valoare pusă” (v2): bucățile în care doar s-au adăugat șiruri de cel mult `valori_max`
/// cuvinte sau s-a schimbat albul nu se dau la citit, ci intră în `Diferente::valori`. `valori_max` 0 = ca la v1.
pub fn diferente_cu(vechi: &str, nou: &str, context: usize, valori_max: usize) -> Diferente {
    let fv = desparte(&curata(vechi));
    let fnn = desparte(&curata(nou));
    let mut harta = BTreeMap::new();
    let sa = simboluri(&fv, &mut harta);
    let sb = simboluri(&fnn, &mut harta);
    // capetele comune întâi (de cele mai multe ori aproape tot textul), apoi tabelul pe biți pe mijloc
    let mut pre = 0;
    while pre < sa.len() && pre < sb.len() && sa[pre] == sb[pre] {
        pre += 1;
    }
    let mut suf = 0;
    while suf < sa.len() - pre && suf < sb.len() - pre && sa[sa.len() - 1 - suf] == sb[sb.len() - 1 - suf] {
        suf += 1;
    }
    let mut n = Numaratori { fraze_vechi: fv.len(), fraze_noi_tot: fnn.len(), ..Default::default() };
    let ma = &sa[pre..sa.len() - suf];
    let mb = &sb[pre..sb.len() - suf];
    let mijloc = match lcs(ma, mb, 256 << 20) {
        Some(x) => x,
        None => {
            n.lacom = true;
            lacom(ma, mb, 2_000)
        }
    };
    n.fraze_vechi_comune = pre + suf + mijloc.len();
    let mut perechi: Vec<(usize, usize)> = (0..pre).map(|i| (i, i)).collect();
    perechi.extend(mijloc.iter().map(|&(i, j)| (i + pre, j + pre)));
    perechi.extend((0..suf).map(|k| (sa.len() - suf + k, sb.len() - suf + k)));

    // semnul fiecărei fraze noi; frazele scoase puse înaintea frazei noi de după ele
    let mut semn_nou = vec![Semn::Noua; fnn.len()];
    let mut scoase_inainte: Vec<Vec<usize>> = vec![Vec::new(); fnn.len() + 1];
    let mut pereche_veche: Vec<Option<usize>> = vec![None; fnn.len()];
    let (mut pi, mut pj) = (0usize, 0usize);
    let mut bucati: Vec<((usize, usize), (usize, usize))> = Vec::new();
    for &(i, j) in perechi.iter().chain(core::iter::once(&(fv.len(), fnn.len()))) {
        if i > pi || j > pj {
            bucati.push(((pi, i), (pj, j)));
        }
        if j < fnn.len() {
            semn_nou[j] = Semn::Context;
        }
        pi = i + 1;
        pj = j + 1;
    }
    let mut lista: Vec<Valoare> = Vec::new();
    for &((a0, a1), (b0, b1)) in &bucati {
        if valori_max > 0 && a1 > a0 && b1 > b0
            && !(fnn[b0..b1].iter().any(|f| f.tabel) && !fv[a0..a1].iter().any(|f| f.tabel))
        {
            let vv: Vec<&str> = fv[a0..a1].iter().map(|f| f.text.as_str()).collect();
            let nn: Vec<&str> = fnn[b0..b1].iter().map(|f| f.text.as_str()).collect();
            let inainte = if b0 > 0 { fnn[b0 - 1].text.as_str() } else { "" };
            let dupa = if b1 < fnn.len() { fnn[b1].text.as_str() } else { "" };
            if let Some(l) = doar_valori(&vv, &nn, inainte, dupa, valori_max) {
                for x in &mut semn_nou[b0..b1] {
                    *x = Semn::Context;
                }
                if l.is_empty() {
                    n.fraze_doar_alb += b1 - b0;
                } else {
                    n.fraze_doar_valori += b1 - b0;
                }
                for v in &l {
                    n.valori_lista += 1;
                    n.cuvinte_lista += cuvinte(&v.stanga) + cuvinte(&v.valoare) + cuvinte(&v.dreapta);
                    n.semn_dublat += v.dublat as usize;
                    n.semn_marcaj += v.marcaj as usize;
                    n.semn_fara_litere += v.fara_litere as usize;
                    n.gol_marcat += (v.fel == FelValoare::GolMarcat) as usize;
                    n.gol_scos += (v.fel == FelValoare::GolScos) as usize;
                }
                lista.extend(l);
                continue;
            }
        }
        let vechi_c: Vec<Vec<String>> = (a0..a1).map(|i| cuvinte_mici(&fv[i].text)).collect();
        let mut folosit = vec![false; a1 - a0];
        for j in b0..b1 {
            if fnn[j].tabel && !fv[a0..a1].iter().any(|f| f.tabel) {
                continue;
            }
            let cn = cuvinte_mici(&fnn[j].text);
            let mut best: Option<(usize, usize, usize)> = None;
            for (k, cv) in vechi_c.iter().enumerate() {
                if folosit[k] || cv.is_empty() {
                    continue;
                }
                let (c, t) = acoperire(cv, &cn);
                if 2 * c >= t && best.map_or(true, |(_, bc, bt)| c * bt > bc * t) {
                    best = Some((k, c, t));
                }
            }
            if let Some((k, _, _)) = best {
                folosit[k] = true;
                semn_nou[j] = Semn::Schimbata;
                pereche_veche[j] = Some(a0 + k);
            }
        }
        for k in 0..(a1 - a0) {
            if !folosit[k] {
                scoase_inainte[b1.min(fnn.len())].push(a0 + k);
                n.scoase += 1;
            }
        }
    }
    // ce se arată: frazele noi / schimbate, cele scoase, și contextul
    let mut arata = vec![false; fnn.len()];
    for j in 0..=fnn.len() {
        let schimb = j < fnn.len() && semn_nou[j] != Semn::Context;
        if schimb {
            let lo = j.saturating_sub(context);
            let hi = (j + context + 1).min(fnn.len());
            for x in &mut arata[lo..hi] {
                *x = true;
            }
        }
        if !scoase_inainte[j].is_empty() {
            // frazele scoase stau între j - 1 și j: context de o parte și de alta
            let lo = j.saturating_sub(context);
            let hi = (j + context).min(fnn.len());
            for x in &mut arata[lo..hi] {
                *x = true;
            }
        }
    }
    // a doua trecere, curată: rândurile în ordine
    let mut d = Diferente::default();
    n.cuvinte_de_citit = 0;
    let mut sarit = false;
    let mut ceva = false;
    for j in 0..=fnn.len() {
        let are_scoase = !scoase_inainte[j].is_empty();
        let se_arata = j < fnn.len() && arata[j];
        if !se_arata && !are_scoase {
            if j < fnn.len() {
                sarit = true;
            }
            continue;
        }
        if sarit && ceva {
            d.randuri.push((Semn::Sarit, String::new()));
        }
        sarit = false;
        for &k in &scoase_inainte[j] {
            n.cuvinte_de_citit += cuvinte(&fv[k].text);
            n.cuv_scoase += cuvinte(&fv[k].text);
            d.randuri.push((Semn::Scoasa, fv[k].text.clone()));
            ceva = true;
        }
        if se_arata {
            let f = &fnn[j];
            let s = semn_nou[j];
            n.cuvinte_de_citit += cuvinte(&f.text);
            match s {
                Semn::Noua if f.tabel => n.cuv_noi_tabel += cuvinte(&f.text),
                Semn::Noua => n.cuv_noi_text += cuvinte(&f.text),
                Semn::Schimbata => n.cuv_schimbate += cuvinte(&f.text),
                _ => n.cuv_context += cuvinte(&f.text),
            }
            match s {
                Semn::Noua => {
                    n.noi += 1;
                    if f.tabel {
                        n.noi_din_tabel += 1;
                    }
                    n.goluri_aratate += f.text.matches(GOL).count();
                }
                Semn::Schimbata => {
                    n.schimbate += 1;
                    if let Some(k) = pereche_veche[j] {
                        n.valori_puse += valori_puse(&fv[k].text, &f.text);
                    }
                    n.goluri_aratate += f.text.matches(GOL).count();
                }
                _ => {}
            }
            d.randuri.push((s, f.text.clone()));
            ceva = true;
        }
    }
    if d.randuri.iter().all(|(s, _)| *s == Semn::Context || *s == Semn::Sarit) {
        d.randuri.clear();
        n.cuvinte_de_citit = 0;
        n.cuv_context = 0;
    }
    n.goluri_text = fnn.iter().map(|f| f.text.matches(GOL).count()).sum();
    n.cuvinte_text = fnn.iter().map(|f| cuvinte(&f.text)).sum();
    d.n = n;
    d.valori = lista;
    d
}

/// Rândul de rezumat al unui text, pentru cititor.
pub fn rezumat(id: &str, titlu: &str, n: &Numaratori) -> String {
    alloc::format!(
        "### {} · {} · noi {} (din tabel {}) · schimbate {} (valori puse {}) · scoase {} · […] rămași {} · cuvinte de citit {} din {} · în lista de valori {}",
        id, titlu, n.noi, n.noi_din_tabel, n.schimbate, n.valori_puse, n.scoase, n.goluri_aratate, n.cuvinte_de_citit,
        n.cuvinte_text, n.valori_lista
    )
}

/// Textul de citit al unui text: rândul de rezumat, apoi rândurile cu semnul în față (` `, `+`, `~`, `-`, `…`).
pub fn de_citit(id: &str, titlu: &str, d: &Diferente) -> String {
    let mut s = rezumat(id, titlu, &d.n);
    s.push('\n');
    for (semn, t) in &d.randuri {
        s.push_str(semn.semn());
        if !t.is_empty() {
            s.push(' ');
            s.push_str(t);
        }
        s.push('\n');
    }
    s.push('\n');
    s
}

fn fara_tab(s: &str) -> String {
    s.chars().map(|c| if c == '\t' || c == '\n' || c == '\r' { ' ' } else { c }).collect()
}

/// Rândurile din lista „valoare pusă” ale unui text: `id`, titlu, fel, semne, stânga, valoare, dreapta (despărțite de tab).
pub fn lista_valori(id: &str, titlu: &str, d: &Diferente) -> String {
    let mut s = String::new();
    for v in &d.valori {
        s.push_str(&alloc::format!(
            "{}\t{}\t{}\t{}\t{}\t{}\t{}\n",
            fara_tab(id), fara_tab(titlu), v.fel.nume(), v.semne(), fara_tab(&v.stanga), fara_tab(&v.valoare), fara_tab(&v.dreapta)
        ));
    }
    s
}
