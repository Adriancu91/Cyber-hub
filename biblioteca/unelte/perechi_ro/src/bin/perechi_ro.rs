//! `perechi_ro` (0.3.2; regulile în `src/lib.rs`, rețeta `biblioteca/retete/perechi-ro/RETETA.md`):
//!   [--articole articole_plin_v7.jsonl --rafturi rafturi.tsv --domenii domenii_c219.tsv]   definițiile (D1–D6)
//!     [--categorii categorii.jsonl --in-viata-nasteri]                                    + regula 2b a raftului (0.2.0)
//!   [--proverbe proverbe.jsonl [--proverbe-scoase de-scos.tsv [--pastreaza-cod COD]…]]   proverbele (P1–P4, S3)
//!   [--texte raft/curat.jsonl --piese piese.tsv]                                          teatrul (T1–T7)
//!   [--fire fire.jsonl --perechi-fire perechi.jsonl]                                    (0.3) întrebările reale (F1–F15, G1)
//!   [--definitii-domenii D02,D04,… (cere --categorii)]                                   (0.3) definițiile alese (A1–A5)
//!   [--scrie DOSAR]                        (0.2.0) scrie perechile: DOSAR/{definitii,proverbe,teatru}.jsonl + ATRIBUIRE.txt
//!   [--proba-parti definitii,intrebari]   (0.3) proba doar din părțile acestea
//!   [--proba-saminta S --proba-n N --proba-iesire DOSAR]   (0.2.0, cere --scrie) proba de citit: proba.md + proba_ids.tsv
//! → `numaratori.json` pe ieșire (doar numere, id-uri de piese și sumele fișierelor scrise; niciun text).
use numara_domenii::{campuri, citeste_domenii, id_si_categorii, id_si_text, loc, nume_domenii, poate_in_viata, rand_raft, semne_nastere, sha256_hex, Loc, RandRaft, Val};
use perechi_ro::{alege_proba, definitie_aleasa, id_fir, intrebare_cu_titlu, pereche_fir, MotivAles, MotivFir, CATEGORII_AFARA, citeste_scoase, cuvinte, definitie, id_definitie, id_proverb, id_teatru, json_sir, largiri, linie_jsonl, perechi_teatru, proverb, replici, Motiv, Pereche, Scrisa, ACOPERIRE_MINIMA};
use std::collections::{BTreeMap, HashMap};
use std::fs;
use std::io::{BufRead, BufReader, Write};
use std::path::PathBuf;

fn arg(a: &[String], n: &str) -> Option<String> { a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()) }
fn toate(a: &[String], n: &str) -> Vec<String> { a.iter().enumerate().filter(|(_, x)| *x == n).filter_map(|(i, _)| a.get(i + 1).cloned()).collect() }

/// Din un rând al `fire.jsonl` (`discutii`): `id` și `an` (număr sau `null`), luate de la cheile de pe primul nivel; o cheie
/// nu poate apărea înăuntrul unui șir JSON fără `\` înaintea ghilimelelor, deci prima potrivire fără `\` e cea bună.
fn id_si_an(l: &str) -> Option<(String, Option<u32>)> {
    let gaseste = |k: &str| -> Option<usize> {
        let mut from = 0;
        while let Some(i) = l[from..].find(k) { let j = from + i; if j == 0 || l.as_bytes()[j - 1] != b'\\' { return Some(j + k.len()); } from = j + 1; }
        None
    };
    let i = gaseste("\"id\": \"")?;
    let id = &l[i..i + l[i..].find('"')?];
    let j = gaseste("\"an\": ")?;
    let rest = &l[j..];
    let an = if rest.starts_with("null") { None } else { Some(rest.chars().take_while(|c| c.is_ascii_digit()).collect::<String>().parse::<u32>().ok()?) };
    Some((id.to_string(), an))
}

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

const ATRIBUIRE: &str = "Perechi întrebare / răspuns așezate de programul perechi_ro (biblioteca lui Kronos, C-220) din text scris de oameni.
Răspunsul e textul omului, neschimbat; întrebarea e replica de dinainte (teatru) sau un tipar fix (definiții, proverbe).
definitii.jsonl: din Wikipedia în limba română (ro.wikipedia.org), de autorii ei; licența CC BY-SA 4.0 și GFDL
  (https://dumps.wikimedia.org/legal.html). Titlul articolului e în câmpul „sursa”. Se dă mai departe sub aceeași licență.
proverbe.jsonl: din Wikicitat în limba română (ro.wikiquote.org), pagina „Proverbe românești”, de autorii ei; CC BY-SA 4.0.
teatru.jsonl: din Wikisource în limba română (ro.wikisource.org); piesele sunt în domeniul public (autor mort de peste 70 de ani),
  paginile sub CC BY-SA 4.0. Titlul piesei e în câmpul „sursa”.
intrebari.jsonl, intrebari_delicate.jsonl (0.3): din paginile Wikipedia:Oracol și Wikipedia:Cafenea ale Wikipediei în limba română
  (ro.wikipedia.org), de contribuitorii ei; CC BY-SA 4.0 și GFDL. MODIFICAT: din fiecare fir s-au luat doar titlul, primul mesaj și
  primul răspuns al altui om; semnăturile, datele și numele de utilizatori au fost scoase sau înlocuite cu un cuvânt neutru de
  programul discutii (pachet_kronos, ANONIM.md). Titlul firului e în câmpul „sursa”. Se dă mai departe sub aceeași licență.
Eticheta raftului: perechi așezate de un program din text scris de oameni; nu se adună la „scris de oameni”.
";

struct Parte { nume: &'static str, linii: Vec<String>, ids: Vec<String>, perechi: Vec<Pereche>, surse: Vec<String> }
impl Parte {
    fn noua(nume: &'static str) -> Self { Parte { nume, linii: Vec::new(), ids: Vec::new(), perechi: Vec::new(), surse: Vec::new() } }
    fn pune(&mut self, s: Scrisa, scrie: bool) {
        if !scrie { return; }
        self.linii.push(linie_jsonl(&s));
        self.ids.push(s.id);
        self.surse.push(s.sursa);
        self.perechi.push(s.pereche);
    }
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let scrie = arg(&a, "--scrie").map(PathBuf::from);
    let saminta = arg(&a, "--proba-saminta");
    if saminta.is_some() && scrie.is_none() { rau("--proba-saminta cere --scrie") }
    let mut parti: Vec<String> = Vec::new();
    let mut scrise: Vec<Parte> = Vec::new();

    // ——— definițiile ———
    if let Some(fa) = arg(&a, "--articole") {
        let (Some(fr), Some(fd)) = (arg(&a, "--rafturi"), arg(&a, "--domenii")) else { rau("--articole cere --rafturi și --domenii") };
        let dom = citeste_domenii(&fs::read_to_string(&fd).unwrap_or_else(|e| rau(&e.to_string())));
        let nume = nume_domenii(&dom);
        let mut raft: HashMap<String, RandRaft> = HashMap::new();
        for l in randuri(&fr) { if let Some(r) = rand_raft(&l) { raft.insert(r.id.clone(), r); } }
        // regula 2b a raftului (ca `numara_domenii` 0.4.0): om care poate fi în viață
        let in_viata_2b = a.iter().any(|x| x == "--in-viata-nasteri");
        let mut nasteri: HashMap<String, (Option<u32>, bool)> = HashMap::new();
        // 0.3.0: alegerea A1–A5 (doar cu --definitii-domenii)
        let cerute: Vec<String> = arg(&a, "--definitii-domenii").map(|x| x.split(',').map(|y| y.trim().to_string()).filter(|y| !y.is_empty()).collect()).unwrap_or_default();
        let alege = !cerute.is_empty();
        let mut cat_afara: std::collections::HashSet<String> = std::collections::HashSet::new();
        if in_viata_2b || alege {
            let fc = arg(&a, "--categorii").unwrap_or_else(|| rau("--in-viata-nasteri / --definitii-domenii cer --categorii"));
            for l in randuri(&fc) {
                if let Some((id, cat)) = id_si_categorii(&l) {
                    if in_viata_2b { let sn = semne_nastere(&cat); if sn != (None, false) { nasteri.insert(id.clone(), sn); } }
                    if alege && cat.iter().any(|c| { let c = c.to_lowercase(); CATEGORII_AFARA.iter().any(|w| c.contains(w)) }) { cat_afara.insert(id); }
                }
            }
        }
        let mut alese_motive = [0u64; 5];
        let (mut citite, mut stricate, mut fara_raft, mut in_afara, mut numarate, mut nascut) = (0u64, 0u64, 0u64, 0u64, 0u64, 0u64);
        let mut motive = [0u64; 7];
        let (mut este, mut sunt, mut d2b, mut d3b) = (0u64, 0u64, 0u64, 0u64);
        let mut tot = Nr::default();
        let mut pe_dom = vec![Nr::default(); nume.len()];
        let mut parte = Parte::noua("definitii");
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
            if in_viata_2b && poate_in_viata(nasteri.get(&id).copied().unwrap_or((None, false)), &text) { nascut += 1; continue; }
            numarate += 1;
            match definitie(&titlu, &text) {
                Err(m) => { motive[m.index()] += 1; let (x, y) = largiri(&titlu, &text); d2b += x as u64; d3b += y as u64; }
                Ok(p) => {
                    if alege {
                        let dn: Vec<String> = d.iter().map(|i| nume[*i].clone()).collect();
                        let cat: Vec<String> = if cat_afara.contains(&id) { vec![String::from(CATEGORII_AFARA[0])] } else { Vec::new() };
                        if let Err(m) = definitie_aleasa(&titlu, cuvinte(&text), &dn, &cerute, &cat) {
                            // A4 are nevoie doar să știe dacă vreo categorie e pe listă: semnul de mai sus ține locul categoriei
                            alese_motive[m.index()] += 1; continue;
                        }
                    }
                    if p.intrebare.starts_with("Ce este ") { este += 1 } else { sunt += 1 }
                    let (q, rr) = (cuvinte(&p.intrebare), cuvinte(&p.raspuns));
                    tot.pune(q, p.cuvinte_tipar, rr);
                    for i in &d { pe_dom[*i].pune(q, p.cuvinte_tipar, rr); }
                    let domenii = d.iter().map(|i| nume[*i].clone()).collect();
                    let sursa = format!("Wikipedia RO: {}", titlu.trim());
                    parte.pune(Scrisa { id: id_definitie(&id), parte: "definitii", sursa, domenii, pereche: p, cu_semn: None }, scrie.is_some());
                }
            }
        }
        let mut nascut_s = if in_viata_2b { format!(", \"in_viata_nascut\": {nascut}") } else { String::new() };
        if alege {
            nascut_s.push_str(&format!(", \"alese_domenii\": [{}], \"nealese\": {{", cerute.iter().map(|x| json_sir(x)).collect::<Vec<_>>().join(", ")));
            for (k, m) in MotivAles::TOATE.iter().enumerate() { nascut_s.push_str(&format!("{}\"{}\": {}", if k > 0 { ", " } else { "" }, m.nume(), alese_motive[k])); }
            nascut_s.push('}');
        }
        let mut s = format!("  \"definitii\": {{\n    \"citite\": {citite}, \"randuri_stricate\": {stricate}, \"fara_rand_raft\": {fara_raft}, \"in_afara_raftului\": {in_afara}{nascut_s}, \"numarate_pe_raft\": {numarate},\n    \"motive\": {{");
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
        scrise.push(parte);
    }

    // ——— proverbele ———
    if let Some(fp) = arg(&a, "--proverbe") {
        let mut scoase: HashMap<u64, String> = HashMap::new();
        let pastreaza = toate(&a, "--pastreaza-cod");
        let lista = arg(&a, "--proverbe-scoase");
        if let Some(fl) = &lista {
            for (r, cod) in citeste_scoase(&fs::read_to_string(fl).unwrap_or_else(|e| rau(&format!("{fl}: {e}")))) {
                if !pastreaza.contains(&cod) { scoase.insert(r, cod); }
            }
        }
        let (mut citite, mut stricate, mut pe_pagina, mut fara_expl) = (0u64, 0u64, 0u64, 0u64);
        let mut pe_cod: BTreeMap<String, u64> = BTreeMap::new();
        let mut tot = Nr::default();
        let mut parte = Parte::noua("proverbe");
        for (nr, l) in randuri(&fp).enumerate() {
            let rand = nr as u64 + 1;
            if l.trim().is_empty() { continue; }
            citite += 1;
            let Some(c) = campuri(&l) else { stricate += 1; continue };
            let pagina = camp(&c, "pagina");
            if pagina.trim() == perechi_ro::PAGINA_PROVERBE { pe_pagina += 1; }
            match proverb(&pagina, &camp(&c, "text"), &camp(&c, "explicatie")) {
                Some(p) => {
                    if let Some(cod) = scoase.get(&rand) { *pe_cod.entry(cod.clone()).or_insert(0) += 1; continue; }
                    tot.pune(cuvinte(&p.intrebare), p.cuvinte_tipar, cuvinte(&p.raspuns));
                    parte.pune(Scrisa { id: id_proverb(rand), parte: "proverbe", sursa: String::from("Wikicitat RO: Proverbe românești"), domenii: Vec::new(), pereche: p, cu_semn: None }, scrie.is_some());
                }
                None => if pagina.trim() == perechi_ro::PAGINA_PROVERBE { fara_expl += 1 },
            }
        }
        let mut sc = String::new();
        if lista.is_some() {
            sc.push_str(&format!(", \"in_lista_de_scos\": {}, \"scoase_din_lista\": {{", scoase.len()));
            for (k, (c, n)) in pe_cod.iter().enumerate() { sc.push_str(&format!("{}{}: {}", if k > 0 { ", " } else { "" }, json_sir(c), n)); }
            sc.push('}');
            if !pastreaza.is_empty() { sc.push_str(&format!(", \"coduri_pastrate\": [{}]", pastreaza.iter().map(|x| json_sir(x)).collect::<Vec<_>>().join(", "))); }
        }
        parti.push(format!("  \"proverbe\": {{\"citite\": {citite}, \"randuri_stricate\": {stricate}, \"pe_pagina\": {pe_pagina}, \"fara_explicatie_sau_cu_gol\": {fara_expl}{sc}, \"total\": {}}}", tot.json()));
        scrise.push(parte);
    }

    // ——— teatrul ———
    if let Some(ft) = arg(&a, "--texte") {
        let fpi = arg(&a, "--piese").unwrap_or_else(|| rau("--texte cere --piese"));
        let mut piese: Vec<(String, String)> = Vec::new();
        for l in randuri(&fpi) {
            let l = l.trim_end_matches('\r').to_string();
            if l.trim().is_empty() || l.starts_with('#') { continue; }
            let mut c = l.split('\t');
            if let Some(id) = c.next() {
                if !id.trim().is_empty() {
                    let rest: Vec<&str> = c.collect();
                    piese.push((id.trim().to_string(), rest.iter().map(|x| x.trim()).filter(|x| !x.is_empty()).collect::<Vec<_>>().join(", ")));
                }
            }
        }
        let cerute: Vec<String> = piese.iter().map(|x| x.0.clone()).collect();
        let mut gasite: HashMap<String, String> = HashMap::new();
        for l in randuri(&ft) {
            if let Some((id, text)) = id_si_text(&l) { if cerute.contains(&id) { gasite.insert(id, text); } }
        }
        let mut tot = Nr::default();
        let (mut cu_semn, mut intra, mut ies) = (0u64, 0u64, 0u64);
        let mut parte = Parte::noua("teatru");
        let mut s = String::from("  \"teatru\": {\n    \"piese\": [");
        for (k, (id, descriere)) in piese.iter().enumerate() {
            s.push_str(if k > 0 { ",\n      " } else { "\n      " });
            let Some(text) = gasite.get(id) else { s.push_str(&format!("{{\"id\": {}, \"lipsa\": true}}", json_sir(id))); ies += 1; continue };
            let (r, p) = replici(text);
            let per = perechi_teatru(&r);
            let bun = p.acoperire_miimi() >= ACOPERIRE_MINIMA;
            let mut n = Nr::default();
            let mut semn = 0u64;
            for (nr, (i, j)) in per.iter().enumerate() {
                n.pune(cuvinte(&r[*i].text), 0, cuvinte(&r[*j].text));
                let are = r[*i].text.trim_end().ends_with('?');
                if are { semn += 1; }
                if bun {
                    let sursa = if descriere.is_empty() { format!("Wikisource RO: piesa {id}") } else { format!("Wikisource RO: piesa {id} ({descriere})") };
                    let pr = Pereche { intrebare: r[*i].text.clone(), raspuns: r[*j].text.clone(), cuvinte_tipar: 0 };
                    parte.pune(Scrisa { id: id_teatru(id, nr + 1), parte: "teatru", sursa, domenii: Vec::new(), pereche: pr, cu_semn: Some(are) }, scrie.is_some());
                }
            }
            s.push_str(&format!("{{\"id\": {}, \"cuvinte\": {}, \"acoperire_miimi\": {}, \"scene\": {}, \"replici\": {}, \"replici_peste_80\": {}, \"didascalii\": {}, \"perechi\": {}, \"cu_semn\": {}, \"cuvinte_perechi\": {}, \"intra\": {}}}",
                json_sir(id), p.cuvinte, p.acoperire_miimi(), p.scene, p.replici, p.replici_lungi, p.didascalii, n.perechi, semn, n.cuv_intrebare + n.cuv_raspuns, bun));
            if bun { intra += 1; cu_semn += semn; tot.perechi += n.perechi; tot.cuv_intrebare += n.cuv_intrebare; tot.cuv_raspuns += n.cuv_raspuns; } else { ies += 1; }
        }
        s.push_str(&format!("\n    ],\n    \"piese_cerute\": {}, \"piese_intra\": {intra}, \"piese_ies\": {ies}, \"cu_semn\": {cu_semn},\n    \"total\": {}\n  }}", piese.len(), tot.json()));
        parti.push(s);
        scrise.push(parte);
    }

    // ——— întrebările reale (0.3.0, F1–F13) ———
    if let Some(fp) = arg(&a, "--perechi-fire") {
        let ff = arg(&a, "--fire").unwrap_or_else(|| rau("--perechi-fire cere --fire"));
        let mut ani: HashMap<String, Option<u32>> = HashMap::new();
        let (mut fire, mut fire_stricate) = (0u64, 0u64);
        for l in randuri(&ff) {
            if l.trim().is_empty() { continue; }
            fire += 1;
            let Some((id, an)) = id_si_an(&l) else { fire_stricate += 1; continue };
            ani.insert(id, an);
        }
        let (mut citite, mut stricate, mut fara_fir) = (0u64, 0u64, 0u64);
        let mut motive = [0u64; 15];
        let mut pe_tip: BTreeMap<String, (u64, u64)> = BTreeMap::new();
        let (mut tot, mut del) = (Nr::default(), Nr::default());
        let mut vazute: Vec<String> = Vec::new();
        let mut cuv_titlu = 0u64;
        let mut parte = Parte::noua("intrebari");
        let mut parte_d = Parte::noua("intrebari_delicate");
        for l in randuri(&fp) {
            if l.trim().is_empty() { continue; }
            citite += 1;
            let Some(c) = campuri(&l) else { stricate += 1; continue };
            let pid = camp(&c, "id");
            // `disc_<pagină>_<nr>` (perechi.jsonl) ↔ `<pagină>#<nr>` (fire.jsonl)
            let fir = pid.strip_prefix("disc_").and_then(|x| x.rsplit_once('_')).map(|(p, n)| format!("{p}#{n}")).unwrap_or_default();
            let Some(an) = ani.get(&fir).copied() else { fara_fir += 1; continue };
            let (q, r, subiect, tip) = (camp(&c, "intrebare"), camp(&c, "raspuns"), camp(&c, "subiect"), camp(&c, "tip"));
            let e = pe_tip.entry(tip.clone()).or_insert((0, 0));
            e.0 += 1;
            match pereche_fir(an, &subiect, &q, &r, &mut vazute) {
                Err(m) => motive[m.index()] += 1,
                Ok(delicat) => {
                    e.1 += 1;
                    let (cq, cr) = (cuvinte(&q), cuvinte(&r));
                    let sursa = format!("Wikipedia RO: {} — „{}”", if tip == "oracol" { "Oracol" } else { "Cafenea" }, subiect.trim());
                    let (qt, ct) = intrebare_cu_titlu(&subiect, &q);
                    cuv_titlu += ct;
                    let pr = Pereche { intrebare: qt, raspuns: r, cuvinte_tipar: 0 };
                    let sc = Scrisa { id: id_fir(&fir), parte: if delicat { "intrebari_delicate" } else { "intrebari" }, sursa, domenii: Vec::new(), pereche: pr, cu_semn: None };
                    if delicat { del.pune(cq, 0, cr); parte_d.pune(sc, scrie.is_some()); } else { tot.pune(cq, 0, cr); parte.pune(sc, scrie.is_some()); }
                }
            }
        }
        let mut s = format!("  \"intrebari\": {{\n    \"fire_citite\": {fire}, \"fire_stricate\": {fire_stricate}, \"perechi_citite\": {citite}, \"randuri_stricate\": {stricate}, \"fara_fir\": {fara_fir},\n    \"motive\": {{");
        for (k, m) in MotivFir::TOATE.iter().enumerate() { s.push_str(&format!("{}\"{}\": {}", if k > 0 { ", " } else { "" }, m.nume(), motive[k])); }
        s.push_str("},\n    \"pe_tip\": {");
        for (k, (t, (n, d))) in pe_tip.iter().enumerate() { s.push_str(&format!("{}{}: {{\"citite\": {n}, \"dau_pereche\": {d}}}", if k > 0 { ", " } else { "" }, json_sir(t))); }
        s.push_str(&format!("}},\n    \"total\": {},\n    \"delicate\": {},\n    \"cuvinte_titlu\": {cuv_titlu}\n  }}", tot.json(), del.json()));
        parti.push(s);
        scrise.push(parte);
        scrise.push(parte_d);
    }

    if parti.is_empty() { rau("folosire: perechi_ro [--articole … --rafturi … --domenii …] [--proverbe …] [--texte … --piese …] [--scrie DOSAR]") }

    // ——— scrierea (S1–S2) și proba (S4) ———
    if let Some(dir) = &scrie {
        fs::create_dir_all(dir).unwrap_or_else(|e| rau(&format!("{}: {e}", dir.display())));
        let mut s = String::from("  \"scrise\": {");
        for (k, p) in scrise.iter().enumerate() {
            let mut t = p.linii.join("\n");
            if !t.is_empty() { t.push('\n'); }
            let f = format!("{}.jsonl", p.nume);
            fs::write(dir.join(&f), t.as_bytes()).unwrap_or_else(|e| rau(&format!("{f}: {e}")));
            s.push_str(&format!("{}\n    {}: {{\"randuri\": {}, \"octeti\": {}, \"sha256\": \"{}\"}}", if k > 0 { "," } else { "" }, json_sir(&f), p.linii.len(), t.len(), sha256_hex(t.as_bytes())));
        }
        fs::write(dir.join("ATRIBUIRE.txt"), ATRIBUIRE).unwrap_or_else(|e| rau(&format!("ATRIBUIRE.txt: {e}")));
        s.push_str("\n  }");
        if let Some(sm) = &saminta {
            let n: usize = arg(&a, "--proba-n").unwrap_or_else(|| rau("--proba-saminta cere --proba-n")).parse().unwrap_or_else(|_| rau("--proba-n: un număr"));
            let pd = PathBuf::from(arg(&a, "--proba-iesire").unwrap_or_else(|| rau("--proba-saminta cere --proba-iesire")));
            fs::create_dir_all(&pd).unwrap_or_else(|e| rau(&format!("{}: {e}", pd.display())));
            let mut md = format!("# Proba perechilor (perechi_ro {}, sămânța {sm}, {n} pe fiecare parte)\n\n\
Fiecare pereche are o întrebare și un răspuns. Răspunsul e textul scris de oameni, neschimbat; întrebarea e replica de dinainte\n\
(teatru) sau un tipar fix („Ce este …?”, „Ce înseamnă proverbul «…»?”). La fiecare pereche scrie **bine** sau **nu** (și, dacă\n\
vrei, de ce). Sursa și licența: la fiecare pereche și în ATRIBUIRE.txt.\n", env!("CARGO_PKG_VERSION"));
            let mut tsv = format!("# proba perechi_ro {}, samanta {sm}, n {n}\nparte\tnr\tid\tsha256_pereche\n", env!("CARGO_PKG_VERSION"));
            let mut nr = 0usize;
            // 0.3: `--proba-parti a,b` = doar părțile acestea (altfel toate)
            let proba_parti: Vec<String> = arg(&a, "--proba-parti").map(|x| x.split(',').map(|y| y.trim().to_string()).collect()).unwrap_or_default();
            for p in scrise.iter().filter(|p| proba_parti.is_empty() || proba_parti.iter().any(|x| x == p.nume)) {
                let alese = alege_proba(sm, &p.ids, n);
                md.push_str(&format!("\n## {} ({} alese din {})\n", p.nume, alese.len(), p.ids.len()));
                for (k, i) in alese.iter().enumerate() {
                    nr += 1;
                    let pr = &p.perechi[*i];
                    let mut hb = pr.intrebare.clone(); hb.push('\t'); hb.push_str(&pr.raspuns);
                    tsv.push_str(&format!("{}\t{}\t{}\t{}\n", p.nume, k + 1, p.ids[*i], sha256_hex(hb.as_bytes())));
                    md.push_str(&format!("\n**{nr}.** `{}` — {}\n\n- **Întrebare:** {}\n- **Răspuns:** {}\n- bine / nu: \n",
                        p.ids[*i], p.surse[*i], pr.intrebare.replace('\n', " / "), pr.raspuns.replace('\n', " / ")));
                }
            }
            fs::write(pd.join("proba.md"), md.as_bytes()).unwrap_or_else(|e| rau(&format!("proba.md: {e}")));
            fs::write(pd.join("proba_ids.tsv"), tsv.as_bytes()).unwrap_or_else(|e| rau(&format!("proba_ids.tsv: {e}")));
            s.push_str(&format!(",\n  \"proba\": {{\"saminta\": {}, \"n\": {n}, \"perechi\": {nr}, \"proba_ids_sha256\": \"{}\"}}", json_sir(sm), sha256_hex(tsv.as_bytes())));
        }
        parti.push(s);
    }

    let o = format!("{{\n  \"format\": \"perechi_ro\",\n  \"versiune\": \"{}\",\n{}\n}}\n", env!("CARGO_PKG_VERSION"), parti.join(",\n"));
    std::io::stdout().lock().write_all(o.as_bytes()).unwrap_or_else(|e| rau(&e.to_string()));
}
