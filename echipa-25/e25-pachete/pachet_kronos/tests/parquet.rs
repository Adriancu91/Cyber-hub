//! Runda a douăsprezecea (2′): cititorul nostru de parquet (`pachet_kronos::parquet`) și programul `w2_id_titlu`.
//! Fișierele mici din `tests/aur/parquet/` le-a scris pyarrow 27.0.0 (`proba/valori_parquet.py`, texte scrise de noi);
//! proba pe copia W2 adevărată (467 MB, nu e în hub) e `w2_adevarat` (`W2_PARQUET=<dosar> … -- --ignored`).

use std::path::{Path, PathBuf};
use std::process::Command;

use pachet_kronos::parquet::{self, T};
use pachet_kronos::sha256::sha256_hex;

fn aur() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur/parquet")
}

#[test]
fn snappy_vectori_scrisi_de_mana() {
    // (comprimat, desfăcut) — fiecare element din „format_description.txt”, scris de noi
    let cazuri: Vec<(Vec<u8>, Vec<u8>)> = vec![
        (vec![0], vec![]),
        (b"\x05\x10hello".to_vec(), b"hello".to_vec()),                                   // literal de 5
        (vec![10, 0x00, b'a', 0x15, 0x01], vec![b'a'; 10]),                               // copie 1 octet: 9, suprapusă
        (b"\x0c\x0cabcd\x1e\x04\x00".to_vec(), b"abcdabcdabcd".to_vec()),                // copie 2 octeți: 8 de la 4
        (b"\x07\x04xy\x13\x02\x00\x00\x00".to_vec(), b"xyxyxyx".to_vec()),               // copie 4 octeți: 5 de la 2 (întâi scrisesem eticheta literalului greșit: 0x08 = 3 octeți)
    ];
    for (c, d) in &cazuri {
        assert_eq!(&parquet::snappy(c).unwrap(), d);
    }
    // literal lung: 100 de octeți, lungimea pe un octet după eticheta 60
    let mut c = vec![100, 0xf0, 99];
    c.extend((0..100u8).collect::<Vec<_>>());
    assert_eq!(parquet::snappy(&c).unwrap(), (0..100u8).collect::<Vec<_>>());
    // stricate: copie de la 0, copie dinaintea începutului, lungime anunțată greșit, literal trunchiat
    for r in [vec![4, 0x00, b'a', 0x01, 0x00], vec![10, 0x00, b'a', 0x15, 0x02], b"\x06\x10hello".to_vec(), b"\x05\x10hel".to_vec()] {
        assert!(parquet::snappy(&r).is_err(), "{:?}", r);
    }
}

#[test]
fn rle_hibrid_ca_in_specificatie() {
    // exemplul din „Encodings”: 0 … 7 pe 3 biți, bit-packed = 10001000 11000110 11111010
    assert_eq!(parquet::rle_hibrid(&[3, 0x88, 0xc6, 0xfa], 3, 8).unwrap(), (0..8).collect::<Vec<u32>>());
    // o rulare: 5 × 7 pe 3 biți (ce urmează după ea nu se mai citește); apoi bit-packed 1 0 1 1 pe 1 bit (un grup de 8,
    // doar 4 cerute)
    assert_eq!(parquet::rle_hibrid(&[10, 7, 3, 0b1101], 3, 5).unwrap(), vec![7; 5]);
    assert_eq!(parquet::rle_hibrid(&[3, 0b1101], 1, 4).unwrap(), vec![1, 0, 1, 1]);
    // lățime 0: toate zero
    assert_eq!(parquet::rle_hibrid(&[6], 0, 3).unwrap(), vec![0, 0, 0]);
    assert!(parquet::rle_hibrid(&[3, 0x88], 3, 8).is_err());
}

#[test]
fn thrift_compact_scris_de_mana() {
    // struct { 1: i32 = -3, 2: string "ab", 4: list<i32> [1, 2], 5: struct { 1: true } }
    let b = [0x15, 0x05, 0x18, 0x02, b'a', b'b', 0x29, 0x25, 0x02, 0x04, 0x1c, 0x11, 0x00, 0x00];
    let (t, l) = parquet::thrift(&b).unwrap();
    assert_eq!(l, b.len());
    assert_eq!(t.camp(1).unwrap().int(), Some(-3));
    assert_eq!(t.camp(2).unwrap().bin(), Some(&b"ab"[..]));
    assert_eq!(t.camp(4).unwrap().lista().unwrap(), &[T::Int(1), T::Int(2)]);
    assert_eq!(t.camp(5).unwrap().camp(1), Some(&T::Bool(true)));
    assert!(parquet::thrift(&b[..5]).is_err());
}

fn tsv(f: &Path) -> String {
    let d = std::fs::read(f).unwrap();
    let id = parquet::coloana_text(&d, "id").unwrap();
    let ti = parquet::coloana_text(&d, "title").unwrap();
    let mut s = String::new();
    for (a, b) in id.iter().zip(&ti) {
        s.push_str(std::str::from_utf8(a).unwrap());
        s.push('\t');
        s.push_str(std::str::from_utf8(b).unwrap());
        s.push('\n');
    }
    s
}

#[test]
fn fisierele_mici_ca_pyarrow() {
    let asteptat = std::fs::read_to_string(aur().join("asteptat.tsv")).unwrap();
    for f in ["snappy_dict", "fara_plain", "v2", "pagini_mici", "required"] {
        let p = aur().join(format!("{}.parquet", f));
        assert_eq!(tsv(&p), asteptat, "{}", f);
        let d = std::fs::read(&p).unwrap();
        assert_eq!(parquet::coloane(&d).unwrap().0, 300);
    }
    let d = std::fs::read(aur().join("fara_plain.parquet")).unwrap();
    assert_eq!(parquet::coloane(&d).unwrap().1, vec!["id", "url", "title", "text"]);
    let text = parquet::coloana_text(&d, "text").unwrap();
    assert_eq!(text[16], "ș".repeat(16).into_bytes());
    // valoarea lipsă e refuzată, nu scrisă; coloana care nu există, la fel; fișierul stricat, la fel
    let l = std::fs::read(aur().join("cu_lipsa.parquet")).unwrap();
    assert!(parquet::coloana_text(&l, "title").unwrap_err().contains("lipsă"));
    assert_eq!(parquet::coloana_text(&l, "id").unwrap().len(), 5);
    assert!(parquet::coloana_text(&d, "nu_exista").is_err());
    let mut r = d.clone();
    let n = r.len();
    r[n - 1] = b'X';
    assert!(parquet::coloane(&r).is_err());
}

#[test]
fn programul_pe_fisierele_mici() {
    let o = Command::new(env!("CARGO_BIN_EXE_w2_id_titlu")).arg(aur().join("snappy_dict.parquet"))
        .arg(aur().join("v2.parquet")).output().unwrap();
    assert!(o.status.success());
    let a = std::fs::read_to_string(aur().join("asteptat.tsv")).unwrap();
    assert_eq!(String::from_utf8(o.stdout).unwrap(), format!("{}{}", a, a));
    let o = Command::new(env!("CARGO_BIN_EXE_w2_id_titlu")).arg(aur().join("cu_lipsa.parquet")).output().unwrap();
    assert!(!o.status.success());
}

#[test]
#[ignore]
fn w2_adevarat() {
    // cele două fișiere publice `wikimedia/wikipedia` `20231101.ro` (revizia b04c8d1ceb): aceeași ieșire ca pyarrow
    let d = PathBuf::from(std::env::var("W2_PARQUET").expect("W2_PARQUET=<dosarul cu train-0000{0,1}-of-00002.parquet>"));
    let o = Command::new(env!("CARGO_BIN_EXE_w2_id_titlu")).arg(d.join("train-00000-of-00002.parquet"))
        .arg(d.join("train-00001-of-00002.parquet")).output().unwrap();
    assert!(o.status.success());
    assert_eq!(o.stdout.len(), 11_801_874);
    assert_eq!(sha256_hex(&o.stdout), "e8d226b4e32cd75b5eb7c3995b5593cfb08c6f3baaa158f7260ee5f43325e31c");
}
