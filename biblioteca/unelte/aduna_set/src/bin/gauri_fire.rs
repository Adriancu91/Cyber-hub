//! ```text
//! gauri_fire --vechi fire.jsonl --plin fire_plin.jsonl --iesire <dosar gol>
//! ```
//! Lista firelor la care **desfacerea veche** a paginilor de discuții (cea citită de cititori pe 24 dec) a pierdut ceva
//! față de **desfacerea plină** a aceleiași arhive (tura a douăzecea, 25 dec 2026; `rafturi/discutii.md` §9).
//! - `--vechi`: `fire.jsonl` al programului `discutii` din care s-au făcut feliile citite;
//! - `--plin`: `fire.jsonl` al aceluiași program, pe aceeași arhivă și cu aceleași opțiuni, dar cu desfacerea plină.
//! Regula (`aduna_set::deosebire`): un fir e „cu gaură” dacă oricare din textele lui (întrebarea, răspunsurile) diferă la
//! octet. Ieșirea: `gauri.txt` (un id pe rând, pentru `aduna_set --gauri`; rămâne pe TUF), `numaratori.json` (doar
//! numere, vine în hub). 0.3.1: numără, **fără să schimbe lista**, și firele cu alt titlu (`fire_cu_alt_titlu`,
//! `fire_doar_cu_alt_titlu`): titlul nu e în regula găurii scrisă înainte de rulare; dacă e peste 0, hotărăște centrul.
//! Cod 0; 1 la o eroare de citire; 4 dacă un id e doar într-unul din fișiere (alte opțiuni sau
//! altă arhivă: comparația nu are sens).
use aduna_set::{deosebire, json, numar_cuvinte, texte_fir};
use std::collections::{BTreeMap, HashSet};
use std::io::{BufRead, BufReader, BufWriter, Write};

fn fire(cale: &str) -> (Vec<(String, Vec<String>, Option<String>)>, usize) {
    let f = std::fs::File::open(cale).unwrap_or_else(|e| {
        eprintln!("{}: {}", cale, e);
        std::process::exit(1)
    });
    let mut o = Vec::new();
    let mut rele = 0usize;
    for r in BufReader::new(f).lines() {
        let r = r.unwrap_or_else(|e| {
            eprintln!("{}: {}", cale, e);
            std::process::exit(1)
        });
        if r.trim().is_empty() {
            continue;
        }
        let v = match json::citeste(&r) {
            Ok(v) => v,
            Err(_) => {
                rele += 1;
                continue;
            }
        };
        let id = match v.camp("id") {
            Some(json::Val::Sir(s)) => s.clone(),
            _ => {
                rele += 1;
                continue;
            }
        };
        let titlu = match v.camp("titlu") {
            Some(json::Val::Sir(s)) => Some(s.clone()),
            _ => None,
        };
        match texte_fir(&v) {
            Some(t) => o.push((id, t.into_iter().map(String::from).collect(), titlu)),
            None => rele += 1,
        }
    }
    (o, rele)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (mut vechi, mut plin, mut iesire) = (None, None, None);
    let mut i = 0;
    while i + 1 < a.len() {
        match a[i].as_str() {
            "--vechi" => vechi = Some(a[i + 1].clone()),
            "--plin" => plin = Some(a[i + 1].clone()),
            "--iesire" => iesire = Some(a[i + 1].clone()),
            x => {
                eprintln!("argument necunoscut: {}", x);
                std::process::exit(2)
            }
        }
        i += 2;
    }
    let (Some(vechi), Some(plin), Some(iesire)) = (vechi, plin, iesire) else {
        eprintln!("folosire: gauri_fire --vechi fire.jsonl --plin fire_plin.jsonl --iesire dosar");
        std::process::exit(2)
    };
    let (fv, rv) = fire(&vechi);
    let (fp, rp) = fire(&plin);
    let pm: BTreeMap<&str, (&Vec<String>, &Option<String>)> = fp.iter().map(|(k, t, ti)| (k.as_str(), (t, ti))).collect();
    let vm: HashSet<&str> = fv.iter().map(|(k, _, _)| k.as_str()).collect();
    let doar_vechi = fv.iter().filter(|(k, _, _)| !pm.contains_key(k.as_str())).count();
    let doar_plin = fp.iter().filter(|(k, _, _)| !vm.contains(k.as_str())).count();
    let (mut alt_titlu, mut doar_titlu) = (0usize, 0usize);
    std::fs::create_dir_all(&iesire).expect("dosarul de ieșire");
    let mut g = BufWriter::new(std::fs::File::create(format!("{}/gauri.txt", iesire)).expect("gauri.txt"));
    let (mut n, mut cu, mut texte, mut texte_sch, mut cuv, mut cuv_sch, mut alt_nr, mut cu_gol, mut goluri) =
        (0usize, 0usize, 0usize, 0usize, 0usize, 0usize, 0usize, 0usize, 0usize);
    for (id, tv, tiv) in &fv {
        let Some(&(tp, tip)) = pm.get(id.as_str()) else { continue };
        n += 1;
        texte += tv.len();
        let w: usize = tv.iter().map(|t| numar_cuvinte(t)).sum();
        cuv += w;
        let a: Vec<&str> = tv.iter().map(|s| s.as_str()).collect();
        let b: Vec<&str> = tp.iter().map(|s| s.as_str()).collect();
        let d = deosebire(&a, &b);
        if tiv != tip {
            alt_titlu += 1;
            if !d.schimbat() {
                doar_titlu += 1;
            }
        }
        if d.schimbat() {
            cu += 1;
            texte_sch += d.texte;
            cuv_sch += w;
            if d.alt_numar {
                alt_nr += 1;
            }
            if d.goluri_ramase > 0 {
                cu_gol += 1;
                goluri += d.goluri_ramase;
            }
            writeln!(g, "{}", id).unwrap();
        }
    }
    g.flush().unwrap();
    let js = format!(
        "{{\n  \"program\": \"gauri_fire (aduna_set 0.3.1)\",\n  \"randuri_stricate\": {{\"vechi\": {}, \"plin\": {}}},\n  \"id_doar_vechi\": {},\n  \"id_doar_plin\": {},\n  \"fire\": {},\n  \"texte\": {},\n  \"cuvinte_vechi\": {},\n  \"fire_cu_gaura\": {},\n  \"la_suta_din_fire\": {:.2},\n  \"texte_schimbate\": {},\n  \"cuvinte_vechi_in_firele_cu_gaura\": {},\n  \"la_suta_din_cuvinte\": {:.2},\n  \"fire_cu_alt_numar_de_replici\": {},\n  \"fire_cu_goluri_ramase_in_plin\": {},\n  \"goluri_ramase_in_plin\": {},\n  \"fire_cu_alt_titlu\": {},\n  \"fire_doar_cu_alt_titlu\": {}\n}}\n",
        rv, rp, doar_vechi, doar_plin, n, texte, cuv, cu,
        if n > 0 { cu as f64 * 100.0 / n as f64 } else { 0.0 },
        texte_sch, cuv_sch,
        if cuv > 0 { cuv_sch as f64 * 100.0 / cuv as f64 } else { 0.0 },
        alt_nr, cu_gol, goluri, alt_titlu, doar_titlu
    );
    std::fs::write(format!("{}/numaratori.json", iesire), js).expect("numaratori.json");
    if doar_vechi > 0 || doar_plin > 0 {
        eprintln!("{} id-uri doar în --vechi, {} doar în --plin: altă arhivă sau alte opțiuni", doar_vechi, doar_plin);
        std::process::exit(4);
    }
}
