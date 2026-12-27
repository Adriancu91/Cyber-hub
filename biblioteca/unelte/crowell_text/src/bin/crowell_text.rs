//! `crowell_text desface --radacina <arhiva/lm> --iesire <dosar> <capitol>…` (de ex. `pr/a n1/b`):
//!   ia `<radacina>/lm/<capitol>.rbtex`, scoate `<% … %>`, desface `__incl(cale)` și scrie `<dosar>/<dir>_<nume>.tex`.
//!   Căutarea: `../../share/x/y` → `<radacina>/share/x/y.tex`; altfel `<radacina>/share/*/<cale>.tex` (o singură
//!   potrivire; zero = lipsă, două = „doua”, amândouă numărate și lăsate afară). Pe ieșire: numărătorile.
//! `crowell_text carte --radacina <arhiva/lm> --iesire <dosar> [--carte lm] [--definitii lm.m4,lmseries.m4] <capitol>…` (0.2.0, C1):
//!   la fel, dar întâi m4 cu definițiile cărții (implicit `lm.m4` și `lmseries.m4`, citite din `<radacina>`): condițiile
//!   `m4_ifelse` alese pentru „Light and Matter”, `__incl` desfăcut în ordinea lui m4; apoi blocurile `<% … %>` scoase.
//! `crowell_text fara-semn --texte <texte.jsonl din latex_text> --iesire <dosar>` (0.2.0, C6b): paragrafele cu semnul
//!   trimiterii lipsă ies; scrie `<dosar>/texte.jsonl` (aceleași câmpuri, `cuvinte` numărate din nou) și `numaratori.json`.
//! `crowell_text proba --pdf <text.txt> --texte <texte.jsonl> --samanta S [--n 30] [--min-cuvinte 40] [--ngram 6]
//!   [--citire <fisier>]`: paragrafele (despărțite de un rând gol) cu cel puțin `min` cuvinte în afara formulelor,
//!   `n` trase la întâmplare, fiecare cu acoperirea față de PDF și martorul negativ (cuvintele în ordine inversă).
//!   `--citire` scrie paragrafele trase, pentru citit (în afara hub-ului: e textul cărții).
use crowell_text::{acoperire, carte, cuvinte, desface, fara_paragrafe_cu_semn, ngrame, trage, Gasire, Numar, ADANCIME};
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
        Some("carte") => carte_cmd(&a[1..]),
        Some("fara-semn") => fara_semn_cmd(&a[1..]),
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

fn carte_cmd(a: &[String]) {
    let rad = PathBuf::from(arg(a, "--radacina").unwrap_or_else(|| { eprintln!("lipsește --radacina"); std::process::exit(2) }));
    let ies = PathBuf::from(arg(a, "--iesire").unwrap_or_else(|| { eprintln!("lipsește --iesire"); std::process::exit(2) }));
    let defs = arg(a, "--definitii").unwrap_or_else(|| "lm.m4,lmseries.m4".into());
    let cartea = arg(a, "--carte").unwrap_or_else(|| "lm".into());
    let mut dt = String::new();
    for f in defs.split(',') {
        dt.push_str(&String::from_utf8_lossy(&fs::read(rad.join(f.trim())).unwrap_or_else(|e| { eprintln!("{}: {}", f, e); std::process::exit(2) })));
        dt.push('\n');
    }
    fs::create_dir_all(&ies).expect("dosarul de ieșire");
    let mut cap = Vec::new();
    let mut i = 0;
    while i < a.len() {
        if a[i] == "--radacina" || a[i] == "--iesire" || a[i] == "--definitii" || a[i] == "--carte" { i += 2; continue; }
        cap.push(a[i].clone());
        i += 1;
    }
    let mut tot = Numar::default();
    let (mut absente, mut conditii) = (0u32, 0u32);
    for c in &cap {
        let f = rad.join(&cartea).join(format!("{}.rbtex", c));
        let Ok(b) = fs::read(&f) else { absente += 1; println!("{}\tABSENT", c); continue; };
        let t = String::from_utf8_lossy(&b);
        let (o, n, k) = carte(&t, &dt, &mut |x| cauta(&rad, x));
        fs::write(ies.join(format!("{}.tex", c.replace('/', "_"))), o.as_bytes()).expect("scriere");
        println!("{}\teruby {}\tincluse {}\tlipsa {}\tdoua {}\tconditii {}", c, n.blocuri_eruby, n.incluse, n.lipsa, n.doua, k);
        tot.blocuri_eruby += n.blocuri_eruby; tot.incluse += n.incluse; tot.lipsa += n.lipsa; tot.doua += n.doua; tot.prea_adanc += n.prea_adanc;
        conditii += k;
    }
    println!("{{\"capitole\":{},\"absente\":{},\"blocuri_eruby\":{},\"incluse\":{},\"lipsa\":{},\"doua\":{},\"prea_adanc\":{},\"conditii_m4\":{}}}",
        cap.len() as u32 - absente, absente, tot.blocuri_eruby, tot.incluse, tot.lipsa, tot.doua, tot.prea_adanc, conditii);
}

fn fara_semn_cmd(a: &[String]) {
    let texte = arg(a, "--texte").expect("--texte");
    let ies = PathBuf::from(arg(a, "--iesire").expect("--iesire"));
    fs::create_dir_all(&ies).expect("dosarul de ieșire");
    let jt = fs::read_to_string(&texte).expect("texte.jsonl");
    let mut out = fs::File::create(ies.join("texte.jsonl")).expect("texte.jsonl");
    let (mut texte_n, mut par, mut cuv_scoase, mut cuv_raman) = (0u32, 0u32, 0usize, 0usize);
    for r in jt.lines().filter(|r| !r.trim().is_empty()) {
        let v = aduna_set::json::citeste(r).expect("json");
        let camp = |k: &str| v.camp(k).and_then(|x| x.sir()).unwrap_or("").to_string();
        let (t, n, w) = fara_paragrafe_cu_semn(&camp("text"));
        let c = t.split_whitespace().filter(|x| x.chars().any(|c| c.is_alphabetic())).count();
        par += n; cuv_scoase += w; cuv_raman += c; texte_n += 1;
        let mut o = String::from("{\"id\":");
        aduna_set::json::scrie_sir(&mut o, &camp("id"));
        o.push_str(",\"sursa\":"); aduna_set::json::scrie_sir(&mut o, &camp("sursa"));
        o.push_str(",\"licenta\":"); aduna_set::json::scrie_sir(&mut o, &camp("licenta"));
        o.push_str(&format!(",\"cuvinte\":{},\"text\":", c));
        aduna_set::json::scrie_sir(&mut o, &t);
        o.push('}');
        writeln!(out, "{}", o).expect("scriere");
    }
    let num = format!("{{\"texte\":{},\"c6_paragrafe_scoase\":{},\"c6_cuvinte_scoase\":{},\"cuvinte_raman\":{}}}\n", texte_n, par, cuv_scoase, cuv_raman);
    fs::write(ies.join("numaratori.json"), num.as_bytes()).expect("numaratori");
    print!("{}", num);
}
