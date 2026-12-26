//! `oameni_fire` (aduna_set 0.5.0; `rafturi/discutii.md` §9e): numără, într-un `fire.jsonl` al programului `discutii`,
//! textele (întrebarea și fiecare răspuns) în care `aduna_set::fel_oameni` găsește date despre un om — aceeași regulă
//! ca opțiunea `--oameni` a lui `aduna_set`. Nu scrie niciun text: doar `oameni.tsv` (id-ul firului, al câtelea text e,
//! 0 = întrebarea, felul) și `numaratori.json`.
//! Folosire: `oameni_fire --fire <fire.jsonl> --iesire <dosar>`.
use aduna_set::{fel_oameni, json, texte_fir};
use std::collections::BTreeMap;
use std::io::Write;

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut fire = None;
    let mut iesire = None;
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--fire" if i + 1 < a.len() => { fire = Some(a[i + 1].clone()); i += 2; }
            "--iesire" if i + 1 < a.len() => { iesire = Some(a[i + 1].clone()); i += 2; }
            x => { eprintln!("nu știu „{}”; folosire: oameni_fire --fire <fire.jsonl> --iesire <dosar>", x); std::process::exit(2); }
        }
    }
    let (fire, iesire) = match (fire, iesire) {
        (Some(f), Some(o)) => (f, o),
        _ => { eprintln!("folosire: oameni_fire --fire <fire.jsonl> --iesire <dosar>"); std::process::exit(2); }
    };
    let t = std::fs::read_to_string(&fire).expect("fire.jsonl");
    std::fs::create_dir_all(&iesire).expect("dosarul de ieșire");
    let mut tsv = std::io::BufWriter::new(std::fs::File::create(format!("{}/oameni.tsv", iesire)).expect("oameni.tsv"));
    let (mut n_fire, mut n_texte, mut stricate) = (0usize, 0usize, 0usize);
    let mut fel: BTreeMap<&str, usize> = BTreeMap::new();
    let mut fire_atinse = 0usize;
    for r in t.lines().filter(|r| !r.trim().is_empty()) {
        let v = match json::citeste(r) { Ok(v) => v, Err(_) => { stricate += 1; continue; } };
        let (id, tx) = match (v.camp("id").and_then(|x| x.sir()), texte_fir(&v)) {
            (Some(id), Some(tx)) => (id, tx),
            _ => { stricate += 1; continue; }
        };
        n_fire += 1;
        let mut atins = false;
        for (k, x) in tx.iter().enumerate() {
            n_texte += 1;
            if let Some(f) = fel_oameni(x) {
                *fel.entry(f).or_insert(0) += 1;
                atins = true;
                writeln!(tsv, "{}\t{}\t{}", id, k, f).unwrap();
            }
        }
        if atins { fire_atinse += 1; }
    }
    tsv.flush().unwrap();
    let mut f = String::from("{");
    for (k, (m, n)) in fel.iter().enumerate() {
        if k > 0 { f.push_str(", "); }
        f.push_str(&format!("\"{}\": {}", m, n));
    }
    f.push('}');
    let total: usize = fel.values().sum();
    let js = format!(
        "{{\n  \"program\": \"oameni_fire (aduna_set 0.5.0)\",\n  \"randuri_stricate\": {},\n  \"fire\": {},\n  \"texte\": {},\n  \"texte_cu_oameni\": {},\n  \"fire_cu_oameni\": {},\n  \"pe_feluri\": {}\n}}\n",
        stricate, n_fire, n_texte, total, fire_atinse, f
    );
    std::fs::write(format!("{}/numaratori.json", iesire), js).expect("numaratori.json");
    if stricate > 0 { std::process::exit(4); }
}
