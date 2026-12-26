//! ```text
//! biblia_veche --texte texte.jsonl --prefix <începutul titlului> [--fara-titlu <titlu> …] [--fara-rezumate] --iesire <dosar>
//! ```
//! Citește ieșirea lui `texte_vechi` (`e25-pachete`; un text pe rând, `id`, `title`, `text`), păstrează doar rândurile al
//! căror `title` începe cu `--prefix`, scoate titlurile date cu `--fara-titlu` (de ex. pagina-cuprins) → `FARA_TITLU`, iar
//! cu `--fara-rezumate` scoate rezumatele de capitol ([`biblia_veche::fara_rezumate`]) și semnele `[n.↟]`
//! ([`biblia_veche::fara_sageti`]). Scrie `texte.jsonl` (`id`,
//! `title`, `text`), `afara.tsv` (id, motiv, cuvinte) și `numaratori.json` (doar numere). Cod 0; 1 la o eroare de citire,
//! un rând stricat sau un `--fara-titlu` care nu s-a găsit (nu sare nimic pe tăcute).
use aduna_set::json;
use biblia_veche::{fara_rezumate, fara_sageti};
use std::io::{BufRead, BufReader, BufWriter, Write};

fn opreste(m: &str) -> ! {
    eprintln!("biblia_veche: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (mut texte, mut iesire, mut prefix) = (None, None, None);
    let mut fara_titlu: Vec<String> = Vec::new();
    let mut rezumate = false;
    let mut i = 0;
    while i < a.len() {
        if a[i] == "--fara-rezumate" {
            rezumate = true;
            i += 1;
            continue;
        }
        let v = a.get(i + 1).cloned().unwrap_or_else(|| opreste("lipsește o valoare"));
        match a[i].as_str() {
            "--texte" => texte = Some(v),
            "--iesire" => iesire = Some(v),
            "--prefix" => prefix = Some(v),
            "--fara-titlu" => fara_titlu.push(v),
            x => opreste(&format!("argument necunoscut: {}", x)),
        }
        i += 2;
    }
    let (texte, iesire, prefix) = match (texte, iesire, prefix) {
        (Some(t), Some(e), Some(p)) => (t, e, p),
        _ => opreste("folosire: biblia_veche --texte f.jsonl --prefix P [--fara-titlu T] [--fara-rezumate] --iesire dosar"),
    };
    std::fs::create_dir_all(&iesire).unwrap_or_else(|e| opreste(&e.to_string()));
    let cr = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", iesire, n)).unwrap_or_else(|e| opreste(&e.to_string())));
    let (mut out, mut afa) = (cr("texte.jsonl"), cr("afara.tsv"));
    let f = std::fs::File::open(&texte).unwrap_or_else(|e| opreste(&format!("{}: {}", texte, e)));
    let (mut alese, mut pastrate, mut cuv_in, mut cuv_out, mut sarite) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let (mut ft_texte, mut ft_cuv, mut rz_par, mut rz_cuv, mut rz_texte, mut caps) = (0usize, 0usize, 0usize, 0usize, 0usize, 0usize);
    let mut gasite = vec![false; fara_titlu.len()];
    let (mut sg, mut sg_texte) = (0usize, 0usize);
    for (k, r) in BufReader::new(f).lines().enumerate() {
        let r = r.unwrap_or_else(|e| opreste(&e.to_string()));
        if r.trim().is_empty() {
            continue;
        }
        let v = json::citeste(&r).unwrap_or_else(|e| opreste(&format!("rândul {}: {}", k + 1, e)));
        let titlu = v.camp("title").and_then(|x| x.sir()).unwrap_or_else(|| opreste(&format!("rândul {}: fără title", k + 1)));
        if !titlu.starts_with(prefix.as_str()) {
            sarite += 1;
            continue;
        }
        alese += 1;
        let id = match v.camp("id") {
            Some(json::Val::Sir(s)) => s.clone(),
            Some(json::Val::Num(x)) if *x >= 0.0 && x.fract() == 0.0 => format!("{}", *x as u64),
            _ => opreste(&format!("rândul {}: fără id", k + 1)),
        };
        let t = v.camp("text").and_then(|x| x.sir()).unwrap_or_else(|| opreste(&format!("rândul {}: fără text", k + 1)));
        let w = t.split_whitespace().count();
        cuv_in += w;
        if let Some(j) = fara_titlu.iter().position(|x| x == titlu) {
            gasite[j] = true;
            ft_texte += 1;
            ft_cuv += w;
            writeln!(afa, "{}\tFARA_TITLU\t{}", id, w).unwrap();
            continue;
        }
        let t2 = if rezumate {
            let (t1, ns) = fara_sageti(t);
            if ns > 0 {
                sg_texte += 1;
                sg += ns;
            }
            let (t2, s) = fara_rezumate(&t1);
            caps += s.titluri_cap;
            if s.paragrafe > 0 {
                rz_texte += 1;
                rz_par += s.paragrafe;
                rz_cuv += s.cuvinte;
                writeln!(afa, "{}\tREZUMAT_CAP\t{}", id, s.cuvinte).unwrap();
            }
            t2
        } else {
            t.to_string()
        };
        pastrate += 1;
        cuv_out += t2.split_whitespace().count();
        let mut o = String::from("{\"id\": ");
        json::scrie_sir(&mut o, &id);
        o.push_str(", \"title\": ");
        json::scrie_sir(&mut o, titlu);
        o.push_str(", \"text\": ");
        json::scrie_sir(&mut o, &t2);
        o.push('}');
        writeln!(out, "{}", o).unwrap();
    }
    out.flush().unwrap();
    afa.flush().unwrap();
    if let Some(j) = gasite.iter().position(|g| !g) {
        opreste(&format!("--fara-titlu negăsit: {}", fara_titlu[j]));
    }
    let n = format!(
        "{{\n \"program\": \"biblia_veche 0.1.0\",\n \"rezumate_scoase\": {},\n \"randuri_sarite_alt_titlu\": {},\n \"texte_alese\": {},\n \"cuvinte_alese\": {},\n \"FARA_TITLU\": {{\"texte\": {}, \"cuvinte\": {}}},\n \"REZUMAT_CAP\": {{\"texte\": {}, \"paragrafe\": {}, \"cuvinte\": {}, \"titluri_cap\": {}}},\n \"SAGETI\": {{\"texte\": {}, \"semne\": {}}},\n \"texte_pastrate\": {},\n \"cuvinte_pastrate\": {}\n}}\n",
        rezumate, sarite, alese, cuv_in, ft_texte, ft_cuv, rz_texte, rz_par, rz_cuv, caps, sg_texte, sg, pastrate, cuv_out
    );
    std::fs::write(format!("{}/numaratori.json", iesire), n).unwrap_or_else(|e| opreste(&e.to_string()));
}
