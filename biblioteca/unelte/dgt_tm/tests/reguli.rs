//! Teste pe fragmente inventate (niciun text din sursă).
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
    let mut n = Numar::default();
    n.adauga("TM8_cuv", 3);
    assert!(n.json().contains("\"TM3_cuv\": 0, \"TM8_acte_persoane\": 0, \"TM8_cuv\": 3, \"TM4_seg\""));
}

fn alloc_s(i: usize) -> String {
    format!("Segmentul {}", i)
}
