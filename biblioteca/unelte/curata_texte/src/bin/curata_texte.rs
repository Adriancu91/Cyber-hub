//! ```text
//! curata_texte --texte texte.jsonl [--camp text] [--doar regula_70=intra] [--lipeste] [--limba-ro]
//!              [--scoate lista.jsonl …] [--lista ales.jsonl …] --iesire <dosar>
//! ```
//! `--fara-note-goale` (0.3.0): **singura regulă proprie**, înaintea regulilor `curatare`: dacă ultimul rând nevid al
//! textului e exact „Note” (titlul secțiunii de note rămas fără note, după ce desfacerea a scos `<references/>`), rândul
//! iese, cu rândurile goale și spațiile dinaintea lui; numărat la `reguli` → `proprii.note_goale` și scris în
//! `jurnal.jsonl` (`{"id": …, "jurnal": {"regula": "proprii.note_goale", "la_octetul": n, "era": "…", "acum": ""}}`).
//! `--lista` (0.3.0, 26 dec 2026): păstrează **doar** rândurile al căror `id` e într-unul din fișiere (același fel de
//! fișier ca la `--scoate`); celelalte sunt sărite și numărate la `texte_sarite_de_filtru`. Fără `--lista`, ieșirea e la
//! octet cea a lui 0.2.0 (și `numaratori.json`, cu „curata_texte 0.2.0”).
//! `--scoate`: id-urile de scos (câmpul `id` al fiecărui rând JSON, de ex. `PREFIX.dubluri.jsonl` al lui
//! `curata --dubluri`), înainte de curățare → `SCOS_DIN_LISTA`. `--limba-ro`: după curățare, regula `ALTA_LIMBA`
//! (`curatare::limba` + semnele românești, vezi `alta_limba`). Ce iese merge în `afara.tsv` (id, motiv, cuvinte).
//! Citește un text pe rând (JSON; `id` șir sau număr, textul în `--camp`), sare rândurile care nu au `--doar cheie=valoare`
//! (o valoare șir), curăță fiecare text cu `curatare::curata_cu` (§1 + §2, plus §2b dacă `--lipeste`) și scrie:
//! `curat.jsonl` (`id`, `title` și `autor` dacă sunt șiruri, `text`), `jurnal.jsonl` (un rând pe corectură:
//! `{"id": …, "jurnal": <rândul din jurnalul lui curata>}` — de aici se pot întoarce), `numaratori.json` (doar numere).
//! Cod 0; 1 la o eroare de citire sau un rând stricat (nu sare nimic pe tăcute).
use aduna_set::json;
use curata_texte::{alta_limba, semne_ro_la_mie, Numaratori};
use std::collections::HashSet;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn opreste(m: &str) -> ! {
    eprintln!("curata_texte: {}", m);
    std::process::exit(1)
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let (mut texte, mut iesire, mut doar) = (None, None, None);
    let mut scoate: Vec<String> = Vec::new();
    let mut lista: Vec<String> = Vec::new();
    let mut limba_ro = false;
    let mut note_goale = false;
    let mut camp = String::from("text");
    let mut opt = curatare::Optiuni::default();
    let mut i = 0;
    while i < a.len() {
        match a[i].as_str() {
            "--lipeste" => {
                opt.lipire = true;
                i += 1;
                continue;
            }
            "--limba-ro" => {
                limba_ro = true;
                i += 1;
                continue;
            }
            "--fara-note-goale" => {
                note_goale = true;
                i += 1;
                continue;
            }
            "--texte" | "--iesire" | "--camp" | "--doar" | "--scoate" | "--lista" => {}
            x => opreste(&format!("argument necunoscut: {}", x)),
        }
        let v = a.get(i + 1).cloned().unwrap_or_else(|| opreste("lipsește o valoare"));
        match a[i].as_str() {
            "--texte" => texte = Some(v),
            "--iesire" => iesire = Some(v),
            "--camp" => camp = v,
            "--scoate" => scoate.push(v),
            "--lista" => lista.push(v),
            _ => doar = Some(v),
        }
        i += 2;
    }
    let (texte, iesire) = match (texte, iesire) {
        (Some(t), Some(e)) => (t, e),
        _ => opreste("folosire: curata_texte --texte f.jsonl [--camp text] [--doar cheie=valoare] [--lipeste] --iesire dosar"),
    };
    let filtru: Option<(String, String)> = doar.as_ref().map(|d| {
        let (k, v) = d.split_once('=').unwrap_or_else(|| opreste("--doar cere cheie=valoare"));
        (k.to_string(), v.to_string())
    });
    let ids_din = |fisiere: &[String]| -> HashSet<String> {
        let mut h = HashSet::new();
        for f in fisiere {
            let t = std::fs::read_to_string(f).unwrap_or_else(|e| opreste(&format!("{}: {}", f, e)));
            for (k, r) in t.lines().enumerate() {
                if r.trim().is_empty() {
                    continue;
                }
                match json::citeste(r).ok().and_then(|v| v.camp("id").and_then(|x| x.sir()).map(|s| s.to_string())) {
                    Some(id) => {
                        h.insert(id);
                    }
                    None => opreste(&format!("{}: rândul {} fără id", f, k + 1)),
                }
            }
        }
        h
    };
    let doar_lista: Option<HashSet<String>> = if lista.is_empty() { None } else { Some(ids_din(&lista)) };
    let mut de_scos: HashSet<String> = HashSet::new();
    for f in &scoate {
        let t = std::fs::read_to_string(f).unwrap_or_else(|e| opreste(&format!("{}: {}", f, e)));
        for (k, r) in t.lines().enumerate() {
            if r.trim().is_empty() {
                continue;
            }
            match json::citeste(r).ok().and_then(|v| v.camp("id").and_then(|x| x.sir()).map(|s| s.to_string())) {
                Some(id) => {
                    de_scos.insert(id);
                }
                None => opreste(&format!("{}: rândul {} fără id", f, k + 1)),
            }
        }
    }
    let tab = curatare::limba::Tabel::nou();
    std::fs::create_dir_all(&iesire).unwrap_or_else(|e| opreste(&e.to_string()));
    let cr = |n: &str| BufWriter::new(std::fs::File::create(format!("{}/{}", iesire, n)).unwrap_or_else(|e| opreste(&e.to_string())));
    let (mut cur, mut jur, mut afa) = (cr("curat.jsonl"), cr("jurnal.jsonl"), cr("afara.tsv"));
    let f = std::fs::File::open(&texte).unwrap_or_else(|e| opreste(&format!("{}: {}", texte, e)));
    let mut n = Numaratori::default();
    let mut sarite = 0usize;
    for (k, r) in BufReader::new(f).lines().enumerate() {
        let r = r.unwrap_or_else(|e| opreste(&e.to_string()));
        if r.trim().is_empty() {
            continue;
        }
        let v = json::citeste(&r).unwrap_or_else(|e| opreste(&format!("rândul {}: {}", k + 1, e)));
        if let Some((fk, fv)) = &filtru {
            if v.camp(fk).and_then(|x| x.sir()) != Some(fv.as_str()) {
                sarite += 1;
                continue;
            }
        }
        let id = match v.camp("id") {
            Some(json::Val::Sir(s)) => s.clone(),
            Some(json::Val::Num(x)) if *x >= 0.0 && x.fract() == 0.0 => format!("{}", *x as u64),
            _ => opreste(&format!("rândul {}: fără id", k + 1)),
        };
        if let Some(l) = &doar_lista {
            if !l.contains(&id) {
                sarite += 1;
                continue;
            }
        }
        let t = v.camp(&camp).and_then(|x| x.sir()).unwrap_or_else(|| opreste(&format!("rândul {}: fără {}", k + 1, camp)));
        if de_scos.contains(&id) {
            n.scoate("SCOS_DIN_LISTA", t.split_whitespace().count());
            writeln!(afa, "{}\tSCOS_DIN_LISTA\t{}", id, t.split_whitespace().count()).unwrap();
            continue;
        }
        let mut taiat: Option<(usize, String)> = None;
        let t: &str = if note_goale {
            let tr = t.trim_end();
            match tr.rfind('\n') {
                Some(p) if tr[p + 1..].trim() == "Note" => {
                    let inainte = tr[..p].trim_end();
                    taiat = Some((inainte.len(), t[inainte.len()..].to_string()));
                    inainte
                }
                _ => t,
            }
        } else {
            t
        };
        let rez = curatare::curata_cu(t, opt);
        if limba_ro {
            let tc = rez.text();
            let v = curatare::limba::ghiceste(&tab, &tc);
            if alta_limba(v.limba, semne_ro_la_mie(&tc)) {
                let w = tc.split_whitespace().count();
                n.scoate("ALTA_LIMBA", w);
                writeln!(afa, "{}\tALTA_LIMBA\t{}", id, w).unwrap();
                continue;
            }
        }
        n.adauga(&rez);
        if let Some((la, era)) = &taiat {
            let e = n.reguli.entry("proprii.note_goale").or_insert((0, 0));
            e.0 += 1;
            e.1 += 1;
            if rez.intrare == rez.iesire {
                n.texte_schimbate += 1;
            }
            let mut o = String::from("{\"id\": ");
            json::scrie_sir(&mut o, &id);
            o.push_str(&format!(", \"jurnal\": {{\"regula\": \"proprii.note_goale\", \"la_octetul\": {}, \"era\": ", la));
            json::scrie_sir(&mut o, era);
            o.push_str(", \"acum\": \"\"}}");
            writeln!(jur, "{}", o).unwrap();
        }
        let mut o = String::from("{\"id\": ");
        json::scrie_sir(&mut o, &id);
        for c in ["title", "autor"] {
            if let Some(s) = v.camp(c).and_then(|x| x.sir()) {
                o.push_str(&format!(", \"{}\": ", c));
                json::scrie_sir(&mut o, s);
            }
        }
        o.push_str(", \"text\": ");
        json::scrie_sir(&mut o, &rez.text());
        o.push('}');
        writeln!(cur, "{}", o).unwrap();
        for l in rez.jurnal().lines() {
            if l.trim().is_empty() {
                continue;
            }
            let mut o = String::from("{\"id\": ");
            json::scrie_sir(&mut o, &id);
            o.push_str(", \"jurnal\": ");
            o.push_str(l);
            o.push('}');
            writeln!(jur, "{}", o).unwrap();
        }
    }
    cur.flush().unwrap();
    jur.flush().unwrap();
    afa.flush().unwrap();
    let fl = doar.unwrap_or_default();
    std::fs::write(format!("{}/numaratori.json", iesire), n.json(match (doar_lista.is_some(), note_goale) {
        (false, false) => "curata_texte 0.2.0",
        (true, false) => "curata_texte 0.3.0 --lista",
        (false, true) => "curata_texte 0.3.0 --fara-note-goale",
        (true, true) => "curata_texte 0.3.0 --lista --fara-note-goale",
    }, opt.lipire, &fl, sarite))
        .unwrap_or_else(|e| opreste(&e.to_string()));
}
