//! ```text
//! aduna_set --citit felie_0001.jsonl [--citit …] [--camp text] --verdicte verdicte_0001 [--verdicte …]
//!           [--jurnal jurnal_0001 …] [--sita sita.tsv] [--examene lista.txt …] [--gauri gauri.txt …] [--nou texte_noi.jsonl]
//!           [--doza 10] [--saminta 20261225] --iesire <dosar gol>
//! ```
//! - `--citit`: textele **așa cum le-au citit cititorii** (JSONL, `id` + textul în câmpul `--camp`, implicit `text`).
//!   Un id văzut a doua oară (felie de control) se ia o singură dată; dacă textul diferă, iese (`DUBLU_ALTFEL`).
//! - `--verdicte`: rândurile cititorilor; **ultimul rând pentru un id câștigă** (o recitire se dă după feliile vechi).
//!   Feliile de control nu se dau aici (ele doar măsoară potrivirea).
//! - `--jurnal`: îndreptările cititorilor (`id · al câtelea cuvânt · cum era · cum e · felul`).
//! - `--sita`: `sita.tsv` scris de `sita_intern` (id, motiv, …). Fără el, partea B rămâne goală.
//! - `--examene`: liste de id-uri de scos (primul câmp al fiecărui rând; rândurile cu `#` la început se sar).
//! - `--gauri` (0.3.0): liste de id-uri scrise de `gauri_fire` — firele la care desfacerea veche a pierdut ceva; ies cu
//!   `GAURA_DESFACERE` (regula 1b), înaintea verdictului.
//! - `--oameni` (0.4.0): și textele cu verdictul `PASTREZ` (partea A) trec prin regula 4 a sitei (e-mail, IPv4, telefon)
//!   → `OAMENI` (`aduna_set::cu_oameni`). Fără el, ieșirea e la octet cea a lui 0.3.1.
//! - `--nou`: textele după anonimizare, în aceeași formă (opțional; în v0 nu se dă).
//! Ieșirea: `set.jsonl` (`id`, `parte` A/B, `text`), `afara.tsv` (id, motiv, cuvinte — fără text), `numaratori.json`
//! (doar numere). Cod de ieșire 0; 1 la o eroare de citire; 3 dacă îndreptările trec de 1 % din cuvintele setului.
use aduna_set::{
    alege_b, amprenta, aplica, cu_oameni, e_jurnal_gol, e_rezumat, json, lasa_neindreptat, loc_cu_gauri, numar_cuvinte, peste_unu_la_suta, rand_jurnal, rand_verdict, Indreptare, Loc,
    Nepotrivire, Verdict,
};
use std::collections::{BTreeMap, HashMap, HashSet};
use std::io::{BufRead, BufReader, BufWriter, Write};

fn randuri(cale: &str) -> impl Iterator<Item = String> {
    let f = std::fs::File::open(cale).unwrap_or_else(|e| {
        eprintln!("{}: {}", cale, e);
        std::process::exit(1)
    });
    let c = cale.to_string();
    BufReader::new(f).lines().map(move |r| {
        r.unwrap_or_else(|e| {
            eprintln!("{}: {}", c, e);
            std::process::exit(1)
        })
    })
}

fn id_text(r: &str, camp: &str) -> Option<(String, String)> {
    let v = json::citeste(r).ok()?;
    let id = match v.camp("id")? {
        json::Val::Sir(s) => s.clone(),
        json::Val::Num(n) => format!("{}", n),
        _ => return None,
    };
    let t = v.camp(camp)?.sir()?;
    Some((id, t.to_string()))
}

struct Candidat {
    id: String,
    parte: Loc,
    text: String,
    cuvinte: usize,
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (mut citit, mut verd, mut jur, mut exam) = (Vec::new(), Vec::new(), Vec::new(), Vec::new());
    let mut gau: Vec<String> = Vec::new();
    let (mut sita, mut nou, mut iesire) = (None, None, None);
    let mut camp = String::from("text");
    let mut doza = 10usize;
    let mut saminta = 20261225u64;
    let mut oameni = false;
    let mut i = 0;
    while i < a.len() {
        if a[i] == "--oameni" {
            oameni = true;
            i += 1;
            continue;
        }
        let v = a.get(i + 1).cloned().unwrap_or_else(|| {
            eprintln!("lipsește valoarea după {}", a[i]);
            std::process::exit(2)
        });
        match a[i].as_str() {
            "--citit" => citit.push(v),
            "--verdicte" => verd.push(v),
            "--jurnal" => jur.push(v),
            "--examene" => exam.push(v),
            "--gauri" => gau.push(v),
            "--sita" => sita = Some(v),
            "--nou" => nou = Some(v),
            "--iesire" => iesire = Some(v),
            "--camp" => camp = v,
            "--doza" => doza = v.parse().unwrap_or_else(|_| { eprintln!("--doza: un număr de la 0 la 100"); std::process::exit(2) }),
            "--saminta" => saminta = v.parse().unwrap_or_else(|_| { eprintln!("--saminta: un număr"); std::process::exit(2) }),
            _ => {
                eprintln!("argument necunoscut: {}", a[i]);
                std::process::exit(2)
            }
        }
        i += 2;
    }
    if citit.is_empty() || verd.is_empty() || iesire.is_none() || doza > 100 {
        eprintln!("folosire: aduna_set --citit f.jsonl … --verdicte v … [--jurnal j …] [--sita sita.tsv] [--examene l …] [--gauri g …] [--nou n.jsonl] [--doza 10] [--saminta N] --iesire dosar");
        std::process::exit(2);
    }
    let iesire = iesire.unwrap();

    // verdictele (ultimul câștigă)
    let mut verdicte: HashMap<String, (usize, Verdict)> = HashMap::new();
    let (mut rv, mut rv_rele, mut rv_rezumat) = (0usize, 0usize, 0usize);
    for f in &verd {
        for r in randuri(f) {
            if r.trim().is_empty() {
                continue;
            }
            if e_rezumat(&r) {
                rv_rezumat += 1;
                continue;
            }
            match rand_verdict(&r) {
                Some((id, n, v)) => {
                    rv += 1;
                    verdicte.insert(id, (n, v));
                }
                None => rv_rele += 1,
            }
        }
    }
    // jurnalul
    let mut jurnal: HashMap<String, Vec<Indreptare>> = HashMap::new();
    let mut jurnal_stricat: HashSet<String> = HashSet::new();
    let (mut rj, mut rj_rele, mut rj_gol) = (0usize, 0usize, 0usize);
    for f in &jur {
        for r in randuri(f) {
            if r.trim().is_empty() {
                continue;
            }
            if e_jurnal_gol(&r) {
                rj_gol += 1;
                continue;
            }
            match rand_jurnal(&r) {
                Some(x) => {
                    rj += 1;
                    jurnal.entry(x.id.clone()).or_default().push(x);
                }
                None => {
                    rj_rele += 1;
                    if let Some(id) = aduna_set::campuri(&r).first() {
                        if !id.is_empty() {
                            jurnal_stricat.insert(id.to_string());
                        }
                    }
                }
            }
        }
    }
    // sita
    let mut sita_m: HashMap<String, String> = HashMap::new();
    if let Some(f) = &sita {
        for r in randuri(f) {
            let mut p = r.split('\t');
            if let (Some(id), Some(m)) = (p.next(), p.next()) {
                sita_m.insert(id.to_string(), m.to_string());
            }
        }
    }
    // examenele
    let mut examene: HashSet<String> = HashSet::new();
    for f in &exam {
        for r in randuri(f) {
            let t = r.trim();
            if t.is_empty() || t.starts_with('#') {
                continue;
            }
            let id = t.split(|c: char| c == '\t' || c == '·' || c == '|').next().unwrap_or("").trim();
            if !id.is_empty() {
                examene.insert(id.to_string());
            }
        }
    }
    // găurile desfacerii (regula 1b, 0.3.0): același fel de listă ca examenele
    let mut gauri: HashSet<String> = HashSet::new();
    for f in &gau {
        for r in randuri(f) {
            let t = r.trim();
            if t.is_empty() || t.starts_with('#') {
                continue;
            }
            gauri.insert(t.split(|c: char| c == '\t' || c == '·' || c == '|').next().unwrap_or("").trim().to_string());
        }
    }
    gauri.remove("");
    // textele noi (după anonimizare)
    let mut noi: Option<HashMap<String, String>> = None;
    let mut rn_rele = 0usize;
    if let Some(f) = &nou {
        let mut m = HashMap::new();
        for r in randuri(f) {
            if r.trim().is_empty() {
                continue;
            }
            match id_text(&r, &camp) {
                Some((id, t)) => {
                    m.insert(id, t);
                }
                None => rn_rele += 1,
            }
        }
        noi = Some(m);
    }

    std::fs::create_dir_all(&iesire).expect("dosarul de ieșire");
    let mut afara = BufWriter::new(std::fs::File::create(format!("{}/afara.tsv", iesire)).expect("afara.tsv"));
    let mut motive: BTreeMap<String, (usize, usize)> = BTreeMap::new();
    let mut scoate = |afara: &mut BufWriter<std::fs::File>, id: &str, m: &str, n: usize| {
        writeln!(afara, "{}\t{}\t{}", id, m, n).unwrap();
        let e = motive.entry(m.to_string()).or_insert((0, 0));
        e.0 += 1;
        e.1 += n;
    };
    let mut vazute: HashMap<String, u64> = HashMap::new();
    let mut cand: Vec<Candidat> = Vec::new();
    let (mut texte, mut rc_rele, mut dubluri, mut cuv_altfel) = (0usize, 0usize, 0usize, 0usize);
    let (mut ind_texte, mut ind_cuv, mut ind_randuri) = (0usize, 0usize, 0usize);
    let (mut lasate_texte, mut lasate_cuv) = (0usize, 0usize);
    let mut cu_verdict: HashSet<String> = HashSet::new();
    for f in &citit {
        for r in randuri(f) {
            if r.trim().is_empty() {
                continue;
            }
            let (id, t) = match id_text(&r, &camp) {
                Some(x) => x,
                None => {
                    rc_rele += 1;
                    continue;
                }
            };
            let am = amprenta(0, &t);
            if let Some(&v) = vazute.get(&id) {
                dubluri += 1;
                if v != am {
                    // același id, alt text: nu știm pe care l-a judecat verdictul
                    let inainte = cand.len();
                    cand.retain(|c| c.id != id);
                    if cand.len() < inainte {
                        scoate(&mut afara, &id, "DUBLU_ALTFEL", numar_cuvinte(&t));
                    }
                    vazute.insert(id, u64::MAX);
                }
                continue;
            }
            vazute.insert(id.clone(), am);
            texte += 1;
            let n = numar_cuvinte(&t);
            let v = verdicte.get(&id);
            if let Some((nv, _)) = v {
                cu_verdict.insert(id.clone());
                if *nv != n {
                    cuv_altfel += 1;
                }
            }
            let mut l = loc_cu_gauri(examene.contains(&id), gauri.contains(&id), v.map(|x| &x.1), sita_m.get(&id).map(|s| s.as_str()));
            if oameni {
                l = cu_oameni(l, &t);
            }
            if let Loc::Afara(m) = &l {
                scoate(&mut afara, &id, m, n);
                continue;
            }
            if let Some(m) = &noi {
                match m.get(&id) {
                    None => {
                        scoate(&mut afara, &id, "LIPSA_NOU", n);
                        continue;
                    }
                    Some(x) if *x != t => {
                        scoate(&mut afara, &id, "SCHIMBAT", n);
                        continue;
                    }
                    _ => {}
                }
            }
            if jurnal_stricat.contains(&id) {
                scoate(&mut afara, &id, "JURNAL_STRICAT", n);
                continue;
            }
            let mut text = t;
            if let Some(js) = jurnal.get(&id) {
                match aplica(&text, js) {
                    Ok((o, at)) => {
                        if peste_unu_la_suta(at, n) {
                            if lasa_neindreptat(js.len(), n) {
                                // Î44 (b): rămâne cum l-a scris omul
                                lasate_texte += 1;
                                lasate_cuv += n;
                            } else {
                                scoate(&mut afara, &id, "INDREPTARI_PESTE_1", n);
                                continue;
                            }
                        } else {
                            ind_texte += 1;
                            ind_cuv += at;
                            ind_randuri += js.len();
                            text = o;
                        }
                    }
                    Err(e) => {
                        let m = match e {
                            Nepotrivire::Afara => "JURNAL_AFARA",
                            Nepotrivire::Altceva => "JURNAL_NEPOTRIVIT",
                            Nepotrivire::Suprapuse => "JURNAL_SUPRAPUS",
                        };
                        scoate(&mut afara, &id, m, n);
                        continue;
                    }
                }
            }
            cand.push(Candidat { id, parte: l, text, cuvinte: n });
        }
    }
    // partea B, după doză
    let a_cuv: usize = cand.iter().filter(|c| c.parte == Loc::A).map(|c| c.cuvinte).sum();
    let bi: Vec<usize> = (0..cand.len()).filter(|&i| cand[i].parte == Loc::B).collect();
    let bc: Vec<(u64, usize)> = bi.iter().map(|&i| (amprenta(saminta, &cand[i].id), cand[i].cuvinte)).collect();
    let alese: HashSet<usize> = alege_b(a_cuv, &bc, doza).into_iter().map(|k| bi[k]).collect();
    let mut set = BufWriter::new(std::fs::File::create(format!("{}/set.jsonl", iesire)).expect("set.jsonl"));
    let (mut na, mut nb, mut b_cuv) = (0usize, 0usize, 0usize);
    for (i, c) in cand.iter().enumerate() {
        let parte = match c.parte {
            Loc::A => "A",
            Loc::B if alese.contains(&i) => "B",
            _ => {
                scoate(&mut afara, &c.id, "INTERN_PESTE_DOZA", c.cuvinte);
                continue;
            }
        };
        if parte == "A" { na += 1; } else { nb += 1; b_cuv += c.cuvinte; }
        let mut o = String::from("{\"id\": ");
        json::scrie_sir(&mut o, &c.id);
        o.push_str(", \"parte\": \"");
        o.push_str(parte);
        o.push_str("\", \"text\": ");
        json::scrie_sir(&mut o, &c.text);
        o.push('}');
        writeln!(set, "{}", o).unwrap();
    }
    set.flush().unwrap();
    afara.flush().unwrap();
    let verdicte_fara_text = verdicte.keys().filter(|k| !cu_verdict.contains(*k)).count();
    let tot = a_cuv + b_cuv;
    let peste = tot > 0 && peste_unu_la_suta(ind_cuv, tot);
    let mut mot = String::from("{");
    for (k, (m, (t, c))) in motive.iter().enumerate() {
        if k > 0 {
            mot.push_str(", ");
        }
        mot.push_str(&format!("\"{}\": {{\"texte\": {}, \"cuvinte\": {}}}", m, t, c));
    }
    mot.push('}');
    let js = format!(
        "{{\n  \"program\": \"{}\",\n  \"doza_b_procente_din_cuvinte\": {},\n  \"saminta\": {},\n  \"texte_citite\": {},\n  \"randuri_citit_stricate\": {},\n  \"dubluri_de_id\": {},\n  \"randuri_verdict\": {},\n  \"randuri_verdict_stricate\": {},\n  \"randuri_rezumat\": {},\n  \"verdicte_fara_text\": {},\n  \"cuvinte_altfel_decat_la_cititor\": {},\n  \"randuri_jurnal\": {},\n  \"randuri_jurnal_stricate\": {},\n  \"randuri_jurnal_fara_indreptari\": {},\n  \"randuri_noi_stricate\": {},\n  \"examene_pe_lista\": {},\n  \"gauri_pe_lista\": {},\n  \"set\": {{\"A\": {{\"texte\": {}, \"cuvinte\": {}}}, \"B\": {{\"texte\": {}, \"cuvinte\": {}}}, \"cuvinte\": {}, \"b_la_suta_din_cuvinte\": {:.3}}},\n  \"indreptari\": {{\"texte_atinse\": {}, \"randuri\": {}, \"cuvinte_atinse\": {}, \"la_suta_din_set\": {:.4}, \"peste_1_la_suta_la_raft\": {}}},\n  \"lasate_neindreptate_i44b\": {{\"texte\": {}, \"cuvinte\": {}}},\n  \"afara\": {}\n}}\n",
        if oameni { "aduna_set 0.5.1 --oameni" } else { "aduna_set 0.3.1" },
        doza, saminta, texte, rc_rele, dubluri, rv, rv_rele, rv_rezumat, verdicte_fara_text, cuv_altfel, rj, rj_rele, rj_gol, rn_rele,
        examene.len(), gauri.len(), na, a_cuv, nb, b_cuv, tot,
        if tot > 0 { b_cuv as f64 * 100.0 / tot as f64 } else { 0.0 },
        ind_texte, ind_randuri, ind_cuv,
        if tot > 0 { ind_cuv as f64 * 100.0 / tot as f64 } else { 0.0 },
        peste, lasate_texte, lasate_cuv, mot
    );
    std::fs::write(format!("{}/numaratori.json", iesire), js).expect("numaratori.json");
    if peste {
        eprintln!("îndreptările trec de 1 % din cuvintele setului: de întrebat centrul");
        std::process::exit(3);
    }
}
