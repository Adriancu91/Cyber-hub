//! `numara_domenii --rafturi rafturi.tsv --domenii domenii_c219.tsv --articole articole.jsonl --w2 w2_id_titlu.tsv`
//!   [--categorii categorii.jsonl --calitate calitate.txt]  (0.2.0: semnul de calitate, regula 6; o categorie pe rând)
//!   [--proba-saminta S --proba-n 30 --proba-grup D04-…:ciot --proba-grup D08-… --proba-iesire <dosar>]
//!   (0.3.0: proba la întâmplare, regula 7: `<dosar>/proba_ids.tsv` fără text, pentru hub; `<dosar>/proba.jsonl` cu text, rămâne pe TUF)
//! → `numaratori.json` pe ieșire (doar numere). Regulile: `src/lib.rs`.
use numara_domenii::{are_calitate, grup, Proba, citeste_domenii, cuvinte, id_si_categorii, id_si_text, loc, nume_domenii, rand_raft, RandRaft, Socoteala};
use std::collections::{HashMap, HashSet};
use std::fs;
use std::io::{BufRead, BufReader, Write};

fn arg(a: &[String], n: &str) -> String {
    a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()).unwrap_or_else(|| {
        eprintln!("lipsește {n}; folosire: numara_domenii --rafturi <f> --domenii <f> --articole <f> --w2 <f>");
        std::process::exit(2)
    })
}

fn arg_opt(a: &[String], n: &str) -> Option<String> { a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()) }

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let dom = citeste_domenii(&fs::read_to_string(arg(&a, "--domenii")).expect("fișierul de domenii"));
    let nume = nume_domenii(&dom);
    let mut rafturi: HashMap<String, RandRaft> = HashMap::new();
    for l in BufReader::new(fs::File::open(arg(&a, "--rafturi")).expect("rafturi.tsv")).lines() {
        let l = l.expect("rafturi.tsv: citire");
        if let Some(r) = rand_raft(&l) { rafturi.insert(r.id.clone(), r); }
    }
    let mut w2: HashSet<String> = HashSet::new();
    for l in BufReader::new(fs::File::open(arg(&a, "--w2")).expect("w2_id_titlu.tsv")).lines() {
        let l = l.expect("w2: citire");
        if let Some(id) = l.split('\t').next() { if !id.is_empty() { w2.insert(id.to_string()); } }
    }
    let mut calitate: HashSet<String> = HashSet::new();
    let mut lista_calitate: Vec<String> = Vec::new();
    let mut cu_categorii = 0u64;
    if let (Some(fc), Some(fl)) = (arg_opt(&a, "--categorii"), arg_opt(&a, "--calitate")) {
        lista_calitate = fs::read_to_string(fl).expect("lista de calitate").lines().map(|x| x.trim().to_string()).filter(|x| !x.is_empty()).collect();
        for l in BufReader::new(fs::File::open(fc).expect("categorii.jsonl")).lines() {
            let l = l.expect("categorii.jsonl: citire");
            if let Some((id, cat)) = id_si_categorii(&l) { cu_categorii += 1; if are_calitate(&cat, &lista_calitate) { calitate.insert(id); } }
        }
    }
    let saminta = arg_opt(&a, "--proba-saminta");
    let mut proba = saminta.as_ref().map(|_| {
        let n: usize = arg(&a, "--proba-n").parse().expect("--proba-n: un număr");
        let mut g = Vec::new();
        for (i, x) in a.iter().enumerate() {
            if x == "--proba-grup" {
                let spec = a.get(i + 1).expect("--proba-grup fără valoare");
                g.push(grup(spec, &nume).unwrap_or_else(|| { eprintln!("grup necunoscut: {spec}"); std::process::exit(2) }));
            }
        }
        if g.is_empty() { eprintln!("--proba-saminta cere cel puțin un --proba-grup"); std::process::exit(2) }
        Proba::noua(n, g)
    });
    let mut s = Socoteala::noua(&nume);
    for l in BufReader::new(fs::File::open(arg(&a, "--articole")).expect("articole.jsonl")).lines() {
        let l = l.expect("articole.jsonl: citire");
        if l.trim().is_empty() { continue; }
        s.citite += 1;
        let Some((id, text)) = id_si_text(&l) else { s.randuri_stricate += 1; continue };
        let Some(r) = rafturi.get(&id) else { s.fara_rand_raft += 1; continue };
        let lc = loc(r, text.chars().count(), &dom, &nume);
        let (cuv, iw, cal) = (cuvinte(&text), w2.contains(&id), calitate.contains(&id));
        if let (Some(p), Some(sm)) = (proba.as_mut(), saminta.as_ref()) { p.pune(sm, &lc, &id, &text, cuv, iw, cal); }
        s.pune(&lc, cuv, iw, cal);
    }
    let antet = format!("  \"format\": \"numara_domenii\",\n  \"versiune\": \"{}\",\n  \"randuri_rafturi\": {},\n  \"randuri_w2\": {},\n  \"reguli_domenii\": {},\n  \"randuri_categorii\": {},\n  \"categorii_calitate\": {},\n  \"articole_cu_semn_calitate\": {},\n",
        env!("CARGO_PKG_VERSION"), rafturi.len(), w2.len(), dom.len(), cu_categorii, lista_calitate.len(), calitate.len());
    if let (Some(p), Some(sm)) = (proba.as_ref(), saminta.as_ref()) {
        let d = std::path::PathBuf::from(arg(&a, "--proba-iesire"));
        fs::create_dir_all(&d).expect("dosarul probei");
        fs::write(d.join("proba_ids.tsv"), p.tsv(sm)).expect("proba_ids.tsv");
        fs::write(d.join("proba.jsonl"), p.jsonl()).expect("proba.jsonl");
    }
    std::io::stdout().lock().write_all(s.json(&nume, &antet).as_bytes()).expect("scriere");
}
