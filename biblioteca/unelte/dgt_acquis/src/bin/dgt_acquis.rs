//! ```text
//! dgt_acquis --ro data.ro.txt --a1 data.a1.txt --iesire <dosar> [--persoane]
//! ```
//! Cele două fișiere, dezarhivate, din pachetul „paragraph level” al DGT-Acquis (`rafturi/legi.md` §10). Scrie:
//! `docs.jsonl` (`{"id", "paragrafe", "cuvinte", "text"}` pe rând, în ordinea din sursă), `afara.tsv`
//! (`id⇥motiv⇥cuvinte⇥tipar`), `numaratori.json` (doar numere). Cod 0; 1 la o eroare (nu sare nimic pe tăcute).
use aduna_set::json::scrie_sir;
use dgt_acquis::*;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn opreste(m: &str) -> ! {
    eprintln!("dgt_acquis: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let ro = ia("--ro").unwrap_or_else(|| opreste("lipsește --ro"));
    let a1 = ia("--a1").unwrap_or_else(|| opreste("lipsește --a1"));
    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    let persoane = a.iter().any(|x| x == "--persoane");
    std::fs::create_dir_all(&iesire).unwrap_or_else(|_| opreste("nu pot face dosarul"));
    let fis = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", iesire, n)).unwrap_or_else(|_| opreste("nu pot scrie")));
    let (mut docs, mut af) = (fis("docs.jsonl"), fis("afara.tsv"));
    let deschide = |f: &str| BufReader::new(std::fs::File::open(f).unwrap_or_else(|_| opreste("nu pot deschide un fișier")));
    let (mut lr, mut la) = (deschide(&ro).lines(), deschide(&a1).lines());
    let mut g = Grupare::default();
    let (mut randuri, mut scrise, mut cuv_scrise, mut scurt, mut pers, mut cuv_afara) = (0usize, 0usize, 0usize, 0usize, 0usize, 0usize);
    let mut trateaza = |d: Document, docs: &mut BufWriter<std::fs::File>, af: &mut BufWriter<std::fs::File>| {
        let t = d.text();
        let n = cuvinte(&t);
        match motiv_afara(&t, persoane) {
            Some((m, tip)) => {
                if m == "SCURT" { scurt += 1 } else { pers += 1 }
                cuv_afara += n;
                writeln!(af, "{}\t{}\t{}\t{}", d.id, m, n, tip.unwrap_or("")).unwrap_or_else(|_| opreste("scriere"));
            }
            None => {
                scrise += 1;
                cuv_scrise += n;
                let mut o = String::from("{\"id\":");
                scrie_sir(&mut o, &d.id);
                o.push_str(&format!(",\"paragrafe\":{},\"cuvinte\":{},\"text\":", d.paragrafe.len(), n));
                scrie_sir(&mut o, &t);
                o.push('}');
                writeln!(docs, "{}", o).unwrap_or_else(|_| opreste("scriere"));
            }
        }
    };
    loop {
        match (lr.next(), la.next()) {
            (None, None) => break,
            (Some(r), Some(n)) => {
                let (r, n) = (r.unwrap_or_else(|_| opreste("citire --ro (nu e UTF-8?)")), n.unwrap_or_else(|_| opreste("citire --a1")));
                randuri += 1;
                if let Some(d) = g.rand(&n, &r) {
                    trateaza(d, &mut docs, &mut af);
                }
            }
            _ => opreste("DA0: --ro și --a1 nu au același număr de rânduri"),
        }
    }
    if let Some(d) = g.sfarsit() {
        trateaza(d, &mut docs, &mut af);
    }
    docs.flush().unwrap_or_else(|_| opreste("scriere"));
    af.flush().unwrap_or_else(|_| opreste("scriere"));
    let j = format!(
        "{{\n \"program\": \"{}{}\",\n \"randuri\": {},\n \"randuri_ro_goale\": {},\n \"documente_fara_ro\": {},\n \"reluate\": {},\n \"documente_scrise\": {},\n \"cuvinte_scrise\": {},\n \"afara_SCURT\": {},\n \"afara_PERSOANE\": {},\n \"cuvinte_afara\": {}\n}}\n",
        VERSIUNE, if persoane { " --persoane" } else { "" }, randuri, g.randuri_goale, g.fara_ro, g.reluate, scrise, cuv_scrise, scurt, pers, cuv_afara
    );
    std::fs::write(format!("{}/numaratori.json", iesire), j).unwrap_or_else(|_| opreste("scriere"));
}
