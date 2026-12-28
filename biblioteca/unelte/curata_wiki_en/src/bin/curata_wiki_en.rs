//! ```text
//! curata_wiki_en <plin.jsonl> <wikitext.jsonl> <we8_sabloane.txt> <dosar-iesire>
//! ```
//! Ieșirea: `texte.jsonl` (`id`, `title`, `cuvinte`, `text`, în ordinea arhivei) și `numaratori.json`. Cod 0; 1 la eroare.
use curata_wiki_en::{cuvinte, curata, json, rand_iesire, Numar};
use std::collections::HashSet;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn moare(m: &str) -> ! {
    eprintln!("curata_wiki_en: {}", m);
    std::process::exit(1)
}

fn deschide(c: &str) -> BufReader<std::fs::File> {
    BufReader::new(std::fs::File::open(c).unwrap_or_else(|e| moare(&format!("{}: {}", c, e))))
}

fn camp(v: &json::Val, k: &str) -> String {
    v.camp(k).and_then(|x| x.sir()).map(String::from).unwrap_or_else(|| moare(&format!("lipsește câmpul {}", k)))
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.len() != 4 {
        eprintln!("curata_wiki_en <plin.jsonl> <wikitext.jsonl> <we8_sabloane.txt> <dosar-iesire>");
        std::process::exit(2);
    }
    let we8: Vec<String> = std::fs::read_to_string(&a[2])
        .unwrap_or_else(|e| moare(&e.to_string()))
        .split('\n')
        .filter(|r| !r.is_empty())
        .map(String::from)
        .collect();
    std::fs::create_dir_all(&a[3]).unwrap_or_else(|e| moare(&e.to_string()));
    let mut out = BufWriter::new(std::fs::File::create(format!("{}/texte.jsonl", a[3])).unwrap_or_else(|e| moare(&e.to_string())));
    let mut n = Numar::default();
    let mut vazute: HashSet<String> = HashSet::new();
    let mut wt_l = deschide(&a[1]).lines();
    for lp in deschide(&a[0]).lines() {
        let lp = lp.unwrap_or_else(|e| moare(&e.to_string()));
        let lw = match wt_l.next() {
            Some(x) => x.unwrap_or_else(|e| moare(&e.to_string())),
            None => break,
        };
        let p = json::citeste(&lp).unwrap_or_else(|e| moare(e));
        let w = json::citeste(&lw).unwrap_or_else(|e| moare(e));
        let (id, idw) = (camp(&p, "id"), camp(&w, "id"));
        if id != idw {
            moare(&format!("id-uri diferite: {} {}", id, idw));
        }
        let (titlu, text, wt) = (camp(&p, "title"), camp(&p, "text"), camp(&w, "text"));
        n.citite += 1;
        n.cuvinte_intrare += cuvinte(&text);
        if let Ok(t) = curata(&titlu, &text, &wt, &we8, &mut n) {
            if vazute.contains(&t) {
                n.we7 += 1;
                continue;
            }
            let k = cuvinte(&t);
            n.texte_raft += 1;
            n.cuvinte_raft += k;
            writeln!(out, "{}", rand_iesire(&id, &titlu, k, &t)).unwrap_or_else(|e| moare(&e.to_string()));
            vazute.insert(t);
        }
    }
    out.flush().unwrap_or_else(|e| moare(&e.to_string()));
    let j = n.json();
    std::fs::write(format!("{}/numaratori.json", a[3]), format!("{}\n", j)).unwrap_or_else(|e| moare(&e.to_string()));
    println!("{}", j);
}
