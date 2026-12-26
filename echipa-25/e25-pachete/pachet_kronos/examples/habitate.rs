//! Unealtă de măsură (plin v8, nota centrului 26 dec 08:40, regresia habitatelor): `desface --wikitext arhiva > w.jsonl`,
//! apoi `cargo run --release --example habitate -- w.jsonl > h.tsv` → pentru fiecare articol cu „habitate naturale”,
//! id, titlu, câte elemente scoase din enumerări (regula 3) și rândul desfăcut cu „habitate naturale:” (tab-uri scoase).
use pachet_kronos::json::{self, Json};
use std::io::{BufRead, Write};
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let mut o = std::io::BufWriter::new(std::io::stdout());
    for l in r.lines() {
        let l = l.unwrap();
        if !l.contains("habitate") {
            continue;
        }
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        if !w.contains("habitate") {
            continue;
        }
        let id = match v.cheie("id") { Some(Json::Text(x)) => x.clone(), _ => String::new() };
        let titlu = match v.cheie("title") { Some(Json::Text(x)) => x.clone(), _ => String::new() };
        let d = pachet_kronos::plin::desface_plin(w);
        let rand = d.text.split('\n').find(|r| r.contains("habitate naturale:")).unwrap_or("").replace('\t', " ");
        writeln!(o, "{}\t{}\t{}\t{}", id, titlu, d.repetari.enumerari, rand).unwrap();
    }
}
