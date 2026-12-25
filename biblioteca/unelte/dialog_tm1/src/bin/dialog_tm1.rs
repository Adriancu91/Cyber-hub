//! `dialog_tm1 self-dialogs.json train.csv <dosar>` — pe TUF, după rețeta `dialog-en` (W2, Taskmaster-1 scris).
//! Scrie în `<dosar>`: `dialoguri.jsonl` (dialogurile care trec: id-ul, sursa, licența, scenariul, rostirile),
//! `oprite.tsv` (id-ul și regula, fără text) și `numaratori.json` (doar numere, la fel ca rândul tipărit de martor).
//! Cu `--martor iesire.jsonl` în loc de `<dosar>` scrie doar dialogurile și tipărește numărătorile (pentru comparație).
use dialog_tm1::{proceseaza, Oprit};
use std::collections::BTreeSet as SB;
use std::io::Write;

fn iesi(m: &str) -> ! {
    eprintln!("{}", m);
    std::process::exit(2)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (martor, a) = if a.first().map(|s| s.as_str()) == Some("--martor") { (true, a[1..].to_vec()) } else { (false, a) };
    if a.len() != 3 {
        iesi("folosire: dialog_tm1 [--martor] self-dialogs.json train.csv <dosar | iesire.jsonl>");
    }
    let data = std::fs::read_to_string(&a[0]).unwrap_or_else(|e| iesi(&format!("{}: {}", a[0], e)));
    let t = std::fs::read_to_string(&a[1]).unwrap_or_else(|e| iesi(&format!("{}: {}", a[1], e)));
    let antrenare: SB<String> =
        t.lines().map(|l| l.trim().trim_end_matches(',').to_string()).filter(|l| !l.is_empty()).collect();
    let cale_d = if martor {
        std::path::PathBuf::from(&a[2])
    } else {
        std::fs::create_dir_all(&a[2]).unwrap_or_else(|e| iesi(&format!("{}: {}", a[2], e)));
        std::path::Path::new(&a[2]).join("dialoguri.jsonl")
    };
    let mut w = std::io::BufWriter::new(std::fs::File::create(&cale_d).unwrap_or_else(|e| iesi(&format!("{:?}: {}", cale_d, e))));
    let mut oprite: Vec<Oprit> = Vec::new();
    let c = proceseaza(&data, &antrenare, |r| {
        w.write_all(r.as_bytes()).and_then(|_| w.write_all(b"\n")).unwrap_or_else(|e| iesi(&format!("scriere: {}", e)))
    }, &mut oprite)
    .unwrap_or_else(|e| iesi(&format!("self-dialogs.json: {}", e)));
    w.flush().unwrap_or_else(|e| iesi(&format!("scriere: {}", e)));
    if martor {
        println!("{}", c.json());
        return;
    }
    let mut t = String::from("id\tregula\n");
    for o in &oprite {
        t.push_str(&format!("{}\t{}\n", o.id, o.regula));
    }
    let d = std::path::Path::new(&a[2]);
    std::fs::write(d.join("oprite.tsv"), t).unwrap_or_else(|e| iesi(&format!("oprite.tsv: {}", e)));
    std::fs::write(d.join("numaratori.json"), c.json() + "\n").unwrap_or_else(|e| iesi(&format!("numaratori.json: {}", e)));
    eprintln!("{}", c.json());
}
