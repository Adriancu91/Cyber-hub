//! Unealtă de măsură (plin v10, Î50 i, nota centrului 26 dec 07:07, punctul 4): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v10 -- w.jsonl` → câte legături `[url]` fără etichetă s-au scris ca adresa, câte
//! legături `mw:` / `wmf:` / `voy:` au rămas cu textul lor, câte `{{f}}` / `{{tl}}` și `{{ill2}}` s-au desfăcut, golurile; JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "adrese", "articole_adrese", "adrese_oameni", "alte_proiecte", "articole_alte_proiecte", "sabloane_f",
        "articole_sabloane_f", "ill2", "articole_ill2", "goluri"];
    let mut t = [0u64; 11];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let n = [1, d.adrese as u64, (d.adrese > 0) as u64, d.adrese_oameni as u64, d.alte_proiecte as u64, (d.alte_proiecte > 0) as u64,
            d.sabloane_f as u64, (d.sabloane_f > 0) as u64, d.ill2 as u64, (d.ill2 > 0) as u64, d.goluri as u64];
        for k in 0..11 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
