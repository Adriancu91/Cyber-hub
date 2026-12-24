//! `comun.py` (restul): `normalizeaza` / NFC, `clasifica`, `cheie_pereche`, `alta_proba_e_c`, `scrie_jsonl`,
//! `prompt_alegere` față de Python 3.12 (`vectori/r4_comun.json`, din `vectori/fa_vectori_comun.py`).

use note_r4::comun::{alta_proba_e_c, cheie_pereche, clasifica, nfc, normalizeaza, prompt_alegere, scrie_jsonl};
use note_r4::json::{egal, loads, V};

#[test]
fn comun_ca_python() {
    let cale = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/r4_comun.json");
    let v = loads(std::fs::read_to_string(cale).unwrap().trim_end()).unwrap();
    let mut rele = Vec::new();
    for x in v.cheie("nfc").unwrap().lista().unwrap() {
        let x = x.lista().unwrap();
        let t = x[0].text().unwrap();
        if nfc(t) != x[1].text().unwrap() {
            rele.push(format!("nfc({:?}) = {:?}, python {:?}", t, nfc(t), x[1].text().unwrap()));
        }
        if normalizeaza(t) != x[2].text().unwrap() {
            rele.push(format!("normalizeaza({:?}) = {:?}, python {:?}", t, normalizeaza(t), x[2].text().unwrap()));
        }
    }
    for x in v.cheie("clasifica").unwrap().lista().unwrap() {
        let x = x.lista().unwrap();
        let (u, n) = (x[0].text().unwrap(), x[1].text().unwrap());
        let c = clasifica(u, n).map(|c| c.v()).unwrap_or(V::Nul);
        if !egal(&c, &x[2]) {
            rele.push(format!("clasifica({:?}, {:?}) = {:?}, python {:?}", u, n, c, x[2]));
        }
        if cheie_pereche(n) != x[3].text().unwrap() {
            rele.push(format!("cheie_pereche({:?}) = {:?}, python {:?}", n, cheie_pereche(n), x[3]));
        }
        if V::Bool(alta_proba_e_c(n)).adevarat() != x[4].adevarat() {
            rele.push(format!("alta_proba_e_c({:?})", n));
        }
    }
    for x in v.cheie("jsonl").unwrap().lista().unwrap() {
        let x = x.lista().unwrap();
        let s = scrie_jsonl(x[0].lista().unwrap()).unwrap();
        if s != x[1].text().unwrap() {
            rele.push(format!("scrie_jsonl: {:?} / python {:?}", s, x[1].text().unwrap()));
        }
    }
    for x in v.cheie("prompt").unwrap().lista().unwrap() {
        let x = x.lista().unwrap();
        assert_eq!(prompt_alegere(x[0].text().unwrap(), x[1].text().unwrap()), x[2].text().unwrap());
    }
    for r in rele.iter().take(12) {
        eprintln!("{}", r);
    }
    assert!(rele.is_empty(), "{} diferențe", rele.len());
}
