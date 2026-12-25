//! Unealtă de măsură (plin v6, nota centrului 25 dec 22:01): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v6 -- w.jsonl [titluri.txt]` → câte repetări a scos fiecare regulă din
//! `plin_repetari` (pe toată arhiva și, dacă e dat, pe titlurile din listă), doar numere, pe ieșire JSON.
use pachet_kronos::json::{self, Json};
use std::collections::HashSet;
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let lista: HashSet<String> = match std::env::args().nth(2) {
        Some(p) => std::fs::read_to_string(p).unwrap().lines().map(String::from).collect(),
        None => HashSet::new(),
    };
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let mut t = [0u64; 8];
    let mut l2 = [0u64; 8];
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        let titlu = match v.cheie("title") { Some(Json::Text(x)) => x.clone(), _ => String::new() };
        let d = pachet_kronos::plin::desface_plin(w);
        let x = d.repetari;
        let n = [1, x.categorii as u64, (x.categorii > 0) as u64, x.lipite as u64, (x.lipite > 0) as u64, x.enumerari as u64,
            (x.enumerari > 0) as u64, (x.categorii + x.lipite + x.enumerari > 0) as u64];
        for k in 0..8 {
            t[k] += n[k];
            if lista.contains(&titlu) {
                l2[k] += n[k];
            }
        }
    }
    let scrie = |a: &[u64; 8]| format!(
        "{{\"articole\": {}, \"categorii_dublate\": {}, \"articole_categorii\": {}, \"bucati_lipite\": {}, \"articole_lipite\": {}, \"elemente_enumerare\": {}, \"articole_enumerare\": {}, \"articole_cu_oricare\": {}}}",
        a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7]);
    println!("{{\"toata_arhiva\": {}, \"lista\": {}}}", scrie(&t), scrie(&l2));
}
