//! Unealtă de măsură (plin v9, nota centrului 26 dec 07:07, punctele 1–2): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v9 -- w.jsonl` → câte `{{dbio}}` / `{{este}}` s-au pus din categorii, câte
//! paranteze au ieșit, câte legături spre categorii ascunse au ieșit, și golurile rămase; doar numere, JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "dbio_puse", "articole_dbio_puse", "dbio_scoase", "paranteze_scoase", "este", "a_fost",
        "ascunse", "articole_ascunse", "urmarire", "goluri", "dbio_ramase_q", "este_ramase_q"];
    let mut t = [0u64; 13];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let b = d.biografii;
        let q = |n: &str| d.nume_goluri.iter().filter(|x| x.as_str() == n).count() as u64;
        let n = [1, b.dbio_puse as u64, (b.dbio_puse > 0) as u64, b.dbio_scoase as u64, b.paranteze_scoase as u64,
            b.este as u64, b.a_fost as u64, d.repetari.ascunse as u64, (d.repetari.ascunse > 0) as u64,
            d.repetari.urmarire as u64, d.goluri as u64, q("Date biografice") + q("Dbio") + q("Informații biografice"), q("Este")];
        for k in 0..13 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
