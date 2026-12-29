//! `dgt_tm` — regulile TM1–TM12 ale rețetei `biblioteca/retete/dgt-tm-2012/RETETA.md` §3: partea română a memoriei de
//! traducere DGT-TM (fișiere TMX în UTF-16LE, un act pe fișier). Scris de sesiunea `biblioteca`, 28 dec 2026, după forma
//! TMX descrisă de pagina JRC și văzută în fișiere. `no_std + alloc`; martorul: `retete/dgt-tm-2012/martor/tm_martor.py`.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

/// Albul de la capetele unui segment (aceeași listă ca în martor).
pub fn alb(c: char) -> bool {
    matches!(c, ' ' | '\t' | '\r' | '\n' | '\u{b}' | '\u{c}' | '\u{a0}')
}

/// Cuvintele: bucăți despărțite de spațiu, tab, `\r`, `\n`.
pub fn cuvinte(t: &str) -> u64 {
    let (mut n, mut in_c) = (0u64, false);
    for c in t.chars() {
        if matches!(c, ' ' | '\t' | '\r' | '\n') {
            in_c = false;
        } else if !in_c {
            in_c = true;
            n += 1;
        }
    }
    n
}

/// O literă: ASCII, sau de la U+00C0 încolo, fără × ÷, U+2000–U+2BFF și U+3000–U+303F.
pub fn litera(c: char) -> bool {
    let o = c as u32;
    c.is_ascii_alphabetic()
        || (o >= 0xC0 && o != 0xD7 && o != 0xF7 && !(0x2000..=0x2BFF).contains(&o) && !(0x3000..=0x303F).contains(&o))
}

/// TM2: sedila → virgula.
pub fn virgula(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            'ş' => 'ș',
            'ţ' => 'ț',
            'Ş' => 'Ș',
            'Ţ' => 'Ț',
            c => c,
        })
        .collect()
}

/// UTF-16LE → text (fără BOM la început); `None` dacă octeții nu sunt UTF-16 bun.
pub fn din_utf16le(b: &[u8]) -> Option<String> {
    if b.len() % 2 != 0 {
        return None;
    }
    let u = b.chunks(2).map(|p| u16::from_le_bytes([p[0], p[1]]));
    let mut s = String::new();
    for r in core::char::decode_utf16(u) {
        s.push(r.ok()?);
    }
    if s.starts_with('\u{feff}') {
        s.remove(0);
    }
    Some(s)
}

/// TM1: segmentele `<tuv lang="RO-RO">…<seg>…</seg>`, în ordine, cu entitățile de bază desfăcute, tăiate și cu TM2.
pub fn segmente_ro(t: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut i = 0;
    while let Some(a) = t[i..].find("<tuv lang=\"RO-RO\">").map(|k| i + k) {
        let b = match t[a..].find("<seg>") {
            Some(k) => a + k,
            None => break,
        };
        let c = match t[b..].find("</seg>") {
            Some(k) => b + k,
            None => break,
        };
        let s = t[b + 5..c]
            .replace("&lt;", "<")
            .replace("&gt;", ">")
            .replace("&quot;", "\"")
            .replace("&apos;", "'")
            .replace("&amp;", "&");
        out.push(virgula(s.trim_matches(alb)));
        i = c;
    }
    out
}

/// TM4: fără nicio literă, sau doar o trimitere la Jurnalul Oficial („JO L 196, 28.7.2011, p. 3.”; 0.3.0: și cu spațiul
/// nedespărțitor U+00A0 după „JO”, cum apare în 129 de segmente ale ediției, și cu ghilimeaua de închidere a unei
/// modificări după punct: „JO L 204, 11.8.2000, p. 1.”).
pub fn de_scos(s: &str) -> bool {
    let jo = s.starts_with("JO ") || s.starts_with("JO\u{a0}");
    !s.chars().any(litera) || (jo && (s.ends_with('.') || s.ends_with(".\u{201d}")) && s.chars().count() < 60)
}

/// TM12 (0.3.0): două bucăți lipite fără spațiu la cusătură — „…185,având în vedere”, „…[1];aditivii”, „[2].Articolul 2”
/// — primesc un spațiu: după `,` sau `;` urmat de „având în vedere”, și după `],` / `];` / `].` urmat de o literă (după
/// trimiterea la o notă). Nimic altceva (formulele tehnice ca „awot,ref” rămân). Întoarce textul și câte spații a pus.
pub fn dezlipeste(s: &str) -> (String, u64) {
    let c: Vec<char> = s.chars().collect();
    let mut o = String::new();
    let mut k = 0u64;
    for i in 0..c.len() {
        o.push(c[i]);
        if matches!(c[i], ',' | ';' | '.') && i > 0 && i + 1 < c.len() && !matches!(c[i - 1], ' ' | '\u{a0}') {
            let rest: String = c[i + 1..].iter().take(16).collect();
            let lit = litera(c[i + 1]);
            if (c[i] != '.' && rest.starts_with("având în vedere")) || (c[i - 1] == ']' && lit) {
                o.push(' ');
                k += 1;
            }
        }
    }
    (o, k)
}

/// TM10 (0.3.0): o celulă de tabel sau un titlu de rubrică — cel mult 8 cuvinte și fără semn de sfârșit de propoziție
/// (`. ; : ? ! , ” "`) la capăt („Numele navei”, „acid elagic”, „Articolul 202”). Se scoate segmentul, nu actul.
pub fn tabel(s: &str) -> bool {
    cuvinte(s) <= 8 && !s.ends_with(['.', ';', ':', '?', '!', ',', '\u{201d}', '"'])
}

/// TM11 (0.3.0): alt alfabet — mai mult de 30 % din litere (cele numărate de `litera`) sunt după U+024F (greacă, chirilică
/// ș.a.: denumiri de firme sau citate în limba lor). Se scoate segmentul.
pub fn alt_alfabet(s: &str) -> bool {
    let (mut l, mut a) = (0u64, 0u64);
    for c in s.chars() {
        if litera(c) {
            l += 1;
            if c as u32 > 0x24F {
                a += 1;
            }
        }
    }
    a * 10 > l * 3
}

/// TM8 (0.2.0): un act cu o listă de persoane iese întreg (Î55 (3 b), ca DA4 la `dgt_acquis`, dar mai strâns: DA4 dădea
/// afară și actele unde „data nașterii” e doar rubrica unui formular, iar „pașaport” e și pașaportul animalelor sau al
/// plantelor). Tiparele de valoare — după ele urmează date despre un om — se caută în tot actul:
pub const TIPARE_PERSOANE: [&str; 9] = [
    "data nașterii:",
    "data nasterii:",
    "locul nașterii:",
    "locul nasterii:",
    "data și locul nașterii",
    "locul și data nașterii",
    "număr de pașaport",
    "pașaport nr",
    "pașaport:",
];
/// … iar tiparele de numire doar în titlu (primele 4 segmente): actele care numesc pe cineva.
pub const TIPARE_NUMIRE: [&str; 2] = ["privind numirea", "de numire a"];

/// Litere mici doar pentru A–Z și Ă Â Î Ș Ț (aceeași listă în martor; nu se scrie nicăieri, doar pentru căutare).
pub fn mici(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            'A'..='Z' => ((c as u8) + 32) as char,
            'Ă' => 'ă',
            'Â' => 'â',
            'Î' => 'î',
            'Ș' => 'ș',
            'Ț' => 'ț',
            c => c,
        })
        .collect()
}

/// TM8 (0.3.0, mai larg după proba 6, care a găsit o listă de sancțiuni scăpată: „născut la …”, „pașaport rusesc nr.”):
/// tiparele „născut(ă) la” oriunde; „născut(ă) în” și „data nașterii” urmate în cel mult 40 de caractere de o cifră
/// („născut în 1951”, „Născut în provincia Daraa, în 1964”; nu „„născut în țară” înseamnă …”); „pașapoarte:”, „pașaport
/// rusesc”; și „alias” într-un act al cărui titlu (primele 4 segmente) vorbește de „măsuri restrictive” (listele de sancțiuni).
pub const TIPARE_PERSOANE_2: [&str; 4] = ["născut la ", "născută la ", "nascut la ", "nascuta la "];
pub const TIPARE_CU_CIFRA: [&str; 6] = ["născut în ", "născută în ", "nascut in ", "data nașterii", "data nasterii", "data de naștere"];
pub const TIPARE_PERSOANE_3: [&str; 2] = ["pașapoarte:", "pașaport rusesc"];

fn cifra_dupa(c: &str, p: &str) -> bool {
    let mut i = 0;
    while let Some(k) = c[i..].find(p) {
        let a = i + k + p.len();
        if c[a..].chars().take(40).any(|x| x.is_ascii_digit()) {
            return true;
        }
        i = a;
    }
    false
}

fn alias(c: &str) -> bool {
    let mut i = 0;
    while let Some(k) = c[i..].find("alias") {
        let a = i + k;
        let inainte = c[..a].chars().next_back();
        let dupa = c[a + 5..].chars().next();
        if inainte.map(|x| matches!(x, ' ' | '\n' | '(' | '[')).unwrap_or(true) && !dupa.map(|x| x.is_alphanumeric()).unwrap_or(false) {
            return true;
        }
        i = a + 5;
    }
    false
}

/// TM8: tiparul găsit în segmentele actului (după TM2), sau `None`.
pub fn persoane(segs: &[String]) -> Option<&'static str> {
    let c = mici(&segs.join("\n"));
    if let Some(p) = TIPARE_PERSOANE.iter().chain(TIPARE_PERSOANE_2.iter()).chain(TIPARE_PERSOANE_3.iter()).find(|p| c.contains(**p)) {
        return Some(*p);
    }
    if let Some(p) = TIPARE_CU_CIFRA.iter().find(|p| cifra_dupa(&c, p)) {
        return Some(*p);
    }
    let k = segs.len().min(4);
    let t = mici(&segs[..k].join("\n"));
    if (t.contains("măsuri restrictive") || t.contains("măsurilor restrictive")) && alias(&c) {
        return Some("alias");
    }
    TIPARE_NUMIRE.iter().find(|p| t.contains(**p)).copied()
}

/// TM8c (0.3.1; Î75 (1) = (a), nota centrului din 29 dec 21:35): actul de „măsuri restrictive” care vorbește de o listă de
/// persoane iese întreg (listele de sancțiuni sunt acuzații despre oameni). Tiparele, căutate în tot actul (litere mici, după
/// TM2), sunt chiar cele ale căutării care a găsit cele 19 acte după proba 7 (`RETETA.md` §4e, §4g).
pub const TIPARE_RESTRICTIVE: [&str; 2] = ["măsuri restrictive", "măsurilor restrictive"];
pub const TIPARE_LISTA: [&str; 2] = ["lista persoanelor", "pe lista"];

/// TM8c: `true` = actul iese întreg.
pub fn restrictive_cu_lista(segs: &[String]) -> bool {
    let c = mici(&segs.join("\n"));
    TIPARE_RESTRICTIVE.iter().any(|p| c.contains(p)) && TIPARE_LISTA.iter().any(|p| c.contains(p))
}

/// Numărătorile, în ordinea din `numaratori.json`.
#[derive(Default, Debug, Clone, PartialEq)]
pub struct Numar {
    pub v: [u64; 26],
}

pub const CHEI: [&str; 26] = [
    "acte", "acte_cu_ro", "seg_ro", "cuv_ro", "TM3_acte_indreptare", "TM3_cuv", "TM8_acte_persoane", "TM8_cuv", "TM8c_acte_restrictive",
    "TM8c_cuv", "TM4_seg",
    "TM11_seg_alfabet", "TM11_cuv", "TM10_seg_tabel", "TM10_cuv", "TM7_seg_ferite", "TM7_cuv", "TM12_spatii", "TM5_seg_dubluri", "TM5_cuv",
    "TM9_acte_schelet", "TM9_cuv", "TM6_acte_scurte", "TM6_cuv", "acte_raft", "cuv_raft",
];

impl Numar {
    pub fn adauga(&mut self, k: &str, x: u64) {
        let i = CHEI.iter().position(|c| *c == k).expect("cheie");
        self.v[i] += x;
    }
    pub fn json(&self) -> String {
        let mut o = String::from("{");
        for (i, k) in CHEI.iter().enumerate() {
            if i > 0 {
                o.push_str(", ");
            }
            json::scrie_sir(&mut o, k);
            o.push_str(&alloc::format!(": {}", self.v[i]));
        }
        o.push('}');
        o
    }
}

/// Rândul din `texte.jsonl`, ca `json.dumps(…, ensure_ascii=False)`.
pub fn rand_iesire(id: &str, vol: &str, k: u64, t: &str) -> String {
    let mut o = String::from("{\"id\": ");
    json::scrie_sir(&mut o, id);
    o.push_str(", \"vol\": ");
    json::scrie_sir(&mut o, vol);
    o.push_str(&alloc::format!(", \"cuvinte\": {}, \"text\": ", k));
    json::scrie_sir(&mut o, t);
    o.push('}');
    o
}
