//! `str.lower()` și `normal()` față de Python 3.12 pe 4.000 de texte (`vectori/r4_lower.json`, din `fa_vectori_lower.py`).

use note_r4::json::loads;
use note_r4::text::{lower, normal};

#[test]
fn lower_si_normal_ca_python() {
    let cale = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/r4_lower.json");
    let v = loads(std::fs::read_to_string(cale).unwrap().trim_end()).unwrap();
    let mut n = 0;
    for x in v.lista().unwrap() {
        let x = x.lista().unwrap();
        let t = x[0].text().unwrap();
        assert_eq!(lower(t), x[1].text().unwrap(), "lower({:?})", t);
        assert_eq!(normal(t), x[2].text().unwrap(), "normal({:?})", t);
        n += 1;
    }
    assert_eq!(n, 4000);
}
