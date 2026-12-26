//! Unealtă de măsură (plin v14, conținutul ascuns, `../SEMNE.md` §15): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v14 -- w.jsonl` → câte etichete ascunse (`display:none`, `visibility:hidden`)
//! au fost scoase cu tot conținutul, câte au rămas (neînchise), câte articole are fiecare; `[…]` rămase; JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "ascunse_scoase", "articole_ascunse", "invizibile", "articole_invizibile", "refuzate",
        "articole_refuzate", "goluri"];
    let mut t = [0u64; 8];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let a = d.ascunse;
        let n = [1, a.scoase as u64, (a.scoase > 0) as u64, a.invizibile as u64, (a.invizibile > 0) as u64,
            a.refuzate as u64, (a.refuzate > 0) as u64, d.goluri as u64];
        for k in 0..8 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
