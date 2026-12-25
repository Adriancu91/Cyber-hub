//! ```text
//! curata_mic <carti|calatorii|stiri> --xml <arhiva.xml | -> --plin <plin.jsonl> --wikitext <wt.jsonl> --iesire <dosar>
//! ```
//! - `--xml`: arhiva desfăcută (`bzcat …-pages-articles-multistream.xml.bz2`), doar pentru data ultimei revizii; `-` = intrarea standard.
//! - `--plin`: ieșirea lui `desface --plin --formule latex <arhiva>` (`pachet_kronos`).
//! - `--wikitext`: ieșirea lui `desface --wikitext <arhiva>` (aceleași id-uri).
//! Ieșirea: `curat.jsonl` (`id`, `title`, `text`, în ordinea arhivei), `afara.tsv` (id și motiv, fără text),
//! `numaratori.json` (doar numere). Cod 0; 1 la o eroare de citire.
use curata_mic::{json, judeca, Numar, Pagina, Proiect, Revizii};
use std::collections::{BTreeMap, HashMap, HashSet};
use std::io::{BufRead, BufReader, BufWriter, Write};

fn moare(m: &str) -> ! {
    eprintln!("curata_mic: {}", m);
    std::process::exit(1)
}

fn deschide(c: &str) -> Box<dyn BufRead> {
    if c == "-" {
        return Box::new(BufReader::new(std::io::stdin()));
    }
    match std::fs::File::open(c) {
        Ok(f) => Box::new(BufReader::new(f)),
        Err(e) => moare(&format!("{}: {}", c, e)),
    }
}

fn camp<'a>(v: &'a json::Val, k: &str) -> &'a str {
    v.camp(k).and_then(|x| x.sir()).unwrap_or_else(|| moare(&format!("lipsește câmpul {}", k)))
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let p = a.first().and_then(|x| Proiect::din(x)).unwrap_or_else(|| {
        eprintln!("curata_mic <carti|calatorii|stiri> --xml <arhiva.xml|-> --plin <plin.jsonl> --wikitext <wt.jsonl> --iesire <dosar>");
        std::process::exit(2)
    });
    let arg = |k: &str| -> String {
        a.iter().position(|x| x == k).and_then(|i| a.get(i + 1)).cloned().unwrap_or_else(|| moare(&format!("lipsește {}", k)))
    };
    let (xml, plin, wtf, ies) = (arg("--xml"), arg("--plin"), arg("--wikitext"), arg("--iesire"));
    let mut rev = Revizii::nou();
    for l in deschide(&xml).lines() {
        rev.rand(&l.unwrap_or_else(|e| moare(&e.to_string())));
    }
    let mut wt: HashMap<String, String> = HashMap::new();
    for l in deschide(&wtf).lines() {
        let l = l.unwrap_or_else(|e| moare(&e.to_string()));
        let v = json::citeste(&l).unwrap_or_else(|e| moare(e));
        wt.insert(camp(&v, "id").to_string(), camp(&v, "text").to_string());
    }
    std::fs::create_dir_all(&ies).unwrap_or_else(|e| moare(&e.to_string()));
    let fis = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", ies, n)).unwrap_or_else(|e| moare(&e.to_string())));
    let (mut oc, mut oa) = (fis("curat.jsonl"), fis("afara.tsv"));
    let mut n = Numar::new();
    let mut afara: BTreeMap<&'static str, u64> = BTreeMap::new();
    let mut vazut: HashSet<String> = HashSet::new();
    let (mut pagini, mut intrate, mut octeti, mut cuvinte) = (0u64, 0u64, 0u64, 0u64);
    for l in deschide(&plin).lines() {
        let l = l.unwrap_or_else(|e| moare(&e.to_string()));
        let v = json::citeste(&l).unwrap_or_else(|e| moare(e));
        let (id, titlu, text) = (camp(&v, "id"), camp(&v, "title"), camp(&v, "text"));
        pagini += 1;
        let w = wt.get(id).unwrap_or_else(|| moare(&format!("id {} lipsește din --wikitext", id)));
        let g = Pagina { id, titlu, text, wt: w, revizie: rev.date.get(id).map(|s| s.as_str()).unwrap_or("") };
        let mut n2 = Numar::new();
        let r = judeca(p, &g, &mut n2).and_then(|t| if vazut.contains(&t) { Err("DUBLURA") } else { Ok(t) });
        match r {
            Ok(t) => {
                for (k, x) in n2 {
                    *n.entry(k).or_insert(0) += x;
                }
                let mut o = String::from("{\"id\": ");
                json::scrie_sir(&mut o, id);
                o.push_str(", \"title\": ");
                json::scrie_sir(&mut o, titlu);
                o.push_str(", \"text\": ");
                json::scrie_sir(&mut o, &t);
                o.push_str("}\n");
                oc.write_all(o.as_bytes()).unwrap_or_else(|e| moare(&e.to_string()));
                intrate += 1;
                octeti += t.len() as u64;
                cuvinte += t.split_whitespace().count() as u64;
                vazut.insert(t);
            }
            Err(m) => {
                // `gaura_byline` se numără și la știrile care ies mai târziu (ca la martor)
                if let Some(x) = n2.get("gaura_byline") {
                    *n.entry("gaura_byline").or_insert(0) += x;
                }
                *afara.entry(m).or_insert(0) += 1;
                writeln!(oa, "{}\t{}", id, m).unwrap_or_else(|e| moare(&e.to_string()));
            }
        }
    }
    oc.flush().unwrap();
    oa.flush().unwrap();
    let harta = |m: &BTreeMap<&'static str, u64>| -> String {
        let v: Vec<String> = m.iter().map(|(k, x)| format!("\"{}\": {}", k, x)).collect();
        format!("{{{}}}", v.join(", "))
    };
    let mut o = fis("numaratori.json");
    writeln!(
        o,
        "{{\"proiect\": \"{}\", \"pagini\": {}, \"intrate\": {}, \"octeti\": {}, \"cuvinte\": {}, \"afara\": {}, \"curatare\": {}}}",
        a[0], pagini, intrate, octeti, cuvinte, harta(&afara), harta(&n)
    )
    .unwrap();
    eprintln!("{}: {} pagini, {} intrate, {} octeți, {} cuvinte", a[0], pagini, intrate, octeti, cuvinte);
}
