//! `wiki_nou`: bucata nouă de Wikipedia (`../WIKI-NOU.md`), din articolele deja desfăcute, doar cu crate-ul.
//!
//! ```text
//! wiki_nou --articole articole.jsonl --w2-id-titlu id_titlu.tsv --w2-curat antrenare.txt [--w2-curat validare.txt]
//!          [--deoparte titluri.txt] [--ferit validare_curata.txt | examen.json ...] [--tokenizer bpe_16384.json]
//!          --sursa <nume arhivă> --sha256-sursa <sumă> --desfacere <cum> --iesire <dosar nou>
//! ```
//! `articole.jsonl`: câte un obiect pe rând, `{"id": "...", "title": "...", "text": "..."}`, în ordinea arhivei.
//! Scrie `antrenare.txt`, `validare.txt`, `manifest.json` într-un dosar care nu există încă.

use std::collections::BTreeSet;
use std::fs;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};

use pachet_kronos::json::{self, Json};
use pachet_kronos::sha256::{self, Sha256};
use pachet_kronos::tokenizer::Tokenizer;
use pachet_kronos::wiki_nou::{self, BucataNoua, CopieW2, DateManifest, Ferit, Intrare, Soarta};

fn sha_fisier(p: &Path) -> Result<String, String> {
    let b = fs::read(p).map_err(|e| format!("{}: {}", p.display(), e))?;
    Ok(pachet_kronos::sha256::sha256_hex(&b))
}

fn nume(p: &Path) -> String {
    p.file_name().map(|x| x.to_string_lossy().into_owned()).unwrap_or_default()
}

fn ruleaza() -> Result<(), String> {
    let mut a: Vec<String> = std::env::args().skip(1).collect();
    let mut ia = |k: &str| -> Vec<String> {
        let mut v = Vec::new();
        let mut i = 0;
        while i + 1 < a.len() {
            if a[i] == k {
                v.push(a.remove(i + 1));
                a.remove(i);
            } else {
                i += 1;
            }
        }
        v
    };
    let unul = |v: Vec<String>, k: &str| v.into_iter().next().ok_or_else(|| format!("lipsește {}", k));
    let articole = PathBuf::from(unul(ia("--articole"), "--articole")?);
    let id_titlu: Vec<PathBuf> = ia("--w2-id-titlu").into_iter().map(PathBuf::from).collect();
    let curat: Vec<PathBuf> = ia("--w2-curat").into_iter().map(PathBuf::from).collect();
    let deoparte_f: Vec<PathBuf> = ia("--deoparte").into_iter().map(PathBuf::from).collect();
    let ferit_f: Vec<PathBuf> = ia("--ferit").into_iter().map(PathBuf::from).collect();
    let tok_f = ia("--tokenizer").into_iter().next();
    let sursa = unul(ia("--sursa"), "--sursa")?;
    let sha_sursa = unul(ia("--sha256-sursa"), "--sha256-sursa")?;
    let desfacere = unul(ia("--desfacere"), "--desfacere")?;
    let iesire = PathBuf::from(unul(ia("--iesire"), "--iesire")?);
    let lungime: usize = ia("--fereastra").into_iter().next().map(|x| x.parse().unwrap_or(0)).unwrap_or(wiki_nou::FEREASTRA);
    if !a.is_empty() {
        return Err(format!("argumente necunoscute: {:?}", a));
    }
    if id_titlu.is_empty() || curat.is_empty() {
        return Err(String::from("trebuie cel puțin un --w2-id-titlu și un --w2-curat"));
    }
    if iesire.exists() {
        return Err(format!("{} există deja", iesire.display()));
    }
    let citeste = |p: &Path| fs::read_to_string(p).map_err(|e| format!("{}: {}", p.display(), e));
    let mut w2 = CopieW2::default();
    let mut in_id = Vec::new();
    for p in &id_titlu {
        let inainte = w2.randuri;
        w2.adauga_id_titlu(&citeste(p)?)?;
        in_id.push(Intrare { nume: nume(p), sha256: sha_fisier(p)?, cate: w2.randuri - inainte });
    }
    let mut in_curat = Vec::new();
    for p in &curat {
        let n = w2.adauga_curat(&citeste(p)?);
        in_curat.push(Intrare { nume: nume(p), sha256: sha_fisier(p)?, cate: n });
    }
    let mut deoparte = BTreeSet::new();
    let mut in_deop = Vec::new();
    for p in &deoparte_f {
        let t = wiki_nou::titluri_pe_randuri(&citeste(p)?);
        in_deop.push(Intrare { nume: nume(p), sha256: sha_fisier(p)?, cate: t.len() as u64 });
        deoparte.extend(t);
    }
    let mut ferit = Ferit::nou(lungime);
    let mut in_ferit = Vec::new();
    for p in &ferit_f {
        let s = citeste(p)?;
        let inainte = ferit.texte;
        let n = nume(p);
        if n.ends_with(".jsonl") {
            for r in s.lines().filter(|r| !r.trim().is_empty()) {
                let v = json::citeste(r)?;
                let mut out = Vec::new();
                wiki_nou::siruri_din_json(&v, &mut out);
                out.into_iter().for_each(|x| ferit.adauga(x));
            }
        } else if n.ends_with(".json") {
            let v = json::citeste(&s)?;
            let mut out = Vec::new();
            wiki_nou::siruri_din_json(&v, &mut out);
            out.into_iter().for_each(|x| ferit.adauga(x));
        } else {
            wiki_nou::texte_din_fisier(&s).into_iter().for_each(|x| ferit.adauga(x));
        }
        in_ferit.push(Intrare { nume: n, sha256: sha_fisier(p)?, cate: ferit.texte - inainte });
    }
    let ferestre = ferit.ferestre() as u64;
    let tok = match tok_f {
        Some(p) => {
            let b = fs::read(&p).map_err(|e| format!("{}: {}", p, e))?;
            Some(if p.ends_with(".kgr") { Tokenizer::din_kgr1(&b)? } else {
                Tokenizer::din_json(std::str::from_utf8(&b).map_err(|_| String::from("tokenizerul nu e UTF-8"))?)?
            })
        }
        None => None,
    };
    fs::create_dir_all(&iesire).map_err(|e| e.to_string())?;
    let mut fa = fs::File::create(iesire.join("antrenare.txt")).map_err(|e| e.to_string())?;
    let mut fv = fs::File::create(iesire.join("validare.txt")).map_err(|e| e.to_string())?;
    let (mut ha, mut hv, mut hart) = (Sha256::new(), Sha256::new(), Sha256::new());
    let mut b = BucataNoua::noua(&w2, &deoparte, &mut ferit, tok.as_ref());
    let f = fs::File::open(&articole).map_err(|e| format!("{}: {}", articole.display(), e))?;
    let mut r = BufReader::new(f);
    let mut rand = Vec::new();
    loop {
        rand.clear();
        let n = r.read_until(b'\n', &mut rand).map_err(|e| e.to_string())?;
        if n == 0 {
            break;
        }
        hart.actualizeaza(&rand);
        let s = std::str::from_utf8(&rand).map_err(|_| String::from("articole.jsonl nu e UTF-8"))?;
        if s.trim().is_empty() {
            continue;
        }
        let v = json::citeste(s.trim_end_matches(['\n', '\r']))?;
        let camp = |k: &str| v.cheie(k).and_then(Json::ca_text).ok_or_else(|| format!("articol fără „{}”", k));
        match b.adauga(camp("id")?, camp("title")?, camp("text")?) {
            Soarta::Antrenare(o) => {
                fa.write_all(&o).map_err(|e| e.to_string())?;
                ha.actualizeaza(&o);
            }
            Soarta::Validare(o) => {
                fv.write_all(&o).map_err(|e| e.to_string())?;
                hv.actualizeaza(&o);
            }
            _ => {}
        }
    }
    let (sa, sv) = (sha256::hex(&ha.termina()), sha256::hex(&hv.termina()));
    let sha_art = sha256::hex(&hart.termina());
    let d = DateManifest {
        sursa: &sursa, sha256_sursa: &sha_sursa, desfacere: &desfacere,
        articole: Intrare { nume: nume(&articole), sha256: sha_art, cate: b.n.citite },
        w2_id_titlu: in_id, w2_curat: in_curat, deoparte: in_deop, ferit: in_ferit,
        ferestre_de_ferit: ferestre, sha256_antrenare: &sa, sha256_validare: &sv,
    };
    let m = wiki_nou::manifest(&b, &d);
    fs::write(iesire.join("manifest.json"), m.as_bytes()).map_err(|e| e.to_string())?;
    println!("citite {} · antrenare {} · validare {} · simboluri {} + {}", b.n.citite, b.n.texte_antrenare,
             b.n.texte_validare, b.n.simboluri_antrenare, b.n.simboluri_validare);
    Ok(())
}

fn main() {
    if let Err(e) = ruleaza() {
        eprintln!("wiki_nou: {}", e);
        std::process::exit(1);
    }
}
