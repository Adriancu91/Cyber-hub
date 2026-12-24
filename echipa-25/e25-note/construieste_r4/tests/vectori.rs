//! Vectorii `vectori/construieste_r4_*.jsonl.z` (scriși de `vectori/fa_vectori_construieste.py` cu `construieste.py`
//! ADEVĂRAT): crate-ul trebuie să scrie aceleași fișiere (aceeași sumă SHA-256 pe fiecare), același ecran, sau să se
//! oprească la fel (același `REFUZ: …`, aceeași excepție Python). `Nesuportat` = o limită declarată, numărată separat.
//! `CONSTRUIESTE_VECTORI` = alt dosar (o probă mai mare, nesalvată în hub); `CONSTRUIESTE_DIFERENTE` = un dosar în care
//! se scriu fișierele crate-ului la cazurile care nu ies la fel.

use construieste_r4::construieste::construieste;
use construieste_r4::{cititor_propriu, Citire, Eroare};
use note_r4::json::{loads, V};
use note_r4::sha256::sha256_hex;

fn hex(h: &str) -> Vec<u8> {
    (0..h.len()).step_by(2).map(|i| u8::from_str_radix(&h[i..i + 2], 16).unwrap()).collect()
}

fn text<'a>(v: &'a V, k: &str) -> &'a str {
    v.cheie(k).unwrap().text().unwrap()
}

pub fn ruleaza(prefix: &str) -> (usize, usize, usize, Vec<String>) {
    let d = std::env::var("CONSTRUIESTE_VECTORI")
        .unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori")));
    let mut fis: Vec<_> = std::fs::read_dir(&d)
        .unwrap()
        .map(|e| e.unwrap().path())
        .filter(|p| {
            let n = p.file_name().unwrap().to_str().unwrap();
            n.starts_with(prefix) && n.ends_with(".jsonl.z")
        })
        .collect();
    fis.sort();
    assert!(!fis.is_empty(), "niciun fișier de vectori {}", prefix);
    let dif = std::env::var("CONSTRUIESTE_DIFERENTE").ok();
    let (mut tot, mut bune, mut limite, mut rele) = (0, 0, 0, Vec::new());
    for f in fis {
        let z = std::fs::read(&f).unwrap();
        let t = String::from_utf8(pdf_text_r4::inflate::flate(&z).unwrap()).unwrap();
        for ln in t.lines() {
            let caz = loads(ln).unwrap();
            let nume = text(&caz, "nume");
            let fel_b = nume.starts_with('B');
            let mut fisiere: Vec<(String, Vec<u8>)> = Vec::new();
            if let V::Obiect(o) = caz.cheie("fisiere").unwrap() {
                for (k, v) in o {
                    let s = v.text().unwrap();
                    let b = if fel_b { hex(s) } else { s.chars().map(|c| c as u32 as u8).collect() };
                    fisiere.push((k.clone(), b));
                }
            }
            let texte = caz.cheie("texte").unwrap().clone();
            let al = match caz.cheie("al_doilea").unwrap() {
                V::Text(s) => Some(s.clone()),
                _ => None,
            };
            let mut citeste = |c: &str| fisiere.iter().find(|x| x.0 == c).map(|x| x.1.clone());
            let cititor_a = |b: &[u8]| -> Citire {
                let t = texte.cheie(&sha256_hex(b)).unwrap().lista().unwrap();
                match t[0].text().unwrap() {
                    "T" => Citire::Text(String::from(t[1].text().unwrap())),
                    _ => Citire::Necitit(String::from(t[1].text().unwrap())),
                }
            };
            let r = if fel_b {
                construieste(&mut citeste, &cititor_propriu, "propriu", al.as_deref())
            } else {
                construieste(&mut citeste, &cititor_a, "propriu", al.as_deref())
            };
            tot += 1;
            let iesire = caz.cheie("iesire").unwrap();
            let ok = match (&r, iesire) {
                (Err(Eroare::Nesuportat(_)), _) => {
                    limite += 1;
                    continue;
                }
                (Err(Eroare::Refuz(m)), V::Obiect(o)) if o[0].0 == "refuz" => m == o[0].1.text().unwrap(),
                (Err(Eroare::Python(n)), V::Obiect(o)) if o[0].0 == "python" => *n == o[0].1.text().unwrap(),
                (Ok(rz), V::Obiect(o)) if o[0].0 == "ok" => {
                    let asteptat = match &o[0].1 {
                        V::Obiect(x) => x.clone(),
                        _ => Vec::new(),
                    };
                    let mut ale_mele: Vec<(String, String)> =
                        rz.fisiere.iter().map(|(c, b)| (c.clone(), sha256_hex(b))).collect();
                    ale_mele.push((String::from("<ecran>"), sha256_hex(rz.ecran.as_bytes())));
                    ale_mele.sort();
                    let mut ast: Vec<(String, String)> =
                        asteptat.iter().map(|(k, v)| (k.clone(), String::from(v.text().unwrap()))).collect();
                    ast.sort();
                    let la_fel = ale_mele == ast;
                    if !la_fel {
                        if let Some(dd) = &dif {
                            let tinta = std::path::Path::new(dd).join(nume);
                            std::fs::create_dir_all(tinta.join("text")).unwrap();
                            for (c, b) in &rz.fisiere {
                                std::fs::write(tinta.join(c), b).unwrap();
                            }
                            std::fs::write(tinta.join("ecran.txt"), &rz.ecran).unwrap();
                        }
                        let rau: Vec<&String> = ast.iter().filter(|x| !ale_mele.contains(x)).map(|x| &x.0).collect();
                        rele.push(format!("{}: fișiere diferite {:?}", nume, rau));
                        continue;
                    }
                    true
                }
                _ => false,
            };
            if ok {
                bune += 1;
            } else {
                rele.push(format!("{}: python {} / rust {:?}", nume, ln.len(), r.as_ref().err()));
            }
        }
    }
    (tot, bune, limite, rele)
}

#[test]
fn construieste_la_fel_ca_python() {
    let (tot, bune, limite, rele) = ruleaza("construieste_r4_");
    eprintln!("construieste_r4: {} cazuri, {} identice, {} limite declarate, {} diferite", tot, bune, limite, rele.len());
    for r in rele.iter().take(15) {
        eprintln!("{}", r);
    }
    assert!(rele.is_empty());
    assert!(tot >= 200);
}
