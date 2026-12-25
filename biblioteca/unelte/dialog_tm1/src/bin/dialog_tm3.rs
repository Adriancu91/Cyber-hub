//! `dialog_tm3 <dosar> data_00.json … data_19.json` — pe TUF, după rețeta `dialog-en` W3 (Taskmaster-3).
//! Scrie în `<dosar>`: `dialoguri.jsonl` (dialogurile care trec: id-ul, sursa, licența, scenariul, rostirile),
//! `oprite.tsv` (id-ul și regula, fără text) și `numaratori.json` (doar numere, la fel ca rândul tipărit de martor).
//! Cu `--martor iesire.jsonl` în loc de `<dosar>` scrie doar dialogurile și tipărește numărătorile (pentru comparație).
use dialog_tm1::tm3::proceseaza;
use std::io::Write;

fn iesi(m: &str) -> ! {
    eprintln!("{}", m);
    std::process::exit(2)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (martor, a) = if a.first().map(|s| s.as_str()) == Some("--martor") { (true, a[1..].to_vec()) } else { (false, a) };
    if a.len() < 2 {
        iesi("folosire: dialog_tm3 [--martor] <dosar | iesire.jsonl> data_00.json [data_01.json …]");
    }
    let date: Vec<String> =
        a[1..].iter().map(|f| std::fs::read_to_string(f).unwrap_or_else(|e| iesi(&format!("{}: {}", f, e)))).collect();
    let refs: Vec<&str> = date.iter().map(|s| s.as_str()).collect();
    let cale_d = if martor {
        std::path::PathBuf::from(&a[0])
    } else {
        std::fs::create_dir_all(&a[0]).unwrap_or_else(|e| iesi(&format!("{}: {}", a[0], e)));
        std::path::Path::new(&a[0]).join("dialoguri.jsonl")
    };
    let mut w = std::io::BufWriter::new(std::fs::File::create(&cale_d).unwrap_or_else(|e| iesi(&format!("{:?}: {}", cale_d, e))));
    let mut oprite = Vec::new();
    let c = proceseaza(&refs, |r| {
        w.write_all(r.as_bytes()).and_then(|_| w.write_all(b"\n")).unwrap_or_else(|e| iesi(&format!("scriere: {}", e)))
    }, &mut oprite)
    .unwrap_or_else(|e| iesi(&format!("data_*.json: {}", e)));
    w.flush().unwrap_or_else(|e| iesi(&format!("scriere: {}", e)));
    if martor {
        println!("{}", c.json());
        return;
    }
    let mut t = String::from("id\tregula\n");
    for (id, r) in &oprite {
        t.push_str(&format!("{}\t{}\n", id, r));
    }
    let d = std::path::Path::new(&a[0]);
    std::fs::write(d.join("oprite.tsv"), t).unwrap_or_else(|e| iesi(&format!("oprite.tsv: {}", e)));
    std::fs::write(d.join("numaratori.json"), c.json() + "\n").unwrap_or_else(|e| iesi(&format!("numaratori.json: {}", e)));
    eprintln!("{}", c.json());
}
