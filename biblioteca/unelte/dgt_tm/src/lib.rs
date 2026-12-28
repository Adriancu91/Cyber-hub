//! `dgt_tm` — regulile TM1–TM8 ale rețetei `biblioteca/retete/dgt-tm-2012/RETETA.md` §3: partea română a memoriei de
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

/// TM4: fără nicio literă, sau doar o trimitere la Jurnalul Oficial („JO L 196, 28.7.2011, p. 3.”).
pub fn de_scos(s: &str) -> bool {
    !s.chars().any(litera) || (s.starts_with("JO ") && s.ends_with('.') && s.chars().count() < 60)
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

/// TM8: tiparul găsit în segmentele actului (după TM2), sau `None`.
pub fn persoane(segs: &[String]) -> Option<&'static str> {
    let c = mici(&segs.join("\n"));
    if let Some(p) = TIPARE_PERSOANE.iter().find(|p| c.contains(**p)) {
        return Some(*p);
    }
    let k = segs.len().min(4);
    let t = mici(&segs[..k].join("\n"));
    TIPARE_NUMIRE.iter().find(|p| t.contains(**p)).copied()
}

/// Numărătorile, în ordinea din `numaratori.json`.
#[derive(Default, Debug, Clone, PartialEq)]
pub struct Numar {
    pub v: [u64; 17],
}

pub const CHEI: [&str; 17] = [
    "acte", "acte_cu_ro", "seg_ro", "cuv_ro", "TM3_acte_indreptare", "TM3_cuv", "TM8_acte_persoane", "TM8_cuv", "TM4_seg", "TM7_seg_ferite", "TM7_cuv",
    "TM5_seg_dubluri", "TM5_cuv", "TM6_acte_scurte", "TM6_cuv", "acte_raft", "cuv_raft",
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
