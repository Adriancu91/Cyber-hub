//! `numara_pachet`: numărările „ce urmează după ultimele 1 … 4 simboluri”, din exact ferestrele văzute ale unui pachet,
//! scrise pe felii `MEMFELv1` (formatul lui `e25-memoria`), cu memorie mărginită (FORMAT.md §31).
//!
//! ```text
//! cargo run --release --bin numara_pachet -- --pachet <dosar cu ferestre.bin> --sir <dosar cu index.json + bucăți>
//!     --iesire <dosar nou> [--pasi N | --vazute M] [--pozitii-felie 16777216] [--v 16384] [--k 4]
//!     [--lungime L] [--margine-s229]
//! ```
//! - `--pasi N`: primii N pași (N × adunare × lot ferestre, în ordinea din `ferestre.bin`); `--vazute M`: primele M
//!   ferestre; fără ele: toate.
//! - `--lungime`: lungimea ferestrei; implicit context + K din antetul lui `ferestre.bin` (516 la pachetele de noapte).
//! - `--margine-s229`: pozițiile p < 13 ale șirului nu se numără (ca `unelte/a2_memoria_numarata.py`); implicit toate.
//!
//! Ies: `felie_NNNNN.mfel` (una pe bucată de `--pozitii-felie` poziții ale șirului) și `manifest.json` (parametrii,
//! sumele intrărilor, pozițiile și vederile fiecărei felii, înregistrările, octeții, SHA-256, secundele). Unirea lor într-un
//! tabel `MEMNUMv2`: `numarari` (`cargo run --release --example unealta -- uneste <taieri> <iesire.tab> <felii…>`).
//! Memoria: ~24 de octeți pe poziția unei felii (+ începuturile ferestrelor, 8 octeți pe fereastră).

use std::fs;
use std::io::{Read, Seek, SeekFrom};
use std::path::{Path, PathBuf};
use std::time::Instant;

use pachet_kronos::bucati::{self, Tip};
use pachet_kronos::kfe1::Ferestre;
use pachet_kronos::numara::{self, Param, Vederi};
use pachet_kronos::sha256::sha256_hex;

fn arg(a: &[String], nume: &str) -> Option<String> {
    a.iter().position(|x| x == nume).and_then(|i| a.get(i + 1)).cloned()
}

fn nr(a: &[String], nume: &str) -> Result<Option<u64>, String> {
    match arg(a, nume) {
        None => Ok(None),
        Some(x) => x.parse::<u64>().map(Some).map_err(|_| format!("{}: nu e un număr întreg ≥ 0", nume)),
    }
}

fn citeste(p: &Path) -> Result<Vec<u8>, String> {
    fs::read(p).map_err(|e| format!("{}: {}", p.display(), e))
}

/// Simbolurile [a, b) ale șirului, din bucățile de pe disc (fără să citească tot șirul).
fn simboluri(dosar: &Path, ix: &bucati::Index, a: u64, b: u64) -> Result<Vec<u16>, String> {
    let w = ix.tip.octeti() as u64;
    let mut out = Vec::with_capacity((b - a) as usize);
    for bu in &ix.bucati {
        let (lo, hi) = (a.max(bu.inceput), b.min(bu.inceput + bu.simboluri));
        if lo >= hi {
            continue;
        }
        let cale = dosar.join(&bu.fisier);
        let mut f = fs::File::open(&cale).map_err(|e| format!("{}: {}", cale.display(), e))?;
        f.seek(SeekFrom::Start((lo - bu.inceput) * w)).map_err(|e| e.to_string())?;
        let mut o = vec![0u8; ((hi - lo) * w) as usize];
        f.read_exact(&mut o).map_err(|e| format!("{}: {}", cale.display(), e))?;
        for c in o.chunks_exact(w as usize) {
            let x = match ix.tip {
                Tip::Int16 => i16::from_le_bytes([c[0], c[1]]) as i64,
                Tip::Int32 => i32::from_le_bytes([c[0], c[1], c[2], c[3]]) as i64,
            };
            if !(0..65536).contains(&x) {
                return Err(format!("simbolul {} nu încape pe 16 biți", x));
            }
            out.push(x as u16);
        }
    }
    if out.len() as u64 != b - a {
        return Err(String::from("bucățile din index nu acoperă șirul"));
    }
    Ok(out)
}

fn json_text(s: &str) -> String {
    let mut o = String::from("\"");
    for ch in s.chars() {
        match ch {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            c if (c as u32) < 0x20 => o.push_str(&format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}

fn ruleaza(a: &[String]) -> Result<(), String> {
    let pachet = PathBuf::from(arg(a, "--pachet").ok_or("lipsește --pachet")?);
    let sir = PathBuf::from(arg(a, "--sir").ok_or("lipsește --sir")?);
    let iesire = PathBuf::from(arg(a, "--iesire").ok_or("lipsește --iesire")?);
    if iesire.exists() {
        return Err(format!("{} există deja (nu scriu peste)", iesire.display()));
    }
    let t0 = Instant::now();
    let fe_cale = pachet.join("ferestre.bin");
    let fe_octeti = citeste(&fe_cale)?;
    let fe = Ferestre::citeste(&fe_octeti)?;
    let pe_pas = fe.adunare as u64 * fe.lot as u64;
    let total = fe.inceputuri.len() as u64;
    let vazute = match (nr(a, "--pasi")?, nr(a, "--vazute")?) {
        (Some(_), Some(_)) => return Err(String::from("--pasi și --vazute nu merg împreună")),
        (Some(p), None) => p.checked_mul(pe_pas).ok_or("prea mulți pași")?,
        (None, Some(m)) => m,
        (None, None) => total,
    };
    if vazute > total {
        return Err(format!("pachetul are doar {} ferestre (cerute {})", total, vazute));
    }
    let lungime = nr(a, "--lungime")?.unwrap_or(fe.context as u64 + fe.k as u64);
    let p = Param {
        v: nr(a, "--v")?.unwrap_or(16384) as u32,
        k: nr(a, "--k")?.unwrap_or(4) as usize,
        margine: if a.iter().any(|x| x == "--margine-s229") { numara::MARGINE_S229 } else { 0 },
    };
    let pozitii = nr(a, "--pozitii-felie")?.unwrap_or(1 << 24);
    let ix = bucati::citeste_index(&citeste(&sir.join("index.json"))?)?;
    let n = ix.simboluri_total;
    let vederi = Vederi::noi(&fe.inceputuri[..vazute as usize], lungime)?;
    if vederi.capat() > n {
        return Err(format!("o fereastră trece de capătul șirului ({} > {} simboluri)", vederi.capat(), n));
    }
    fs::create_dir_all(&iesire).map_err(|e| format!("{}: {}", iesire.display(), e))?;
    let mut randuri = Vec::new();
    let mut v_tot = 0u64;
    let mut rec_tot = [0u64; numara::KMAX];
    let mut octeti_tot = 0u64;
    let g = numara::granite(n, pozitii);
    for (j, &(fa, fb)) in g.iter().enumerate() {
        let t = Instant::now();
        let de_la = fa - fa.min(p.k as u64);
        let s = simboluri(&sir, &ix, de_la, fb)?;
        let f = numara::felie(&s, de_la, fa, fb, &vederi, p, v_tot)?;
        let nume = format!("felie_{:05}.mfel", j);
        fs::write(iesire.join(&nume), &f.octeti).map_err(|e| format!("{}: {}", nume, e))?;
        randuri.push(format!(
            "    {{\"fisier\": {}, \"pozitii\": [{}, {}], \"vederi\": [{}, {}], \"inregistrari\": [{}], \"octeti\": {}, \"sha256\": {}, \"secunde\": {:.3}}}",
            json_text(&nume), fa, fb, v_tot, v_tot + f.vederi,
            f.inregistrari.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(", "),
            f.octeti.len(), json_text(&sha256_hex(&f.octeti)), t.elapsed().as_secs_f64()));
        v_tot += f.vederi;
        for o in 0..numara::KMAX {
            rec_tot[o] += f.inregistrari[o];
        }
        octeti_tot += f.octeti.len() as u64;
        eprintln!("felia {}/{}: poziții {}…{}, {} octeți, {:.1} s", j + 1, g.len(), fa, fb, f.octeti.len(),
                  t.elapsed().as_secs_f64());
    }
    let m = format!(
        "{{\n  \"ce_este\": {},\n  \"format_felii\": \"MEMFELv1 (echipa-25/e25-memoria/FORMAT.md); a / b din antet = vederi\",\n  \"pachet\": {},\n  \"sha256_ferestre\": {},\n  \"sir\": {},\n  \"sha256_tot_sir\": {},\n  \"simboluri_sir\": {},\n  \"ferestre_pachet\": {},\n  \"ferestre_pe_pas\": {},\n  \"vazute\": {},\n  \"lungime_fereastra\": {},\n  \"v\": {},\n  \"k\": {},\n  \"margine\": {},\n  \"pozitii_felie\": {},\n  \"vederi\": {},\n  \"inregistrari\": [{}],\n  \"octeti_felii\": {},\n  \"secunde\": {:.3},\n  \"felii\": [\n{}\n  ]\n}}\n",
        json_text("numărările ferestrelor văzute (ca S229, unelte/a2_memoria_numarata.py), pe felii"),
        json_text(&pachet.to_string_lossy()), json_text(&sha256_hex(&fe_octeti)), json_text(&sir.to_string_lossy()),
        json_text(&ix.sha256_tot), n, total, pe_pas, vazute, lungime, p.v, p.k, p.margine, pozitii, v_tot,
        rec_tot.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(", "), octeti_tot,
        t0.elapsed().as_secs_f64(), randuri.join(",\n"));
    fs::write(iesire.join("manifest.json"), m).map_err(|e| e.to_string())?;
    // ce s-a scris se recitește și se verifică (suma, ordinea, unigramele)
    for (j, _) in g.iter().enumerate() {
        let c = iesire.join(format!("felie_{:05}.mfel", j));
        numara::verifica_felie(&citeste(&c)?).map_err(|e| format!("{}: {}", c.display(), e))?;
    }
    eprintln!("gata: {} felii, {} vederi, {} octeți, {:.1} s", g.len(), v_tot, octeti_tot, t0.elapsed().as_secs_f64());
    Ok(())
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    if let Err(e) = ruleaza(&a) {
        eprintln!("eroare: {}", e);
        std::process::exit(1);
    }
}
