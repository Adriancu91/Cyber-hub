//! `taie_domenii --rafturi rafturi.tsv --domenii domenii_c219.tsv --articole articole_plin_v7.jsonl --w2 w2_id_titlu.tsv
//!   --categorii categorii.jsonl --calitate calitate.txt --iesire DOSAR`
//! → `DOSAR/articole.jsonl`, `DOSAR/cu_goluri.jsonl`, `DOSAR/manifest.json` (doar numere; vine în hub). Regulile: `src/lib.rs`.
//! Regula 2b e mereu pornită (Î103 (1) „da”), deci `--categorii` e obligatoriu.
use numara_domenii::{are_calitate, citeste_domenii, id_si_categorii, id_si_text, loc, nume_domenii, poate_in_viata, rand_raft, semne_nastere, campuri, Loc, RandRaft, Val};
use std::collections::{HashMap, HashSet};
use std::fs;
use std::io::{BufRead, BufReader, BufWriter, Write};
use taie_domenii::{cuvinte, domenii_scrise, goluri, json_sir, linie, Taiat, CIOT_CUVINTE};

fn rau(m: &str) -> ! { eprintln!("taie_domenii: {m}"); std::process::exit(2) }
fn arg(a: &[String], n: &str) -> String { a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned()).unwrap_or_else(|| rau(&format!("lipsește {n}"))) }
fn randuri(f: &str) -> impl Iterator<Item = String> {
    BufReader::new(fs::File::open(f).unwrap_or_else(|e| rau(&format!("{f}: {e}")))).lines().map(|l| l.unwrap_or_else(|e| rau(&e.to_string())))
}

#[derive(Default, Clone, Copy)]
struct N { articole: u64, cuvinte: u64, cioturi: u64, w2: u64, calitate: u64 }
impl N {
    fn pune(&mut self, c: u64, w2: bool, cal: bool) { self.articole += 1; self.cuvinte += c; self.cioturi += (c < CIOT_CUVINTE) as u64; self.w2 += w2 as u64; self.calitate += cal as u64; }
    fn json(&self) -> String { format!("{{\"articole\": {}, \"cuvinte\": {}, \"cioturi\": {}, \"in_w2\": {}, \"calitate\": {}}}", self.articole, self.cuvinte, self.cioturi, self.w2, self.calitate) }
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let dom = citeste_domenii(&fs::read_to_string(arg(&a, "--domenii")).unwrap_or_else(|e| rau(&e.to_string())));
    let nume = nume_domenii(&dom);
    let mut raft: HashMap<String, RandRaft> = HashMap::new();
    for l in randuri(&arg(&a, "--rafturi")) { if let Some(r) = rand_raft(&l) { raft.insert(r.id.clone(), r); } }
    let mut w2: HashSet<String> = HashSet::new();
    for l in randuri(&arg(&a, "--w2")) { if let Some(id) = l.split('\t').next() { if !id.is_empty() { w2.insert(id.to_string()); } } }
    let lista: Vec<String> = fs::read_to_string(arg(&a, "--calitate")).unwrap_or_else(|e| rau(&e.to_string())).lines().map(|x| x.trim().to_string()).filter(|x| !x.is_empty()).collect();
    let (mut nasteri, mut calitate): (HashMap<String, (Option<u32>, bool)>, HashSet<String>) = (HashMap::new(), HashSet::new());
    for l in randuri(&arg(&a, "--categorii")) {
        if let Some((id, cat)) = id_si_categorii(&l) {
            let sn = semne_nastere(&cat);
            if sn != (None, false) { nasteri.insert(id.clone(), sn); }
            if are_calitate(&cat, &lista) { calitate.insert(id); }
        }
    }
    let dir = std::path::PathBuf::from(arg(&a, "--iesire"));
    fs::create_dir_all(&dir).unwrap_or_else(|e| rau(&e.to_string()));
    let mut fa = BufWriter::new(fs::File::create(dir.join("articole.jsonl")).unwrap_or_else(|e| rau(&e.to_string())));
    let mut fg = BufWriter::new(fs::File::create(dir.join("cu_goluri.jsonl")).unwrap_or_else(|e| rau(&e.to_string())));
    let (mut citite, mut stricate, mut fara_raft, mut afara, mut nascut) = (0u64, 0u64, 0u64, 0u64, 0u64);
    let (mut ta, mut tg) = (N::default(), N::default());
    let mut da = vec![N::default(); nume.len()];
    let mut dg = vec![N::default(); nume.len()];
    let mut semne_gol = 0u64;
    for l in randuri(&arg(&a, "--articole")) {
        if l.trim().is_empty() { continue; }
        citite += 1;
        let Some((id, text)) = id_si_text(&l) else { stricate += 1; continue };
        let Some(r) = raft.get(&id) else { fara_raft += 1; continue };
        let Loc::Domenii(d) = loc(r, text.chars().count(), &dom, &nume) else { afara += 1; continue };
        let d = domenii_scrise(&d, &nume);
        if d.is_empty() { afara += 1; continue; }
        if poate_in_viata(nasteri.get(&id).copied().unwrap_or((None, false)), &text) { nascut += 1; continue; }
        let titlu = campuri(&l).and_then(|c| c.into_iter().find(|(k, _)| k == "title").and_then(|(_, v)| if let Val::Sir(s) = v { Some(s) } else { None })).unwrap_or_default();
        let (c, iw, cal, g) = (cuvinte(&text), w2.contains(&id), calitate.contains(&id), goluri(&text));
        let t = Taiat { id: &id, titlu: &titlu, domenii: d.iter().map(|i| nume[*i].as_str()).collect(), cuvinte: c, in_w2: iw, calitate: cal, text: &text };
        let s = linie(&t);
        if g > 0 {
            semne_gol += g;
            tg.pune(c, iw, cal);
            for i in &d { dg[*i].pune(c, iw, cal); }
            writeln!(fg, "{s}").unwrap_or_else(|e| rau(&e.to_string()));
        } else {
            ta.pune(c, iw, cal);
            for i in &d { da[*i].pune(c, iw, cal); }
            writeln!(fa, "{s}").unwrap_or_else(|e| rau(&e.to_string()));
        }
    }
    fa.flush().unwrap_or_else(|e| rau(&e.to_string()));
    fg.flush().unwrap_or_else(|e| rau(&e.to_string()));
    let mut m = format!("{{\n  \"format\": \"taie_domenii\",\n  \"versiune\": \"{}\",\n  \"citite\": {citite}, \"randuri_stricate\": {stricate}, \"fara_rand_raft\": {fara_raft}, \"in_afara\": {afara}, \"in_viata_nascut\": {nascut},\n  \"semne_gol\": {semne_gol},\n",
        env!("CARGO_PKG_VERSION"));
    let mut tot = ta; tot.articole += tg.articole; tot.cuvinte += tg.cuvinte; tot.cioturi += tg.cioturi; tot.w2 += tg.w2; tot.calitate += tg.calitate;
    m.push_str(&format!("  \"total\": {},\n  \"articole.jsonl\": {},\n  \"cu_goluri.jsonl\": {},\n  \"pe_domeniu\": {{", tot.json(), ta.json(), tg.json()));
    let mut k = 0;
    for (i, n) in nume.iter().enumerate() {
        if n.starts_with("Dx-") { continue; }
        m.push_str(&format!("{}\n    {}: {{\"articole.jsonl\": {}, \"cu_goluri.jsonl\": {}}}", if k > 0 { "," } else { "" }, json_sir(n), da[i].json(), dg[i].json()));
        k += 1;
    }
    m.push_str("\n  }\n}\n");
    fs::write(dir.join("manifest.json"), m).unwrap_or_else(|e| rau(&e.to_string()));
}
