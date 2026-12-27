//! `crowell_text desface --radacina <arhiva/lm> --iesire <dosar> <capitol>…` (de ex. `pr/a n1/b`):
//!   ia `<radacina>/lm/<capitol>.rbtex`, scoate `<% … %>`, desface `__incl(cale)` și scrie `<dosar>/<dir>_<nume>.tex`.
//!   Căutarea: `../../share/x/y` → `<radacina>/share/x/y.tex`; altfel `<radacina>/share/*/<cale>.tex` (o singură
//!   potrivire; zero = lipsă, două = „doua”, amândouă numărate și lăsate afară). Pe ieșire: numărătorile.
//! `crowell_text proba --pdf <text.txt> --texte <texte.jsonl> --samanta S [--n 30] [--min-cuvinte 40] [--ngram 6]
//!   [--citire <fisier>]`: paragrafele (despărțite de un rând gol) cu cel puțin `min` cuvinte în afara formulelor,
//!   `n` trase la întâmplare, fiecare cu acoperirea față de PDF și martorul negativ (cuvintele în ordine inversă).
//!   `--citire` scrie paragrafele trase, pentru citit (în afara hub-ului: e textul cărții).
use crowell_text::{acoperire, cuvinte, desface, ngrame, trage, Gasire, Numar, ADANCIME};
use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};

fn arg(a: &[String], k: &str) -> Option<String> {
    a.iter().position(|x| x == k).and_then(|i| a.get(i + 1).cloned())
}

fn cauta(rad: &Path, cale: &str) -> Gasire {
    if let Some(r) = cale.strip_prefix("../../share/") {
        return match fs::read(rad.join("share").join(format!("{}.tex", r))) {
            Ok(b) => Gasire::Text(String::from_utf8_lossy(&b).into_owned()),
            Err(_) => Gasire::Lipsa,
        };
    }
    let mut gasite: Vec<PathBuf> = Vec::new();
    if let Ok(d) = fs::read_dir(rad.join("share")) {
        let mut dirs: Vec<PathBuf> = d.filter_map(|e| e.ok().map(|e| e.path())).filter(|p| p.is_dir()).collect();
        dirs.sort();
        for p in dirs {
            let f = p.join(format!("{}.tex", cale));
            if f.is_file() { gasite.push(f); }
        }
    }
    match gasite.len() {
        0 => Gasire::Lipsa,
        1 => Gasire::Text(String::from_utf8_lossy(&fs::read(&gasite[0]).unwrap_or_default()).into_owned()),
        _ => Gasire::Doua,
    }
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    match a.first().map(|s| s.as_str()) {
        Some("desface") => desface_cmd(&a[1..]),
        Some("proba") => proba_cmd(&a[1..]),
        _ => { eprintln!("folosire: crowell_text desface|proba …"); std::process::exit(2); }
    }
}

fn desface_cmd(a: &[String]) {
    let rad = PathBuf::from(arg(a, "--radacina").unwrap_or_else(|| { eprintln!("lipsește --radacina"); std::process::exit(2) }));
    let ies = PathBuf::from(arg(a, "--iesire").unwrap_or_else(|| { eprintln!("lipsește --iesire"); std::process::exit(2) }));
    fs::create_dir_all(&ies).expect("dosarul de ieșire");
    let mut cap = Vec::new();
    let mut i = 0;
    while i < a.len() {
        if a[i] == "--radacina" || a[i] == "--iesire" { i += 2; continue; }
        cap.push(a[i].clone());
        i += 1;
    }
    let mut tot = Numar::default();
    let mut absente = 0u32;
    for c in &cap {
        let f = rad.join("lm").join(format!("{}.rbtex", c));
        let Ok(b) = fs::read(&f) else { absente += 1; println!("{}\tABSENT", c); continue; };
        let t = String::from_utf8_lossy(&b);
        let (o, n) = desface(&t, &mut |x| cauta(&rad, x), ADANCIME);
        let nume = c.replace('/', "_");
        fs::write(ies.join(format!("{}.tex", nume)), o.as_bytes()).expect("scriere");
        println!("{}\teruby {}\tincluse {}\tlipsa {}\tdoua {}\tprea_adanc {}", c, n.blocuri_eruby, n.incluse, n.lipsa, n.doua, n.prea_adanc);
        tot.blocuri_eruby += n.blocuri_eruby; tot.incluse += n.incluse; tot.lipsa += n.lipsa; tot.doua += n.doua; tot.prea_adanc += n.prea_adanc;
    }
    println!("{{\"capitole\":{},\"absente\":{},\"blocuri_eruby\":{},\"incluse\":{},\"lipsa\":{},\"doua\":{},\"prea_adanc\":{}}}",
        cap.len() as u32 - absente, absente, tot.blocuri_eruby, tot.incluse, tot.lipsa, tot.doua, tot.prea_adanc);
}

fn proba_cmd(a: &[String]) {
    let pdf = arg(a, "--pdf").expect("--pdf");
    let texte = arg(a, "--texte").expect("--texte");
    let sam: u64 = arg(a, "--samanta").and_then(|x| x.parse().ok()).expect("--samanta");
    let n: usize = arg(a, "--n").and_then(|x| x.parse().ok()).unwrap_or(30);
    let min: usize = arg(a, "--min-cuvinte").and_then(|x| x.parse().ok()).unwrap_or(40);
    let ng: usize = arg(a, "--ngram").and_then(|x| x.parse().ok()).unwrap_or(6);
    let pt = String::from_utf8_lossy(&fs::read(&pdf).expect("pdf")).into_owned();
    let pw = cuvinte(&pt, false);
    let set = ngrame(&pw, ng);
    let mut par: Vec<(String, usize, String, Vec<String>)> = Vec::new();
    let jt = fs::read_to_string(&texte).expect("texte.jsonl");
    for r in jt.lines().filter(|r| !r.trim().is_empty()) {
        let v = aduna_set::json::citeste(r).expect("json");
        let id = v.camp("id").and_then(|x| x.sir()).unwrap_or("").to_string();
        let t = v.camp("text").and_then(|x| x.sir()).unwrap_or("");
        for (k, p) in t.split("\n\n").enumerate() {
            let w = cuvinte(p, true);
            if w.len() >= min { par.push((id.clone(), k, p.to_string(), w)); }
        }
    }
    println!("cuvinte_pdf {}\tngrame_pdf {}\tparagrafe_in_tragere {}", pw.len(), set.len(), par.len());
    let ales = trage(par.len(), n, sam);
    let mut cit = arg(a, "--citire").map(|f| fs::File::create(f).expect("citire"));
    let (mut peste90, mut intre, mut sub50) = (0, 0, 0);
    for (nr, &i) in ales.iter().enumerate() {
        let (id, k, p, w) = &par[i];
        let (g, t) = acoperire(w, &set, ng);
        let mut inv = w.clone();
        inv.reverse();
        let (gi, ti) = acoperire(&inv, &set, ng);
        let pc = if t > 0 { 100.0 * g as f64 / t as f64 } else { 0.0 };
        let pci = if ti > 0 { 100.0 * gi as f64 / ti as f64 } else { 0.0 };
        if pc >= 90.0 { peste90 += 1 } else if pc >= 50.0 { intre += 1 } else { sub50 += 1 }
        println!("{:2}\t{}\t#{}\tcuvinte {}\tacoperire {:.1} %\tinvers {:.1} %", nr + 1, id, k, w.len(), pc, pci);
        if let Some(f) = cit.as_mut() {
            writeln!(f, "=== {} · {} #{} · {} cuvinte · acoperire {:.1} %\n{}\n", nr + 1, id, k, w.len(), pc, p).ok();
        }
    }
    println!("{{\"trase\":{},\"peste_90\":{},\"intre_50_90\":{},\"sub_50\":{},\"samanta\":{},\"ngram\":{},\"min_cuvinte\":{}}}",
        ales.len(), peste90, intre, sub50, sam, ng, min);
}
