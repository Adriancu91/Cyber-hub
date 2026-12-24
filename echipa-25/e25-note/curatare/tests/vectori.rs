//! Proba crate-ului față de martorul Python (vectorii din `vectori/`, scriși de `unelte/fa_vectori.py`):
//! textul, jurnalul, ambiguele și rezumatul identice la octet; întoarcerea din jurnal dă intrarea; tabelele de codare
//! la fel cu codecurile Python.

use curatare::cod::{decodeaza, Cod};
use curatare::jurnal::{intoarce, obiect_plat, Val};

fn sir(v: &[(String, Val)], k: &str) -> String {
    match v.iter().find(|(x, _)| x == k) {
        Some((_, Val::Sir(s))) => s.iter().collect(),
        _ => panic!("lipsește {}", k),
    }
}

fn optiuni(v: &[(String, Val)]) -> curatare::Optiuni {
    let f = sir(v, "fara");
    let lipire = matches!(v.iter().find(|(x, _)| x == "lipire"), Some((_, Val::Sir(s))) if s.iter().collect::<String>() == "da");
    curatare::Optiuni { diacritice: f != "diacritice", forma: f != "forma", lipire }
}

fn vectori() -> Vec<Vec<(String, Val)>> {
    // CURATARE_VECTORI = alt fișier (proba nesalvată, din `fa_vectori.py DOSAR SĂMÂNȚĂ N`)
    let fs: Vec<String> = match std::env::var("CURATARE_VECTORI") {
        Ok(f) => vec![f],
        Err(_) => ["diacritice", "forma", "lipire"]
            .iter()
            .map(|n| format!("{}/vectori/{}.jsonl.z", env!("CARGO_MANIFEST_DIR"), n))
            .collect(),
    };
    let mut r = Vec::new();
    for f in fs {
        let z = std::fs::read(f).unwrap();
        let d = pdf_text_r4::inflate::flate(&z).unwrap();
        let s = String::from_utf8(d).unwrap();
        r.extend(s.split('\n').filter(|r| !r.is_empty()).map(|r| obiect_plat(r).unwrap()));
    }
    r
}

#[test]
fn identic_cu_martorul() {
    let vs = vectori();
    assert!(vs.len() >= 400, "prea puțini vectori: {}", vs.len());
    let mut rau = Vec::new();
    for (i, v) in vs.iter().enumerate() {
        let intrare = sir(v, "intrare");
        let r = curatare::curata_cu(&intrare, optiuni(v));
        let mut bine = true;
        for (k, a) in [("text", r.text()), ("jurnal", r.jurnal()), ("ambigue", r.ambigue()), ("rezumat", r.rezumat())] {
            if a != sir(v, k) {
                bine = false;
                if rau.len() < 5 {
                    eprintln!("vectorul {} ({}): {:?}\n crate:  {:?}\n martor: {:?}", i, k, intrare, a, sir(v, k));
                }
            }
        }
        if !bine {
            rau.push(i);
        }
    }
    eprintln!("identice: {} din {}", vs.len() - rau.len(), vs.len());
    assert!(rau.is_empty(), "diferă: {:?}", rau);
}

#[test]
fn intoarcerea_da_intrarea() {
    for v in vectori() {
        let intrare = sir(&v, "intrare");
        let r = curatare::curata_cu(&intrare, optiuni(&v));
        assert_eq!(intoarce(&r.text(), &r.jurnal()).unwrap(), intrare);
    }
}

#[test]
fn tabelele_de_codare() {
    let s = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/vectori/tabele_cod.json")).unwrap();
    let v = obiect_plat(&s).unwrap();
    for (nume, cod) in [("cp1250", Cod::Cp1250), ("latin2", Cod::Latin2), ("latin1", Cod::Latin1)] {
        let t: Vec<char> = sir(&v, nume).chars().collect();
        assert_eq!(t.len(), 128);
        for b in 0x80u8..=0xFF {
            let a = decodeaza(&[b'a', b], cod);
            let p = t[(b - 0x80) as usize];
            if p == '\0' {
                assert_eq!(a, Err(1), "{} {:02X}", nume, b);
            } else {
                assert_eq!(a, Ok(format!("a{}", p)), "{} {:02X}", nume, b);
            }
        }
    }
    assert_eq!(decodeaza(b"ab\xC3", Cod::Utf8), Err(2));
    assert_eq!(decodeaza("ăș".as_bytes(), Cod::Utf8), Ok(String::from("ăș")));
}

#[test]
fn siruri_json_ca_python() {
    let s = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/vectori/tabele_cod.json")).unwrap();
    let v = obiect_plat(&s).unwrap();
    let mut o = String::new();
    curatare::jurnal::sir_json(&mut o, sir(&v, "json_in").chars());
    assert_eq!(o, sir(&v, "json_out"));
}

#[test]
fn jurnal_de_mana() {
    // o îndreptare de mână (JURNAL-CORECTURI.md §3) se întoarce la fel, cu cheia în plus `nota`
    let j = "{\"pas\":100,\"regula\":\"mana\",\"poz\":3,\"rand\":1,\"col\":4,\"era\":\"csa\",\"este\":\"casa\",\"nota\":\"literă lipsă\"}\n";
    assert_eq!(intoarce("Ce casa", j).unwrap(), "Ce csa");
    assert!(intoarce("Ce masa", j).is_err());
}
