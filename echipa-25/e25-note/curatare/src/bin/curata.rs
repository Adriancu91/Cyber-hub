//! `curata INTRARE PREFIX [--cod utf8|cp1250|latin2|latin1] [--fara diacritice|forma] [--lipeste]`
//! Scrie PREFIX.txt (textul curățat), PREFIX.jurnal.jsonl, PREFIX.ambigue.jsonl, PREFIX.rezumat.json.
//! `curata --intoarce TEXT JURNAL IESIRE` scrie textul de la început (din textul curățat și jurnal).
//! `curata --dubluri TEXTE.jsonl PREFIX` scrie PREFIX.dubluri.jsonl și PREFIX.dubluri-rezumat.json (§3, §3b: și „cuprins în”).
//! `curata --limba TEXTE.jsonl PREFIX` scrie PREFIX.limba.jsonl și PREFIX.limba-rezumat.json (§4).
//! `curata --sita TEXTE.jsonl PREFIX [--limba ro|en]` scrie PREFIX.sita.jsonl și PREFIX.sita-rezumat.json (§5).
//! Coduri de ieșire: 0 bine; 2 apel greșit, fișier care nu se citește sau nu e în codarea cerută.

use curatare::cod::{decodeaza, Cod};
use std::process::exit;

fn opreste(m: &str) -> ! {
    eprintln!("curata: {}", m);
    exit(2)
}

fn scrie(cale: &str, s: &str) {
    if let Err(e) = std::fs::write(cale, s.as_bytes()) {
        opreste(&format!("nu pot scrie {}: {}", cale, e));
    }
}

fn citeste(cale: &str) -> Vec<u8> {
    std::fs::read(cale).unwrap_or_else(|e| opreste(&format!("nu pot citi {}: {}", cale, e)))
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.first().map(|s| s.as_str()) == Some("--intoarce") {
        if a.len() != 4 {
            opreste("folosire: curata --intoarce TEXT JURNAL IESIRE");
        }
        let t = String::from_utf8(citeste(&a[1])).unwrap_or_else(|_| opreste("textul nu e UTF-8"));
        let j = String::from_utf8(citeste(&a[2])).unwrap_or_else(|_| opreste("jurnalul nu e UTF-8"));
        match curatare::jurnal::intoarce(&t, &j) {
            Ok(s) => scrie(&a[3], &s),
            Err(m) => opreste(&m),
        }
        return;
    }
    if a.first().map(|s| s.as_str()) == Some("--dubluri") {
        if a.len() != 3 {
            opreste("folosire: curata --dubluri TEXTE.jsonl PREFIX");
        }
        let s = String::from_utf8(citeste(&a[1])).unwrap_or_else(|_| opreste("fișierul cu texte nu e UTF-8"));
        let docs = curatare::dubluri::citeste_docs(&s).unwrap_or_else(|m| opreste(&m));
        let (rap, rez) = curatare::dubluri::dubluri(&docs);
        scrie(&format!("{}.dubluri.jsonl", a[2]), &rap);
        scrie(&format!("{}.dubluri-rezumat.json", a[2]), &rez);
        return;
    }
    if a.first().map(|s| s.as_str()) == Some("--limba") {
        if a.len() != 3 {
            opreste("folosire: curata --limba TEXTE.jsonl PREFIX");
        }
        let s = String::from_utf8(citeste(&a[1])).unwrap_or_else(|_| opreste("fișierul cu texte nu e UTF-8"));
        let docs = curatare::dubluri::citeste_docs(&s).unwrap_or_else(|m| opreste(&m));
        let (r, rez) = curatare::limba::raport(&docs);
        scrie(&format!("{}.limba.jsonl", a[2]), &r);
        scrie(&format!("{}.limba-rezumat.json", a[2]), &rez);
        return;
    }
    if a.first().map(|s| s.as_str()) == Some("--sita") {
        let raft = match (a.len(), a.get(3).map(|s| s.as_str()), a.get(4).map(|s| s.as_str())) {
            (3, _, _) => "ro",
            (5, Some("--limba"), Some("ro")) => "ro",
            (5, Some("--limba"), Some("en")) => "en",
            _ => opreste("folosire: curata --sita TEXTE.jsonl PREFIX [--limba ro|en]"),
        };
        let s = String::from_utf8(citeste(&a[1])).unwrap_or_else(|_| opreste("fișierul cu texte nu e UTF-8"));
        let docs = curatare::dubluri::citeste_docs(&s).unwrap_or_else(|m| opreste(&m));
        let (r, rez) = curatare::sita::sita(&docs, raft);
        scrie(&format!("{}.sita.jsonl", a[2]), &r);
        scrie(&format!("{}.sita-rezumat.json", a[2]), &rez);
        return;
    }
    let mut poz = Vec::new();
    let mut cod: Option<Cod> = None;
    let mut opt = curatare::Optiuni::default();
    let mut i = 0;
    while i < a.len() {
        if a[i] == "--cod" {
            i += 1;
            cod = Some(a.get(i).and_then(|s| Cod::din_nume(s)).unwrap_or_else(|| opreste("--cod cere utf8, cp1250, latin2 sau latin1")));
        } else if a[i] == "--lipeste" {
            opt.lipire = true;
        } else if a[i] == "--fara" {
            i += 1;
            match a.get(i).map(|s| s.as_str()) {
                Some("diacritice") => opt.diacritice = false,
                Some("forma") => opt.forma = false,
                _ => opreste("--fara cere diacritice sau forma"),
            }
        } else {
            poz.push(a[i].clone());
        }
        i += 1;
    }
    if poz.len() != 2 {
        opreste("folosire: curata INTRARE PREFIX [--cod utf8|cp1250|latin2|latin1] [--fara diacritice|forma] [--lipeste]");
    }
    let date = citeste(&poz[0]);
    let text = match decodeaza(&date, cod.unwrap_or(Cod::Utf8)) {
        Ok(s) => s,
        Err(k) => opreste(&match cod {
            None => format!("fișierul nu e UTF-8 valid (octetul {}); alege --cod cp1250, latin2 sau latin1", k),
            Some(_) => format!("octetul {} nu există în codarea aleasă", k),
        }),
    };
    let r = curatare::curata_cu(&text, opt);
    let p = &poz[1];
    scrie(&format!("{}.txt", p), &r.text());
    scrie(&format!("{}.jurnal.jsonl", p), &r.jurnal());
    scrie(&format!("{}.ambigue.jsonl", p), &r.ambigue());
    scrie(&format!("{}.rezumat.json", p), &r.rezumat());
}
