//! Programul pentru disc (cu `std`): `note_r4 noteaza …` și `note_r4 scurgeri …`, cu aceleași opțiuni ca programele Python.
//!
//!     note_r4 noteaza --dest D --raspunsuri biti.jsonl --excluse scurgeri_r4.json --iesire nota_r4.json
//!     note_r4 scurgeri --dest D --antrenare a.txt [b.jsonl …] [--data-surse 2024-04-30] [--caractere N] --iesire s.json
//! Refuzurile merg pe stderr cu codul 1, ca `SystemExit("REFUZ: …")`; o excepție Python → numele ei pe stderr, codul 1.

use std::path::{Path, PathBuf};
use std::process::exit;
use std::time::Instant;

use note_r4::{noteaza, scurgeri, Eroare};

fn opt(a: &[String], k: &str) -> Option<String> {
    a.iter().position(|x| x == k).and_then(|i| a.get(i + 1).cloned())
}

fn obligatoriu(a: &[String], k: &str) -> String {
    opt(a, k).unwrap_or_else(|| {
        eprintln!("eroare: lipsește {}", k);
        exit(2)
    })
}

fn termina(e: Result<i32, Eroare>) -> ! {
    match e {
        Ok(n) => exit(n),
        Err(e) => {
            eprintln!("{}", e.mesaj());
            exit(1)
        }
    }
}

struct DiscFs;
impl scurgeri::Disc for DiscFs {
    fn citeste(&self, cale: &str) -> Option<Vec<u8>> {
        std::fs::read(cale).ok()
    }
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    match a.first().map(|s| s.as_str()) {
        Some("noteaza") => {
            let dest = PathBuf::from(obligatoriu(&a, "--dest"));
            let rasp = obligatoriu(&a, "--raspunsuri");
            let exc = obligatoriu(&a, "--excluse");
            let iesire = obligatoriu(&a, "--iesire");
            let man = std::fs::read(dest.join("MANIFEST.json")).ok();
            let itemi = std::fs::read(dest.join(noteaza::ITEMI)).ok();
            let sc = std::fs::read(&exc).ok();
            let r = std::fs::read(&rasp).ok();
            let nume = Path::new(&rasp).file_name().map(|n| n.to_string_lossy().into_owned()).unwrap_or_default();
            let rez = noteaza::principal(&noteaza::Intrari {
                manifest: man.as_deref(),
                itemi: itemi.as_deref(),
                excluse: sc.as_deref(),
                raspunsuri: r.as_deref(),
                nume_raspunsuri: &nume,
            });
            if let Some(f) = &rez.fisier {
                std::fs::write(&iesire, f).expect("nu pot scrie --iesire");
            }
            print!("{}", rez.ecran);
            termina(rez.iesire)
        }
        Some("scurgeri") => {
            let dest = PathBuf::from(obligatoriu(&a, "--dest"));
            let iesire = obligatoriu(&a, "--iesire");
            let i = a.iter().position(|x| x == "--antrenare").unwrap_or_else(|| {
                eprintln!("eroare: lipsește --antrenare");
                exit(2)
            });
            let antrenare: Vec<String> = a[i + 1..].iter().take_while(|x| !x.starts_with("--")).cloned().collect();
            let data = opt(&a, "--data-surse").unwrap_or_else(|| String::from(scurgeri::DATA_SURSE));
            let caractere: i64 = opt(&a, "--caractere").map(|s| s.trim().parse().expect("--caractere")).unwrap_or(scurgeri::CARACTERE);
            struct D(PathBuf);
            impl scurgeri::Disc for D {
                fn citeste(&self, cale: &str) -> Option<Vec<u8>> {
                    if cale == "itemi_r4.jsonl" { std::fs::read(self.0.join(cale)).ok() } else { DiscFs.citeste(cale) }
                }
            }
            let inceput = Instant::now();
            let refs: Vec<&str> = antrenare.iter().map(|s| s.as_str()).collect();
            let rez = scurgeri::principal(&D(dest), &refs, &data, caractere, &mut || inceput.elapsed().as_secs_f64());
            if let Some(f) = &rez.fisier {
                std::fs::write(&iesire, f).expect("nu pot scrie --iesire");
            }
            print!("{}", rez.ecran);
            termina(rez.iesire)
        }
        _ => {
            eprintln!("folosire: note_r4 noteaza|scurgeri …");
            exit(2)
        }
    }
}
