//! Programul pentru disc (cu `std`): `pdf_text_r4 fisier.pdf` scrie textul pe ecran, ca `python pdftext.py fisier.pdf
//! propriu`; dacă fișierul nu intră: mesajul pe stderr și codul 1.

use std::io::Write;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    if a.len() != 2 {
        eprintln!("folosire: pdf_text_r4 fisier.pdf");
        std::process::exit(2);
    }
    let d = match std::fs::read(&a[1]) {
        Ok(d) => d,
        Err(e) => {
            eprintln!("{}: {}", a[1], e);
            std::process::exit(1);
        }
    };
    match pdf_text_r4::citeste_pdf(&d) {
        Ok(t) => {
            std::io::stdout().write_all(t.as_bytes()).unwrap();
            eprintln!("[extractor: propriu]");
        }
        Err(pdf_text_r4::Eroare::Necitit(m)) => {
            eprintln!("propriu: {}", m);
            std::process::exit(1);
        }
        Err(pdf_text_r4::Eroare::Python(n)) => {
            eprintln!("propriu: {}", n);
            std::process::exit(1);
        }
        Err(pdf_text_r4::Eroare::Nesuportat(m)) => {
            eprintln!("nesuportat: {}", m);
            std::process::exit(3);
        }
    }
}
