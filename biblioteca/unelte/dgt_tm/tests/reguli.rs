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
