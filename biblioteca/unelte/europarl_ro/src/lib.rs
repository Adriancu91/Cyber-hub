//! `europarl_ro`: partea română din Europarl v7 (perechea ro–en, `statmt.org/europarl`), pentru raftul „dezbateri UE
//! (traducere oficială)” (`biblioteca/rafturi/europarl-ro.md`, rețeta `retete/europarl-ro/RETETA.md`, Î68). Aceleași reguli
//! ca martorul Python `retete/europarl-ro/martor/europarl_martor.py`; ieșirea trebuie să fie la fel, la octet. Niciun cuvânt
//! nu se rescrie: se scot doar resturi de marcaj, se aduce sedila la virgulă și se refac granițele dezbaterilor.
//! - EP0: rândurile goale (după tăierea spațiilor, tab-urilor, `\r`) nu intră;
//! - EP1: `VIRGULA` — ş ţ Ş Ţ → ș ț Ș Ț (aceeași literă, codarea corectă; sursa le amestecă);
//! - EP2: `ETICHETA` — „(DE) ” la început de rând (limba originală a vorbitorului, una din cele 24 ale UE) iese;
//! - EP3: `ROL` — restul rolului vorbitorului rămas după ce sursa a scos numele („în scris. - ”, „membră a Comisiei - ”…):
//!   (a) prima liniuță (`-` sau `–`) din primele `MAX_ROL + 2` semne, cu spațiu, tab, `.` sau `,` înaintea ei; partea de
//!   dinainte (fără spațiile și un punct de la capăt) are 1–`MAX_ROL` semne, niciunul din `.!?()-–`, un cuvânt din
//!   `CUVINTE_ROL` (în litere mici) și începe cu literă mică sau cu unul din `INCEPUT_ROL_MARE`; după liniuță (și spații)
//!   urmează o majusculă sau „(”; (b) fără liniuță, doar „în scris.” (și alte puncte) + spațiu + majusculă sau „(”.
//!   EP3 și EP2 se încearcă de două ori, în ordinea asta (pot sta în orice ordine);
//! - EP4: un text nou începe la „Următorul punct …ordinea de zi” (primele 80 de semne) sau la un rând care se termină cu
//!   „(dezbatere)” / „(prezentare succintă)” (cu 3–250 de semne înainte); un text se încheie după „Dezbaterea a fost închisă.”;
//! - EP7: resturi de listă din sursă: un rând care e doar un număr cu punct („3.”) iese; un „(” de la capătul rândului
//!   (titlu tăiat de sursă acolo unde a scos trimiterea) iese, cu spațiile dinainte;
//! - EP5: `SCURT` — textele sub `MIN_CUVINTE` cuvinte ies; EP6: `DUBLURA` — un text identic cu unul de dinainte iese.
#![no_std]
extern crate alloc;
use alloc::collections::BTreeSet;
use alloc::string::String;
use alloc::vec::Vec;

pub const VERSIUNE: &str = "europarl_ro 0.2.0";
pub const LIMBI: [&str; 24] = [
    "BG", "CS", "DA", "DE", "EL", "EN", "ES", "ET", "FI", "FR", "GA", "HU", "IT", "LT", "LV", "MT", "NL", "PL", "PT", "RO",
    "SK", "SL", "SV", "HR",
];
pub const CUVINTE_ROL: [&str; 13] = [
    "grup", "comisi", "consiliu", "scris", "raport", "autor", "supleant", "deputat", "parlament", "președin", "membr",
    "comisar", "vicepre",
];
pub const INCEPUT_ROL_MARE: [&str; 6] = ["membr", "președin", "vicepreședin", "comisar", "raportor", "raportoar"];
pub const MAX_ROL: usize = 90;
pub const MIN_CUVINTE: usize = 100;
pub const TITLURI: [&str; 2] = ["(dezbatere)", "(prezentare succintă)"];

fn e_mare(c: char) -> bool {
    c.is_alphabetic() && c.is_uppercase()
}
fn sp(c: char) -> bool {
    c == ' ' || c == '\t'
}
fn liniuta(c: char) -> bool {
    c == '-' || c == '–'
}

/// EP1: întoarce rândul cu virgulă și câte litere s-au schimbat.
pub fn virgula(r: &str) -> (String, usize) {
    let mut o = String::with_capacity(r.len());
    let mut n = 0;
    for c in r.chars() {
        let d = match c {
            'ş' => 'ș',
            'ţ' => 'ț',
            'Ş' => 'Ș',
            'Ţ' => 'Ț',
            x => x,
        };
        if d != c {
            n += 1;
        }
        o.push(d);
    }
    (o, n)
}

/// EP3: rândul fără rolul de la început, sau `None`.
pub fn scoate_rol(r: &str) -> Option<&str> {
    let mut s = r.strip_prefix(',').unwrap_or(r);
    s = s.trim_start_matches(sp);
    if s.is_empty() {
        return None;
    }
    // (a) cu liniuță
    let mut prev: Option<char> = None;
    for (i, (b, c)) in s.char_indices().enumerate() {
        if i >= MAX_ROL + 2 {
            break;
        }
        if liniuta(c) {
            if i > 0 && matches!(prev, Some(' ') | Some('\t') | Some('.') | Some(',')) {
                let mut cap = s[..b].trim_end_matches(sp);
                if let Some(x) = cap.strip_suffix('.') {
                    cap = x.trim_end_matches(sp);
                }
                let rest = s[b + c.len_utf8()..].trim_start_matches(sp);
                let r0 = rest.chars().next();
                let n = cap.chars().count();
                if n > 0
                    && n <= MAX_ROL
                    && !cap.chars().any(|x| ".!?()-–".contains(x))
                    && matches!(r0, Some(x) if e_mare(x) || x == '(')
                {
                    let mic = cap.to_lowercase();
                    let c0 = cap.chars().next().unwrap();
                    if CUVINTE_ROL.iter().any(|w| mic.contains(w))
                        && (c0.is_lowercase() || INCEPUT_ROL_MARE.iter().any(|w| mic.starts_with(w)))
                    {
                        return Some(rest);
                    }
                }
            }
            break;
        }
        prev = Some(c);
    }
    // (b) fără liniuță: „în scris.” + spațiu + majusculă sau „(”
    let primele: String = s.chars().take(9).collect();
    if primele.chars().count() == 9 && primele.to_lowercase() == "în scris." {
        let mut rest = &s[primele.len()..];
        rest = rest.trim_start_matches('.');
        if rest.starts_with(' ') {
            let rest = rest.trim_start_matches(sp);
            if matches!(rest.chars().next(), Some(x) if e_mare(x) || x == '(') {
                return Some(rest);
            }
        }
    }
    None
}

/// EP2: „(DE) ” la început de rând.
pub fn scoate_eticheta(r: &str) -> Option<&str> {
    let c: Vec<char> = r.chars().take(4).collect();
    if c.len() == 4 && c[0] == '(' && c[3] == ')' {
        let mut l = String::new();
        l.push(c[1]);
        l.push(c[2]);
        if LIMBI.contains(&l.as_str()) {
            return Some(r[1 + c[1].len_utf8() + c[2].len_utf8() + 1..].trim_start_matches(sp));
        }
    }
    None
}

#[derive(Default, Debug, Clone, PartialEq)]
pub struct Numaratori {
    pub randuri_intrare: usize,
    pub cuvinte_intrare: usize,
    pub ep0_rand_gol: usize,
    pub ep0_rand_gol_dupa: usize,
    pub ep1_litere_sedila: usize,
    pub ep2_eticheta_scoasa: usize,
    pub ep3_rol_scos: usize,
    pub ep7_numar_scos: usize,
    pub ep7_paranteza_scoasa: usize,
    pub texte_toate: usize,
    pub ep5_texte_scurte: usize,
    pub ep5_cuvinte_scurte: usize,
    pub ep6_dubluri: usize,
    pub texte_raft: usize,
    pub cuvinte_raft: usize,
}

/// EP0–EP3 pe un rând; `None` dacă rândul nu intră.
pub fn curata(rand: &str, n: &mut Numaratori) -> Option<String> {
    let r = rand.trim_matches(|c| c == ' ' || c == '\t' || c == '\r' || c == '\n');
    if r.is_empty() {
        n.ep0_rand_gol += 1;
        return None;
    }
    let (v, k) = virgula(r);
    n.ep1_litere_sedila += k;
    let mut r: &str = &v;
    for _ in 0..2 {
        if let Some(x) = scoate_rol(r) {
            n.ep3_rol_scos += 1;
            r = x;
        }
        if let Some(x) = scoate_eticheta(r) {
            n.ep2_eticheta_scoasa += 1;
            r = x;
        }
    }
    let mut r = r.trim_matches(sp);
    // EP7: resturi de listă din sursă
    if r.len() >= 2 && r.ends_with('.') && r[..r.len() - 1].bytes().all(|b| b.is_ascii_digit()) {
        n.ep7_numar_scos += 1;
        return None;
    }
    if let Some(x) = r.strip_suffix('(') {
        n.ep7_paranteza_scoasa += 1;
        r = x.trim_end_matches(sp);
    }
    if r.is_empty() {
        n.ep0_rand_gol_dupa += 1;
        return None;
    }
    Some(String::from(r))
}

/// EP4: începutul unui punct nou.
pub fn incepe_text(r: &str) -> bool {
    if r.starts_with("Următorul punct") {
        let p: String = r.chars().take(80).collect();
        if p.contains("ordinea de zi") || p.contains("ordinii de zi") {
            return true;
        }
    }
    let n = r.chars().count();
    TITLURI.iter().any(|t| {
        let m = t.chars().count();
        r.ends_with(t) && n >= m + 3 && n - m <= 250
    })
}

pub fn sfarsit_text(r: &str) -> bool {
    r == "Dezbaterea a fost închisă." || r == "Dezbaterea a fost închisă"
}

/// Cuvintele: bucățile nevide despărțite de spațiu, tab, `\r`, `\n`.
pub fn cuvinte(t: &str) -> usize {
    t.split(|c| c == ' ' || c == '\t' || c == '\r' || c == '\n').filter(|x| !x.is_empty()).count()
}

/// Strânge rândurile în texte (EP4), în ordinea din sursă.
#[derive(Default)]
pub struct Strangere {
    pub texte: Vec<Vec<String>>,
    cur: Vec<String>,
    pub n: Numaratori,
}

impl Strangere {
    /// `rand` = un rând din fișier, cu `\n` cu tot dacă îl are.
    pub fn rand(&mut self, rand: &str) {
        self.n.randuri_intrare += 1;
        self.n.cuvinte_intrare += cuvinte(rand);
        let r = match curata(rand, &mut self.n) {
            Some(r) => r,
            None => return,
        };
        if incepe_text(&r) && !self.cur.is_empty() {
            self.texte.push(core::mem::take(&mut self.cur));
        }
        let sf = sfarsit_text(&r);
        self.cur.push(r);
        if sf {
            self.texte.push(core::mem::take(&mut self.cur));
        }
    }
    pub fn sfarsit(&mut self) {
        if !self.cur.is_empty() {
            self.texte.push(core::mem::take(&mut self.cur));
        }
        self.n.texte_toate = self.texte.len();
    }
}

/// Un text de pe raft.
#[derive(Debug, PartialEq)]
pub struct Text {
    pub index: usize,
    pub randuri: usize,
    pub cuvinte: usize,
    pub text: String,
}

/// EP5 și EP6: textele care rămân, în ordine.
pub fn alege(texte: &[Vec<String>], n: &mut Numaratori) -> Vec<Text> {
    let mut vazute: BTreeSet<String> = BTreeSet::new();
    let mut o = Vec::new();
    for (i, t) in texte.iter().enumerate() {
        let text = t.join("\n");
        let c = cuvinte(&text);
        if c < MIN_CUVINTE {
            n.ep5_texte_scurte += 1;
            n.ep5_cuvinte_scurte += c;
            continue;
        }
        if vazute.contains(&text) {
            n.ep6_dubluri += 1;
            continue;
        }
        vazute.insert(text.clone());
        n.texte_raft += 1;
        n.cuvinte_raft += c;
        o.push(Text { index: i, randuri: t.len(), cuvinte: c, text });
    }
    o
}
