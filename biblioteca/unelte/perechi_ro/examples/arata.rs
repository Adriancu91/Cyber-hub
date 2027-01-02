//! Doar pentru citirea probei în afara hub-ului (nu se rulează pe TUF): tipărește perechile unui fișier, ca să fie citite.
//! `cargo run --example arata -- teatru <texte.jsonl> <id>` · `… definitii <articole.jsonl>` · `… proverbe <proverbe.jsonl>`
use numara_domenii::{campuri, id_si_text, Val};
use perechi_ro::{definitie, perechi_teatru, proverb, replici};
use std::io::BufRead;
fn camp(c: &[(String, Val)], k: &str) -> String {
    c.iter().find(|(x, _)| x == k).and_then(|(_, v)| if let Val::Sir(s) = v { Some(s.clone()) } else { None }).unwrap_or_default()
}
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let f = std::io::BufReader::new(std::fs::File::open(&a[1]).unwrap());
    for l in f.lines() {
        let l = l.unwrap();
        let Some(c) = campuri(&l) else { continue };
        match a[0].as_str() {
            "teatru" => { let Some((id, t)) = id_si_text(&l) else { continue }; if id != a[2] { continue; }
                let (r, _) = replici(&t);
                for (i, j) in perechi_teatru(&r) { println!("{}\tQ[{}]: {}\tR[{}]: {}", id, r[i].vorbitor, r[i].text.replace('\n', " / "), r[j].vorbitor, r[j].text.replace('\n', " / ")); } }
            "definitii" => { let Some((id, t)) = id_si_text(&l) else { continue };
                match definitie(&camp(&c, "title"), &t) { Ok(p) => println!("{}\tOK\t{}\t{}", id, p.intrebare, p.raspuns), Err(m) => println!("{}\t{}\t{}", id, m.nume(), camp(&c, "title")) } }
            _ => { if let Some(p) = proverb(&camp(&c, "pagina"), &camp(&c, "text"), &camp(&c, "explicatie")) { println!("{}\t{}\t{}", camp(&c, "id"), p.intrebare, p.raspuns); } }
        }
    }
}
