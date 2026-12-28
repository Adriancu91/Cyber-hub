//! `curata_wiki_en` — regulile WE1–WE10 ale rețetei `biblioteca/retete/wikimedia-en-2022/RETETA.md` §4, pe o pagină:
//! textul desfăcut de `desface --plin` (pachet_kronos) și wikitext-ul ei (`desface --wikitext`). Scris de sesiunea
//! `biblioteca`, 28 dec 2026. `no_std + alloc`, fără dependențe; martorul Python e
//! `retete/wikimedia-en-2022/martor/wiki_en_martor.py` (ieșirea trebuie să fie aceeași, la octet).
//! Albul, literele și cuvintele sunt definite aici (nu prin funcțiile Unicode ale limbajului), la fel ca în martor.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;

/// Titlurile de la care se taie coada paginii (WE3), cu litere mici.
pub const COADA: &[&str] = &[
    "references", "other websites", "related pages", "notes", "sources", "further reading", "footnotes",
    "external links", "gallery", "bibliography", "citations", "notes and references", "references and notes",
    "official website", "other website", "see also", "related articles", "external link", "reference",
    "gallery of images",
];
/// Semnele paginilor de dezambiguizare (WE1), în wikitext-ul cu literele ASCII mici.
pub const DEZAMB: &[&str] = &[
    "{{disambig", "{{disambiguation", "{{dab}}", "{{dab|", "{{hndis", "{{geodis", "{{surname", "{{given name",
];

/// Albul unui rând (fără `\n`).
pub fn alb(c: char) -> bool {
    matches!(c, ' ' | '\t' | '\r' | '\u{b}' | '\u{c}' | '\u{a0}')
}

/// Literele ASCII mari → mici; restul neschimbat (lungimea rămâne aceeași).
pub fn mic(s: &str) -> String {
    s.chars().map(|c| c.to_ascii_lowercase()).collect()
}

/// Cuvintele: bucăți despărțite de spațiu, tab, `\r`, `\n` (ca la `europarl_ro`).
pub fn cuvinte(t: &str) -> u64 {
    let (mut n, mut in_cuv) = (0u64, false);
    for c in t.chars() {
        if matches!(c, ' ' | '\t' | '\r' | '\n') {
            in_cuv = false;
        } else if !in_cuv {
            in_cuv = true;
            n += 1;
        }
    }
    n
}

/// O literă: ASCII, sau un semn de la U+00C0 încolo, fără × ÷, semnele U+2000–U+2BFF și U+3000–U+303F.
pub fn litera(c: char) -> bool {
    let o = c as u32;
    if c.is_ascii_alphabetic() {
        return true;
    }
    o >= 0xC0 && o != 0xD7 && o != 0xF7 && !(0x2000..=0x2BFF).contains(&o) && !(0x3000..=0x303F).contains(&o)
}

fn taie_alb(s: &str) -> &str {
    s.trim_matches(alb)
}

/// Numele categoriilor paginii, din `[[Category:Nume|…]]` (fără să țină seama de literele mari în „category”).
pub fn categorii(wt: &str) -> Vec<String> {
    let low = mic(wt);
    let mut out: Vec<String> = Vec::new();
    let mut i = low.find("[[category:");
    while let Some(a) = i {
        let j = match wt[a..].find("]]") {
            Some(k) => a + k,
            None => break,
        };
        let interior = &wt[a + 11..j];
        let nume = interior.split('|').next().unwrap_or("").trim_matches(|c| alb(c) || c == '\n');
        if !nume.is_empty() && !out.iter().any(|x| x == nume) {
            out.push(String::from(nume));
        }
        i = low[j..].find("[[category:").map(|k| j + k);
    }
    out
}

/// Numărătorile, în ordinea din `numaratori.json`.
#[derive(Default, Debug, Clone, PartialEq)]
pub struct Numar {
    pub citite: u64,
    pub cuvinte_intrare: u64,
    pub we1: u64,
    pub we8: u64,
    pub we2: u64,
    pub we3: u64,
    pub we9: u64,
    pub we10: u64,
    pub we4: u64,
    pub we6: u64,
    pub we7: u64,
    pub texte_raft: u64,
    pub cuvinte_raft: u64,
}

impl Numar {
    pub fn json(&self) -> String {
        let v: [(&str, u64); 13] = [
            ("citite", self.citite), ("cuvinte_intrare", self.cuvinte_intrare), ("WE1_dezambiguare", self.we1),
            ("WE8_sabloane_ro", self.we8), ("WE2_randuri_categorie", self.we2), ("WE3_cozi_taiate", self.we3),
            ("WE9_randuri_tabel", self.we9), ("WE10_randuri_intretinere", self.we10), ("WE4_goluri", self.we4),
            ("WE6_scurte", self.we6), ("WE7_dubluri", self.we7), ("texte_raft", self.texte_raft),
            ("cuvinte_raft", self.cuvinte_raft),
        ];
        let mut o = String::from("{");
        for (k, (a, b)) in v.iter().enumerate() {
            if k > 0 {
                o.push_str(", ");
            }
            json::scrie_sir(&mut o, a);
            o.push_str(": ");
            o.push_str(&alloc::format!("{}", b));
        }
        o.push('}');
        o
    }
}

/// O pagină: `Ok(text curat)` sau `Err(motiv)` (WE1, WE8, WE4, WE6). Dublurile (WE7) le judecă apelantul.
pub fn curata(titlu: &str, text: &str, wt: &str, we8: &[String], n: &mut Numar) -> Result<String, &'static str> {
    let wl = mic(wt);
    if titlu.ends_with("(disambiguation)") || DEZAMB.iter().any(|d| wl.contains(d)) {
        n.we1 += 1;
        return Err("WE1");
    }
    if we8.iter().any(|x| wt.contains(x.as_str())) {
        n.we8 += 1;
        return Err("WE8");
    }
    let cats = categorii(wt);
    let mut randuri: Vec<&str> = Vec::new();
    for r in text.split('\n') {
        let r = r.trim_end_matches(alb);
        let s = taie_alb(r);
        let sm = mic(s);
        if COADA.iter().any(|c| *c == sm) {
            n.we3 += 1;
            break;
        }
        if s.starts_with('|') || s.starts_with('!') || s.starts_with("{|") || s.contains("||") {
            n.we9 += 1;
            continue;
        }
        if s.contains("you can help Wikipedia") || s.contains("You can help Wikipedia") {
            n.we10 += 1;
            continue;
        }
        if cats.iter().any(|c| c == s) {
            n.we2 += 1;
            continue;
        }
        randuri.push(r);
    }
    let mut curat: Vec<&str> = Vec::new();
    for r in randuri {
        let gol = taie_alb(r).is_empty();
        if gol && (curat.is_empty() || curat.last() == Some(&"")) {
            continue;
        }
        curat.push(if gol { "" } else { r });
    }
    while curat.last() == Some(&"") {
        curat.pop();
    }
    let t = curat.join("\n");
    if t.matches("[…]").count() >= 5 {
        n.we4 += 1;
        return Err("WE4");
    }
    if t.chars().filter(|c| litera(*c)).count() < 300 {
        n.we6 += 1;
        return Err("WE6");
    }
    Ok(t)
}

/// Rândul din `texte.jsonl`, ca `json.dumps(…, ensure_ascii=False)`.
pub fn rand_iesire(id: &str, titlu: &str, k: u64, t: &str) -> String {
    let mut o = String::from("{\"id\": ");
    json::scrie_sir(&mut o, id);
    o.push_str(", \"title\": ");
    json::scrie_sir(&mut o, titlu);
    o.push_str(&alloc::format!(", \"cuvinte\": {}, \"text\": ", k));
    json::scrie_sir(&mut o, t);
    o.push('}');
    o
}
