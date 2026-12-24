//! `alege_titluri legaturi --xml <bucata.xml> --id <id>`  → lista de titluri (un rând pe titlu) pe ieșire;
//! `alege_titluri alege --lista <titluri.txt> --rafturi <rafturi.tsv>` → rândurile alese pe ieșire, numărătorile pe
//! ecranul de erori (`lista`, `gasite`, `lipsa`) și titlurile lipsă în `<lista>.lipsa`.
use alege_titluri::{alege, legaturi, pagina_din_xml};
use std::fs;
use std::io::Write;

fn arg(a: &[String], n: &str) -> Option<String> { a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()) }

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let out = std::io::stdout();
    let mut out = out.lock();
    match a.first().map(|s| s.as_str()) {
        Some("legaturi") => {
            let xml = fs::read_to_string(arg(&a, "--xml").expect("--xml")).expect("nu pot citi XML-ul");
            let id: u64 = arg(&a, "--id").and_then(|x| x.parse().ok()).expect("--id <număr>");
            let Some(t) = pagina_din_xml(&xml, id) else { eprintln!("pagina {id} nu e în bucată"); std::process::exit(1) };
            let l = legaturi(&t);
            for x in &l { writeln!(out, "{x}").unwrap(); }
            eprintln!("{{\"pagina\":{},\"titluri\":{}}}", id, l.len());
        }
        Some("alege") => {
            let fl = arg(&a, "--lista").expect("--lista");
            let lista: Vec<String> = fs::read_to_string(&fl).expect("lista").lines().filter(|l| !l.is_empty()).map(String::from).collect();
            let r = fs::read_to_string(arg(&a, "--rafturi").expect("--rafturi")).expect("rafturi.tsv");
            let (g, lipsa) = alege(&lista, &r);
            for x in &g { writeln!(out, "{x}").unwrap(); }
            fs::write(format!("{fl}.lipsa"), lipsa.join("\n")).expect("scriere");
            eprintln!("{{\"lista\":{},\"gasite\":{},\"lipsa\":{}}}", lista.len(), g.len(), lipsa.len());
        }
        _ => { eprintln!("folosire: alege_titluri legaturi --xml <f> --id <n> | alege --lista <f> --rafturi <f>"); std::process::exit(2); }
    }
}
