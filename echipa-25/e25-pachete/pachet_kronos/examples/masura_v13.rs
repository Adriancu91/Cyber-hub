//! Unealtă de măsură (plin v13, șabloanele-țară cu cod, `../SEMNE.md` §14): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v13 -- w.jsonl` → câte `{{FRA}}` … au fost scrise ca numele afișat, câte au
//! rămas nescrise fiindcă numele stătea chiar lângă ele, câte articole are fiecare; `[…]` rămase; JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "tari_cod", "articole_tari_cod", "tari_cod_alaturi", "articole_tari_cod_alaturi", "goluri"];
    let mut t = [0u64; 6];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let n = [1, d.tari_cod as u64, (d.tari_cod > 0) as u64, d.tari_cod_alaturi as u64, (d.tari_cod_alaturi > 0) as u64,
            d.goluri as u64];
        for k in 0..6 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
