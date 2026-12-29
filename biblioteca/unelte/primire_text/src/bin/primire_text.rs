//! ```text
//! primire_text --raft adrian|prieteni --dosar <dosarul cu .txt> --iesire <dosar>
//!              [--voie voie.tsv] [--lasa lasa.txt] [--cuvinte-lasate cuvinte.txt] [--validare-veche validare.txt]
//!              [--tokenizer mic_f32.kgr] [--fara-titlu]
//! ```
//! Rulează doar pe calculatoarele lui Adrian (rețeta `biblioteca/retete/text-adrian/RETETA.md`). Scrie în `--iesire`:
//! - `invatare/<raft>.jsonl` — `{"id","raft","text"}` pe rând, în ordinea numelor (doar textele primite, fără validare);
//! - `DOAR-PENTRU-MASURARE/<raft>.jsonl` — setul de validare, la fel; **nu se dă niciodată la învățare**;
//! - `validare.txt` — lista de validare (cea veche + cele noi; un nume pe rând, sortată);
//! - `raport.txt` — pentru Adrian, în română: fiecare fișier, primit sau oprit, cu rândul și ce s-a găsit;
//! - `numaratori.json` — doar numere și sume SHA-256 (singurul fișier care poate merge în hub).
//! `--fara-titlu` (0.2.1; implicit oprit, deci ieșirea fără el e aceeași la octet): în JSONL și în numărători intră doar
//! corpul, fără titlu — pentru rafturile la care titlul nu e al autorului; `numaratori.json` scrie atunci `"fara_titlu": true`.
//! Cod 0; 1 la o eroare (nu sare nimic pe tăcute).
use aduna_set::json::scrie_sir;
use primire_text::*;
use std::collections::BTreeMap;
use std::fmt::Write as _;

fn opreste(m: &str) -> ! {
    eprintln!("primire_text: {}", m);
    std::process::exit(1)
}

fn citeste_lista(cale: &Option<String>) -> Vec<String> {
    match cale {
        None => Vec::new(),
        Some(c) => match std::fs::read_to_string(c) {
            Ok(t) => t.lines().map(|r| r.trim().to_string()).filter(|r| !r.is_empty() && !r.starts_with('#')).collect(),
            Err(_) => Vec::new(), // prima rulare: lista nu există încă
        },
    }
}

#[derive(Default, Clone, Copy)]
struct Cifre {
    fisiere: usize,
    caractere: usize,
    cuvinte: usize,
    paragrafe: usize,
    perechi: usize,
    simboluri: usize,
}

impl Cifre {
    fn json(&self, cu_simboluri: bool) -> String {
        let s = if cu_simboluri { self.simboluri.to_string() } else { "null".to_string() };
        format!(
            "{{\"fisiere\": {}, \"caractere\": {}, \"cuvinte\": {}, \"paragrafe\": {}, \"perechi_dialog\": {}, \"simboluri\": {}}}",
            self.fisiere, self.caractere, self.cuvinte, self.paragrafe, self.perechi, s
        )
    }
}

struct Primit {
    nume: String,
    text: String,
    sindrile: Vec<u64>,
    cifre: Cifre,
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let raft = ia("--raft").unwrap_or_else(|| opreste("lipsește --raft"));
    if raft != "adrian" && raft != "prieteni" {
        opreste("--raft e adrian sau prieteni");
    }
    let dosar = ia("--dosar").unwrap_or_else(|| opreste("lipsește --dosar"));
    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    // voia prietenilor: `cod⇥data⇥cum a dat-o` (scris de Adrian); doar codul contează aici
    let voie: Vec<String> = citeste_lista(&ia("--voie")).iter().map(|r| r.split('\t').next().unwrap_or("").to_string()).collect();
    if raft == "prieteni" && ia("--voie").is_none() {
        opreste("raftul prieteni cere --voie");
    }
    let fara_titlu = a.iter().any(|x| x == "--fara-titlu");
    let lasa: Vec<String> = citeste_lista(&ia("--lasa"));
    let lasate: Vec<String> = citeste_lista(&ia("--cuvinte-lasate")).iter().map(|w| w.to_lowercase()).collect();
    let vechi = citeste_lista(&ia("--validare-veche"));
    let tok = ia("--tokenizer").map(|c| {
        let b = std::fs::read(&c).unwrap_or_else(|_| opreste("nu pot citi tokenizerul"));
        let t = pachet_kronos::tokenizer::Tokenizer::din_kgr1(&b).unwrap_or_else(|e| opreste(&e));
        (t, pachet_kronos::sha256::sha256_hex(&b))
    });

    let mut intrari: Vec<String> = std::fs::read_dir(&dosar)
        .unwrap_or_else(|_| opreste("nu pot citi dosarul"))
        .filter_map(|e| e.ok())
        .filter(|e| e.file_type().map(|t| t.is_file()).unwrap_or(false))
        .filter_map(|e| e.file_name().into_string().ok())
        .collect();
    intrari.sort();

    let mut raport = String::new();
    let _ = writeln!(raport, "Primirea textului, raftul „{}” ({}). Un rând pe fișier.\n", raft, VERSIUNE);
    let mut oprite: BTreeMap<&'static str, usize> = BTreeMap::new();
    let mut note: BTreeMap<&'static str, usize> = BTreeMap::new();
    let mut ind_tot = Indreptari::default();
    let mut alte = 0usize;
    let mut primite: Vec<Primit> = Vec::new();
    let mut vazute_text: BTreeMap<String, String> = BTreeMap::new();

    for n in &intrari {
        if !n.ends_with(".txt") {
            alte += 1;
            continue;
        }
        let mut opreste_f = |m: &'static str, de_ce: String, raport: &mut String| {
            *oprite.entry(m).or_insert(0) += 1;
            let _ = writeln!(raport, "{}: OPRIT — {}: {}", n, m, de_ce);
        };
        let nm = match citeste_nume(n) {
            Some(x) => x,
            None => {
                opreste_f("NUME", "numele trebuie să fie ca „adrian-cinste-01.txt” (litere mici fără diacritice, cifre, liniuțe)".into(), &mut raport);
                continue;
            }
        };
        if raft == "adrian" && nm.cod != "adrian" {
            opreste_f("NUME", "pe raftul „adrian” numele începe cu „adrian-”".into(), &mut raport);
            continue;
        }
        if raft == "prieteni" && (nm.cod == "adrian" || !voie.contains(&nm.cod)) {
            opreste_f("FARA_VOIE", format!("codul „{}” nu e în lista voilor", nm.cod), &mut raport);
            continue;
        }
        let b = std::fs::read(format!("{}/{}", dosar, n)).unwrap_or_else(|_| opreste("nu pot citi un fișier"));
        let (text, ind) = match indreapta(&b) {
            Ok(x) => x,
            Err(()) => {
                opreste_f("CODARE", "fișierul nu e text UTF-8 simplu (salvează-l ca „.txt”, UTF-8)".into(), &mut raport);
                continue;
            }
        };
        let (titlu, corp) = match titlu_corp(&text) {
            Some(x) => x,
            None => {
                opreste_f("FARA_TITLU", "prima linie = titlul, apoi o linie goală, apoi textul".into(), &mut raport);
                continue;
            }
        };
        let _ = titlu;
        if cuvinte(corp) < MIN_CUVINTE {
            opreste_f("SCURT", format!("sub {} cuvinte sub titlu", MIN_CUVINTE), &mut raport);
            continue;
        }
        // DUBLURA pe ce se scrie (cu `--fara-titlu`: două corpuri la fel sub titluri diferite sunt tot o dublură)
        if let Some(prim) = vazute_text.get(text_de_scris(&text, corp, fara_titlu)) {
            opreste_f("DUBLURA", format!("același text ca „{}”", prim), &mut raport);
            continue;
        }
        let amp = amprenta(&text);
        let lasat = lasa.iter().any(|r| {
            let mut p = r.split_whitespace();
            p.next() == Some(n.as_str()) && p.next() == Some(amp.as_str())
        });
        let mut oprit = false;
        for (m, g) in [("LEGATURA", legaturi(&text)), ("DATE_OAMENI", date_oameni(&text)), ("NUME_OAMENI", nume_oameni(&text, &lasate))] {
            if !g.is_empty() && !lasat {
                let mut d = String::new();
                for x in g.iter().take(10) {
                    let _ = write!(d, "rândul {}: „{}”; ", x.rand, x.ce);
                }
                if g.len() > 10 {
                    let _ = write!(d, "și încă {}; ", g.len() - 10);
                }
                let _ = write!(d, "dacă e în regulă așa, scrie în lasa.txt rândul: {} {}", n, amp);
                opreste_f(m, d, &mut raport);
                oprit = true;
                break;
            }
        }
        if oprit {
            continue;
        }
        vazute_text.insert(text_de_scris(&text, corp, fara_titlu).to_string(), n.clone());
        ind_tot.aduna(&ind);
        let (perechi, stramb) = dialog(corp);
        let mut n_note = Vec::new();
        if stramb > 0 {
            n_note.push(format!("DIALOG_STRAMB ({} rânduri „Întrebare:” / „Răspuns:” fără pereche)", stramb));
            *note.entry("DIALOG_STRAMB").or_insert(0) += 1;
        }
        if fara_diacritice(corp) {
            n_note.push("FARA_DIACRITICE (ă, â, î, ș, ț aproape lipsesc)".into());
            *note.entry("FARA_DIACRITICE").or_insert(0) += 1;
        }
        let p = prescurtari(corp);
        if p > 0 {
            n_note.push(format!("PRESCURTARI ({} cuvinte ca „pt”, „dc”)", p));
            *note.entry("PRESCURTARI").or_insert(0) += 1;
        }
        let scris = text_de_scris(&text, corp, fara_titlu).to_string();
        let simboluri = tok.as_ref().map(|(t, _)| t.codifica(&scris).len()).unwrap_or(0);
        let cifre = Cifre {
            fisiere: 1,
            caractere: scris.chars().count(),
            cuvinte: cuvinte(&scris),
            paragrafe: paragrafe(corp),
            perechi,
            simboluri,
        };
        let _ = write!(raport, "{}: PRIMIT ({} cuvinte)", n, cifre.cuvinte);
        if !n_note.is_empty() {
            let _ = write!(raport, " — de văzut: {}", n_note.join("; "));
        }
        raport.push('\n');
        primite.push(Primit { nume: n.clone(), sindrile: sindrile(corp), text: scris, cifre });
    }

    // setul de validare
    let fis: Vec<(String, Vec<u64>)> = primite.iter().map(|p| (p.nume.clone(), p.sindrile.clone())).collect();
    let loc = alege_validare(&fis, &vechi);
    let mut lista: Vec<String> = vechi.clone();
    let mut cum: BTreeMap<&'static str, usize> = BTreeMap::new();
    let (mut inv, mut val) = (Cifre::default(), Cifre::default());
    let (mut j_inv, mut j_val) = (String::new(), String::new());
    for (p, l) in primite.iter().zip(loc.iter()) {
        let (c, j) = if let Some(m) = l {
            *cum.entry(m).or_insert(0) += 1;
            if !lista.contains(&p.nume) {
                lista.push(p.nume.clone());
            }
            (&mut val, &mut j_val)
        } else {
            (&mut inv, &mut j_inv)
        };
        c.fisiere += 1;
        c.caractere += p.cifre.caractere;
        c.cuvinte += p.cifre.cuvinte;
        c.paragrafe += p.cifre.paragrafe;
        c.perechi += p.cifre.perechi;
        c.simboluri += p.cifre.simboluri;
        j.push_str("{\"id\": ");
        scrie_sir(j, p.nume.trim_end_matches(".txt"));
        j.push_str(", \"raft\": ");
        scrie_sir(j, &raft);
        j.push_str(", \"text\": ");
        scrie_sir(j, &p.text);
        j.push_str("}\n");
    }
    lista.sort();
    lista.dedup();
    let mut t_lista = String::new();
    for n in &lista {
        t_lista.push_str(n);
        t_lista.push('\n');
    }
    let _ = writeln!(
        raport,
        "\nPentru învățare: {} fișiere, {} cuvinte. Puse deoparte pentru măsurare (nu se învață): {} fișiere, {} cuvinte.",
        inv.fisiere, inv.cuvinte, val.fisiere, val.cuvinte
    );

    let scrie = |cale: String, t: &str| std::fs::write(&cale, t).unwrap_or_else(|_| opreste("nu pot scrie"));
    for d in ["invatare", "DOAR-PENTRU-MASURARE"] {
        std::fs::create_dir_all(format!("{}/{}", iesire, d)).unwrap_or_else(|_| opreste("nu pot face dosarul"));
    }
    scrie(format!("{}/invatare/{}.jsonl", iesire, raft), &j_inv);
    scrie(format!("{}/DOAR-PENTRU-MASURARE/{}.jsonl", iesire, raft), &j_val);
    scrie(format!("{}/validare.txt", iesire), &t_lista);
    scrie(format!("{}/raport.txt", iesire), &raport);

    let harta = |m: &BTreeMap<&'static str, usize>| {
        let v: Vec<String> = m.iter().map(|(k, v)| format!("\"{}\": {}", k, v)).collect();
        format!("{{{}}}", v.join(", "))
    };
    let sha = |t: &str| pachet_kronos::sha256::sha256_hex(t.as_bytes());
    let i = &ind_tot;
    let num = format!(
        "{{\n  \"versiune\": \"{}\",\n  \"raft\": \"{}\",\n{}  \"fisiere_txt\": {},\n  \"alte_fisiere\": {},\n  \"primite\": {},\n  \"oprite\": {},\n  \"note\": {},\n  \"invatare\": {},\n  \"validare\": {},\n  \"validare_de_ce\": {},\n  \"indreptari\": {{\"bom\": {}, \"cr\": {}, \"sedile\": {}, \"combinate\": {}, \"spatii\": {}, \"nevazute\": {}, \"marcaj\": {}, \"emoji\": {}}},\n  \"sha256\": {{\"invatare_jsonl\": \"{}\", \"validare_jsonl\": \"{}\", \"validare_txt\": \"{}\"}},\n  \"tokenizer_sha256\": {}\n}}\n",
        VERSIUNE,
        raft,
        if fara_titlu { "  \"fara_titlu\": true,\n" } else { "" },
        intrari.len() - alte,
        alte,
        primite.len(),
        harta(&oprite),
        harta(&note),
        inv.json(tok.is_some()),
        val.json(tok.is_some()),
        harta(&cum),
        i.bom, i.cr, i.sedile, i.combinate, i.spatii, i.nevazute, i.marcaj, i.emoji,
        sha(&j_inv),
        sha(&j_val),
        sha(&t_lista),
        tok.as_ref().map(|(_, h)| format!("\"{}\"", h)).unwrap_or_else(|| "null".into()),
    );
    scrie(format!("{}/numaratori.json", iesire), &num);
}
