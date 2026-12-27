//! Unealtă de lucru (plin v17, `../SEMNE.md` §18): `desface --wikitext` (JSONL) pe intrare → rândurile desfacerii pline,
//! ca `desface --plin` (aceeași formă), pe ieșire. Pentru probe pe o parte din arhivă.
//! `cargo run --release --example plin_jsonl -- w.jsonl > plin.jsonl`
use pachet_kronos::json::{self, Json};
use std::io::{BufRead, Write};
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let mut o = std::io::BufWriter::new(std::io::stdout());
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let (Some(Json::Text(id)), Some(Json::Text(t)), Some(Json::Text(w))) = (v.cheie("id"), v.cheie("title"), v.cheie("text")) else { continue };
        let d = pachet_kronos::plin::desface_plin(w);
        o.write_all(pachet_kronos::plin::rand_jsonl_plin(id, t, &d).as_bytes()).unwrap();
    }
}
