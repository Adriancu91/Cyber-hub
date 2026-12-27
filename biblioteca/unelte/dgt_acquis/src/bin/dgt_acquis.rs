//! ```text
//! dgt_acquis --ro data.ro.txt --a1 a1.txt --iesire <dosar> [--persoane] [--serii l,ce]
//! ```
//! Cele două fișiere, dezarhivate, din pachetul „paragraph level” al DGT-Acquis (`rafturi/legi.md` §10). Două treceri prin
//! fișiere: prima numără cuvintele de început de paragraf (DA10), a doua scrie. Scrie:
//! `docs.jsonl` (`{"id", "serie", "an", "paragrafe", "cuvinte", "text"}` pe rând, în ordinea din sursă), `afara.tsv`
//! (`id⇥motiv⇥cuvinte⇥tipar`), `numaratori.json` (doar numere). Cod 0; 1 la o eroare (nu sare nimic pe tăcute).
use aduna_set::json::scrie_sir;
use dgt_acquis::*;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn opreste(m: &str) -> ! {
    eprintln!("dgt_acquis: {}", m);
    std::process::exit(1)
}

/// O trecere prin cele două fișiere: `f` primește fiecare document încheiat. Întoarce (rânduri, grupare).
fn parcurge(ro: &str, a1: &str, mut f: impl FnMut(Document)) -> (usize, Grupare) {
    let deschide = |p: &str| BufReader::new(std::fs::File::open(p).unwrap_or_else(|_| opreste("nu pot deschide un fișier")));
    let (mut lr, mut la) = (deschide(ro).lines(), deschide(a1).lines());
    let mut g = Grupare::default();
    let mut randuri = 0usize;
    loop {
        match (lr.next(), la.next()) {
            (None, None) => break,
            (Some(r), Some(n)) => {
                let (r, n) = (r.unwrap_or_else(|_| opreste("citire --ro (nu e UTF-8?)")), n.unwrap_or_else(|_| opreste("citire --a1")));
                randuri += 1;
                if let Some(d) = g.rand(&n, &r) {
                    f(d);
                }
            }
            _ => opreste("DA0: --ro și --a1 nu au același număr de rânduri"),
        }
    }
    if let Some(d) = g.sfarsit() {
        f(d);
    }
    (randuri, g)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let ro = ia("--ro").unwrap_or_else(|| opreste("lipsește --ro"));
    let a1 = ia("--a1").unwrap_or_else(|| opreste("lipsește --a1"));
    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    let persoane = a.iter().any(|x| x == "--persoane");
    let serii: Vec<String> = ia("--serii").map(|v| v.split(',').map(String::from).collect()).unwrap_or_default();
    let in_serii = |id: &str| serii.is_empty() || serii.iter().any(|x| x.as_str() == serie_an(id).0);

    // Prima trecere (DA10): câte paragrafe deschide fiecare cuvânt, după DA9, în seriile alese.
    let mut numarate: Vec<(String, usize)> = Vec::new();
    parcurge(&ro, &a1, |mut d| {
        if !in_serii(&d.id) {
            return;
        }
        virgula(&mut d.paragrafe);
        scoate_titlu_dublu(&mut d.paragrafe);
        for p in &d.paragrafe {
            if let Some(w) = cuvant_de_inceput(p) {
                match numarate.binary_search_by(|(x, _)| x.as_str().cmp(w)) {
                    Ok(i) => numarate[i].1 += 1,
                    Err(i) => numarate.insert(i, (String::from(w), 1)),
                }
            }
        }
    });
    let lista = lista_inceputuri(&numarate);

    // A doua trecere: scrierea.
    std::fs::create_dir_all(&iesire).unwrap_or_else(|_| opreste("nu pot face dosarul"));
    let fis = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", iesire, n)).unwrap_or_else(|_| opreste("nu pot scrie")));
    let (mut docs, mut af) = (fis("docs.jsonl"), fis("afara.tsv"));
    let (mut scrise, mut cuv_scrise, mut cuv_afara) = (0usize, 0usize, 0usize);
    const MOTIVE: [&str; 7] = ["SERIE", "CUPRINS", "SCURT", "PERSOANE", "NU_E_PROZA_RO", "DUBLURA", "APROAPE_DUBLURA"];
    let mut pe_motiv = [0usize; 7];
    let (mut vazute, mut sabloane): (Vec<u64>, Vec<u64>) = (Vec::new(), Vec::new());
    let mut sedile = 0usize;
    let (mut titlu_dublu, mut lipite, mut formule_p, mut formule_c) = (0usize, 0usize, 0usize, 0usize);
    let (randuri, g) = parcurge(&ro, &a1, |mut d| {
        sedile += virgula(&mut d.paragrafe);
        if scoate_titlu_dublu(&mut d.paragrafe) {
            titlu_dublu += 1;
        }
        lipite += desparte_lipite(&mut d.paragrafe, &lista);
        let (fp, fc) = scoate_formule(&mut d.paragrafe);
        formule_p += fp;
        formule_c += fc;
        if d.paragrafe.is_empty() {
            d.paragrafe.push(String::new());
        }
        let t = d.text();
        let n = cuvinte(&t);
        let k = cheie_sablon(&d.paragrafe);
        match motiv_v3(&d.id, &t, Some(&k), persoane, &serii, &mut vazute, &mut sabloane) {
            Some((m, tip)) => {
                pe_motiv[MOTIVE.iter().position(|x| *x == m).unwrap_or_else(|| opreste("motiv necunoscut"))] += 1;
                cuv_afara += n;
                writeln!(af, "{}\t{}\t{}\t{}", d.id, m, n, tip.unwrap_or("")).unwrap_or_else(|_| opreste("scriere"));
            }
            None => {
                scrise += 1;
                cuv_scrise += n;
                let mut o = String::from("{\"id\":");
                scrie_sir(&mut o, &d.id);
                let (se, an) = serie_an(&d.id);
                o.push_str(",\"serie\":");
                scrie_sir(&mut o, se);
                o.push_str(&format!(",\"an\":{}", an));
                o.push_str(&format!(",\"paragrafe\":{},\"cuvinte\":{},\"text\":", d.paragrafe.len(), n));
                scrie_sir(&mut o, &t);
                o.push('}');
                writeln!(docs, "{}", o).unwrap_or_else(|_| opreste("scriere"));
            }
        }
    });
    docs.flush().unwrap_or_else(|_| opreste("scriere"));
    af.flush().unwrap_or_else(|_| opreste("scriere"));
    let mut j = format!(
        "{{\n \"program\": \"{}{}{}\",\n \"randuri\": {},\n \"randuri_ro_goale\": {},\n \"documente_fara_ro\": {},\n \"reluate\": {},\n \"documente_scrise\": {},\n \"cuvinte_scrise\": {},\n",
        VERSIUNE,
        if persoane { " --persoane" } else { "" },
        if serii.is_empty() { String::new() } else { format!(" --serii {}", serii.join(",")) },
        randuri, g.randuri_goale, g.fara_ro, g.reluate, scrise, cuv_scrise
    );
    for (m, k) in MOTIVE.iter().zip(pe_motiv.iter()) {
        j.push_str(&format!(" \"afara_{}\": {},\n", m, k));
    }
    j.push_str(&format!(
        " \"cuvinte_afara\": {},\n \"titlu_dublu_scos\": {},\n \"lista_inceputuri\": {},\n \"lipite_despartite\": {},\n \"formule_paragrafe_scoase\": {},\n \"formule_cuvinte_scoase\": {},\n \"sedile_virgula\": {}\n}}\n",
        cuv_afara, titlu_dublu, lista.len(), lipite, formule_p, formule_c, sedile
    ));
    std::fs::write(format!("{}/numaratori.json", iesire), j).unwrap_or_else(|_| opreste("scriere"));
}
