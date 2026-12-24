//! Vectorii `vectori/biti_item.jsonl.z` (scriși de `vectori/fa_vectori_biti.py`: oracolul Python al regulii, scris
//! separat, cu ferestrele verificate și prin `simboluri_notate` al lui Kronos). Aici, același model de probă (același
//! tokenizator, aceleași numărări), iar `biti_jsonl` trebuie să dea același `biti.jsonl` la octet, sau același refuz.

use biti_item::{biti_jsonl, Eroare, Model};
use note_r4::json::{loads, V};

const IMBINARI: [(u32, u32); 12] = [
    (0x72, 0x65), (0x20, 0x61), (0xC4, 0x83), (0xC8, 0x99), (0xC8, 0x9B), (0x61, 0x72), (256, 0x20), (0x20, 0x6D),
    (0xC3, 0xAE), (0x6E, 0x74), (265, 0x72), (0x0A, 0x52),
];
const TEXT_INVATARE: &str = "ana are mere și pere în țară; măr, pârâu, câine, întrebare: răspuns. \
Rezolvare: 2 + 3 = 5, iar 12 - 7 = 5. Text: frunza cade, norul trece, luna urcă.\n\
Întrebare: cine are mere?\nRăspuns: ana. Întrebare: ce cade?\nRăspuns: frunza.";

struct Proba {
    context: usize,
    c1: std::collections::HashMap<u32, u64>,
    c2: std::collections::HashMap<(u32, u32), u64>,
}

fn codifica(s: &str) -> Vec<u32> {
    let mut t: Vec<u32> = s.bytes().map(|b| b as u32).collect();
    for (k, &(a, b)) in IMBINARI.iter().enumerate() {
        let mut nou = Vec::with_capacity(t.len());
        let mut i = 0;
        while i < t.len() {
            if i + 1 < t.len() && t[i] == a && t[i + 1] == b {
                nou.push(256 + k as u32);
                i += 2;
            } else {
                nou.push(t[i]);
                i += 1;
            }
        }
        t = nou;
    }
    t
}

impl Proba {
    fn nou(context: usize) -> Proba {
        let t = codifica(TEXT_INVATARE);
        let (mut c1, mut c2) = (std::collections::HashMap::new(), std::collections::HashMap::new());
        for w in t.windows(2) {
            *c1.entry(w[0]).or_insert(0) += 1;
            *c2.entry((w[0], w[1])).or_insert(0) += 1;
        }
        Proba { context, c1, c2 }
    }
}

impl Model for Proba {
    fn codifica(&self, text: &str) -> Vec<u32> {
        codifica(text)
    }
    fn context(&self) -> usize {
        self.context
    }
    fn nats(&self, s: &[u32]) -> Vec<f64> {
        let v = (256 + IMBINARI.len()) as u64;
        s.windows(2)
            .map(|w| {
                let a = (self.c2.get(&(w[0], w[1])).copied().unwrap_or(0) + 1) as f64;
                let b = (self.c1.get(&w[0]).copied().unwrap_or(0) + v) as f64;
                -(a / b).ln()
            })
            .collect()
    }
}

#[test]
fn biti_la_fel_ca_oracolul() {
    let f = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/biti_item.jsonl.z");
    let z = std::fs::read(f).unwrap();
    let t = String::from_utf8(note_r4_flate(&z)).unwrap();
    let (mut tot, mut bune, mut rele) = (0, 0, Vec::new());
    for ln in t.lines() {
        let c = loads(ln).unwrap();
        let nume = c.cheie("nume").unwrap().text().unwrap().to_string();
        let ctx = c.cheie("context").unwrap().intreg().unwrap() as usize;
        let itemi = c.cheie("itemi").unwrap().text().unwrap().to_string();
        let r = biti_jsonl(itemi.as_bytes(), &Proba::nou(ctx));
        tot += 1;
        let ok = match (c.cheie("iesire").unwrap(), &r) {
            (V::Obiect(o), Ok(x)) if o[0].0 == "ok" => o[0].1.text().unwrap() == x,
            (V::Obiect(o), Err(Eroare::Item(m))) if o[0].0 == "refuz" => o[0].1.text().unwrap() == m,
            _ => false,
        };
        if ok {
            bune += 1;
        } else {
            rele.push(format!("{}: {:?}", nume, r.as_ref().map(|x| x.chars().take(200).collect::<String>())));
        }
    }
    eprintln!("biti_item: {} cazuri, {} identice, {} diferite", tot, bune, rele.len());
    for r in rele.iter().take(10) {
        eprintln!("{}", r);
    }
    assert!(rele.is_empty());
    assert!(tot >= 300);
}

/// Desfacerea zlib a fișierului de vectori, cu `pdf_text_r4` (doar în test).
fn note_r4_flate(z: &[u8]) -> Vec<u8> {
    pdf_text_r4::inflate::flate(z).unwrap()
}
