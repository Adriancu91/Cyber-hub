//! `sita_intern --fire fire.jsonl [--verdicte verdicte]... --iesire <dosar>`
//! Scrie `<dosar>/sita.tsv` (id, motiv, cuvinte, cuvinte-jargon, INTERN la cititori) și `<dosar>/numaratori.json`
//! (doar numere: pe toate firele și pe cele `INTERN`). Nu schimbă și nu copiază niciun text.
use sita_intern::{json, judeca, rand_verdict, Cititor, Motiv};
use std::collections::HashMap;
use std::io::{BufRead, BufReader, Write};

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut fire = None;
    let mut verdicte = Vec::new();
    let mut iesire = None;
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--fire" => { fire = a.get(i + 1).cloned(); i += 2; }
            "--verdicte" => { if let Some(v) = a.get(i + 1) { verdicte.push(v.clone()); } i += 2; }
            "--iesire" => { iesire = a.get(i + 1).cloned(); i += 2; }
            _ => { eprintln!("argument necunoscut: {}", a[i]); std::process::exit(2); }
        }
    }
    let (fire, iesire) = match (fire, iesire) {
        (Some(f), Some(o)) => (f, o),
        _ => { eprintln!("folosire: sita_intern --fire fire.jsonl [--verdicte f]... --iesire dosar"); std::process::exit(2); }
    };
    // verdictele cititorilor: ultimul rând pentru un id câștigă (o recitire îl înlocuiește pe cel vechi)
    let mut cit: HashMap<String, (Cititor, bool)> = HashMap::new();
    let mut randuri_verdict = 0usize;
    for v in &verdicte {
        let f = std::fs::File::open(v).unwrap_or_else(|e| { eprintln!("{}: {}", v, e); std::process::exit(1) });
        for r in BufReader::new(f).lines() {
            let r = r.expect("citire verdicte");
            if let Some((id, c, intern)) = rand_verdict(&r) { cit.insert(id, (c, intern)); randuri_verdict += 1; }
        }
    }
    std::fs::create_dir_all(&iesire).expect("dosarul de iesire");
    let mut tsv = std::io::BufWriter::new(std::fs::File::create(format!("{}/sita.tsv", iesire)).expect("sita.tsv"));
    let n = Motiv::TOATE.len();
    let (mut tot_f, mut tot_c, mut int_f, mut int_c) = (vec![0usize; n], vec![0usize; n], vec![0usize; n], vec![0usize; n]);
    let mut stricate = 0usize;
    let f = std::fs::File::open(&fire).unwrap_or_else(|e| { eprintln!("{}: {}", fire, e); std::process::exit(1) });
    for r in BufReader::new(f).lines() {
        let r = r.expect("citire fire");
        if r.trim().is_empty() { continue; }
        let fir = match json::fir_din(&r) { Ok(x) => x, Err(_) => { stricate += 1; continue; } };
        let c = cit.get(&fir.id).copied();
        let j = judeca(&fir, c.map(|x| x.0));
        let k = Motiv::TOATE.iter().position(|m| *m == j.motiv).unwrap();
        let intern = c.map(|x| x.1).unwrap_or(false);
        tot_f[k] += 1; tot_c[k] += j.cuvinte;
        if intern { int_f[k] += 1; int_c[k] += j.cuvinte; }
        writeln!(tsv, "{}\t{}\t{}\t{}\t{}", fir.id, j.motiv.nume(), j.cuvinte, j.jargon, if intern { "INTERN" } else { "-" }).unwrap();
    }
    tsv.flush().unwrap();
    let parte = |f: &Vec<usize>, c: &Vec<usize>| -> String {
        let mut s = String::from("{");
        for (k, m) in Motiv::TOATE.iter().enumerate() {
            if k > 0 { s.push_str(", "); }
            s.push_str(&format!("\"{}\": {{\"fire\": {}, \"cuvinte\": {}}}", m.nume(), f[k], c[k]));
        }
        s.push('}');
        s
    };
    let js = format!(
        "{{\n  \"program\": \"sita_intern 0.1.0\",\n  \"randuri_verdict_citite\": {},\n  \"randuri_fire_stricate\": {},\n  \"toate\": {},\n  \"intern\": {}\n}}\n",
        randuri_verdict, stricate, parte(&tot_f, &tot_c), parte(&int_f, &int_c));
    std::fs::write(format!("{}/numaratori.json", iesire), js).expect("numaratori.json");
}
