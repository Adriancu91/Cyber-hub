//! Teste pe fragmente inventate (niciun text din sursă; câteva denumiri scurte de tipul celor din acte).
use dgt_tm::*;

fn utf16(s: &str) -> Vec<u8> {
    let mut b = vec![0xff, 0xfe];
    for u in s.encode_utf16() {
        b.extend_from_slice(&u.to_le_bytes());
    }
    b
}

#[test]
fn citire_si_segmente() {
    let x = "<tu><tuv lang=\"EN-GB\"><seg>One</seg></tuv><tuv lang=\"RO-RO\">\n<seg> Unu &amp; doi ş ţ </seg></tuv></tu>\
             <tu><tuv lang=\"RO-RO\"><seg>JO L 1, 2.1.2012, p. 3.</seg></tuv></tu>";
    let t = din_utf16le(&utf16(x)).unwrap();
    let s = segmente_ro(&t);
    assert_eq!(s, vec![String::from("Unu & doi ș ț"), String::from("JO L 1, 2.1.2012, p. 3.")]);
    assert!(!de_scos(&s[0]) && de_scos(&s[1]) && de_scos("12 / 3"));
    assert!(din_utf16le(&[0x00]).is_none());
}

#[test]
fn numaratori_si_iesire() {
    let mut n = Numar::default();
    n.adauga("acte", 2);
    assert!(n.json().starts_with("{\"acte\": 2, \"acte_cu_ro\": 0"));
    assert_eq!(rand_iesire("3", "V", 1, "a\nb"), "{\"id\": \"3\", \"vol\": \"V\", \"cuvinte\": 1, \"text\": \"a\\nb\"}");
    assert_eq!(cuvinte("a\u{a0}b c"), 2);
}

#[test]
fn persoane_tm8() {
    let a = vec![String::from("Articolul 1"), String::from("Data NAȘTERII: 1.1.1900. Pașaport nr. X")];
    assert_eq!(persoane(&a), Some("data nașterii:"));
    let b = vec![String::from("DECIZIA PRIVIND NUMIREA unui membru")];
    assert_eq!(persoane(&b), Some("privind numirea"));
    let c = vec![String::from("Taxe la import"), String::from("Rubrici: nume; data nașterii; adresa")];
    assert_eq!(persoane(&c), None);
    let d = vec![String::from("Animalul are pașaportul lui"), String::from("Pașaport fitosanitar")];
    assert_eq!(persoane(&d), None);
    let mut e: Vec<String> = (0..5).map(|i| alloc_s(i)).collect();
    e.push(String::from("procedura de numire a personalului"));
    assert_eq!(persoane(&e), None);
    assert_eq!(mici("ĂÂÎȘȚ Ab ş"), "ăâîșț ab ş");
    let f = |x: &str| persoane(&[String::from(x)]);
    assert_eq!(f("X, fost ministru, născut la Damasc"), Some("născut la "));
    assert_eq!(f("Născut în provincia D, în 1964"), Some("născut în "));
    assert_eq!(f("„născut în țară” înseamnă o persoană"), None);
    assert_eq!(f("Data nașterii 3.1.1968."), Some("data nașterii"));
    assert_eq!(f("Rubrica: data nașterii (zz/ll/aa)"), None);
    assert_eq!(f("cu pașaport rusesc"), Some("pașaport rusesc"));
    let r = vec![String::from("privind măsuri restrictive împotriva X"), String::from("Y (alias Z), Vaduz")];
    assert_eq!(persoane(&r), Some("alias"));
    let r2 = vec![String::from("privind etichetele"), String::from("Y (alias Z)")];
    assert_eq!(persoane(&r2), None);
    let mut n = Numar::default();
    n.adauga("TM8_cuv", 3);
    assert!(n.json().contains("\"TM3_cuv\": 0, \"TM8_acte_persoane\": 0, \"TM8_cuv\": 3, \"TM8c_acte_restrictive\": 0, \"TM8c_cuv\": 0, \"TM4_seg\""));
}

fn alloc_s(i: usize) -> String {
    format!("Segmentul {}", i)
}

#[test]
fn tabel_si_alfabet_tm10_tm11() {
    assert!(tabel("Numele navei") && tabel("Articolul 202") && tabel("Lungime 150 mm ± 6 mm la 20") && !tabel("Lungime 150 mm ± 6 mm la 20 °C"));
    assert!(!tabel("Adoptat la Bruxelles, 10 mai 2010.") && !tabel("Clasa 1.1.") && !tabel("se înlocuiește cu:"));
    assert!(!tabel("Un segment destul de lung fără niciun punct la capăt"));
    assert!(tabel("Un text (IGP)") && !tabel("text între ghilimele\u{201d}"));
    assert!(alt_alfabet("GR-1 Πειραιάς") && alt_alfabet("«Фериботен комплекс» АД"));
    assert!(!alt_alfabet("în greacă Ούζο și încă multe cuvinte românești aici") && !alt_alfabet("Jagnięcina podhalańska"));
    let n = Numar::default();
    assert!(n.json().contains("\"TM4_seg\": 0, \"TM11_seg_alfabet\": 0") && n.json().ends_with("\"cuv_raft\": 0}"));
}

#[test]
fn jo_si_lipiri_tm4_tm12() {
    assert!(de_scos("JO\u{a0}L\u{a0}1, 2.1.2012, p. 3.") && de_scos("JO L 2, 1.1.2000, p. 1.\u{201d}") && !de_scos("JOC de cuvinte, nu trimitere"));
    assert_eq!(dezlipeste("articolul 185,având în vedere X"), (String::from("articolul 185, având în vedere X"), 1));
    assert_eq!(dezlipeste("ceva [1];aditivii, [2],apoi"), (String::from("ceva [1]; aditivii, [2], apoi"), 2));
    assert_eq!(dezlipeste("awot,ref și P1,măsurat; 2,4-D"), (String::from("awot,ref și P1,măsurat; 2,4-D"), 0));
    assert_eq!(dezlipeste("deja , având în vedere"), (String::from("deja , având în vedere"), 0));
    assert_eq!(dezlipeste("acord [2].Articolul 2 și [3].5 și 1.Ab"), (String::from("acord [2]. Articolul 2 și [3].5 și 1.Ab"), 1));
}

#[test]
fn tm8c_restrictive_cu_lista() {
    // fragmente inventate (0.3.1, Î75 (1) = (a))
    let s = |v: &[&str]| v.iter().map(|x| String::from(*x)).collect::<Vec<String>>();
    assert!(restrictive_cu_lista(&s(&["Regulament privind Măsuri Restrictive împotriva unei țări", "Se modifică lista persoanelor din anexă."])));
    assert!(restrictive_cu_lista(&s(&["Decizie de modificare a măsurilor restrictive", "Persoanele puse pe lista din anexa II."])));
    // fără listă de persoane, sau fără măsuri restrictive: rămâne
    assert!(!restrictive_cu_lista(&s(&["Regulament privind măsuri restrictive", "Se modifică criteriile din anexă."])));
    assert!(!restrictive_cu_lista(&s(&["Regulament privind etichetarea", "Produsele de pe lista din anexă."])));
    // „pe listă” (cu diacritice) nu e în tiparele aprobate: rămâne (vezi RETETA.md §4g)
    assert!(!restrictive_cu_lista(&s(&["Regulament privind măsuri restrictive", "criteriile de includere pe listă"])));
}
