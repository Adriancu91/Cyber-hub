//! `perechi_ro` (0.1.0, doar numără; regulile în `src/lib.rs`, rețeta `biblioteca/retete/perechi-ro/RETETA.md`):
//!   [--articole articole_plin_v7.jsonl --rafturi rafturi.tsv --domenii domenii_c219.tsv]   definițiile (D1–D6)
//!   [--proverbe proverbe.jsonl]                                                           proverbele (P1–P4)
//!   [--texte raft/curat.jsonl --piese piese.tsv]                                          teatrul (T1–T7)
//! → `numaratori.json` pe ieșire (doar numere și id-uri de piese; niciun text). Cel puțin una din cele trei părți.
use numara_domenii::{campuri, citeste_domenii, id_si_text, loc, nume_domenii, rand_raft, Loc, RandRaft, Val};
use perechi_ro::{cuvinte, definitie, largiri, json_sir, perechi_teatru, proverb, replici, Motiv, ACOPERIRE_MINIMA};
use std::collections::HashMap;
use std::fs;
use std::io::{BufRead, BufReader, Write};

fn arg(a: &[String], n: &str) -> Option<String> { a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()) }

fn rau(m: &str) -> ! { eprintln!("perechi_ro: {m}"); std::process::exit(2) }

fn randuri(f: &str) -> impl Iterator<Item = String> {
    BufReader::new(fs::File::open(f).unwrap_or_else(|e| rau(&format!("{f}: {e}")))).lines().map(|l| l.unwrap_or_else(|e| rau(&e.to_string())))
}

fn camp(c: &[(String, Val)], k: &str) -> String {
    c.iter().find(|(x, _)| x == k).and_then(|(_, v)| if let Val::Sir(s) = v { Some(s.clone()) } else { None }).unwrap_or_default()
}

#[derive(Default, Clone, Copy)]
struct Nr { perechi: u64, cuv_intrebare: u64, cuv_tipar: u64, cuv_raspuns: u64 }
impl Nr {
    fn pune(&mut self, q: u64, t: u64, r: u64) { self.perechi += 1; self.cuv_intrebare += q; self.cuv_tipar += t; self.cuv_raspuns += r; }
    fn json(&self) -> String {
        format!("{{\"perechi\": {}, \"cuvinte_intrebare\": {}, \"cuvinte_tipar\": {}, \"cuvinte_raspuns\": {}}}", self.perechi, self.cuv_intrebare, self.cuv_tipar, self.cuv_raspuns)
    }
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut parti: Vec<String> = Vec::new();

    // ——— definițiile ———
    if let Some(fa) = arg(&a, "--articole") {
        let (Some(fr), Some(fd)) = (arg(&a, "--rafturi"), arg(&a, "--domenii")) else { rau("--articole cere --rafturi și --domenii") };
        let dom = citeste_domenii(&fs::read_to_string(&fd).unwrap_or_else(|e| rau(&e.to_string())));
        let nume = nume_domenii(&dom);
        let mut raft: HashMap<String, RandRaft> = HashMap::new();
        for l in randuri(&fr) { if let Some(r) = rand_raft(&l) { raft.insert(r.id.clone(), r); } }
        let (mut citite, mut stricate, mut fara_raft, mut in_afara, mut numarate) = (0u64, 0u64, 0u64, 0u64, 0u64);
        let mut motive = [0u64; 7];
        let (mut este, mut sunt, mut d2b, mut d3b) = (0u64, 0u64, 0u64, 0u64);
        let mut tot = Nr::default();
        let mut pe_dom = vec![Nr::default(); nume.len()];
        for l in randuri(&fa) {
            if l.trim().is_empty() { continue; }
            citite += 1;
            let Some(c) = campuri(&l) else { stricate += 1; continue };
            let Some((id, text)) = id_si_text(&l) else { stricate += 1; continue };
            let titlu = camp(&c, "title");
            let Some(r) = raft.get(&id) else { fara_raft += 1; continue };
            // regulile 1–5 ale raftului (aceleași ca `numara_domenii`); doar articolele numărate la total (fără `Dx-`)
            let Loc::Domenii(d) = loc(r, text.chars().count(), &dom, &nume) else { in_afara += 1; continue };
            let d: Vec<usize> = d.into_iter().filter(|i| !nume[*i].starts_with("Dx-")).collect();
            if d.is_empty() { in_afara += 1; continue; }
            numarate += 1;
            match definitie(&titlu, &text) {
                Err(m) => { motive[m.index()] += 1; let (x, y) = largiri(&titlu, &text); d2b += x as u64; d3b += y as u64; }
                Ok(p) => {
                    if p.intrebare.starts_with("Ce este ") { este += 1 } else { sunt += 1 }
                    let (q, r) = (cuvinte(&p.intrebare), cuvinte(&p.raspuns));
                    tot.pune(q, p.cuvinte_tipar, r);
                    for i in d { pe_dom[i].pune(q, p.cuvinte_tipar, r); }
                }
            }
        }
        let mut s = format!("  \"definitii\": {{\n    \"citite\": {citite}, \"randuri_stricate\": {stricate}, \"fara_rand_raft\": {fara_raft}, \"in_afara_raftului\": {in_afara}, \"numarate_pe_raft\": {numarate},\n    \"motive\": {{");
        for (k, m) in Motiv::TOATE.iter().enumerate() { s.push_str(&format!("{}\"{}\": {}", if k > 0 { ", " } else { "" }, m.nume(), motive[k])); }
        s.push_str(&format!("}},\n    \"este\": {este}, \"sunt\": {sunt}, \"doar_numarate_largiri\": {{\"D2b_titlu_fara_virgula\": {d2b}, \"D3b_paranteza_si_apozitie\": {d3b}}},\n    \"total\": {},\n    \"pe_domeniu\": {{", tot.json()));
        let mut k = 0;
        for (i, n) in nume.iter().enumerate() {
            if n.starts_with("Dx-") { continue; }
            s.push_str(&format!("{}\n      {}: {}", if k > 0 { "," } else { "" }, json_sir(n), pe_dom[i].json()));
            k += 1;
        }
        s.push_str("\n    }\n  }");
        parti.push(s);
    }

    // ——— proverbele ———
    if let Some(fp) = arg(&a, "--proverbe") {
        let (mut citite, mut stricate, mut pe_pagina, mut fara_expl) = (0u64, 0u64, 0u64, 0u64);
        let mut tot = Nr::default();
        for l in randuri(&fp) {
            if l.trim().is_empty() { continue; }
            citite += 1;
            let Some(c) = campuri(&l) else { stricate += 1; continue };
            let pagina = camp(&c, "pagina");
            if pagina.trim() == perechi_ro::PAGINA_PROVERBE { pe_pagina += 1; }
            match proverb(&pagina, &camp(&c, "text"), &camp(&c, "explicatie")) {
                Some(p) => tot.pune(cuvinte(&p.intrebare), p.cuvinte_tipar, cuvinte(&p.raspuns)),
                None => if pagina.trim() == perechi_ro::PAGINA_PROVERBE { fara_expl += 1 },
            }
        }
        parti.push(format!("  \"proverbe\": {{\"citite\": {citite}, \"randuri_stricate\": {stricate}, \"pe_pagina\": {pe_pagina}, \"fara_explicatie_sau_cu_gol\": {fara_expl}, \"total\": {}}}", tot.json()));
    }

    // ——— teatrul ———
    if let Some(ft) = arg(&a, "--texte") {
        let fpi = arg(&a, "--piese").unwrap_or_else(|| rau("--texte cere --piese"));
        let mut piese: Vec<String> = Vec::new();
        for l in randuri(&fpi) {
            let l = l.trim_end_matches('\r').to_string();
            if l.trim().is_empty() || l.starts_with('#') { continue; }
            if let Some(id) = l.split('\t').next() { if !id.trim().is_empty() { piese.push(id.trim().to_string()); } }
        }
        let mut gasite: HashMap<String, String> = HashMap::new();
        for l in randuri(&ft) {
            if let Some((id, text)) = id_si_text(&l) { if piese.contains(&id) { gasite.insert(id, text); } }
        }
        let mut tot = Nr::default();
        let (mut cu_semn, mut intra, mut ies) = (0u64, 0u64, 0u64);
        let mut s = String::from("  \"teatru\": {\n    \"piese\": [");
        for (k, id) in piese.iter().enumerate() {
            s.push_str(if k > 0 { ",\n      " } else { "\n      " });
            let Some(text) = gasite.get(id) else { s.push_str(&format!("{{\"id\": {}, \"lipsa\": true}}", json_sir(id))); ies += 1; continue };
            let (r, p) = replici(text);
            let per = perechi_teatru(&r);
            let bun = p.acoperire_miimi() >= ACOPERIRE_MINIMA;
            let mut n = Nr::default();
            let mut semn = 0u64;
            for (i, j) in &per {
                n.pune(cuvinte(&r[*i].text), 0, cuvinte(&r[*j].text));
                if r[*i].text.trim_end().ends_with('?') { semn += 1; }
            }
            s.push_str(&format!("{{\"id\": {}, \"cuvinte\": {}, \"acoperire_miimi\": {}, \"scene\": {}, \"replici\": {}, \"replici_peste_80\": {}, \"didascalii\": {}, \"perechi\": {}, \"cu_semn\": {}, \"cuvinte_perechi\": {}, \"intra\": {}}}",
                json_sir(id), p.cuvinte, p.acoperire_miimi(), p.scene, p.replici, p.replici_lungi, p.didascalii, n.perechi, semn, n.cuv_intrebare + n.cuv_raspuns, bun));
            if bun { intra += 1; cu_semn += semn; tot.perechi += n.perechi; tot.cuv_intrebare += n.cuv_intrebare; tot.cuv_raspuns += n.cuv_raspuns; } else { ies += 1; }
        }
        s.push_str(&format!("\n    ],\n    \"piese_cerute\": {}, \"piese_intra\": {intra}, \"piese_ies\": {ies}, \"cu_semn\": {cu_semn},\n    \"total\": {}\n  }}", piese.len(), tot.json()));
        parti.push(s);
    }

    if parti.is_empty() { rau("folosire: perechi_ro [--articole … --rafturi … --domenii …] [--proverbe …] [--texte … --piese …]") }
    let o = format!("{{\n  \"format\": \"perechi_ro\",\n  \"versiune\": \"{}\",\n{}\n}}\n", env!("CARGO_PKG_VERSION"), parti.join(",\n"));
    std::io::stdout().lock().write_all(o.as_bytes()).unwrap_or_else(|e| rau(&e.to_string()));
}
