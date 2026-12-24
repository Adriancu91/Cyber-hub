//! `texte_vechi`: arhiva bibliotecii libere de texte vechi (`rowikisource-…-pages-articles….xml.bz2`) → textele din
//! spațiul principal (`texte.jsonl`), cu bucățile din paginile scanate, și `manifest.json` cu ce s-a luat și ce s-a
//! pierdut. Regulile: `../TEXTE-VECHI.md` (`pachet_kronos::texte_vechi`).
//!
//! ```text
//! cargo run --release --bin texte_vechi -- --arhiva rowikisource-…-pages-articles-multistream.xml.bz2
//!     --iesire <dosar gol> [--sha256-sursa <suma>]
//! ```
//! Un rând din `texte.jsonl`: `{"id", "title", "autor", "traducator", "licente", "categorii", "ortografie_veche", "text"}`.
//! `--an <an>` (implicit 2026): anul față de care se citesc paginile `Autor:` cu `{{Copyvio|an}}`.

mod comun;

use std::collections::BTreeMap;
use std::fs;
use std::io::{BufWriter, Write};
use std::path::PathBuf;

use pachet_kronos::json::Json;
use pachet_kronos::pyjson;
use pachet_kronos::texte_vechi::{self, Biblioteca, Urme};

fn ia(a: &[String], nume: &str) -> Option<String> {
    a.iter().position(|x| x == nume).and_then(|i| a.get(i + 1).cloned())
}

fn opreste(m: &str) -> ! {
    eprintln!("texte_vechi: {}", m);
    std::process::exit(1)
}

/// Sub câte litere (după desfacere) un text nu se ia.
const MINIM_LITERE: usize = 100;
/// De la ce parte din text în legături pagina e un cuprins.
const CUPRINS: f64 = 0.5;

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (Some(arh), Some(ies)) = (ia(&a, "--arhiva"), ia(&a, "--iesire")) else {
        eprintln!("texte_vechi --arhiva <arhiva.xml.bz2> --iesire <dosar> [--sha256-sursa <suma>]");
        std::process::exit(2)
    };
    let dir = PathBuf::from(&ies);
    for f in ["texte.jsonl", "manifest.json"] {
        if dir.join(f).exists() {
            opreste(&format!("{} există deja: nu scriu peste el", dir.join(f).display()));
        }
    }
    let mut bib = Biblioteca::default();
    let mut principale: Vec<(String, String, String)> = Vec::new();
    let mut redirect_principale = 0u64;
    let mut pe_spatii: BTreeMap<String, u64> = BTreeMap::new();
    let c = comun::pagini_din_arhiva(&arh, |p| {
        *pe_spatii.entry(p.ns.clone()).or_default() += 1;
        if p.ns == "0" {
            if p.redirect.is_some() {
                redirect_principale += 1;
            } else {
                principale.push((p.id.clone(), p.titlu.clone(), p.text.clone()));
            }
        } else {
            bib.adauga(&p.ns, &p.titlu, &p.text, p.redirect.as_deref());
        }
        Ok(())
    }).unwrap_or_else(|e| opreste(&e));
    if let Some(s) = ia(&a, "--sha256-sursa") {
        if s != c.sha256 {
            opreste(&format!("{}: suma e {}, nu {}", arh, c.sha256, s));
        }
    }
    fs::create_dir_all(&dir).unwrap_or_else(|e| opreste(&e.to_string()));
    let mut o = BufWriter::new(fs::File::create(dir.join("texte.jsonl")).unwrap_or_else(|e| opreste(&e.to_string())));

    let mut afara: BTreeMap<&str, (u64, u64)> = BTreeMap::new(); // motiv → (texte, octeți de wikitext)
    let mut tot = Urme::default();
    let (mut luate, mut litere, mut octeti, mut cu_poezie, mut veche, mut cu_autor, mut cu_traducator) =
        (0u64, 0u64, 0u64, 0u64, 0u64, 0u64, 0u64);
    let (mut din_scanate, mut tabele_luate, mut fara_licenta) = (0u64, 0u64, 0u64);
    let mut pe_licenta: BTreeMap<String, u64> = BTreeMap::new();
    let an: u32 = ia(&a, "--an").map(|x| x.parse().unwrap_or_else(|_| opreste("--an trebuie să fie un an"))).unwrap_or(2026);
    let calitati = {
        let mut m: BTreeMap<u8, u64> = BTreeMap::new();
        for s in bib.scanate.values() {
            *m.entry(s.calitate).or_default() += 1;
        }
        m
    };
    for (id, titlu, w) in &principale {
        let mut scoate = |m: &'static str| {
            let e = afara.entry(m).or_default();
            e.0 += 1;
            e.1 += w.len() as u64;
        };
        if bib.e_dezambiguizare(w) {
            scoate("dezambiguizare");
            continue;
        }
        let (autor, trad) = bib.antet(w);
        let sub_drepturi = |x: &str| !x.is_empty() && bib.protejati.get(&pachet_kronos::categorii::normalizeaza(x))
            .map_or(false, |&y| y == 0 || y > an);
        if sub_drepturi(&autor) || sub_drepturi(&trad) {
            scoate("autor sau traducător încă sub drepturi (pagina Autor: are {{Copyvio|an}})");
            continue;
        }
        let (t, u) = bib.text(w);
        tot.pages += u.pages;
        tot.pagini_aduse += u.pagini_aduse;
        tot.pagini_lipsa += u.pagini_lipsa;
        tot.pagini_necorectate += u.pagini_necorectate;
        tot.pages_necitite += u.pages_necitite;
        if u.pagini_necorectate > 0 {
            scoate("pagini scanate necorectate");
            continue;
        }
        if u.pagini_lipsa > 0 || u.pages_necitite > 0 {
            scoate("pagini scanate lipsă sau eticheta pages necitită");
            continue;
        }
        if u.pages == 0 && texte_vechi::parte_legaturi(w) >= CUPRINS {
            scoate("cuprins (jumătate sau mai mult din text în legături)");
            continue;
        }
        let n = t.chars().filter(|c| !c.is_whitespace()).count();
        if n < MINIM_LITERE {
            scoate("prea scurt (sub 100 de litere după desfacere)");
            continue;
        }
        let lic = bib.licente_pagina(w);
        if lic.is_empty() {
            fara_licenta += 1;
        }
        for l in &lic {
            *pe_licenta.entry(l.clone()).or_default() += 1;
        }
        tot.semne_scanare += u.semne_scanare;
        tot.cuvinte_lipite += u.cuvinte_lipite;
        tot.formate_pastrate += u.formate_pastrate;
        tabele_luate += u.tabele;
        if u.pages > 0 {
            din_scanate += 1;
        }
        if !autor.is_empty() {
            cu_autor += 1;
        }
        if !trad.is_empty() {
            cu_traducator += 1;
        }
        let v = texte_vechi::ortografie_veche(&t);
        if v {
            veche += 1;
        }
        if w.to_ascii_lowercase().contains("<poem") || w.to_ascii_lowercase().contains("{{ppoem") {
            cu_poezie += 1;
        }
        luate += 1;
        litere += t.chars().count() as u64;
        octeti += t.len() as u64;
        let mut s = String::with_capacity(t.len() + 128);
        s.push_str("{\"id\": ");
        pyjson::text(id, &mut s);
        s.push_str(", \"title\": ");
        pyjson::text(titlu, &mut s);
        s.push_str(", \"autor\": ");
        pyjson::text(&autor, &mut s);
        s.push_str(", \"traducator\": ");
        pyjson::text(&trad, &mut s);
        s.push_str(", \"licente\": [");
        for (i, l) in lic.iter().enumerate() {
            if i > 0 {
                s.push_str(", ");
            }
            pyjson::text(l, &mut s);
        }
        s.push(']');
        s.push_str(", \"categorii\": [");
        for (i, l) in pachet_kronos::categorii::din_text(w).iter().enumerate() {
            if i > 0 {
                s.push_str(", ");
            }
            pyjson::text(l, &mut s);
        }
        s.push(']');
        s.push_str(if v { ", \"ortografie_veche\": true" } else { ", \"ortografie_veche\": false" });
        s.push_str(", \"text\": ");
        pyjson::text(&t, &mut s);
        s.push_str("}\n");
        o.write_all(s.as_bytes()).unwrap_or_else(|e| opreste(&e.to_string()));
    }
    o.flush().unwrap_or_else(|e| opreste(&e.to_string()));
    let man = Json::obiect(vec![
        ("reguli", Json::text(texte_vechi::REGULI)),
        ("desfacere", Json::text(pachet_kronos::wikitext::DESFACERE)),
        ("arhiva", Json::obiect(vec![
            ("fisier", Json::Text(pyjson::nume_cale(&arh))),
            ("octeti", Json::Int(c.octeti as i64)),
            ("sha256", Json::Text(c.sha256.clone())),
            ("pagini", Json::Int(c.pagini as i64)),
        ])),
        ("pagini_pe_spatii", Json::Obiect(pe_spatii.into_iter().map(|(k, v)| (k, Json::Int(v as i64))).collect())),
        ("pagini_scanate_pe_calitate", Json::Obiect(calitati.into_iter()
            .map(|(k, v)| (if k == 255 { String::from("fara") } else { k.to_string() }, Json::Int(v as i64))).collect())),
        ("principale_redirectionari", Json::Int(redirect_principale as i64)),
        ("principale", Json::Int(principale.len() as i64)),
        ("luate", Json::Int(luate as i64)),
        ("luate_litere", Json::Int(litere as i64)),
        ("luate_octeti", Json::Int(octeti as i64)),
        ("luate_din_pagini_scanate", Json::Int(din_scanate as i64)),
        ("luate_cu_poezie", Json::Int(cu_poezie as i64)),
        ("luate_cu_autor", Json::Int(cu_autor as i64)),
        ("luate_cu_traducator", Json::Int(cu_traducator as i64)),
        ("luate_cu_ortografie_veche", Json::Int(veche as i64)),
        ("an_pentru_drepturi", Json::Int(an as i64)),
        ("autori_cu_copyvio", Json::Int(bib.protejati.len() as i64)),
        ("formate_de_licenta", Json::Int(bib.licente.len() as i64)),
        ("luate_fara_format_de_licenta_in_pagina", Json::Int(fara_licenta as i64)),
        ("luate_pe_licenta", Json::Obiect(pe_licenta.into_iter().map(|(k, v)| (k, Json::Int(v as i64))).collect())),
        ("luate_semne_de_scanare_scoase", Json::Int(tot.semne_scanare as i64)),
        ("luate_tabele_pierdute", Json::Int(tabele_luate as i64)),
        ("luate_cuvinte_lipite_intre_pagini", Json::Int(tot.cuvinte_lipite as i64)),
        ("luate_formate_de_forma_pastrate", Json::Int(tot.formate_pastrate as i64)),
        ("etichete_pages", Json::Int(tot.pages as i64)),
        ("etichete_pages_necitite", Json::Int(tot.pages_necitite as i64)),
        ("pagini_scanate_aduse", Json::Int(tot.pagini_aduse as i64)),
        ("pagini_scanate_lipsa", Json::Int(tot.pagini_lipsa as i64)),
        ("pagini_scanate_necorectate_cerute", Json::Int(tot.pagini_necorectate as i64)),
        ("scoase", Json::Obiect(afara.into_iter().map(|(k, (n, b))| (String::from(k), Json::obiect(vec![
            ("texte", Json::Int(n as i64)), ("octeti_wikitext", Json::Int(b as i64))]))).collect())),
    ]);
    fs::write(dir.join("manifest.json"), pyjson::scrie_cu_indent(&man, 1) + "\n")
        .unwrap_or_else(|e| opreste(&e.to_string()));
    eprintln!("principale {} · luate {} · {} litere", principale.len(), luate, litere);
}
