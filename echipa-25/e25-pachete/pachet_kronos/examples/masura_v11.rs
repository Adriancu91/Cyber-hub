//! Unealtă de măsură (plin v11, cele 47 de texte M-70): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v11 -- w.jsonl` → pictogramele scrise cu textul lor, celulele goale nescrise și
//! rândurile repetate scoase din tabelele fără cap, coloanele scoase din capul scris cu `|`, punctele de după note,
//! golurile; câte articole are fiecare; JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "pictograme", "articole_pictograme", "celule_goale", "articole_celule_goale", "randuri_repetate",
        "articole_randuri_repetate", "coloane_cap_simplu", "articole_coloane_cap_simplu", "puncte_dublate", "articole_puncte_dublate", "goluri"];
    let mut t = [0u64; 12];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let n = [1, d.pictograme as u64, (d.pictograme > 0) as u64, d.celule_goale as u64, (d.celule_goale > 0) as u64,
            d.randuri_repetate as u64, (d.randuri_repetate > 0) as u64, d.coloane_cap_simplu as u64, (d.coloane_cap_simplu > 0) as u64,
            d.puncte_dublate as u64, (d.puncte_dublate > 0) as u64, d.goluri as u64];
        for k in 0..12 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
