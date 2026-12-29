//! ```text
//! felii_cantar --intrare F --raft NUME --octeti N [--parti P] [--camp text] [--busola] --iesire DOSAR
//! ```
//! `F` = `.jsonl` (un obiect JSON pe rând, textul în câmpul `--camp`, implicit `text`) sau `.txt` (texte despărțite de
//! `\n<|endoftext|>\n`, ca `antrenare.txt` din `wiki_nou`). Scrie `DOSAR/NUME.jsonl` (toate feliile, cu `parte`) și
//! `DOSAR/NUME.numaratori.json`. Un rând JSON stricat oprește totul, fără nimic scris; un rând fără câmp se numără.
//! Regulile: `felii_cantar` (lib.rs), FC1–FC4.
use felii_cantar::*;
use std::io::Write;

fn arg(a: &[String], k: &str) -> Option<String> {
    a.iter().position(|x| x == k).and_then(|i| a.get(i + 1).cloned())
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (Some(intrare), Some(raft), Some(oct), Some(iesire)) =
        (arg(&a, "--intrare"), arg(&a, "--raft"), arg(&a, "--octeti"), arg(&a, "--iesire"))
    else {
        eprintln!("folosire: felii_cantar --intrare F --raft NUME --octeti N [--parti P] [--camp text] [--busola] --iesire DOSAR");
        std::process::exit(2);
    };
    let octeti: usize = oct.replace('.', "").parse().expect("--octeti");
    let parti: usize = arg(&a, "--parti").map(|x| x.parse().expect("--parti")).unwrap_or(1);
    let camp = arg(&a, "--camp").unwrap_or_else(|| "text".into());
    let busola = a.iter().any(|x| x == "--busola");
    let date = std::fs::read_to_string(&intrare).expect("intrarea nu se citește (UTF-8?)");
    let mut sir: Vec<String> = Vec::new();
    let mut fara_camp = 0usize;
    let texte: Vec<&str>;
    if intrare.ends_with(".txt") {
        texte = date.split("\n<|endoftext|>\n").collect();
    } else {
        for (k, r) in date.split('\n').enumerate() {
            if r.trim().is_empty() {
                continue;
            }
            let v = json::citeste(r).unwrap_or_else(|e| {
                eprintln!("rândul {}: JSON stricat ({})", k + 1, e);
                std::process::exit(1)
            });
            match v.camp(&camp).and_then(|x| x.sir()) {
                Some(t) => sir.push(t.into()),
                None => fara_camp += 1,
            }
        }
        texte = sir.iter().map(|s| s.as_str()).collect();
    }
    let (b, n) = felii(&texte, octeti, parti, busola);
    std::fs::create_dir_all(&iesire).expect("dosarul de ieșire");
    let mut o = std::io::BufWriter::new(std::fs::File::create(format!("{}/{}.jsonl", iesire, raft)).unwrap());
    for x in b.iter() {
        o.write_all(rand(&raft, x).as_bytes()).unwrap();
    }
    o.flush().unwrap();
    let mut j = numaratori_json(&raft, octeti, busola, &n);
    j.truncate(j.len() - 2);
    j.push_str(&format!(", \"fara_camp\": {}}}\n", fara_camp));
    std::fs::write(format!("{}/{}.numaratori.json", iesire, raft), j).unwrap();
}
