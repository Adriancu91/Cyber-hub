//! ```text
//! extrage_adrian --structura --export <conversations.json> [--forma forma.txt]
//! extrage_adrian --export <conversations.json> --iesire <dosar nou>
//!                [--forma forma.txt] [--cuvinte-lasate cuvinte.txt] [--validare-veche validare.txt]
//! ```
//! Rulează doar pe TUF (rețeta `biblioteca/retete/text-adrian-chat/RETETA.md`).
//! - `--structura`: tipărește doar **numele câmpurilor** exportului (cu câte apariții) și valorile câmpurilor de
//!   vorbitor și de tip (scurte, fixe, nu text); niciun text din conversații. E ce trimite Laboratorul bibliotecii.
//! - altfel scrie în `--iesire`:
//!   - `invatare/adrian.jsonl` — `{"id","raft","text"}`, doar mesajele luate, fără validare;
//!   - `DOAR-PENTRU-MASURARE/adrian.jsonl` — validarea, la fel; **nu se dă niciodată la învățare**;
//!   - `deoparte/adrian.jsonl` — `{"id","motiv","text"}`: bucățile lipite (`D_…`), păstrate, nefolosite;
//!   - `validare.txt` — lista de validare (cea veche + cele noi);
//!   - `raport.txt` — pentru Adrian: fiecare conversație și mesaj, luat sau nu și de ce (fără text);
//!   - `numaratori.json` — doar numere, nume de câmpuri și sume SHA-256 (singurul fișier care poate merge în hub).
//! Cod 0; 1 la o eroare.
use aduna_set::json::scrie_sir;
use extrage_adrian::*;
use pachet_kronos::json::Json;
use std::collections::BTreeMap;
use std::fmt::Write as _;

fn opreste(m: &str) -> ! {
    eprintln!("extrage_adrian: {}", m);
    std::process::exit(1)
}

fn citeste_lista(cale: &Option<String>) -> Vec<String> {
    match cale {
        None => Vec::new(),
        Some(c) => match std::fs::read_to_string(c) {
            Ok(t) => t.lines().map(|r| r.trim().to_string()).filter(|r| !r.is_empty() && !r.starts_with('#')).collect(),
            Err(_) => Vec::new(),
        },
    }
}

/// `--structura`: căile câmpurilor (listele ca `[]`), cu câte apariții; valorile doar la câmpurile de vorbitor și de tip.
fn structura(j: &Json, cale: &str, f: &Forma, campuri: &mut BTreeMap<String, usize>, valori: &mut BTreeMap<String, BTreeMap<String, usize>>) {
    match j {
        Json::Obiect(v) => {
            for (k, x) in v {
                let c = if cale.is_empty() { k.clone() } else { format!("{}.{}", cale, k) };
                *campuri.entry(format!("{} ({})", c, tip(x))).or_insert(0) += 1;
                if (k == &f.vorbitor || k == &f.tip) && matches!(x, Json::Text(_)) {
                    if let Json::Text(s) = x {
                        let s: String = if s.chars().count() <= 20 { s.clone() } else { "(lung, nu se arată)".to_string() };
                        let e = valori.entry(c.clone()).or_default();
                        if e.len() < 12 || e.contains_key(&s) {
                            *e.entry(s).or_insert(0) += 1;
                        }
                    }
                }
                structura(x, &c, f, campuri, valori);
            }
        }
        Json::Lista(v) => {
            let c = format!("{}[]", cale);
            for x in v {
                structura(x, &c, f, campuri, valori);
            }
        }
        _ => {}
    }
}

fn tip(j: &Json) -> &'static str {
    match j {
        Json::Nul => "nul",
        Json::Bool(_) => "da/nu",
        Json::Int(_) | Json::Real(_) => "număr",
        Json::Text(_) => "text",
        Json::Lista(_) => "listă",
        Json::Obiect(_) => "obiect",
    }
}

fn scrie(cale: String, b: &[u8]) {
    if let Some(p) = std::path::Path::new(&cale).parent() {
        std::fs::create_dir_all(p).unwrap_or_else(|_| opreste("nu pot face dosarul de ieșire"));
    }
    std::fs::write(&cale, b).unwrap_or_else(|_| opreste(&format!("nu pot scrie {}", cale)));
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let export = ia("--export").unwrap_or_else(|| opreste("lipsește --export"));
    let mut f = Forma::default();
    if let Some(c) = ia("--forma") {
        let t = std::fs::read_to_string(&c).unwrap_or_else(|_| opreste("nu pot citi --forma"));
        citeste_forma(&t, &mut f).unwrap_or_else(|e| opreste(&e));
    }
    let b = std::fs::read(&export).unwrap_or_else(|_| opreste("nu pot citi exportul"));
    let sha_export = sha_hex(&b);
    let t = std::str::from_utf8(&b).unwrap_or_else(|_| opreste("exportul nu e UTF-8"));
    let j = pachet_kronos::json::citeste(t).unwrap_or_else(|e| opreste(&e));
    drop(b);

    if a.iter().any(|x| x == "--structura") {
        let mut campuri = BTreeMap::new();
        let mut valori = BTreeMap::new();
        *campuri.entry(format!("(sus) ({})", tip(&j))).or_insert(0) += 1;
        structura(&j, "", &f, &mut campuri, &mut valori);
        let mut o = String::from("# structura exportului: doar numele câmpurilor, niciun text\n");
        for (c, n) in &campuri {
            let _ = writeln!(o, "{}\t{}", c, n);
        }
        o.push_str("# valorile câmpurilor de vorbitor și de tip\n");
        for (c, v) in &valori {
            for (s, n) in v {
                let _ = writeln!(o, "{} = {}\t{}", c, s, n);
            }
        }
        print!("{}", o);
        return;
    }

    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    if std::path::Path::new(&iesire).join("numaratori.json").exists() {
        opreste("dosarul de ieșire are deja o rulare (o rulare = un dosar nou)");
    }
    let lasate = citeste_lista(&ia("--cuvinte-lasate"));
    let vechi = citeste_lista(&ia("--validare-veche"));
    let (conv, vz) = citeste_export(&j, &f).unwrap_or_else(|e| opreste(&e));
    drop(j);
    let r = ruleaza(&conv, &lasate, &vechi);

    let (mut j_inv, mut j_val, mut j_dep) = (String::new(), String::new(), String::new());
    let mut motive: BTreeMap<&str, (usize, usize)> = BTreeMap::new(); // (mesaje, cuvinte)
    for m in MOTIVE {
        motive.insert(m, (0, 0));
    }
    let (mut inv_m, mut inv_w, mut inv_c, mut val_m, mut val_w) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let mut val_de_ce: BTreeMap<&str, usize> = BTreeMap::new();
    let mut raport = String::from(
        "Raportul extragerii mesajelor tale (rețeta text-adrian-chat). Aici nu e niciun text: doar ce s-a luat și de ce.\n\
         Textele sunt în invatare/adrian.jsonl, DOAR-PENTRU-MASURARE/adrian.jsonl și deoparte/adrian.jsonl.\n\n",
    );
    for (ci, c) in conv.iter().enumerate() {
        let al = r.alegeri[ci];
        let _ = writeln!(raport, "{}  {}  mesaje ale tale: {}", id_conv_scurt(&c.id), al.nume(), c.oameni.len());
        for m in r.mesaje.iter().filter(|m| m.conv == ci) {
            let w = cuvinte(&m.text);
            match m.motiv {
                Some(x) => {
                    let e = motive.get_mut(x).unwrap();
                    e.0 += 1;
                    e.1 += w;
                    let _ = writeln!(raport, "    {}  {}  {}", m.id, if e_deoparte(x) { "DEOPARTE" } else { "LĂSAT" }, x);
                    if e_deoparte(x) {
                        j_dep.push_str("{\"id\": ");
                        scrie_sir(&mut j_dep, &m.id);
                        j_dep.push_str(", \"motiv\": ");
                        scrie_sir(&mut j_dep, x);
                        j_dep.push_str(", \"text\": ");
                        scrie_sir(&mut j_dep, &m.text);
                        j_dep.push_str("}\n");
                    }
                }
                None => {
                    let dest = if m.validare.is_some() { &mut j_val } else { &mut j_inv };
                    dest.push_str("{\"id\": ");
                    scrie_sir(dest, &m.id);
                    dest.push_str(", \"raft\": \"adrian\", \"text\": ");
                    scrie_sir(dest, &m.text);
                    dest.push_str("}\n");
                    if let Some(v) = m.validare {
                        val_m += 1;
                        val_w += w;
                        *val_de_ce.entry(v).or_insert(0) += 1;
                        let _ = writeln!(raport, "    {}  LUAT, LA VALIDARE ({})", m.id, v);
                    } else {
                        inv_m += 1;
                        inv_w += w;
                        inv_c += m.text.chars().count();
                        let _ = writeln!(raport, "    {}  LUAT", m.id);
                    }
                }
            }
        }
    }
    let lista = lista_validare(&conv, &r, &vechi);
    let mut j_lista = lista.join("\n");
    if !j_lista.is_empty() {
        j_lista.push('\n');
    }
    scrie(format!("{}/invatare/adrian.jsonl", iesire), j_inv.as_bytes());
    scrie(format!("{}/DOAR-PENTRU-MASURARE/adrian.jsonl", iesire), j_val.as_bytes());
    scrie(format!("{}/deoparte/adrian.jsonl", iesire), j_dep.as_bytes());
    scrie(format!("{}/validare.txt", iesire), j_lista.as_bytes());
    scrie(format!("{}/raport.txt", iesire), raport.as_bytes());

    let mut alegeri: BTreeMap<&str, (usize, usize)> = BTreeMap::new(); // (conversații, mesaje ale omului)
    for (ci, al) in r.alegeri.iter().enumerate() {
        let e = alegeri.entry(al.nume()).or_insert((0, 0));
        e.0 += 1;
        e.1 += conv[ci].oameni.len();
    }
    let mut o = String::from("{\n");
    let _ = writeln!(o, "  \"versiune\": \"{}\",\n  \"raft\": \"adrian\",\n  \"export_sha256\": \"{}\",", VERSIUNE, sha_export);
    let _ = writeln!(
        o,
        "  \"export\": {{\"conversatii\": {}, \"mesaje\": {}, \"mesaje_om\": {}, \"mesaje_asistent\": {}, \"mesaje_alt_vorbitor\": {}, \"atasari\": {}}},",
        vz.conversatii, vz.mesaje, vz.mesaje_om, vz.mesaje_asistent, vz.mesaje_alt_vorbitor, vz.atasari
    );
    o.push_str("  \"tipuri_bucati\": {");
    for (i, (k, n)) in vz.tipuri.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        scrie_sir(&mut o, k);
        let _ = write!(o, ": {}", n);
    }
    o.push_str("},\n  \"alegere_conversatii\": {");
    for (i, (k, (c, m))) in alegeri.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {{\"conversatii\": {}, \"mesaje_om\": {}}}", k, c, m);
    }
    o.push_str("},\n  \"motive\": {");
    for (i, (k, (m, w))) in motive.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {{\"mesaje\": {}, \"cuvinte\": {}}}", k, m, w);
    }
    let _ = writeln!(o, "}},\n  \"invatare\": {{\"mesaje\": {}, \"cuvinte\": {}, \"caractere\": {}}},", inv_m, inv_w, inv_c);
    let _ = write!(o, "  \"validare\": {{\"mesaje\": {}, \"cuvinte\": {}, \"de_ce\": {{", val_m, val_w);
    for (i, (k, n)) in val_de_ce.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {}", k, n);
    }
    let _ = writeln!(
        o,
        "}}}},\n  \"lista_validare\": {},\n  \"cuvinte_lasate_adaugate\": {},\n  \"forma\": {{\"conversatii\": \"{}\", \"mesaje\": \"{}\", \"vorbitor\": \"{}\", \"om\": \"{}\", \"continut\": \"{}\", \"tip_text\": \"{}\"}},",
        lista.len(),
        lasate.len(),
        f.conversatii, f.mesaje, f.vorbitor, f.om, f.continut, f.tip_text
    );
    let _ = writeln!(
        o,
        "  \"sha256\": {{\"invatare_jsonl\": \"{}\", \"validare_jsonl\": \"{}\", \"deoparte_jsonl\": \"{}\", \"validare_txt\": \"{}\"}}\n}}",
        sha_hex(j_inv.as_bytes()),
        sha_hex(j_val.as_bytes()),
        sha_hex(j_dep.as_bytes()),
        sha_hex(j_lista.as_bytes())
    );
    scrie(format!("{}/numaratori.json", iesire), o.as_bytes());
    print!("{}", o);
}
