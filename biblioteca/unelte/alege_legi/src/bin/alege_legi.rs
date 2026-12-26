//! ```text
//! alege_legi --texte texte.jsonl [--ani ani.tsv] --iesire <dosar>
//! ```
//! `texte.jsonl` = ieșirea lui `texte_vechi` (`e25-pachete`) cu `--categorylinks` (câmpurile `id`, `title`, `categorii`,
//! `regula_70`, `ortografie_veche`, `publicare`, `text`). `ani.tsv` = `id⇥an⇥unde` (anul citit de om, regula 8).
//! Scrie: `ro.jsonl`, `md.jsonl` (`{"id", "an", "an_din", "delicat"}` pe rând — se dau la `curata_texte --lista`),
//! `afara.tsv` (`id⇥motiv⇥cuvinte`), `numaratori.json` (doar numere). Cod 0; 1 la o eroare (nu sare nimic pe tăcute).
use aduna_set::json::{self, Val};
use alege_legi::*;
use std::collections::BTreeMap;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn opreste(m: &str) -> ! {
    eprintln!("alege_legi: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let texte = ia("--texte").unwrap_or_else(|| opreste("lipsește --texte"));
    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    let mut ani: BTreeMap<String, u32> = BTreeMap::new();
    if let Some(f) = ia("--ani") {
        let s = std::fs::read_to_string(&f).unwrap_or_else(|_| opreste("nu pot citi --ani"));
        for l in s.lines().filter(|l| !l.is_empty() && !l.starts_with('#')) {
            let mut c = l.split('\t');
            let (id, an) = (c.next().unwrap_or(""), c.next().unwrap_or(""));
            let an: u32 = an.parse().unwrap_or_else(|_| opreste("an stricat în --ani"));
            ani.insert(id.to_string(), an);
        }
    }
    std::fs::create_dir_all(&iesire).unwrap_or_else(|_| opreste("nu pot face dosarul"));
    let fis = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", iesire, n)).unwrap_or_else(|_| opreste("nu pot scrie")));
    let (mut ro, mut md, mut af) = (fis("ro.jsonl"), fis("md.jsonl"), fis("afara.tsv"));
    let mut nr: BTreeMap<String, usize> = BTreeMap::new();
    let mut plus = |k: &str, v: usize| *nr.entry(k.to_string()).or_insert(0) += v;
    let r = BufReader::new(std::fs::File::open(&texte).unwrap_or_else(|_| opreste("nu pot deschide --texte")));
    for (n, l) in r.lines().enumerate() {
        let l = l.unwrap_or_else(|_| opreste("citire"));
        let v = json::citeste(&l).unwrap_or_else(|_| opreste(&format!("rândul {} stricat", n + 1)));
        plus("randuri", 1);
        let sir = |k: &str| v.camp(k).and_then(|x| x.sir()).unwrap_or("").to_string();
        let id = match v.camp("id") {
            Some(Val::Sir(s)) => s.clone(),
            Some(Val::Num(x)) => format!("{}", *x as u64),
            _ => opreste(&format!("rândul {} fără id", n + 1)),
        };
        let titlu = sir("title");
        let text = sir("text");
        let cats: Vec<String> = match v.camp("categorii") {
            Some(Val::Lista(x)) => x.iter().filter_map(|c| c.sir().map(|s| s.to_string())).collect(),
            _ => Vec::new(),
        };
        if !candidat(&titlu, &cats) {
            continue;
        }
        plus("candidati", 1);
        let veche = matches!(v.camp("ortografie_veche"), Some(Val::Bool(true)));
        let cuv = cuvinte(&text);
        if let Some(m) = motiv_afara(&titlu, &text, &sir("regula_70"), veche) {
            writeln!(af, "{}\t{}\t{}", id, m, cuv).unwrap();
            plus(&format!("afara.{}", m), 1);
            plus(&format!("afara_cuvinte.{}", m), cuv);
            continue;
        }
        let publicare = match v.camp("publicare") {
            Some(Val::Lista(x)) => x.first().and_then(|y| if let Val::Num(f) = y { Some(*f as u32) } else { None }),
            _ => None,
        };
        let (an, din) = if let Some(x) = an_din_titlu(&titlu) {
            (Some(x), "titlu")
        } else if let Some(x) = publicare {
            (Some(x), "publicare")
        } else if let Some(x) = ani.get(&id) {
            (Some(*x), "tabel")
        } else {
            (None, "lipsa")
        };
        let rf = raft(&titlu, &cats, &text);
        let d = delicat(&titlu);
        let mut o = String::from("{\"id\": ");
        json::scrie_sir(&mut o, &id);
        o.push_str(&match an { Some(x) => format!(", \"an\": {}", x), None => ", \"an\": null".into() });
        o.push_str(&format!(", \"an_din\": \"{}\", \"delicat\": {}}}", din, d));
        writeln!(if rf == "md" { &mut md } else { &mut ro }, "{}", o).unwrap();
        plus(&format!("raft.{}", rf), 1);
        plus(&format!("raft_cuvinte.{}", rf), cuv);
        plus(&format!("an_din.{}.{}", rf, din), 1);
        if d {
            plus(&format!("delicat.{}", rf), 1);
        }
    }
    let mut j = String::from("{\"program\": \"alege_legi 0.2.0\"");
    for (k, v) in &nr {
        j.push_str(&format!(", \"{}\": {}", k, v));
    }
    j.push_str("}\n");
    std::fs::write(format!("{}/numaratori.json", iesire), j).unwrap_or_else(|_| opreste("numaratori"));
}
