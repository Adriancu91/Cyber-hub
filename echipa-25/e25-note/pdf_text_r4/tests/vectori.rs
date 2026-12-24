//! Vectorii `vectori/pdf_r4_*.tsv` (scriși de `vectori/fa_vectori_pdf.py` cu `citeste_pdf` ADEVĂRAT din `pdftext.py`):
//! crate-ul trebuie să dea același text la octet, sau aceeași oprire (`PdfNecitit` + același mesaj / aceeași excepție).
//! Cazurile `S` (surogat Unicode singur în textul lui Python) trebuie să se oprească cu `Nesuportat`.

use pdf_text_r4::{citeste_pdf, Eroare};

fn hex(h: &str) -> Vec<u8> {
    (0..h.len()).step_by(2).map(|i| u8::from_str_radix(&h[i..i + 2], 16).unwrap()).collect()
}

fn fisiere(prefix: &str) -> Vec<std::path::PathBuf> {
    // `PDF_VECTORI` = alt dosar (pentru o probă mai mare, nesalvată în hub)
    let d = std::env::var("PDF_VECTORI").unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori")));
    let mut v: Vec<_> = std::fs::read_dir(d)
        .unwrap()
        .map(|e| e.unwrap().path())
        .filter(|p| {
            let n = p.file_name().unwrap().to_str().unwrap();
            n.starts_with(prefix) && n.ends_with(".tsv")
        })
        .collect();
    v.sort();
    v
}

pub fn ruleaza(prefix: &str) -> (usize, usize, usize, Vec<String>) {
    let (mut tot, mut bune, mut limite) = (0, 0, 0);
    let mut rele = Vec::new();
    for f in fisiere(prefix) {
        for ln in std::fs::read_to_string(&f).unwrap().lines() {
            let p: Vec<&str> = ln.split('\t').collect();
            let (nume, pdf, k, t) = (p[0], hex(p[1]), p[2], String::from_utf8(hex(p[3])).unwrap());
            tot += 1;
            let r = citeste_pdf(&pdf);
            let ok = match (k, &r) {
                ("T", Ok(x)) => *x == t,
                ("N", Err(Eroare::Necitit(m))) => *m == t,
                ("E", Err(Eroare::Python(n))) => *n == t,
                ("S", Err(Eroare::Nesuportat(_))) => true,
                _ => false,
            };
            if ok && k == "S" {
                limite += 1;
            } else if ok {
                bune += 1;
            } else {
                let rr = match &r {
                    Ok(x) => format!("T {:?}", x.chars().take(300).collect::<String>()),
                    Err(e) => format!("{:?}", e),
                };
                rele.push(format!("{}: python {} {:?}\n  rust {}", nume, k, t.chars().take(300).collect::<String>(), rr));
            }
        }
    }
    (tot, bune, limite, rele)
}

#[test]
fn pdf_la_fel_ca_python() {
    let (tot, bune, limite, rele) = ruleaza("pdf_r4_");
    eprintln!("{} din {} identici; {} limite declarate oprite cu „nesuportat”; {} diferă", bune, tot, limite, rele.len());
    for r in rele.iter().take(8) {
        eprintln!("{}\n", r);
    }
    assert!(tot >= 500, "prea puțini vectori: {}", tot);
    assert!(rele.is_empty(), "{} vectori diferă", rele.len());
}
