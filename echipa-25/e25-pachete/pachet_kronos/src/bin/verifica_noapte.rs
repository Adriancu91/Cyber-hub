//! `verifica_noapte`: e bun dosarul acesta de pus pe stick pentru o noapte? (FORMAT.md §34, `pachet_kronos::noapte`).
//!
//! ```text
//! verifica_noapte <dosar> [--minute 304] [--forma 12x768 | 16x768]
//! ```
//! Citește tot dosarul (doar citire): socotește SHA-256 al fiecărui fișier, citește `ferestre.bin`, `reteta.json`,
//! `index.json` și antetul lui `start_f32.kgr` (numărând din mers numerele nefinite ale startului). Pe ecran: un rând pe
//! verificare bună, apoi fiecare refuz, apoi verdictul. Codul de ieșire: **0 = BUN**, **1 = REFUZAT** (sau dosar de necitit).

use std::fs;
use std::io::Read;
use std::path::Path;

use pachet_kronos::kgr::Kgr;
use pachet_kronos::noapte::{self, Asteptari, Fisier, Intrare};
use pachet_kronos::sha256::Sha256;

const ANTET_START: u64 = 64 << 20;

fn hex(d: &[u8; 32]) -> String {
    d.iter().map(|b| format!("{:02x}", b)).collect()
}

/// SHA-256 al fișierului, citit pe bucăți; pentru start, și numerele F32 nefinite din zona de date.
fn suma(c: &Path, date_de_la: Option<u64>) -> Result<(String, u64), String> {
    let mut f = fs::File::open(c).map_err(|e| format!("{}: {}", c.display(), e))?;
    let mut h = Sha256::new();
    let mut buf = vec![0u8; 1 << 20];
    let mut poz = 0u64;
    let mut nef = 0u64;
    let mut rest: Vec<u8> = Vec::new();
    loop {
        let k = f.read(&mut buf).map_err(|e| format!("{}: {}", c.display(), e))?;
        if k == 0 {
            break;
        }
        h.actualizeaza(&buf[..k]);
        if let Some(d) = date_de_la {
            let a = if poz + k as u64 <= d { k } else if poz >= d { 0 } else { (d - poz) as usize };
            if a < k {
                rest.extend_from_slice(&buf[a..k]);
                let m = rest.len() / 4 * 4;
                nef += rest[..m].chunks_exact(4).filter(|x| !f32::from_le_bytes([x[0], x[1], x[2], x[3]]).is_finite()).count() as u64;
                rest.drain(..m);
            }
        }
        poz += k as u64;
    }
    Ok((hex(&h.termina()), nef))
}

fn citeste(d: &Path, n: &str) -> Option<Vec<u8>> {
    fs::read(d.join(n)).ok()
}

fn ruleaza(a: &[String]) -> Result<bool, String> {
    let dosar = a.get(1).filter(|x| !x.starts_with("--")).ok_or("folosire: verifica_noapte <dosar> [--minute M] [--forma 12x768]")?;
    let d = Path::new(dosar);
    let arg = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1)).cloned();
    let mut ast = Asteptari::default();
    if let Some(m) = arg("--minute") {
        ast.minute = Some(m.parse::<f64>().map_err(|_| "--minute: aștept un număr")?);
    }
    if let Some(f) = arg("--forma") {
        let (l, e) = f.split_once(['x', 'X', '×']).ok_or("--forma: aștept straturi x lățime, de ex. 12x768")?;
        ast.forma = Some((l.trim().parse().map_err(|_| "--forma: straturi")?, e.trim().parse().map_err(|_| "--forma: lățime")?));
    }
    let mut fisiere = Vec::new();
    let mut subdosare = Vec::new();
    let mut nume: Vec<(String, bool)> = Vec::new();
    for e in fs::read_dir(d).map_err(|e| format!("{}: {}", d.display(), e))? {
        let e = e.map_err(|e| e.to_string())?;
        let n = e.file_name().into_string().map_err(|_| String::from("un nume de fișier nu e UTF-8"))?;
        nume.push((n, e.file_type().map_err(|e| e.to_string())?.is_dir()));
    }
    nume.sort();
    let start = citeste_antet_start(&d.join("start_f32.kgr"));
    let date_start = start.as_ref().and_then(|(b, m)| Kgr::citeste_antet(b, *m).ok()).map(|k| k.inceput_date as u64);
    let mut nefinite = None;
    for (n, dir) in nume {
        if dir {
            subdosare.push(n);
            continue;
        }
        let c = d.join(&n);
        let marime = fs::metadata(&c).map_err(|e| e.to_string())?.len();
        let (s, nef) = suma(&c, if n == "start_f32.kgr" { date_start } else { None })?;
        if n == "start_f32.kgr" && date_start.is_some() {
            nefinite = Some(nef);
        }
        fisiere.push(Fisier { nume: n, marime, sha256: s });
    }
    let (sume, fe, re, ix) = (citeste(d, "SHA256SUMS"), citeste(d, "ferestre.bin"), citeste(d, "reteta.json"), citeste(d, "index.json"));
    let i = Intrare {
        fisiere, subdosare, sume: sume.as_deref(), ferestre: fe.as_deref(), reteta: re.as_deref(), index: ix.as_deref(),
        start_antet: start.as_ref().map(|(b, _)| &b[..]), start_nefinite: nefinite, asteptari: ast,
    };
    let r = noapte::verifica(&i);
    println!("verifica_noapte: {}", d.display());
    for b in &r.bune {
        println!("  bun    {}", b);
    }
    for b in &r.refuzuri {
        println!("  REFUZ  {}", b);
    }
    if r.bun() {
        println!("BUN: dosarul se poate pune pe stick pentru noapte.");
    } else {
        println!("REFUZAT: {} motive (mai sus). Nu-l pune pe stick așa.", r.refuzuri.len());
    }
    Ok(r.bun())
}

/// Începutul startului (cheile și tabelul) + mărimea lui.
fn citeste_antet_start(c: &Path) -> Option<(Vec<u8>, u64)> {
    let m = fs::metadata(c).ok()?.len();
    let mut f = fs::File::open(c).ok()?;
    let mut b = vec![0u8; m.min(ANTET_START) as usize];
    f.read_exact(&mut b).ok()?;
    Some((b, m))
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    match ruleaza(&a) {
        Ok(true) => {}
        Ok(false) => std::process::exit(1),
        Err(e) => {
            println!("REFUZAT: {}", e);
            std::process::exit(1);
        }
    }
}
