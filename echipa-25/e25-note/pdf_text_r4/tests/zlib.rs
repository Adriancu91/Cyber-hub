//! Desfacerea Flate față de `zlib` din Python (`vectori/zlib_r4.tsv`, scris de `vectori/fa_vectori_zlib.py`): același
//! text sau aceeași eroare, pe fluxuri întregi, tăiate, cu biți schimbați și cu octeți la urmă. Calea fișierului se poate
//! schimba cu `ZLIB_VECTORI` (pentru o probă mai mare, nesalvată în hub).

fn hex(h: &str) -> Vec<u8> {
    (0..h.len()).step_by(2).map(|i| u8::from_str_radix(&h[i..i + 2], 16).unwrap()).collect()
}

#[test]
fn flate_ca_zlib() {
    let cale = std::env::var("ZLIB_VECTORI").unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/zlib_r4.tsv")));
    let (mut tot, mut rele) = (0, Vec::new());
    for ln in std::fs::read_to_string(&cale).unwrap().lines() {
        let p: Vec<&str> = ln.split('\t').collect();
        let (z, k, o) = (hex(p[0]), p[1], hex(p[2]));
        tot += 1;
        let r = pdf_text_r4::inflate::flate(&z);
        let ok = match (k, &r) {
            ("F", Some(x)) => *x == o,
            ("E", None) => true,
            _ => false,
        };
        if !ok {
            rele.push(format!("{}: python {} ({} octeți), rust {:?}", tot, k, o.len(), r.map(|x| x.len())));
        }
    }
    eprintln!("{} din {} la fel ca zlib", tot - rele.len(), tot);
    for r in rele.iter().take(8) {
        eprintln!("{}", r);
    }
    assert!(tot >= 1000);
    assert!(rele.is_empty(), "{} diferă", rele.len());
}
