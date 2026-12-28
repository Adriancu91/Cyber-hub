//! ```text
//! europarl_ro <europarl-v7.ro-en.ro> <dosar-iesire>
//! ```
//! Scrie `texte.jsonl` (`{"id": "ep7-NNNNNN", "randuri", "cuvinte", "text"}` pe rând, în ordinea din sursă) și
//! `numaratori.json` (doar numere și versiunea), la fel ca martorul Python. Cod 0; 1 la o eroare.
use aduna_set::json::scrie_sir;
use europarl_ro::*;
use std::io::Write;

fn opreste(m: &str) -> ! {
    eprintln!("europarl_ro: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.len() != 2 {
        opreste("folosire: europarl_ro <fisier.ro> <dosar-iesire>");
    }
    let date = std::fs::read(&a[0]).unwrap_or_else(|_| opreste("nu pot citi fișierul"));
    let t = String::from_utf8(date).unwrap_or_else(|_| opreste("fișierul nu e UTF-8"));
    let mut s = Strangere::default();
    let mut rest: &str = &t;
    while !rest.is_empty() {
        let (rand, dupa) = match rest.find('\n') {
            Some(i) => (&rest[..=i], &rest[i + 1..]),
            None => (rest, ""),
        };
        s.rand(rand);
        rest = dupa;
    }
    s.sfarsit();
    let mut n = s.n.clone();
    let alese = alege(&s.texte, &mut n);
    std::fs::create_dir_all(&a[1]).unwrap_or_else(|_| opreste("nu pot face dosarul"));
    let d = std::path::Path::new(&a[1]);
    let mut o = std::io::BufWriter::new(std::fs::File::create(d.join("texte.jsonl")).unwrap_or_else(|_| opreste("texte.jsonl")));
    for x in &alese {
        let mut l = format!("{{\"id\": \"ep7-{:06}\", \"randuri\": {}, \"cuvinte\": {}, \"text\": ", x.index, x.randuri, x.cuvinte);
        scrie_sir(&mut l, &x.text);
        l.push_str("}\n");
        o.write_all(l.as_bytes()).unwrap_or_else(|_| opreste("scriere"));
    }
    o.flush().unwrap_or_else(|_| opreste("scriere"));
    let mut v: Vec<(&str, String)> = vec![
        ("randuri_intrare", n.randuri_intrare.to_string()),
        ("cuvinte_intrare", n.cuvinte_intrare.to_string()),
        ("EP0_rand_gol", n.ep0_rand_gol.to_string()),
        ("EP0_rand_gol_dupa", n.ep0_rand_gol_dupa.to_string()),
        ("EP1_litere_sedila", n.ep1_litere_sedila.to_string()),
        ("EP2_eticheta_scoasa", n.ep2_eticheta_scoasa.to_string()),
        ("EP3_rol_scos", n.ep3_rol_scos.to_string()),
        ("EP7_numar_scos", n.ep7_numar_scos.to_string()),
        ("EP7_paranteza_scoasa", n.ep7_paranteza_scoasa.to_string()),
        ("texte_toate", n.texte_toate.to_string()),
        ("EP5_texte_scurte", n.ep5_texte_scurte.to_string()),
        ("EP5_cuvinte_scurte", n.ep5_cuvinte_scurte.to_string()),
        ("EP6_dubluri", n.ep6_dubluri.to_string()),
        ("texte_raft", n.texte_raft.to_string()),
        ("cuvinte_raft", n.cuvinte_raft.to_string()),
        ("versiune", format!("\"{}\"", VERSIUNE)),
    ];
    v.sort();
    let corp: Vec<String> = v.iter().map(|(k, x)| format!(" \"{}\": {}", k, x)).collect();
    std::fs::write(d.join("numaratori.json"), format!("{{\n{}\n}}\n", corp.join(",\n"))).unwrap_or_else(|_| opreste("numaratori.json"));
    eprintln!("{:?}", n);
}
