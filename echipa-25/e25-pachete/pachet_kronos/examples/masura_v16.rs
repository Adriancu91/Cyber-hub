//! Unealtă de măsură (plin v16, tabelele de episoade și `<includeonly>`, `../SEMNE.md` §17): `desface --wikitext arhiva >
//! w.jsonl`, apoi `cargo run --release --example masura_v16 -- w.jsonl` → câte rânduri de episod, rezumate, tabele
//! `{{Episode table}}`, apeluri lăsate și bucăți `<includeonly>` scoase / neînchise, cu articolele lor; JSON. Cu
//! `--lasate`: și titlurile articolelor cu apeluri lăsate, pe ieșirea de erori.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let nume = ["articole", "randuri", "articole_randuri", "rezumate", "tabele", "articole_tabele", "lasate",
        "articole_lasate", "includeonly", "articole_includeonly", "includeonly_neinchise", "goluri"];
    let lasate = std::env::args().any(|a| a == "--lasate");
    let mut t = [0u64; 12];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        let e = d.episoade;
        if lasate && e.lasate > 0 {
            if let Some(Json::Text(x)) = v.cheie("title") {
                eprintln!("{} {}", e.lasate, x);
            }
        }
        let n = [1, e.randuri as u64, (e.randuri > 0) as u64, e.rezumate as u64, e.tabele as u64, (e.tabele > 0) as u64,
            e.lasate as u64, (e.lasate > 0) as u64, e.includeonly as u64, (e.includeonly > 0) as u64,
            e.includeonly_neinchise as u64, d.goluri as u64];
        for k in 0..12 {
            t[k] += n[k];
        }
    }
    let p: Vec<String> = nume.iter().zip(t).map(|(n, x)| format!("\"{}\": {}", n, x)).collect();
    println!("{{{}}}", p.join(", "));
}
