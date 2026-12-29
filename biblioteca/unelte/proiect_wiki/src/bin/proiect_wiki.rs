//! ```text
//! proiect_wiki <arhiva.xml.bz2 | arhiva.xml | -> --iesire <dosar>
//! ```
//! Citește arhiva `rowiki-…-pages-articles` (`.bz2` dezarhivat aici, cu `pachet_kronos::bz2`; `.xml` sau `-` = XML
//! deja dezarhivat), pagină cu pagină, și scrie în `<dosar>`:
//! - `pagini.jsonl`: `{"id", "title", "fel", "text"}` pentru paginile păstrate, în ordinea arhivei;
//! - `gauri.jsonl`: la fel, pentru paginile care ar trece, dar au o gaură `[…]` (deoparte, „de citit după”);
//! - `afara.tsv`: id, spațiu, motiv (fără titlu și fără text) pentru paginile din spațiile 4 și 12 scoase;
//! - `numaratori.json`: doar numere (pagini citite, pe motive, pe feluri, cuvinte, rânduri scoase, sedile, suma SHA-256
//!   a octeților citiți).
//! Regulile: `proiect_wiki` (lib) și `biblioteca/retete/wikipedia-ro-proiect/RETETA.md`. Cod 0; 1 la o eroare.
use pachet_kronos::bz2::{Decodor, Sursa};
use pachet_kronos::sha256::Sha256;
use pachet_kronos::xml_wiki::{rand_jsonl, Pagini};
use proiect_wiki::{are_gaura, gol_ascuns, scoasa_licenta, curata, fara_adrese, fara_sectiuni, judeca_text, judeca_wikitext, numar_cuvinte, Numar};
use std::collections::{BTreeMap, HashSet};
use std::io::{BufReader, BufWriter, Read, Write};

fn moare(m: &str) -> ! {
    eprintln!("proiect_wiki: {}", m);
    std::process::exit(1)
}

struct SursaCit<R: Read> {
    r: R,
    buf: Vec<u8>,
    i: usize,
    n: usize,
    sha: Sha256,
    octeti: u64,
}

impl<R: Read> Sursa for SursaCit<R> {
    fn octet(&mut self) -> Option<u8> {
        if self.i == self.n {
            self.n = self.r.read(&mut self.buf).ok()?;
            self.i = 0;
            if self.n == 0 {
                return None;
            }
            self.sha.actualizeaza(&self.buf[..self.n]);
            self.octeti += self.n as u64;
        }
        self.i += 1;
        Some(self.buf[self.i - 1])
    }
}

fn hex(b: &[u8]) -> String {
    b.iter().map(|x| format!("{:02x}", x)).collect()
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let k = a.iter().position(|x| x == "--iesire").unwrap_or_else(|| moare("lipsește --iesire <dosar>"));
    let ies = a.get(k + 1).cloned().unwrap_or_else(|| moare("lipsește dosarul după --iesire"));
    let intr: Vec<&String> = a.iter().enumerate().filter(|(i, _)| *i != k && *i != k + 1).map(|(_, x)| x).collect();
    if intr.len() != 1 {
        moare("proiect_wiki <arhiva.xml.bz2 | arhiva.xml | -> --iesire <dosar>");
    }
    let cale = intr[0].as_str();
    std::fs::create_dir_all(&ies).unwrap_or_else(|e| moare(&format!("{}: {}", ies, e)));
    let fis = |n: &str| {
        let p = format!("{}/{}", ies, n);
        BufWriter::new(std::fs::File::create(&p).unwrap_or_else(|e| moare(&format!("{}: {}", p, e))))
    };
    let (mut opag, mut oafara, mut ogauri) = (fis("pagini.jsonl"), fis("afara.tsv"), fis("gauri.jsonl"));
    let mut randuri: Numar = BTreeMap::new();
    let mut gauri: (u64, u64) = (0, 0);

    let mut num: Numar = BTreeMap::new();
    let mut feluri: BTreeMap<&'static str, (u64, u64)> = BTreeMap::new();
    let mut vazute: HashSet<[u8; 32]> = HashSet::new();
    let (mut citite, mut sp4, mut sp12, mut sedile) = (0u64, 0u64, 0u64, 0u64);
    let mut c = Pagini::nou();

    let mut trateaza = |p: pachet_kronos::xml_wiki::Pagina,
                        num: &mut Numar,
                        feluri: &mut BTreeMap<&'static str, (u64, u64)>| {
        citite += 1;
        if p.ns != "4" && p.ns != "12" {
            return;
        }
        if p.ns == "4" { sp4 += 1 } else { sp12 += 1 }
        let jw = judeca_wikitext(&p.titlu, &p.ns, p.redirect.is_some(), &p.text);
        let jw = match jw {
            Ok(_) if scoasa_licenta(&p.id) => Err("LICENTA"),
            x => x,
        };
        let ascuns = gol_ascuns(&p.text);
        let mot = match jw {
            Err(m) => Err(m),
            Ok(fel) => {
                let (w, ns) = fara_sectiuni(&p.text);
                *randuri.entry("sectiuni_scoase").or_insert(0) += ns;
                let d = pachet_kronos::plin::desface_plin_opt(&w, pachet_kronos::plin::Optiuni::default());
                let (t, s) = pachet_kronos::curatare::normalizeaza(&d.text);
                sedile += s;
                let t = curata(&t, &mut randuri);
                let (t, na, nr) = fara_adrese(&t);
                *randuri.entry("adrese_scoase").or_insert(0) += na;
                *randuri.entry("rand_adresa").or_insert(0) += nr;
                match judeca_text(&t) {
                    Err(m) => Err(m),
                    Ok(()) => {
                        let mut h = Sha256::new();
                        h.actualizeaza(t.as_bytes());
                        if !vazute.insert(h.termina()) {
                            Err("DUBLURA")
                        } else {
                            Ok((fel, t))
                        }
                    }
                }
            }
        };
        match mot {
            Err(m) => {
                *num.entry(m).or_insert(0) += 1;
                writeln!(oafara, "{}\t{}\t{}", p.id, p.ns, m).unwrap();
            }
            Ok((fel, t)) if are_gaura(&t) || ascuns => {
                *num.entry(if are_gaura(&t) { "GAURA_DEOPARTE" } else { "GOL_ASCUNS_DEOPARTE" }).or_insert(0) += 1;
                gauri.0 += 1;
                gauri.1 += numar_cuvinte(&t) as u64;
                let mut r = rand_jsonl(&p.id, &p.titlu, &t);
                r.truncate(r.len() - 2);
                r.push_str(&format!(", \"fel\": \"{}\"}}\n", fel.nume()));
                ogauri.write_all(r.as_bytes()).unwrap();
            }
            Ok((fel, t)) => {
                let w = numar_cuvinte(&t) as u64;
                let e = feluri.entry(fel.nume()).or_insert((0, 0));
                e.0 += 1;
                e.1 += w;
                let mut r = rand_jsonl(&p.id, &p.titlu, &t);
                r.truncate(r.len() - 2);
                r.push_str(&format!(", \"fel\": \"{}\"}}\n", fel.nume()));
                opag.write_all(r.as_bytes()).unwrap();
            }
        }
    };

    let (sha, octeti);
    if cale.ends_with(".bz2") {
        let f = std::fs::File::open(cale).unwrap_or_else(|e| moare(&format!("{}: {}", cale, e)));
        let mut d = Decodor::nou(SursaCit { r: BufReader::new(f), buf: vec![0; 1 << 20], i: 0, n: 0, sha: Sha256::new(), octeti: 0 });
        let mut bloc = Vec::new();
        loop {
            bloc.clear();
            match d.bloc_urmator(&mut bloc) {
                Ok(true) => {}
                Ok(false) => break,
                Err(e) => moare(&format!("{}: bz2 {:?}", cale, e)),
            }
            c.adauga(&bloc);
            while let Some(p) = c.urmatoarea() {
                let p = p.unwrap_or_else(|e| moare(&format!("xml {:?}", e)));
                trateaza(p, &mut num, &mut feluri);
            }
        }
        let s = d.sursa();
        sha = hex(&s.sha.clone().termina());
        octeti = s.octeti;
    } else {
        let mut r: Box<dyn Read> = if cale == "-" {
            Box::new(std::io::stdin())
        } else {
            Box::new(std::fs::File::open(cale).unwrap_or_else(|e| moare(&format!("{}: {}", cale, e))))
        };
        let mut h = Sha256::new();
        let mut buf = vec![0u8; 1 << 20];
        let mut n_oct = 0u64;
        loop {
            let n = r.read(&mut buf).unwrap_or_else(|e| moare(&e.to_string()));
            if n == 0 {
                break;
            }
            h.actualizeaza(&buf[..n]);
            n_oct += n as u64;
            c.adauga(&buf[..n]);
            while let Some(p) = c.urmatoarea() {
                let p = p.unwrap_or_else(|e| moare(&format!("xml {:?}", e)));
                trateaza(p, &mut num, &mut feluri);
            }
        }
        sha = hex(&h.termina());
        octeti = n_oct;
    }
    c.sfarsit().unwrap_or_else(|e| moare(&format!("xml {:?}", e)));
    drop(trateaza);
    opag.flush().unwrap();
    oafara.flush().unwrap();
    ogauri.flush().unwrap();

    let mut j = String::from("{\n");
    j.push_str(&format!(" \"format\": \"proiect_wiki\",\n \"versiune\": \"{}\",\n", env!("CARGO_PKG_VERSION")));
    j.push_str(&format!(" \"intrare_octeti\": {},\n \"intrare_sha256\": \"{}\",\n", octeti, sha));
    j.push_str(&format!(" \"pagini_citite\": {},\n \"spatiul_4\": {},\n \"spatiul_12\": {},\n", citite, sp4, sp12));
    j.push_str(&format!(" \"sedile_inlocuite\": {},\n \"motive\": {{", sedile));
    let mut prim = true;
    for (k, v) in &num {
        j.push_str(&format!("{}\"{}\": {}", if prim { "" } else { ", " }, k, v));
        prim = false;
    }
    j.push_str("},\n \"curatare\": {");
    prim = true;
    for (k, v) in &randuri {
        j.push_str(&format!("{}\"{}\": {}", if prim { "" } else { ", " }, k, v));
        prim = false;
    }
    j.push_str(&format!("}},\n \"deoparte_gaura\": {{\"pagini\": {}, \"cuvinte\": {}}},\n \"pastrate\": {{", gauri.0, gauri.1));
    let (mut tp, mut tw) = (0u64, 0u64);
    prim = true;
    for (k, (p, w)) in &feluri {
        j.push_str(&format!("{}\"{}\": {{\"pagini\": {}, \"cuvinte\": {}}}", if prim { "" } else { ", " }, k, p, w));
        prim = false;
        tp += p;
        tw += w;
    }
    j.push_str(&format!("}},\n \"pastrate_pagini\": {},\n \"pastrate_cuvinte\": {}\n}}\n", tp, tw));
    let mut o = fis("numaratori.json");
    o.write_all(j.as_bytes()).unwrap();
    o.flush().unwrap();
    eprint!("{}", j);
}
