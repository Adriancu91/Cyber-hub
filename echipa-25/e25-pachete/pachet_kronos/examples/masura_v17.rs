//! Unealtă de măsură (plin v17, `../SEMNE.md` §18): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v17 -- w.jsonl` → câte acolade fără pereche s-au făcut litere, câte tabele
//! neînchise s-au închis, câte piese noi s-au pus și câte articole au rămas ca la v16, cu articolele lor; JSON. Cu
//! `--inapoi`: titlurile articolelor rămase ca la v16, pe ieșirea de erori.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let inapoi = std::env::args().any(|a| a == "--inapoi");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "acolade_litere", "articole_acolade", "tabele_inchise", "articole_tabele_inchise", "piese_v17",
        "articole_piese_v17", "articole_ca_v16"];
    let mut t = [0u64; 8];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let a = pachet_kronos::plin::desface_plin(w).acolade;
        if inapoi && a.inapoi {
            if let Some(Json::Text(x)) = v.cheie("title") {
                eprintln!("{}", x);
            }
        }
        let n = [1, a.litere as u64, (a.litere > 0) as u64, a.tabele_inchise as u64, (a.tabele_inchise > 0) as u64,
            a.piese_v17 as u64, (a.piese_v17 > 0) as u64, a.inapoi as u64];
        for k in 0..8 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
