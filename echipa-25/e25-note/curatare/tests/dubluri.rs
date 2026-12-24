//! §3: dublurile, față de martorul Python (`vectori/dubluri.jsonl.z`, de la `unelte/fa_vectori_dubluri.py`): raportul și
//! rezumatul identice la octet, cu citirea `.jsonl` (scăpări `\u`, chei în plus, rânduri goale, `\r\n`).

use curatare::dubluri::{citeste_docs, dubluri};
use curatare::jurnal::{obiect_plat, Val};

fn sir(v: &[(String, Val)], k: &str) -> String {
    match v.iter().find(|(x, _)| x == k) {
        Some((_, Val::Sir(s))) => s.iter().collect(),
        _ => panic!("lipsește {}", k),
    }
}

#[test]
fn identic_cu_martorul() {
    let f = std::env::var("CURATARE_DUBLURI")
        .unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/vectori/dubluri.jsonl.z")));
    let z = std::fs::read(f).unwrap();
    let s = String::from_utf8(pdf_text_r4::inflate::flate(&z).unwrap()).unwrap();
    let mut n = 0;
    let mut rau = 0;
    for r in s.split('\n').filter(|r| !r.is_empty()) {
        let v = obiect_plat(r).unwrap();
        let docs = citeste_docs(&sir(&v, "intrare")).unwrap();
        let (rap, rez) = dubluri(&docs);
        n += 1;
        if rap != sir(&v, "raport") || rez != sir(&v, "rezumat") {
            rau += 1;
            if rau <= 3 {
                eprintln!("colecția {}:\n crate:  {:?}\n martor: {:?}\n {:?}\n {:?}", n, rap, sir(&v, "raport"), rez, sir(&v, "rezumat"));
            }
        }
    }
    eprintln!("identice: {} din {}", n - rau, n);
    assert!(n >= 200 && rau == 0);
}

#[test]
fn refuzuri() {
    assert!(citeste_docs("{\"id\":1,\"text\":\"a\"}").is_err());
    assert!(citeste_docs("{\"id\":\"a\"}").is_err());
    assert!(citeste_docs("nu e json").is_err());
    assert_eq!(citeste_docs("\n  \n").unwrap().len(), 0);
}
