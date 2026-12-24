//! `construieste_r4 --dest D [--extractor propriu] [--al-doilea propriu]`: ca `python construieste.py`, pe disc.
//! Codul de ieșire: 0 = gata; 1 = refuz sau excepție Python (ca la Python); 3 = o limită a crate-ului.

use std::io::Write;
use std::path::PathBuf;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (mut dest, mut extractor, mut al_doilea) = (None, String::from("propriu"), None);
    let mut i = 1;
    while i < a.len() {
        match a[i].as_str() {
            "--dest" if i + 1 < a.len() => dest = Some(PathBuf::from(&a[i + 1])),
            "--extractor" if i + 1 < a.len() => extractor = a[i + 1].clone(),
            "--al-doilea" if i + 1 < a.len() => al_doilea = Some(a[i + 1].clone()),
            _ => {
                eprintln!("folosire: construieste_r4 --dest D [--extractor propriu] [--al-doilea propriu]");
                std::process::exit(2);
            }
        }
        i += 2;
    }
    let dest = dest.unwrap_or_else(|| {
        eprintln!("lipsește --dest");
        std::process::exit(2)
    });
    let d2 = dest.clone();
    let mut citeste = move |c: &str| std::fs::read(d2.join(c)).ok();
    match construieste_r4::construieste::construieste(&mut citeste, &construieste_r4::cititor_propriu, &extractor, al_doilea.as_deref()) {
        Ok(r) => {
            std::fs::create_dir_all(dest.join("text")).expect("text/");
            for (c, b) in &r.fisiere {
                std::fs::write(dest.join(c), b).expect("scriere");
            }
            std::io::stdout().write_all(r.ecran.as_bytes()).ok();
        }
        Err(construieste_r4::Eroare::Refuz(m)) => {
            eprintln!("{}", m);
            std::process::exit(1);
        }
        Err(construieste_r4::Eroare::Python(n)) => {
            eprintln!("excepție Python: {}", n);
            std::process::exit(1);
        }
        Err(construieste_r4::Eroare::Nesuportat(m)) => {
            eprintln!("nesuportat: {}", m);
            std::process::exit(3);
        }
    }
}
