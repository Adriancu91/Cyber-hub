//! `discutii`: arhiva Wikipediei (`…-pages-articles….xml.bz2`) → firele de discuții (`fire.jsonl`), perechile în forma
//! veriga de conversație Kronos (`perechi.jsonl`) și `manifest.json`. Regulile: `../DISCUTII.md`.
//!
//! ```text
//! cargo run --release --bin discutii -- --arhiva rowiki-…-pages-articles-multistream.xml.bz2 --iesire <dosar>
//!     [--prefix Wikipedia:Oracol --prefix Wikipedia:Cafenea] [--tokenizer bpe_16384.json] [--sha256-sursa <suma>]
//! ```
//! Mai multe `--arhiva` se citesc la rând (de exemplu fluxuri luate separat).

mod comun;

use std::fs;
use std::io::Write;
use std::path::PathBuf;

use pachet_kronos::discutii::{self, Fir};
use pachet_kronos::json::Json;
use pachet_kronos::pyjson;
use pachet_kronos::sha256::Sha256;
use pachet_kronos::tokenizer::Tokenizer;

fn ia(a: &[String], nume: &str) -> Vec<String> {
    a.iter().enumerate().filter(|(_, x)| *x == nume).filter_map(|(i, _)| a.get(i + 1).cloned()).collect()
}

fn tip(pagina: &str) -> &'static str {
    if pagina.starts_with("Wikipedia:Oracol") {
        "oracol"
    } else if pagina.starts_with("Wikipedia:Cafenea") {
        "cafenea"
    } else {
        "discutie"
    }
}

#[derive(Default)]
struct Sume {
    fire: u64,
    replici: u64,
    replici_intrebator: u64,
    perechi: u64,
    simboluri_fire: u64,
    simboluri_perechi: u64,
}

fn main() {
    if let Err(e) = ruleaza() {
        eprintln!("{}", e);
        std::process::exit(2);
    }
}

fn ruleaza() -> Result<(), String> {
    let a: Vec<String> = std::env::args().collect();
    let arhive = ia(&a, "--arhiva");
    let iesire = PathBuf::from(ia(&a, "--iesire").pop().ok_or("lipsește --iesire")?);
    if arhive.is_empty() {
        return Err(String::from("lipsește --arhiva"));
    }
    let mut prefixe = ia(&a, "--prefix");
    if prefixe.is_empty() {
        prefixe = discutii::PREFIXE.iter().map(|s| String::from(*s)).collect();
    }
    let pref: Vec<&str> = prefixe.iter().map(|s| s.as_str()).collect();
    let tok = match ia(&a, "--tokenizer").pop() {
        Some(p) => {
            let b = fs::read(&p).map_err(|e| format!("{}: {}", p, e))?;
            Some(if p.ends_with(".kgr") {
                Tokenizer::din_kgr1(&b)?
            } else {
                Tokenizer::din_json(std::str::from_utf8(&b).map_err(|_| String::from("tokenizerul nu e UTF-8"))?)?
            })
        }
        None => None,
    };
    let sha_cerut = ia(&a, "--sha256-sursa").pop();
    if iesire.exists() {
        return Err(format!("{} există deja: nu scriu peste el", iesire.display()));
    }
    fs::create_dir_all(&iesire).map_err(|e| e.to_string())?;
    let mut ff = fs::File::create(iesire.join("fire.jsonl")).map_err(|e| e.to_string())?;
    let mut fp = fs::File::create(iesire.join("perechi.jsonl")).map_err(|e| e.to_string())?;
    let (mut hf, mut hp) = (Sha256::new(), Sha256::new());
    let mut s = Sume::default();
    let mut pana2022 = Sume::default();
    let mut fara_an = 0u64;
    let mut num = discutii::Numaratori::default();
    let mut pagini_luate: Vec<Json> = Vec::new();
    let mut in_arhive: Vec<Json> = Vec::new();
    let mut pagini_citite = 0u64;
    for arh in &arhive {
        let c = comun::pagini_din_arhiva(arh, |p| {
            if !discutii::se_ia(&p.titlu, &p.ns, p.redirect.is_some(), &pref) {
                return Ok(());
            }
            let (fire, n) = discutii::fire(&p.text);
            num.sectiuni += n.sectiuni;
            num.fara_raspuns += n.fara_raspuns;
            num.fara_intrebare += n.fara_intrebare;
            num.replici_goale += n.replici_goale;
            num.semnaturi += n.semnaturi;
            num.nume_inlocuite += n.nume_inlocuite;
            pagini_luate.push(Json::obiect(vec![
                ("id", Json::text(&p.id)),
                ("titlu", Json::text(&p.titlu)),
                ("fire", Json::Int(fire.len() as i64)),
            ]));
            for f in &fire {
                let r = discutii::rand_fir(&p.id, &p.titlu, f);
                ff.write_all(r.as_bytes()).map_err(|e| e.to_string())?;
                hf.actualizeaza(r.as_bytes());
                let simb = |f: &Fir| -> u64 {
                    tok.as_ref().map_or(0, |t| {
                        let mut x = f.intrebare.clone();
                        for r in &f.raspunsuri {
                            x.push('\n');
                            x.push_str(&r.text);
                        }
                        t.codifica(&x).len() as u64
                    })
                };
                let sf = simb(f);
                let adauga = |s: &mut Sume| {
                    s.fire += 1;
                    s.replici += f.raspunsuri.len() as u64;
                    s.replici_intrebator += f.raspunsuri.iter().filter(|r| r.de_la_intrebator).count() as u64;
                    s.simboluri_fire += sf;
                };
                adauga(&mut s);
                match f.an {
                    Some(an) if an <= 2022 => adauga(&mut pana2022),
                    None => fara_an += 1,
                    _ => {}
                }
                if let Some(r) = discutii::primul_raspuns(f) {
                    let id = format!("disc_{}_{}", p.id, f.nr);
                    let rp = discutii::rand_pereche(tip(&p.titlu), f, r, &id);
                    fp.write_all(rp.as_bytes()).map_err(|e| e.to_string())?;
                    hp.actualizeaza(rp.as_bytes());
                    let sp = tok.as_ref().map_or(0, |t| {
                        let text = format!("{} {}\n<|endoftext|>\n", discutii::intrebarea(&f.intrebare), r.text.trim());
                        t.codifica(&text).len() as u64
                    });
                    s.perechi += 1;
                    s.simboluri_perechi += sp;
                    if f.an.is_some_and(|an| an <= 2022) {
                        pana2022.perechi += 1;
                        pana2022.simboluri_perechi += sp;
                    }
                }
            }
            Ok(())
        })?;
        pagini_citite += c.pagini;
        let nume = std::path::Path::new(arh).file_name().map(|x| x.to_string_lossy().into_owned()).unwrap_or_default();
        in_arhive.push(Json::obiect(vec![
            ("fisier", Json::Text(nume)),
            ("octeti", Json::Int(c.octeti as i64)),
            ("sha256", Json::Text(c.sha256.clone())),
        ]));
        if let Some(cerut) = &sha_cerut {
            if arhive.len() == 1 && *cerut != c.sha256 {
                return Err(format!("suma arhivei e {}, nu {}", c.sha256, cerut));
            }
        }
    }
    let sume = |s: &Sume| {
        let mut v = vec![
            ("fire", Json::Int(s.fire as i64)),
            ("replici", Json::Int(s.replici as i64)),
            ("replici_de_la_intrebator", Json::Int(s.replici_intrebator as i64)),
            ("perechi", Json::Int(s.perechi as i64)),
        ];
        if tok.is_some() {
            v.push(("simboluri_fire", Json::Int(s.simboluri_fire as i64)));
            v.push(("simboluri_perechi", Json::Int(s.simboluri_perechi as i64)));
        }
        Json::obiect(v)
    };
    let (sha_f, sha_p) = (pachet_kronos::sha256::hex(&hf.termina()), pachet_kronos::sha256::hex(&hp.termina()));
    let manifest = Json::obiect(vec![
        ("reguli", Json::text(discutii::REGULI)),
        ("desfacere", Json::text(pachet_kronos::wikitext::DESFACERE)),
        ("arhive", Json::Lista(in_arhive)),
        ("prefixe", Json::Lista(prefixe.iter().map(|p| Json::text(p)).collect())),
        ("pagini_citite", Json::Int(pagini_citite as i64)),
        ("pagini_luate", Json::Lista(pagini_luate)),
        ("total", sume(&s)),
        ("pana_in_2022", sume(&pana2022)),
        ("fire_fara_an", Json::Int(fara_an as i64)),
        ("lasate_deoparte", Json::obiect(vec![
            ("sectiuni", Json::Int(num.sectiuni as i64)),
            ("fara_raspuns", Json::Int(num.fara_raspuns as i64)),
            ("fara_intrebare", Json::Int(num.fara_intrebare as i64)),
            ("replici_goale", Json::Int(num.replici_goale as i64)),
            ("semnaturi_scoase", Json::Int(num.semnaturi as i64)),
            ("nume_inlocuite", Json::Int(num.nume_inlocuite as i64)),
        ])),
        ("forma_perechi", Json::text(
            "prompt = „Întrebare: <întrebarea>⏎Răspuns:”, raspuns = primul răspuns care nu e al celui care a întrebat; \
             textul antrenat (veriga Kronos) = prompt + \" \" + raspuns.strip() + \"\\n<|endoftext|>\\n\"")),
        ("sha256", Json::obiect(vec![("fire.jsonl", Json::Text(sha_f)), ("perechi.jsonl", Json::Text(sha_p))])),
    ]);
    let m = pyjson::scrie(&manifest);
    fs::write(iesire.join("manifest.json"), m.as_bytes()).map_err(|e| e.to_string())?;
    println!("{}", m);
    Ok(())
}
