//! ```text
//! curia_text <dosar cu <celex>.html> <alese-v1.tsv> <iesire.jsonl> [oprite.txt]
//! ```
//! Rândurile listei în ordine; un fișier lipsă se sare (eșecurile aducerii); `oprite.txt` = CELEX-uri oprite (CC8).
//! Numărătorile pe stderr, ca martorul (`CHEIE N`, în ordinea cheilor, apoi `CUVINTE N`). Cod 0; 1 la eroare.
use curia_text::{document, linii_unix, rand_iesire};
use std::collections::{BTreeMap, HashSet};
use std::io::{BufWriter, Write};

fn moare(m: &str) -> ! {
    eprintln!("curia_text: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.len() < 3 {
        eprintln!("curia_text <dosar> <alese-v1.tsv> <iesire.jsonl> [oprite.txt]");
        std::process::exit(2);
    }
    let mut oprite: HashSet<String> = HashSet::new();
    if a.len() > 3 {
        let t = std::fs::read_to_string(&a[3]).unwrap_or_else(|e| moare(&e.to_string()));
        for l in t.lines() {
            let l = l.trim();
            if !l.is_empty() {
                oprite.insert(l.to_string());
            }
        }
    }
    let lista = std::fs::read_to_string(&a[1]).unwrap_or_else(|e| moare(&e.to_string()));
    let mut o = BufWriter::new(std::fs::File::create(&a[2]).unwrap_or_else(|e| moare(&e.to_string())));
    let mut num: BTreeMap<String, u64> = BTreeMap::new();
    let mut cuv = 0u64;
    for l in lista.lines().skip(1) {
        let c: Vec<&str> = l.split('\t').collect();
        if c.len() < 5 {
            moare(&format!("rând stricat în listă: {}", l));
        }
        let (celex, fel, an) = (c[0], c[1], c[2]);
        let p = format!("{}/{}.html", a[0], celex);
        if !std::path::Path::new(&p).exists() {
            continue;
        }
        if oprite.contains(celex) {
            *num.entry("OPRIT_ROBOTS".into()).or_insert(0) += 1;
            continue;
        }
        let b = std::fs::read(&p).unwrap_or_else(|e| moare(&e.to_string()));
        let t = match String::from_utf8(b) {
            Ok(t) => linii_unix(&t),
            Err(_) => {
                *num.entry("CODARE".into()).or_insert(0) += 1;
                continue;
            }
        };
        match document(&t) {
            Err(m) => *num.entry(m.into()).or_insert(0) += 1,
            Ok((f, text, n, ini)) => {
                if ini {
                    *num.entry("CU_INITIALE".into()).or_insert(0) += 1;
                }
                *num.entry(format!("PASTRAT_{}", f.nume())).or_insert(0) += 1;
                cuv += n;
                writeln!(o, "{}", rand_iesire(celex, fel, an, f, n, &text)).unwrap_or_else(|e| moare(&e.to_string()));
            }
        }
    }
    o.flush().unwrap_or_else(|e| moare(&e.to_string()));
    for (k, v) in &num {
        eprintln!("{} {}", k, v);
    }
    eprintln!("CUVINTE {}", cuv);
}
