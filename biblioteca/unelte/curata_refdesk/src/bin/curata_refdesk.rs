//! `curata_refdesk` — două feluri de rulare:
//!
//! * pe TUF, după rețeta D1: `curata_refdesk --pagini refdesk-2022.jsonl --iesire <dosar>`
//!   (fiecare rând: un obiect cu `titlu` și `text`, textul ca în arhiva XML). Scrie în `<dosar>`:
//!   `fire.jsonl` (firele care trec: pagina, secțiunea, titlul, textul curățat, câte nume înlocuite),
//!   `oprite.tsv` (pagina, secțiunea, motivele — fără text) și `numaratori.json` (doar numere).
//! * la comparația cu martorul Python: `curata_refdesk --martor pagini.json --toate toate.jsonl`
//!   (`pagini.json` = obiectul titlu → text făcut de `refdesk_aduce_titluri.py`); scrie toate firele, cu motivele.
use curata_refdesk::{birou, fire, json, Reguli};
use std::collections::BTreeMap;
use std::io::{BufRead, BufReader, Write};

fn iesi(m: &str) -> ! {
    eprintln!("{}", m);
    std::process::exit(2)
}

fn rand_fir(pagina: &str, sec: usize, titlu: &str, r: &curata_refdesk::Rezultat, cu_motive: bool) -> String {
    let mut o = format!(
        "{{\"pagina\": {}, \"sectiune\": {}, \"titlu\": {}, ",
        json::sir_json(pagina),
        sec,
        json::sir_json(titlu)
    );
    if cu_motive {
        let m: Vec<String> = r.motive.iter().map(|x| json::sir_json(x)).collect();
        o.push_str(&format!("\"motiv\": [{}], ", m.join(", ")));
    }
    o.push_str(&format!(
        "\"nume\": {}, \"citate\": {}, \"blocuri\": {}, \"text\": {}}}",
        r.nume,
        r.stat.citat,
        r.stat.bloc,
        json::sir_json(&r.text)
    ));
    o
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut opt: BTreeMap<&str, String> = BTreeMap::new();
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            k @ ("--pagini" | "--iesire" | "--martor" | "--toate") => {
                let v = a.get(i + 1).cloned().unwrap_or_else(|| iesi("lipseste valoarea"));
                opt.insert(k, v);
                i += 2;
            }
            x => iesi(&format!("argument necunoscut: {}", x)),
        }
    }
    let reg = Reguli::noi();
    if let (Some(m), Some(t)) = (opt.get("--martor"), opt.get("--toate")) {
        let txt = std::fs::read_to_string(m).unwrap_or_else(|e| iesi(&format!("{}: {}", m, e)));
        let val = json::citeste(&txt).unwrap_or_else(|e| iesi(e));
        let pag = match val {
            json::Val::Obiect(v) => v,
            _ => iesi("pagini.json trebuie sa fie un obiect"),
        };
        let mut o = std::io::BufWriter::new(std::fs::File::create(t).expect("toate.jsonl"));
        for (titlu, text) in &pag {
            let text = text.sir().unwrap_or_else(|| iesi("text nu e sir"));
            let (u, fs) = fire(&reg, text);
            for (k, (h, b)) in fs.iter().enumerate() {
                let r = reg.judeca(h, b, birou(titlu), &u);
                writeln!(o, "{}", rand_fir(titlu, k + 1, h, &r, true)).unwrap();
            }
        }
        o.flush().unwrap();
        return;
    }
    let (p, d) = match (opt.get("--pagini"), opt.get("--iesire")) {
        (Some(p), Some(d)) => (p.clone(), d.clone()),
        _ => iesi("folosire: curata_refdesk --pagini refdesk-2022.jsonl --iesire <dosar>\n\
                   sau:      curata_refdesk --martor pagini.json --toate toate.jsonl"),
    };
    std::fs::create_dir_all(&d).expect("dosarul de iesire");
    let mut fo = std::io::BufWriter::new(std::fs::File::create(format!("{}/fire.jsonl", d)).expect("fire.jsonl"));
    let mut op = std::io::BufWriter::new(std::fs::File::create(format!("{}/oprite.tsv", d)).expect("oprite.tsv"));
    // numărătorile: pe motive (fire), pe birouri (pagini, fire, trec, cuvinte care trec)
    let mut motive: BTreeMap<String, usize> = BTreeMap::new();
    let mut birouri: BTreeMap<String, [usize; 4]> = BTreeMap::new();
    let (mut pagini, mut stricate, mut fire_tot, mut trec, mut cuv) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let (mut nume, mut citate, mut blocuri, mut semn, mut ec) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let f = std::fs::File::open(&p).unwrap_or_else(|e| iesi(&format!("{}: {}", p, e)));
    for r in BufReader::new(f).lines() {
        let r = r.expect("citire pagini");
        if r.trim().is_empty() {
            continue;
        }
        let val = match json::citeste(&r) {
            Ok(v) => v,
            Err(_) => { stricate += 1; continue; }
        };
        let titlu = val.camp("titlu").or_else(|| val.camp("title")).and_then(|x| x.sir()).map(String::from);
        let text = val.camp("text").and_then(|x| x.sir());
        let (titlu, text) = match (titlu, text) {
            (Some(a), Some(b)) => (a, b),
            _ => { stricate += 1; continue; }
        };
        pagini += 1;
        let bi = birou(&titlu).to_string();
        birouri.entry(bi.clone()).or_insert([0; 4])[0] += 1;
        let (u, fs) = fire(&reg, text);
        for (k, (h, b)) in fs.iter().enumerate() {
            let rz = reg.judeca(h, b, &bi, &u);
            fire_tot += 1;
            let e = birouri.get_mut(&bi).unwrap();
            e[1] += 1;
            nume += rz.nume;
            citate += rz.stat.citat;
            blocuri += rz.stat.bloc;
            semn += rz.stat.semn_mana;
            ec += rz.stat.ec_f15;
            if rz.motive.is_empty() {
                let c = curata_refdesk::cuvinte(&rz.text.chars().collect::<Vec<_>>());
                trec += 1;
                cuv += c;
                e[2] += 1;
                e[3] += c;
                writeln!(fo, "{}", rand_fir(&titlu, k + 1, h, &rz, false)).unwrap();
                *motive.entry("TRECE".into()).or_insert(0) += 1;
            } else {
                writeln!(op, "{}\t{}\t{}", titlu, k + 1, rz.motive.join(",")).unwrap();
                for m in &rz.motive {
                    *motive.entry((*m).into()).or_insert(0) += 1;
                }
            }
        }
    }
    fo.flush().unwrap();
    op.flush().unwrap();
    let mot: Vec<String> = motive.iter().map(|(k, v)| format!("\"{}\": {}", k, v)).collect();
    let bir: Vec<String> = birouri
        .iter()
        .map(|(k, v)| format!("{}: {{\"pagini\": {}, \"fire\": {}, \"trec\": {}, \"cuvinte_trec\": {}}}", json::sir_json(k), v[0], v[1], v[2], v[3]))
        .collect();
    let js = format!(
        "{{\n  \"program\": \"curata_refdesk {}\",\n  \"pagini\": {},\n  \"randuri_stricate\": {},\n  \"fire\": {},\n  \
         \"trec\": {},\n  \"cuvinte_trec\": {},\n  \"nume_inlocuite\": {},\n  \"citate_scoase\": {},\n  \
         \"blocuri_scoase\": {},\n  \"semnaturi_de_mana\": {},\n  \"note_ec\": {},\n  \"motive\": {{{}}},\n  \"birouri\": {{{}}}\n}}\n",
        env!("CARGO_PKG_VERSION"), pagini, stricate, fire_tot, trec, cuv, nume, citate, blocuri, semn, ec,
        mot.join(", "), bir.join(", ")
    );
    std::fs::write(format!("{}/numaratori.json", d), js).expect("numaratori.json");
}
