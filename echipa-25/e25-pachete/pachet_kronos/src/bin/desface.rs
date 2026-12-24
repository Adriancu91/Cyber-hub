//! `desface`: verigile 1–4 din `../WIKI-NOU.md` într-o comandă — arhiva `.xml.bz2` a Wikipediei (unul sau mai multe
//! fluxuri) → articolele (spațiul principal, fără redirecționări) cu textul desfăcut din wikitext
//! (`pachet_kronos::wikitext`, regulile din `../WIKITEXT.md`), ca `articole.jsonl` pentru programul `wiki_nou`.
//!
//! ```text
//! desface <arhiva.xml.bz2> [<arhiva2.xml.bz2> ...] > articole.jsonl     (--wikitext: textul nedesfăcut, pentru probe)
//! ```
//! Fiecare rând: `{"id": "...", "title": "...", "text": "..."}` (ca `json.dumps(…, ensure_ascii=False)`), în ordinea
//! arhivei. Pe ecranul de erori: câte pagini, câte articole.

use std::fs::File;
use std::io::{BufReader, BufWriter, Read, Write};

use pachet_kronos::bz2::{Decodor, Sursa};
use pachet_kronos::pyjson;
use pachet_kronos::wikitext;
use pachet_kronos::xml_wiki::{Pagina, Pagini};

/// Un fișier citit pe bucăți, ca sursă pentru dezarhivator.
pub struct SursaFisier<R: Read> {
    r: R,
    buf: Vec<u8>,
    i: usize,
    n: usize,
}

impl<R: Read> SursaFisier<R> {
    pub fn noua(r: R) -> Self {
        SursaFisier { r, buf: vec![0; 1 << 20], i: 0, n: 0 }
    }
}

impl<R: Read> Sursa for SursaFisier<R> {
    fn octet(&mut self) -> Option<u8> {
        if self.i == self.n {
            self.n = self.r.read(&mut self.buf).ok()?;
            self.i = 0;
            if self.n == 0 {
                return None;
            }
        }
        self.i += 1;
        Some(self.buf[self.i - 1])
    }
}

fn rand_jsonl(p: &Pagina, text: &str) -> String {
    let mut s = String::with_capacity(text.len() + 64);
    s.push_str("{\"id\": ");
    pyjson::text(&p.id, &mut s);
    s.push_str(", \"title\": ");
    pyjson::text(&p.titlu, &mut s);
    s.push_str(", \"text\": ");
    pyjson::text(text, &mut s);
    s.push_str("}\n");
    s
}

fn main() {
    let mut a: Vec<String> = std::env::args().skip(1).collect();
    let brut = a.iter().any(|x| x == "--wikitext");
    a.retain(|x| x != "--wikitext");
    if a.is_empty() {
        eprintln!("desface <arhiva.xml.bz2> ... > articole.jsonl");
        std::process::exit(2);
    }
    let out = std::io::stdout();
    let mut o = BufWriter::new(out.lock());
    let (mut pagini, mut articole) = (0usize, 0usize);
    for f in &a {
        let fis = File::open(f).unwrap_or_else(|e| {
            eprintln!("desface: {}: {}", f, e);
            std::process::exit(1)
        });
        let mut d = Decodor::nou(SursaFisier::noua(BufReader::new(fis)));
        let mut c = Pagini::nou();
        let mut bloc = Vec::new();
        loop {
            bloc.clear();
            match d.bloc_urmator(&mut bloc) {
                Ok(true) => {}
                Ok(false) => break,
                Err(e) => {
                    eprintln!("desface: {}: bz2 {:?}", f, e);
                    std::process::exit(1)
                }
            }
            c.adauga(&bloc);
            while let Some(p) = c.urmatoarea() {
                let p = p.unwrap_or_else(|e| {
                    eprintln!("desface: {}: xml {:?}", f, e);
                    std::process::exit(1)
                });
                pagini += 1;
                if p.e_articol() {
                    articole += 1;
                    let t = if brut { p.text.clone() } else { wikitext::desface(&p.text) };
                    o.write_all(rand_jsonl(&p, &t).as_bytes()).unwrap();
                }
            }
        }
        if let Err(e) = c.sfarsit() {
            eprintln!("desface: {}: xml {:?}", f, e);
            std::process::exit(1)
        }
    }
    o.flush().unwrap();
    eprintln!("pagini {} · articole {}", pagini, articole);
}
