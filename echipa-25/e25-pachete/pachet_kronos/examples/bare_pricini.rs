//! Unealtă de măsură (plin v17, `../SEMNE.md` §18): de ce rămân rânduri cu `||` în desfacerea plină. Reface pașii lui
//! `plin::desface_plin_opt` până la tabele (fără formule și fără `punct_dupa_note`, care nu ating tabelele; `--v16`: pașii
//! de la v16; fără: și pașii v17, dar fără întoarcerea la v16 a articolelor cu tabele refuzate), apoi
//! caută pe nivelul de sus: tabelele `{|…|}` refuzate (au un tabel înăuntru), `{|` fără pereche și rândurile de tabel
//! (`|…||…`, `!…!!…`) aflate în afara oricărui tabel (deschise de un șablon). Fiecare grup e numărat după rândurile lui
//! cu `||` / `!!`, cu rândul care îl deschide. `cargo run --release --example bare_pricini -- w.jsonl [--titluri]` → JSON
//! pe ieșire; cu `--titluri`, pe ieșirea de erori: pricina, rândurile, titlul.
use pachet_kronos::json::{self, Json};
use pachet_kronos::plin::{bucati, Fel};
use pachet_kronos::wikitext;
use std::collections::BTreeMap;
use std::io::BufRead;

fn pregatit(w: &str) -> String {
    let t = wikitext::fara_comentarii(w);
    let mut n = 0;
    let t = pachet_kronos::plin_v12::fara_randuri_de_fisier(&t, &mut n);
    let mut b = pachet_kronos::plin_bio::Biografii::default();
    let t = pachet_kronos::plin_bio::biografii(&t, &mut b);
    let (mut a1, mut a2, mut a3) = (0, 0, 0);
    let t = pachet_kronos::plin_repetari::fara_categorii(&t, &mut a1, &mut a2, &mut a3, true);
    let t = wikitext::literal(&t);
    let mut asc = pachet_kronos::plin_v14::Ascunse::default();
    let t = pachet_kronos::plin_v14::fara_ascunse(&t, &mut asc);
    let t = pachet_kronos::plin_v15::fara_etichete_includere(&t, &mut n);
    let mut ep = pachet_kronos::plin_v16::Episoade::default();
    let t = pachet_kronos::plin_v16::pune_episoade(&t, &mut ep);
    let t = pachet_kronos::plin_v12::fara_note_sus(&t, &mut n);
    let t = wikitext::fara_scoase(&t);
    if std::env::args().any(|a| a == "--v16") {
        return pachet_kronos::plin_piese::pune_piese_v(&t, false).0;
    }
    // v17 (`../SEMNE.md` §18): acoladele fără pereche, piesele noi, tabelele neînchise
    let mut a = pachet_kronos::plin_v17::Acolade::default();
    let t = pachet_kronos::plin_v17::acolade_litera(&t, &mut a);
    let t = pachet_kronos::plin_piese::pune_piese(&t).0;
    pachet_kronos::plin_v17::inchide_tabele(&t, &mut a)
}

fn e_rand_de_tabel(r: &str) -> bool {
    let r = r.trim_start();
    (r.starts_with('|') && !r.starts_with("|}") && r.contains("||")) || (r.starts_with('!') && r.contains("!!"))
}

/// Numele șablonului de pe un rând (`{{Nume|…` → `Nume`), altfel primele 30 de litere.
fn cheie(r: &str) -> String {
    let r = r.trim();
    if let Some(x) = r.strip_prefix("{{") {
        let n: String = x.chars().take_while(|c| *c != '|' && *c != '}' && *c != '\n').collect();
        return format!("{{{{{}}}}}", n.trim());
    }
    if r.starts_with("{|") {
        return String::from("{|");
    }
    r.chars().take(30).collect()
}

fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let titluri = std::env::args().any(|a| a == "--titluri");
    // `--pregatit`: textul pregătit al fiecărui articol, ca JSONL (id, titlu, text), pe ieșire; nimic altceva
    let pregatit_doar = std::env::args().any(|a| a == "--pregatit");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let mut pricini: BTreeMap<String, (u64, u64)> = BTreeMap::new();
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(w)) = v.cheie("text") else { continue };
        if !w.contains("||") && !w.contains("!!") {
            continue;
        }
        let titlu = match v.cheie("title") {
            Some(Json::Text(x)) => x.clone(),
            _ => String::new(),
        };
        let t = pregatit(w);
        if pregatit_doar {
            let mut o = String::from("{\"title\": ");
            o.push_str(&pachet_kronos::pyjson::scrie(&Json::Text(titlu.clone())));
            o.push_str(", \"text\": ");
            o.push_str(&pachet_kronos::pyjson::scrie(&Json::Text(t.clone())));
            o.push('}');
            println!("{}", o);
            continue;
        }
        let mut ale: BTreeMap<String, u64> = BTreeMap::new();
        let bu = bucati(&t);
        let mut acoperit: Vec<(usize, usize)> = Vec::new();
        for b in &bu {
            acoperit.push((b.a, b.z));
            if b.fel == Fel::Tabel {
                let x = &t[b.a..b.z];
                let corp = &x[2..x.len() - 2];
                let corp = match corp.find('\n') {
                    Some(k) => &corp[k + 1..],
                    None => "",
                };
                if bucati(corp).iter().any(|c| c.fel == Fel::Tabel) {
                    let n = x.split('\n').filter(|r| e_rand_de_tabel(r)).count() as u64;
                    *ale.entry(String::from("tabel_in_tabel")).or_default() += n;
                }
            }
        }
        // rândurile de tabel din afara oricărei bucăți
        let mut poz = 0;
        let randuri: Vec<&str> = t.split('\n').collect();
        let mut inceput: Vec<usize> = Vec::new();
        for r in &randuri {
            inceput.push(poz);
            poz += r.len() + 1;
        }
        let in_bucata = |i: usize| acoperit.iter().any(|&(a, z)| a <= i && i < z);
        let mut k = 0;
        while k < randuri.len() {
            if e_rand_de_tabel(randuri[k]) && !in_bucata(inceput[k]) {
                let mut j = k;
                let e_tab = |r: &str| {
                    let s = r.trim_start();
                    (s.starts_with('|') && !s.starts_with("|}")) || s.starts_with('!') || s.trim().is_empty()
                };
                while j > 0 && e_tab(randuri[j - 1]) && !in_bucata(inceput[j - 1]) {
                    j -= 1;
                }
                let desc = if j > 0 { cheie(randuri[j - 1]) } else { String::from("<început>") };
                let mut e = k;
                while e + 1 < randuri.len() && e_tab(randuri[e + 1]) && !in_bucata(inceput[e + 1]) {
                    e += 1;
                }
                let n = randuri[k..=e].iter().filter(|r| e_rand_de_tabel(r)).count() as u64;
                *ale.entry(format!("deschis_de {}", desc)).or_default() += n;
                k = e + 1;
            } else {
                k += 1;
            }
        }
        for (p, n) in ale {
            if n == 0 {
                continue;
            }
            if titluri {
                eprintln!("{}\t{}\t{}", p, n, titlu);
            }
            let e = pricini.entry(p).or_default();
            e.0 += n;
            e.1 += 1;
        }
    }
    if pregatit_doar {
        return;
    }
    let mut v: Vec<(String, (u64, u64))> = pricini.into_iter().collect();
    v.sort_by(|a, b| b.1 .0.cmp(&a.1 .0));
    let p: Vec<String> = v
        .iter()
        .map(|(k, (n, a))| format!("{{\"pricina\": {}, \"randuri\": {}, \"articole\": {}}}", pachet_kronos::pyjson::scrie(&Json::Text(k.clone())), n, a))
        .collect();
    println!("[{}]", p.join(",\n"));
}
