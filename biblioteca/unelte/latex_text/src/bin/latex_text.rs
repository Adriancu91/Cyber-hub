//! `latex_text --iesire <dosar> [--prag-r2 5] [--min-cuvinte 1000] [--sursa <nume>] [--licenta <text>]
//!            [--macrouri <tabel.tsv>] [--medii-afara proof] [--paragraf-dupa-lista earg,ekey]
//!            [--medii-formula displaymath,equation] [--gutenberg] <fișiere .tex/.latex>…`
//!
//! Scrie în `<dosar>`: `texte.jsonl` (un rând pe modul: `id`, `sursa`, `licenta`, `cuvinte`, `text`) și
//! `numaratori.json` (doar cifre: câte module intră, câte ies și de ce, câte paragrafe, capitole și medii au ieșit).
//! Doar `numaratori.json` merge în hub; textele rămân lângă date (pe TUF).
use latex_text::{aplica_r2, json_sir, macrouri, scoate_cu, Modul, Optiuni};
use std::fs;
use std::io::Write;
use std::path::Path;

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut iesire = None;
    let mut prag = 5usize;
    let mut min_cuv = 1000usize;
    let mut sursa = String::from("necunoscuta");
    let mut licenta = String::from("de scris");
    let mut fisiere = Vec::new();
    let mut opt = Optiuni::default();
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--iesire" => { iesire = a.get(i + 1).cloned(); i += 2; }
            "--prag-r2" => { prag = a.get(i + 1).and_then(|x| x.parse().ok()).unwrap_or(5); i += 2; }
            "--min-cuvinte" => { min_cuv = a.get(i + 1).and_then(|x| x.parse().ok()).unwrap_or(1000); i += 2; }
            "--sursa" => { sursa = a.get(i + 1).cloned().unwrap_or_default(); i += 2; }
            "--licenta" => { licenta = a.get(i + 1).cloned().unwrap_or_default(); i += 2; }
            "--macrouri" => {
                let f = a.get(i + 1).cloned().unwrap_or_default();
                let t = fs::read_to_string(&f).unwrap_or_else(|e| { eprintln!("{}: {}", f, e); std::process::exit(2) });
                opt.macrouri = macrouri::citeste(&t).unwrap_or_else(|e| { eprintln!("{}: {}", f, e); std::process::exit(2) });
                i += 2;
            }
            "--medii-afara" => {
                opt.medii_afara = a.get(i + 1).map(|x| x.split(',').map(|s| s.trim().to_string()).filter(|s| !s.is_empty()).collect()).unwrap_or_default();
                i += 2;
            }
            "--medii-formula" => {
                opt.medii_formula = a.get(i + 1).map(|x| x.split(',').map(|s| s.trim().to_string()).filter(|s| !s.is_empty()).collect()).unwrap_or_default();
                i += 2;
            }
            "--gutenberg" => { opt.gutenberg = true; i += 1; }
            "--paragraf-dupa-lista" => {
                opt.paragraf_dupa_lista = true;
                opt.liste = a.get(i + 1).map(|x| x.split(',').map(|s| s.trim().to_string()).filter(|s| !s.is_empty()).collect()).unwrap_or_default();
                i += 2;
            }
            x => { fisiere.push(x.to_string()); i += 1; }
        }
    }
    let Some(iesire) = iesire else { eprintln!("lipsește --iesire <dosar>"); std::process::exit(2); };
    fisiere.sort();
    let mut ids = Vec::new();
    let mut module: Vec<Modul> = Vec::new();
    let mut necitite = 0u32;
    for f in &fisiere {
        match fs::read(f) {
            Ok(b) => {
                let t = String::from_utf8_lossy(&b);
                module.push(scoate_cu(&t, &opt));
                ids.push(Path::new(f).file_stem().map(|s| s.to_string_lossy().into_owned()).unwrap_or_default());
            }
            Err(_) => necitite += 1,
        }
    }
    let cuv_inainte: usize = module.iter().map(|m| m.cuvinte()).sum();
    let r2 = aplica_r2(&mut module, prag);
    fs::create_dir_all(&iesire).expect("nu pot face dosarul de ieșire");
    let mut out = fs::File::create(Path::new(&iesire).join("texte.jsonl")).expect("texte.jsonl");
    let (mut intra, mut prea_scurte, mut cuv_intra) = (0u32, 0u32, 0usize);
    let (mut r0, mut r1, mut r1b, mut r3, mut r4, mut r5, mut r6, mut r7, mut formule) = (0u32, 0u32, 0u32, 0u32, 0u32, 0u32, 0u32, 0u32, 0u32);
    let (mut r8m, mut r8e, mut r8t) = (0u32, 0u32, 0u32);
    let (mut r10o, mut r10p, mut r10g, mut r10v, mut r10c, mut r4d, mut r4e, mut r10d) = (0u32, 0u32, 0u32, 0u32, 0u32, 0u32, 0u32, 0u32);
    for (m, id) in module.iter().zip(ids.iter()) {
        r0 += m.numar.intrari_r0; r1 += m.numar.capitole_r1; r3 += m.numar.paragrafe_r3;
        r4 += m.numar.medii_r4; r5 += m.numar.paragrafe_r5; r1b += m.numar.sectiuni_r1; r6 += m.numar.paragrafe_r6; r7 += m.numar.paragrafe_r7; formule += m.numar.formule;
        r10o += m.numar.octeti_r10; r10p += m.numar.pagini_r10; r10g += m.numar.greaca_r10; r10v += m.numar.voluntari_r10; r10c += m.numar.conditii_r10; r4d += m.numar.plutitoare_r4d; r4e += m.numar.tabele_r4e; r10d += m.numar.desen_r10;
        r8m += m.numar.macrouri_r8; r8e += m.numar.exemple_r8; r8t += m.numar.trimiteri_r8;
        let c = m.cuvinte();
        if c < min_cuv { prea_scurte += 1; continue; }
        intra += 1; cuv_intra += c;
        writeln!(out, "{{\"id\":{},\"sursa\":{},\"licenta\":{},\"cuvinte\":{},\"text\":{}}}",
            json_sir(id), json_sir(&sursa), json_sir(&licenta), c, json_sir(&m.text())).expect("scriere");
    }
    let num = format!(
        "{{\"sursa\":{},\"fisiere\":{},\"necitite\":{},\"module_intra\":{},\"module_prea_scurte_r3\":{},\"cuvinte_inainte_r2\":{},\"cuvinte_intra\":{},\"r0_intrari_nedesfacute\":{},\"r1_capitole_scoase\":{},\"r2_paragrafe_sablon_scoase\":{},\"r2_prag\":{},\"r3_paragrafe_neterminate\":{},\"r3_min_cuvinte\":{},\"r4_medii_scoase\":{},\"r4_formule_pastrate\":{},\"r5_paragrafe_spre_desen_scoase\":{},\"r1b_sectiuni_scoase\":{},\"r6_liste_goale_scoase\":{},\"r7_sablon_concepte_scoase\":{},\"r8_macrouri_desfacute\":{},\"r8_exemple\":{},\"r8_trimiteri_rezolvate\":{},\"medii_afara_in_plus\":{}{}}}\n",
        json_sir(&sursa), fisiere.len(), necitite, intra, prea_scurte, cuv_inainte, cuv_intra, r0, r1, r2, prag, r3, min_cuv, r4, formule, r5, r1b, r6, r7, r8m, r8e, r8t, json_sir(&opt.medii_afara.join(",")),
        if opt.gutenberg { format!(",\"r10_octeti_afara_semne\":{},\"r10_randuri_pagina\":{},\"r10_paragrafe_greaca\":{},\"r10_note_voluntari\":{},\"r10_conditii\":{},\"r4d_desene_din_paragraf\":{},\"r4e_tabele_din_formule\":{},\"r10_trimiteri_la_desen\":{}", r10o, r10p, r10g, r10v, r10c, r4d, r4e, r10d) } else { String::new() });
    fs::write(Path::new(&iesire).join("numaratori.json"), &num).expect("numaratori.json");
    print!("{num}");
}
