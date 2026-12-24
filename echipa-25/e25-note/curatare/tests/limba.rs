//! §4: ghicirea limbii, față de martorul Python (`vectori/limba.jsonl.z`; cu `CURATARE_LIMBA` alt fișier, de ex. proba
//! nesalvată pe textele UD): raportul și rezumatul identice la octet.

use curatare::dubluri::citeste_docs;
use curatare::jurnal::{obiect_plat, Val};

fn sir(v: &[(String, Val)], k: &str) -> String {
    match v.iter().find(|(x, _)| x == k) {
        Some((_, Val::Sir(s))) => s.iter().collect(),
        _ => panic!("lipsește {}", k),
    }
}

#[test]
fn identic_cu_martorul() {
    let f = std::env::var("CURATARE_LIMBA")
        .unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/vectori/limba.jsonl.z")));
    let z = std::fs::read(f).unwrap();
    let s = String::from_utf8(pdf_text_r4::inflate::flate(&z).unwrap()).unwrap();
    let (mut n, mut rau, mut texte) = (0, 0, 0);
    for r in s.split('\n').filter(|r| !r.is_empty()) {
        let v = obiect_plat(r).unwrap();
        let docs = citeste_docs(&sir(&v, "intrare")).unwrap();
        texte += docs.len();
        let (rap, rez) = curatare::limba::raport(&docs);
        n += 1;
        if rap != sir(&v, "raport") || rez != sir(&v, "rezumat") {
            rau += 1;
            if rau <= 2 {
                eprintln!("colecția {}:\n crate:  {:.300}\n martor: {:.300}", n, rap, sir(&v, "raport"));
            }
        }
    }
    eprintln!("identice: {} din {} colecții ({} texte)", n - rau, n, texte);
    assert!(n >= 10 && rau == 0);
}
