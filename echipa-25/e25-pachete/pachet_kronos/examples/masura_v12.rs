//! Unealtă de măsură (plin v12, cele 14 texte necercetate din M-70): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v12 -- w.jsonl` → semnele de notă `<sup>N</sup>` scoase, `<br>` din text scrise ca
//! spațiu, rândurile doar cu imagini scoase din mijlocul paragrafelor; câte articole are fiecare; JSON.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "note_sus", "articole_note_sus", "br_spatii", "articole_br_spatii", "randuri_fisier",
        "articole_randuri_fisier", "goluri"];
    let mut t = [0u64; 8];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let n = [1, d.note_sus as u64, (d.note_sus > 0) as u64, d.br_spatii as u64, (d.br_spatii > 0) as u64,
            d.randuri_fisier as u64, (d.randuri_fisier > 0) as u64, d.goluri as u64];
        for k in 0..8 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
