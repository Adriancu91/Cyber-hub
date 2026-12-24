//! Citirea pe bucăți de octeți (cum ar citi OS-ul un fișier mare) dă exact aceleași bucăți de text ca citirea dintr-o dată,
//! oricum ar fi tăiați octeții (în mijlocul unui caracter UTF-8, între `\r` și `\n`), pe fișierele de antrenare din vectori.

use note_r4::json::{loads, V};
use note_r4::text::{TaietorJsonl, TaietorTxt};

fn hex(h: &str) -> Vec<u8> {
    (0..h.len()).step_by(2).map(|i| u8::from_str_radix(&h[i..i + 2], 16).unwrap()).collect()
}

fn txt(b: &[u8], car: i64, taieturi: &[usize]) -> Vec<String> {
    let mut v = Vec::new();
    let mut t = TaietorTxt::nou(car);
    let mut a = 0;
    for &x in taieturi {
        t.adauga(&b[a..x], &mut |s| v.push(s.to_string()));
        a = x;
    }
    t.adauga(&b[a..], &mut |s| v.push(s.to_string()));
    t.gata(&mut |s| v.push(s.to_string()));
    v
}

fn jsonl(b: &[u8], car: i64, taieturi: &[usize]) -> Vec<String> {
    let mut v = Vec::new();
    let mut t = TaietorJsonl::nou(car);
    let mut a = 0;
    for &x in taieturi {
        t.adauga(&b[a..x], &mut |s| v.push(s.to_string())).unwrap();
        a = x;
    }
    t.adauga(&b[a..], &mut |s| v.push(s.to_string())).unwrap();
    t.gata(&mut |s| v.push(s.to_string())).unwrap();
    v
}

#[test]
fn pe_bucati_la_fel_ca_dintr_o_data() {
    let d = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori");
    let mut st: u64 = 0x2545_F491_4F6C_DD1D;
    let mut n = 0;
    for e in std::fs::read_dir(d).unwrap() {
        let p = e.unwrap().path();
        if !p.file_name().unwrap().to_str().unwrap().starts_with("r4_scurgeri_") {
            continue;
        }
        let doc = loads(std::fs::read_to_string(&p).unwrap().trim_end()).unwrap();
        for c in doc.cheie("cazuri").unwrap().lista().unwrap() {
            let V::Obiect(fs) = c.cheie("fisiere").unwrap() else { panic!() };
            for (nume, v) in fs {
                if nume.ends_with("itemi_r4.jsonl") {
                    continue;
                }
                let b = if v.are("t") { v.cheie("t").unwrap().text().unwrap().as_bytes().to_vec() } else { hex(v.cheie("h").unwrap().text().unwrap()) };
                for car in [1i64, 3, 49, 50, 64, 1000, -1] {
                    let mut taieturi = Vec::new();
                    for x in 1..b.len() {
                        st ^= st << 13;
                        st ^= st >> 7;
                        st ^= st << 17;
                        if st % 5 == 0 {
                            taieturi.push(x);
                        }
                    }
                    if nume.ends_with(".jsonl") {
                        assert_eq!(jsonl(&b, car, &[]), jsonl(&b, car, &taieturi), "{}", nume);
                    } else {
                        assert_eq!(txt(&b, car, &[]), txt(&b, car, &taieturi), "{}", nume);
                    }
                    n += 1;
                }
            }
        }
    }
    assert!(n > 500, "{}", n);
}
