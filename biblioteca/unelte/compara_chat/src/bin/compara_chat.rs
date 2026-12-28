//! ```text
//! compara_chat --original <discuția scoasă din chat .txt> --indreptat <fișierul îndreptat de Adrian .txt> --iesire <dosar>
//! ```
//! Scrie în `--iesire`:
//! - `numaratori.json` — doar numere și sume SHA-256 (singurul fișier care poate merge în hub);
//! - `raport.txt` — pentru Adrian, în română: numerele și fiecare pereche doar cu numărul ei;
//! - `kronos-primit.jsonl` — perechile lăsate („răspuns al lui Kronos, primit de Adrian”);
//! - `adrian-scris.jsonl` — perechile îndreptate și adăugate („răspuns scris de Adrian”).
//!
//! Cod 0; 1 la o eroare (fișier lipsă, fișier care nu e UTF-8, argument greșit). Nu sare nimic pe tăcute.
use compara_chat::ruleaza;
use std::path::Path;

fn opreste(m: &str) -> ! {
    eprintln!("compara_chat: {}", m);
    std::process::exit(1)
}

fn citeste_text(cale: &str) -> String {
    let octeti = match std::fs::read(cale) {
        Ok(o) => o,
        Err(e) => opreste(&format!("nu pot citi {}: {}", cale, e)),
    };
    match String::from_utf8(octeti) {
        Ok(t) => t,
        Err(_) => opreste(&format!("{} nu e text UTF-8 (salvează-l ca text simplu, UTF-8)", cale)),
    }
}

fn main() {
    let (mut original, mut indreptat, mut iesire) = (None, None, None);
    let mut a = std::env::args().skip(1);
    while let Some(x) = a.next() {
        let loc = match x.as_str() {
            "--original" => &mut original,
            "--indreptat" => &mut indreptat,
            "--iesire" => &mut iesire,
            alt => opreste(&format!(
                "argument necunoscut: {}\nfolosire: compara_chat --original <fisier> --indreptat <fisier> --iesire <dosar>",
                alt
            )),
        };
        match a.next() {
            Some(v) => *loc = Some(v),
            None => opreste(&format!("lipsește valoarea după {}", x)),
        }
    }
    let (original, indreptat, iesire) = match (original, indreptat, iesire) {
        (Some(o), Some(i), Some(d)) => (o, i, d),
        _ => opreste("folosire: compara_chat --original <fisier> --indreptat <fisier> --iesire <dosar>"),
    };
    let text_a = citeste_text(&original);
    let text_b = citeste_text(&indreptat);
    let r = ruleaza(&text_a, &text_b);
    if let Err(e) = std::fs::create_dir_all(&iesire) {
        opreste(&format!("nu pot face dosarul {}: {}", iesire, e));
    }
    for (nume, text) in [
        ("numaratori.json", &r.numaratori_json),
        ("raport.txt", &r.raport),
        ("kronos-primit.jsonl", &r.kronos_primit),
        ("adrian-scris.jsonl", &r.adrian_scris),
    ] {
        let cale = Path::new(&iesire).join(nume);
        if let Err(e) = std::fs::write(&cale, text) {
            opreste(&format!("nu pot scrie {}: {}", cale.display(), e));
        }
    }
    let n = &r.rezultat.numere;
    println!(
        "compara_chat: lăsate {}, îndreptate {}, scoase {}, adăugate {}; rata greșelilor {}; raportul: {}",
        n.lasate,
        n.indreptate,
        n.scoase,
        n.adaugate,
        match n.rata_la_mie() {
            Some(x) => format!("{} / {} = {} la mie", n.greseli(), n.din(), x),
            None => String::from("nu se poate socoti (nicio pereche)"),
        },
        Path::new(&iesire).join("raport.txt").display()
    );
}
