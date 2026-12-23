//! `desface <examen> <dosarul EXAMEN> <dosarul de ieșire> [--fara-verificare] [--texte <id/text.jsonl>]`
//! Programul de lângă bibliotecă (cu `std`, doar pentru disc): scrie fișierele desfăcute și ce scrie Python pe ecran.
//! `--fara-verificare`: la raționament / planificare ca la Python; la cod = `--fara-teste` (altfel: sumele, fără teste).
//! `--texte`: la context, rândurile {"id": …, "text": …} scoase din parquet-ul FineWeb-2 (atunci se face și C2 + C3).

use std::collections::BTreeMap;
use std::fs::File;
use std::io::Write;
use std::path::PathBuf;
use std::process::ExitCode;

use desface_examene::{cod, context, json, planificare, rationament, Disc, Eroare};

struct Dosar(PathBuf);

impl Disc for Dosar {
    fn citeste(&self, nume: &str) -> Option<Vec<u8>> {
        std::fs::read(self.0.join(nume)).ok()
    }
}

fn main() -> ExitCode {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.len() < 3 {
        eprintln!("folosire: desface <rationament|planificare|context|cod> <EXAMEN> <ieșire> [--fara-verificare] [--texte F]");
        return ExitCode::from(2);
    }
    let (examen, disc, iesire) = (a[0].as_str(), Dosar(PathBuf::from(&a[1])), PathBuf::from(&a[2]));
    let fara = a.iter().any(|x| x == "--fara-verificare");
    let texte: Option<Vec<(String, String)>> = a.iter().position(|x| x == "--texte").map(|i| {
        let b = std::fs::read(&a[i + 1]).expect("nu pot citi --texte");
        json::citeste_jsonl(&b)
            .expect("--texte nu e JSONL")
            .iter()
            .map(|r| {
                (r.cheie("id").unwrap().text().unwrap().to_string(), r.cheie("text").unwrap().text().unwrap().to_string())
            })
            .collect()
    });
    std::fs::create_dir_all(&iesire).expect("nu pot face dosarul de ieșire");
    let mut deschise: BTreeMap<String, File> = BTreeMap::new();
    let mut scrie = |nume: &str, b: &[u8]| {
        let f = deschise
            .entry(nume.to_string())
            .or_insert_with(|| File::create(iesire.join(nume)).expect("nu pot scrie fișierul desfăcut"));
        f.write_all(b).expect("nu pot scrie");
    };
    let r = match examen {
        "rationament" => rationament::principal(&disc, fara, &mut scrie),
        "planificare" => planificare::principal(&disc, fara, &mut scrie),
        "context" => context::principal(&disc, texte.as_deref(), &mut scrie),
        "cod" => cod::principal(&disc, !fara, &mut scrie),
        _ => {
            eprintln!("examen necunoscut: {}", examen);
            return ExitCode::from(2);
        }
    };
    print!("{}", r.ecran);
    match r.iesire {
        Ok(c) => ExitCode::from(c as u8),
        Err(Eroare::Refuz(m)) => {
            eprintln!("{}", m);
            ExitCode::from(1)
        }
        Err(Eroare::Python(n)) => {
            eprintln!("oprit ca Python, cu {}", n);
            ExitCode::from(1)
        }
    }
}
