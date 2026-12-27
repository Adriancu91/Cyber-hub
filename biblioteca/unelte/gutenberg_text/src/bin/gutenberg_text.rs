//! `gutenberg_text --iesire <dosar> --sursa <nume> --licenta <text> [--min-cuvinte N] [--min-paragraf N] [--g13-strans] [--g16] [--g17] <fișiere…>`
//!
//! Fișierele se dau **în ordinea de întâietate** (G9: la două ediții ale aceleiași cărți rămâne cea dată prima).
//! Scrie în `<dosar>`: `texte.jsonl` (un rând pe carte: `id`, `sursa`, `licenta`, `cuvinte`, `text`) și
//! `numaratori.json` (doar cifre). Doar `numaratori.json` merge în hub; textele rămân lângă date (pe TUF).
use gutenberg_text::{amprente, carte_cu3, cuvinte, json_sir, Num};
use std::collections::HashSet;
use std::fs;
use std::io::Write;
use std::path::Path;

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut iesire = None; let mut sursa = String::from("gutenberg"); let mut licenta = String::new();
    let mut min_cuv = 2000usize; let mut min_par = 1usize; let mut fisiere = Vec::new(); let mut g13_strans = false; let mut g16 = false; let mut g17 = false;
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--iesire" => { iesire = Some(a[i + 1].clone()); i += 2; }
            "--sursa" => { sursa = a[i + 1].clone(); i += 2; }
            "--licenta" => { licenta = a[i + 1].clone(); i += 2; }
            "--min-cuvinte" => { min_cuv = a[i + 1].parse().expect("--min-cuvinte"); i += 2; }
            "--g13-strans" => { g13_strans = true; i += 1; }
            "--g16" => { g16 = true; i += 1; }
            "--g17" => { g17 = true; i += 1; }
            "--min-paragraf" => { min_par = a[i + 1].parse().expect("--min-paragraf"); i += 2; }
            _ => { fisiere.push(a[i].clone()); i += 1; }
        }
    }
    let iesire = iesire.expect("lipsește --iesire");
    fs::create_dir_all(&iesire).expect("nu pot face dosarul de ieșire");
    let mut out = fs::File::create(Path::new(&iesire).join("texte.jsonl")).expect("texte.jsonl");
    let mut vazute: HashSet<String> = HashSet::new();
    let mut ampr_vazute: HashSet<u64> = HashSet::new();
    let mut dubluri_g9b = 0usize;
    let mut tot = Num::default();
    let (mut intra, mut prea_scurte, mut dubluri_carti, mut necitite) = (0usize, 0usize, 0usize, 0usize);
    let (mut cuv_in, mut cuv_intra, mut par_intra) = (0usize, 0usize, 0usize);
    let mut ids_afara: Vec<String> = Vec::new();
    for f in &fisiere {
        let b = match fs::read(f) { Ok(b) => b, Err(_) => { necitite += 1; continue; } };
        let text = gutenberg_text::decodeaza(&b);
        let id = Path::new(f).file_stem().unwrap().to_string_lossy().split('-').next().unwrap().to_string();
        let (pars, mut n) = carte_cu3(&text, g13_strans, g16, g17);
        let c_carte: usize = pars.iter().map(|p| cuvinte(p)).sum();
        cuv_in += c_carte;
        // G9: dublurile (în ordinea dată)
        let mut pastrate = Vec::new(); let mut c_dubl = 0usize;
        let mut noi: Vec<String> = Vec::new();
        for p in pars {
            if cuvinte(&p) < min_par { continue; }
            if cuvinte(&p) >= 8 && (vazute.contains(&p) || noi.contains(&p)) { n.g9_dubluri += 1; c_dubl += cuvinte(&p); continue; }
            if cuvinte(&p) >= 8 { noi.push(p.clone()); }
            pastrate.push(p);
        }
        tot.aduna(&n);
        let c: usize = pastrate.iter().map(|p| cuvinte(p)).sum();
        if n.fara_semne > 0 { ids_afara.push(alloc_fmt(&id, "fara-semne")); continue; }
        if c_dubl * 2 > c_carte { dubluri_carti += 1; ids_afara.push(alloc_fmt(&id, "dublura")); continue; }
        let am: HashSet<u64> = amprente(&pastrate.join("\n")).into_iter().collect();
        let comune = am.iter().filter(|h| ampr_vazute.contains(h)).count();
        if !am.is_empty() && comune * 2 > am.len() { dubluri_g9b += 1; ids_afara.push(alloc_fmt(&id, "dublura-g9b")); continue; }
        if n.g17_carti_franceza > 0 { ids_afara.push(alloc_fmt(&id, "doua-limbi-g17g")); continue; }
        if c < min_cuv { prea_scurte += 1; ids_afara.push(alloc_fmt(&id, "prea-scurta")); continue; }
        for p in noi { vazute.insert(p); }
        ampr_vazute.extend(am);
        intra += 1; cuv_intra += c; par_intra += pastrate.len();
        writeln!(out, "{{\"id\":{},\"sursa\":{},\"licenta\":{},\"cuvinte\":{},\"text\":{}}}",
            json_sir(&id), json_sir(&sursa), json_sir(&licenta), c, json_sir(&pastrate.join("\n\n"))).expect("scriere");
    }
    let afara: Vec<String> = ids_afara.iter().map(|s| json_sir(s)).collect();
    let num = format!(
        "{{\"sursa\":{},\"fisiere\":{},\"necitite\":{},\"carti_intra\":{},\"carti_fara_semne\":{},\"carti_dubluri_g9\":{},\"carti_dubluri_g9b\":{},\"carti_prea_scurte_g10\":{},\"min_cuvinte\":{},\"cuvinte_dupa_curatare\":{},\"cuvinte_intra\":{},\"paragrafe_intra\":{},\"blocuri\":{},\"g2_voluntari\":{},\"g3_versuri\":{},\"g4_tabele\":{},\"g6_despartitoare\":{},\"g7_ilustratii\":{},\"g7_note\":{},\"g7_semne_nota\":{},\"g8_cuprins_index\":{},\"g9_paragrafe_dubluri\":{},\"g0_ghilimele_vechi\":{},\"g12_anunta_desen\":{},\"g13_trimite_la_desen\":{},\"g7e_transliterari\":{},\"g14_semne_pagina\":{},\"g7g_note_margine\":{},\"g8c_indice_final\":{},\"g15_scurte\":{},\"g16_resturi\":{},\"afara\":[{}]}}\n",
        json_sir(&sursa), fisiere.len(), necitite, intra, tot.fara_semne, dubluri_carti, dubluri_g9b, prea_scurte, min_cuv, cuv_in, cuv_intra, par_intra,
        tot.blocuri, tot.g2_voluntari, tot.g3_versuri, tot.g4_tabele, tot.g6_despartitoare, tot.g7_ilustratii, tot.g7_note,
        tot.g7_semne_nota, tot.g8_cuprins_index, tot.g9_dubluri, tot.g0_ghilimele_vechi, tot.g12_anunta_desen, tot.g13_trimite_la_desen, tot.g7e_transliterari, tot.g14_semne_pagina, tot.g7g_note_margine, tot.g8c_indice_final, tot.g15_scurte, tot.g16_resturi, afara.join(","));
    let num = if g17 { format!("{},\"g17_marcaj\":{},\"g17_liste\":{},\"g17_reclame\":{},\"g17_voluntari\":{},\"g17_trimiteri\":{},\"g17_franceza\":{},\"g17_carti_franceza\":{}}}\n", num.trim_end().trim_end_matches('}'), tot.g17_marcaj, tot.g17_liste, tot.g17_reclame, tot.g17_voluntari, tot.g17_trimiteri, tot.g17_franceza, tot.g17_carti_franceza) } else { num };
    fs::write(Path::new(&iesire).join("numaratori.json"), &num).expect("numaratori.json");
    print!("{}", num);
}

fn alloc_fmt(id: &str, m: &str) -> String { format!("{}:{}", id, m) }
