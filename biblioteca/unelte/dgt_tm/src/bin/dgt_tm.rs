//! ```text
//! dgt_tm <dosar-iesire> [--ferit docs.jsonl] <dosar_tmx_1> [<dosar_tmx_2> ...]
//! ```
//! Fiecare dosar = o arhivă `Vol_2012_N.zip` desfăcută; fișierele `.tmx` în ordinea numelui. `--ferit`: `docs.jsonl` al
//! raftului DGT-Acquis (paragrafele lui nu se mai iau, TM7). Ieșirea: `texte.jsonl`, `numaratori.json`. Cod 0; 1 la eroare.
use dgt_tm::{cuvinte, de_scos, din_utf16le, json, persoane, rand_iesire, segmente_ro, virgula, Numar};
use std::collections::HashSet;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn moare(m: &str) -> ! {
    eprintln!("dgt_tm: {}", m);
    std::process::exit(1)
}

fn main() {
    let mut a: Vec<String> = std::env::args().skip(1).collect();
    if a.len() < 2 {
        eprintln!("dgt_tm <dosar-iesire> [--ferit docs.jsonl] <dosar_tmx> ...");
        std::process::exit(2);
    }
    let ies = a.remove(0);
    let mut ferit: HashSet<String> = HashSet::new();
    if a.first().map(|x| x == "--ferit").unwrap_or(false) {
        a.remove(0);
        let f = std::fs::File::open(a.remove(0)).unwrap_or_else(|e| moare(&e.to_string()));
        for l in BufReader::new(f).lines() {
            let l = l.unwrap_or_else(|e| moare(&e.to_string()));
            let v = json::citeste(&l).unwrap_or_else(|e| moare(e));
            let t = v.camp("text").and_then(|x| x.sir()).unwrap_or_else(|| moare("docs.jsonl fără text"));
            for p in t.split('\n') {
                ferit.insert(virgula(p.trim_matches(dgt_tm::alb)));
            }
        }
    }
    std::fs::create_dir_all(&ies).unwrap_or_else(|e| moare(&e.to_string()));
    let mut o = BufWriter::new(std::fs::File::create(format!("{}/texte.jsonl", ies)).unwrap_or_else(|e| moare(&e.to_string())));
    let mut n = Numar::default();
    let mut vazute: HashSet<String> = HashSet::new();
    for d in &a {
        let vol = std::path::Path::new(d.trim_end_matches('/')).file_name().and_then(|x| x.to_str()).unwrap_or("").to_string();
        let mut nume: Vec<String> = std::fs::read_dir(d)
            .unwrap_or_else(|e| moare(&format!("{}: {}", d, e)))
            .filter_map(|e| e.ok().and_then(|e| e.file_name().into_string().ok()))
            .filter(|x| x.ends_with(".tmx"))
            .collect();
        nume.sort();
        for f in nume {
            n.adauga("acte", 1);
            let b = std::fs::read(format!("{}/{}", d, f)).unwrap_or_else(|e| moare(&e.to_string()));
            let t = din_utf16le(&b).unwrap_or_else(|| moare(&format!("{}: nu e UTF-16LE", f)));
            let segs = segmente_ro(&t);
            if segs.is_empty() {
                continue;
            }
            let w: u64 = segs.iter().map(|s| cuvinte(s)).sum();
            n.adauga("acte_cu_ro", 1);
            n.adauga("seg_ro", segs.len() as u64);
            n.adauga("cuv_ro", w);
            if f.contains("R(") {
                n.adauga("TM3_acte_indreptare", 1);
                n.adauga("TM3_cuv", w);
                continue;
            }
            if persoane(&segs).is_some() {
                n.adauga("TM8_acte_persoane", 1);
                n.adauga("TM8_cuv", w);
                continue;
            }
            let mut bune: Vec<String> = Vec::new();
            for s in segs {
                if de_scos(&s) {
                    n.adauga("TM4_seg", 1);
                } else if ferit.contains(&s) {
                    n.adauga("TM7_seg_ferite", 1);
                    n.adauga("TM7_cuv", cuvinte(&s));
                } else if vazute.contains(&s) {
                    n.adauga("TM5_seg_dubluri", 1);
                    n.adauga("TM5_cuv", cuvinte(&s));
                } else {
                    vazute.insert(s.clone());
                    bune.push(s);
                }
            }
            let w: u64 = bune.iter().map(|s| cuvinte(s)).sum();
            if w < 50 {
                n.adauga("TM6_acte_scurte", 1);
                n.adauga("TM6_cuv", w);
                continue;
            }
            n.adauga("acte_raft", 1);
            n.adauga("cuv_raft", w);
            writeln!(o, "{}", rand_iesire(&f[..f.len() - 4], &vol, w, &bune.join("\n"))).unwrap_or_else(|e| moare(&e.to_string()));
        }
    }
    o.flush().unwrap_or_else(|e| moare(&e.to_string()));
    let j = n.json();
    std::fs::write(format!("{}/numaratori.json", ies), format!("{}\n", j)).unwrap_or_else(|e| moare(&e.to_string()));
    println!("{}", j);
}
