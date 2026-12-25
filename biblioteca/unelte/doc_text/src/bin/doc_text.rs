//! `doc_text --iesire <dosar> [--min-cuvinte 200] [--glife <tabel.tsv>] [--incluziuni <rădăcina depozitului>] [--sursa <nume>] [--licenta <text>] [--fara-sabloane] [--fara-atribuiri] <fișiere .html/.md>…`
//!
//! Scrie în `<dosar>`: `texte.jsonl` (un rând pe pagină: `id`, `sursa`, `licenta`, `autori`, `cuvinte`, `text`) și
//! `numaratori.json` (doar cifre: câte pagini intră, câte ies și de ce, ce a scos fiecare regulă D0–D9).
//! Doar `numaratori.json` merge în hub; textele rămân lângă date (pe TUF). Fișierele `.md` / `.markdown` se citesc ca
//! Markdown, restul ca HTML. `id` = calea dată în linia de comandă.
use doc_text::{din_html_cu, din_md_cu, json_sir, scoate_atribuiri, Glife, Numar};
use std::fs;
use std::io::Write;
use std::path::Path;

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let mut iesire = None;
    let mut min_cuv = 200usize;
    let mut sursa = String::from("necunoscuta");
    let mut licenta = String::from("de scris");
    let mut glife = Glife::default();
    let mut fisiere = Vec::new();
    let mut incluziuni: Option<std::path::PathBuf> = None;
    let mut sabloane = true;
    let mut fara_atribuiri = false;
    let (mut p3_paranteze, mut p3_cuvinte, mut p3_goale) = (0usize, 0usize, 0usize);
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--iesire" => { iesire = a.get(i + 1).cloned(); i += 2; }
            "--incluziuni" => { incluziuni = a.get(i + 1).and_then(|p| Path::new(p).canonicalize().ok()); i += 2; }
            "--fara-sabloane" => { sabloane = false; i += 1; }
            "--fara-atribuiri" => { fara_atribuiri = true; i += 1; }
            "--min-cuvinte" => { min_cuv = a.get(i + 1).and_then(|x| x.parse().ok()).unwrap_or(200); i += 2; }
            "--sursa" => { sursa = a.get(i + 1).cloned().unwrap_or_default(); i += 2; }
            "--licenta" => { licenta = a.get(i + 1).cloned().unwrap_or_default(); i += 2; }
            "--glife" => {
                let t = a.get(i + 1).and_then(|p| fs::read_to_string(p).ok()).unwrap_or_else(|| { eprintln!("nu pot citi tabelul de glife"); std::process::exit(2) });
                glife = Glife::din_tsv(&t); i += 2;
            }
            x => { fisiere.push(x.to_string()); i += 1; }
        }
    }
    let Some(iesire) = iesire else { eprintln!("lipsește --iesire <dosar>"); std::process::exit(2); };
    fisiere.sort();
    fs::create_dir_all(&iesire).expect("nu pot face dosarul de ieșire");
    let mut out = fs::File::create(Path::new(&iesire).join("texte.jsonl")).expect("texte.jsonl");
    let mut tot = Numar::default();
    let (mut intra, mut prea_scurte, mut necitite, mut octeti_invalizi) = (0u32, 0u32, 0u32, 0u32);
    let (mut cuv_intra, mut cuv_scurte, mut blocuri_cod) = (0usize, 0usize, 0usize);
    for f in &fisiere {
        let Ok(b) = fs::read(f) else { necitite += 1; continue; };
        if std::str::from_utf8(&b).is_err() { octeti_invalizi += 1; }
        let t = String::from_utf8_lossy(&b);
        let md = f.ends_with(".md") || f.ends_with(".markdown");
        // D1b: incluziunile se citesc față de dosarul paginii, doar cu `--incluziuni`, și doar dinăuntrul acelui arbore
        let dosar = Path::new(f).parent().map(|p| p.to_path_buf()).unwrap_or_default();
        let radacina = incluziuni.clone();
        let citeste = |cale: &str| -> Option<String> {
            let r = radacina.as_ref()?;
            let p = dosar.join(cale).canonicalize().ok()?;
            if !p.starts_with(r) { return None; }
            fs::read_to_string(p).ok()
        };
        let mut d = if md { din_md_cu(&t, &citeste) } else { din_html_cu(&t, &glife, sabloane) };
        let (mut p3n, mut p3c, mut p3g) = (0usize, 0usize, 0usize);
        if fara_atribuiri {
            for b in d.blocuri.iter_mut().filter(|b| !b.cod) {
                let (nou, n, c) = scoate_atribuiri(&b.text);
                if n > 0 { b.text = nou; p3n += n; p3c += c; }
            }
            // un paragraf care era doar paranteza nu lasă un rând gol în plus
            if p3n > 0 {
                let inainte = d.blocuri.len();
                d.blocuri.retain(|b| b.cod || !b.text.trim().is_empty());
                p3g = inainte - d.blocuri.len();
            }
        }
        tot.aduna(&d.numar);
        let c = d.cuvinte();
        if c < min_cuv { prea_scurte += 1; cuv_scurte += c; continue; }
        intra += 1; cuv_intra += c;
        p3_paranteze += p3n; p3_cuvinte += p3c; p3_goale += p3g;
        blocuri_cod += d.blocuri.iter().filter(|b| b.cod).count();
        let autori: Vec<String> = d.autori.iter().map(|x| json_sir(x)).collect();
        writeln!(out, "{{\"id\":{},\"sursa\":{},\"licenta\":{},\"autori\":[{}],\"cuvinte\":{},\"text\":{}}}",
            json_sir(f), json_sir(&sursa), json_sir(&licenta), autori.join(","), c, json_sir(&d.text())).expect("scriere");
    }
    let n = &tot;
    let num = format!(
        "{{\"sursa\":{},\"fisiere\":{},\"necitite\":{},\"cu_octeti_neutf8\":{},\"pagini_intra\":{},\"pagini_prea_scurte_d9\":{},\"d9_min_cuvinte\":{},\"cuvinte_intra\":{},\"cuvinte_in_paginile_scurte\":{},\"blocuri_cod_in_paginile_care_intra\":{},\"d0_antete\":{},\"d1_actiuni_sablon\":{},\"d1_incluziuni_scoase\":{},\"d1_raw_pastrate\":{},\"d2_regiuni_scoase\":{},\"d2_tabele_scoase\":{},\"d2_epigrafe_scoase\":{},\"d3_entitati_necunoscute\":{},\"d4_blocuri_cod\":{},\"d4b_linii_ascunse_scoase\":{},\"d1b_incluziuni_desfacute\":{},\"d5_glife\":{},\"d5_imagini_scoase\":{},\"d5_paragrafe_gaura\":{},\"d5_paragrafe_langa_loc_scos\":{},\"d5_cuvinte_langa_loc_scos\":{},\"d6_semne_note\":{},\"d8_imagini_md\":{}{}}}\n",
        json_sir(&sursa), fisiere.len(), necitite, octeti_invalizi, intra, prea_scurte, min_cuv, cuv_intra, cuv_scurte, blocuri_cod,
        n.antet_d0, n.actiuni_sablon_d1, n.incluziuni_scoase_d1, n.raw_pastrate_d1, n.regiuni_scoase_d2, n.tabele_scoase_d2, n.epigrafe_scoase_d2,
        n.entitati_necunoscute_d3, n.blocuri_cod_d4, n.linii_ascunse_d4, n.incluziuni_desfacute_d1, n.glife_d5, n.imagini_scoase_d5, n.paragrafe_gaura_d5, n.paragrafe_langa_scos_d5, n.cuvinte_langa_scos_d5,
        n.semne_note_d6, n.imagini_md_d8,
        if fara_atribuiri { format!(",\"p3_atribuiri_scoase\":{},\"p3_cuvinte_scoase\":{},\"p3_paragrafe_ramase_goale\":{}", p3_paranteze, p3_cuvinte, p3_goale) } else { String::new() });
    fs::write(Path::new(&iesire).join("numaratori.json"), &num).expect("numaratori.json");
    print!("{num}");
}
