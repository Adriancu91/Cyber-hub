//! ```text
//! extrage_adrian --structura --export <conversations.json> [--export <al doilea> …] [--fel lista|arbore] [--forma forma.txt]
//! extrage_adrian --export <conversations.json> [--export <al doilea> …] --iesire <dosar nou> [--fel lista|arbore]
//!                [--forma forma.txt] [--cuvinte-lasate cuvinte.txt] [--validare-veche validare.txt]
//!                [--alegere proiecte|toate] [--lista-cuvinte lista.txt]
//! extrage_adrian --fel canale --export <channels/messages.json> --canale <channels.json> --membri <memberships.json>
//!                [--rutine <routines.json>] --iesire <dosar nou> [ca mai sus]
//!                [--iesire-veche <dosarul unei rulări vechi>] [--fara-format]
//! extrage_adrian --fa-lista-cuvinte --din <texte.jsonl> [--din <altele.jsonl> …] --lista <lista.txt nouă> [--prag 5]
//! ```
//! 0.7.0 (rețeta v0.8 §10): motivul `D_FORMAT` (DEOPARTE, pornit mereu; `--fara-format` doar pentru comparații);
//! `--fel canale` (CC4: mesajele contului `owner` din canale, pe fire); `--iesire-veche` compară mesajele luate acum cu
//! cele luate de o rulare veche (după id și SHA-256 al textului; doar numere, `fata_de_iesirea_veche`).
//! 0.6.0 (rețeta v0.6 §9): forma „listă” a exportului Claude confirmată; `om:<tip>`, bucățile ascunse ale omului lăsate, `D_SISTEM`.
//! 0.5.0 (rețeta v0.5 §8e): `--alegere toate` = toate conversațiile (implicit `proiecte`, ca înainte; `AFARA_TITLU`
//! rămâne); `--lista-cuvinte` pornește sita vocii (fără ea, mesajele dictate rămân toate `D_VOCE`, ca în 0.4.0); cele care
//! trec merg în `invatare/voce.jsonl` / `DOAR-PENTRU-MASURARE/voce.jsonl`, cu eticheta „dictat de Adrian, transcris de o
//! mașină”. `--fa-lista-cuvinte` face lista de cuvinte din fișiere JSONL cu câmpul `text` (rafturile „gata”, pe TUF): un
//! cuvânt pe rând, formele care apar de cel puțin `--prag` ori; tipărește doar numere și suma SHA-256 a listei.
//! `--fel` (0.2.0): `lista` (implicit; forma din 0.1.0, mesajele într-o listă) sau `arbore` (mesajele într-un arbore de
//! noduri, autorul cu rol, textul în părți — al doilea export al lui Adrian, nota centrului la C-218 din 30 dec 00:43).
//! 0.3.0: `--export` se poate da de mai multe ori (exportul împărțit în `conversations-000.json`, `conversations-001.json`,
//! …): fișierele se citesc pe rând, în ordinea dată, și se socotesc împreună ca un singur export.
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
/// `stea`: în forma „arbore”, cheile obiectului cu noduri sunt id-uri — se scriu toate ca `*` (altfel o linie pe nod).
fn structura(j: &Json, cale: &str, chei: &[&str], stea: &str, campuri: &mut BTreeMap<String, usize>, valori: &mut BTreeMap<String, BTreeMap<String, usize>>) {
    match j {
        Json::Obiect(v) => {
            let e_stea = !stea.is_empty() && cale.rsplit('.').next() == Some(stea);
            for (k, x) in v {
                let k = if e_stea { "*".to_string() } else { k.clone() };
                let c = if cale.is_empty() { k.clone() } else { format!("{}.{}", cale, k) };
                *campuri.entry(format!("{} ({})", c, tip(x))).or_insert(0) += 1;
                if chei.iter().any(|c| k == *c) && matches!(x, Json::Text(_)) {
                    if let Json::Text(s) = x {
                        let s: String = if s.chars().count() <= 40 { s.clone() } else { "(lung, nu se arată)".to_string() };
                        let e = valori.entry(c.clone()).or_default();
                        if e.len() < 12 || e.contains_key(&s) {
                            *e.entry(s).or_insert(0) += 1;
                        }
                    }
                }
                structura(x, &c, chei, stea, campuri, valori);
            }
        }
        Json::Lista(v) => {
            let c = format!("{}[]", cale);
            for x in v {
                structura(x, &c, chei, stea, campuri, valori);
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

/// 0.5.0 `--fa-lista-cuvinte`: citește fișierele rând cu rând (un obiect JSON pe rând, câmpul `text`), numără formele și
/// scrie lista. Nu scrie niciun text; tipărește doar numere.
fn fa_lista(a: &[String]) {
    use std::io::BufRead;
    let din: Vec<String> = a.iter().enumerate().filter(|(_, x)| *x == "--din").filter_map(|(i, _)| a.get(i + 1).cloned()).collect();
    if din.is_empty() {
        opreste("lipsește --din");
    }
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let lista = ia("--lista").unwrap_or_else(|| opreste("lipsește --lista"));
    if std::path::Path::new(&lista).exists() {
        opreste("--lista există deja (o listă = un fișier nou)");
    }
    let prag: u64 = match ia("--prag") {
        None => PRAG_LEXICON,
        Some(x) => x.parse().unwrap_or_else(|_| opreste("--prag e un număr")),
    };
    let mut n: BTreeMap<String, u64> = BTreeMap::new();
    let mut o = String::from("{\n");
    let _ = writeln!(o, "  \"versiune\": \"{}\",\n  \"prag\": {},\n  \"fisiere\": [", VERSIUNE, prag);
    let (mut tot_r, mut tot_t, mut tot_w) = (0usize, 0usize, 0usize);
    for (fi, cale) in din.iter().enumerate() {
        let fis = std::fs::File::open(cale).unwrap_or_else(|_| opreste(&format!("nu pot citi {}", cale)));
        let (mut r, mut t, mut w, mut fara) = (0usize, 0usize, 0usize, 0usize);
        for rand in std::io::BufReader::new(fis).lines() {
            let rand = rand.unwrap_or_else(|_| opreste(&format!("{}: rând care nu e UTF-8", cale)));
            if rand.trim().is_empty() {
                continue;
            }
            r += 1;
            let j = pachet_kronos::json::citeste(&rand).unwrap_or_else(|e| opreste(&format!("{} rândul {}: {}", cale, r, e)));
            match j.cheie("text") {
                Some(Json::Text(x)) => {
                    t += 1;
                    w += numara_forme(x, &mut n);
                }
                _ => fara += 1,
            }
        }
        let nume = std::path::Path::new(cale).file_name().map(|x| x.to_string_lossy().to_string()).unwrap_or_default();
        let _ = writeln!(
            o,
            "    {{\"nume\": \"{}\", \"randuri\": {}, \"texte\": {}, \"fara_text\": {}, \"cuvinte\": {}}}{}",
            nume, r, t, fara, w, if fi + 1 < din.len() { "," } else { "" }
        );
        tot_r += r;
        tot_t += t;
        tot_w += w;
    }
    let mut l = String::from("# lista de cuvinte a sitei vocii (extrage_adrian --fa-lista-cuvinte); un cuvânt pe rând\n");
    let mut pastrate = 0usize;
    for (k, v) in &n {
        if *v >= prag {
            l.push_str(k);
            l.push('\n');
            pastrate += 1;
        }
    }
    scrie(lista.clone(), l.as_bytes());
    let _ = writeln!(
        o,
        "  ],\n  \"randuri\": {}, \"texte\": {}, \"cuvinte\": {}, \"forme\": {}, \"forme_pastrate\": {},\n  \"lista_sha256\": \"{}\"\n}}",
        tot_r, tot_t, tot_w, n.len(), pastrate, sha_hex(l.as_bytes())
    );
    print!("{}", o);
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.iter().any(|x| x == "--fa-lista-cuvinte") {
        fa_lista(&a);
        return;
    }
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let exporturi: Vec<String> =
        a.iter().enumerate().filter(|(_, x)| *x == "--export").filter_map(|(i, _)| a.get(i + 1).cloned()).collect();
    if exporturi.is_empty() {
        opreste("lipsește --export");
    }
    let (arbore, canale) = match ia("--fel").as_deref() {
        None | Some("lista") => (false, false),
        Some("arbore") => (true, false),
        Some("canale") => (false, true),
        Some(_) => opreste("--fel e lista, arbore sau canale"),
    };
    let mut f = Forma::default();
    let mut fa = FormaArbore::default();
    if let Some(c) = ia("--forma") {
        let t = std::fs::read_to_string(&c).unwrap_or_else(|_| opreste("nu pot citi --forma"));
        if arbore {
            citeste_forma_arbore(&t, &mut fa).unwrap_or_else(|e| opreste(&e));
        } else {
            citeste_forma(&t, &mut f).unwrap_or_else(|e| opreste(&e));
        }
    }
    let citeste_fisier = |cale: &str| -> (String, Json) {
        let b = std::fs::read(cale).unwrap_or_else(|_| opreste(&format!("nu pot citi exportul {}", cale)));
        let sha = sha_hex(&b);
        let t = std::str::from_utf8(&b).unwrap_or_else(|_| opreste("exportul nu e UTF-8"));
        let j = pachet_kronos::json::citeste(t).unwrap_or_else(|e| opreste(&e));
        (sha, j)
    };

    if a.iter().any(|x| x == "--structura") {
        let mut o = String::new();
        let mai_multe = exporturi.len() > 1;
        for cale in &exporturi {
            let (_, j) = citeste_fisier(cale);
            let mut campuri = BTreeMap::new();
            let mut valori = BTreeMap::new();
            *campuri.entry(format!("(sus) ({})", tip(&j))).or_insert(0) += 1;
            let chei: Vec<&str> = if arbore { vec![fa.rol.as_str(), fa.tip.as_str()] } else { vec![f.vorbitor.as_str(), f.tip.as_str()] };
            let stea = if arbore { fa.noduri.as_str() } else { "" };
            structura(&j, "", &chei, stea, &mut campuri, &mut valori);
            if mai_multe {
                let nume = std::path::Path::new(cale).file_name().map(|x| x.to_string_lossy().to_string()).unwrap_or_default();
                let _ = writeln!(o, "## {}", nume);
            }
            o.push_str("# structura exportului: doar numele câmpurilor, niciun text\n");
            for (c, n) in &campuri {
                let _ = writeln!(o, "{}\t{}", c, n);
            }
            o.push_str("# valorile câmpurilor de vorbitor și de tip\n");
            for (c, v) in &valori {
                for (s, n) in v {
                    let _ = writeln!(o, "{} = {}\t{}", c, s, n);
                }
            }
        }
        print!("{}", o);
        return;
    }

    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    if std::path::Path::new(&iesire).join("numaratori.json").exists() {
        opreste("dosarul de ieșire are deja o rulare (o rulare = un dosar nou)");
    }
    let mut shas: Vec<String> = Vec::new();
    let mut conv: Vec<Conversatie> = Vec::new();
    let mut vz = Vazut::default();
    let mut ids = std::collections::BTreeSet::new();
    let mut vcan: Option<VazutCanale> = None;
    let mut shas_canale: Vec<String> = Vec::new();
    if canale {
        if exporturi.len() != 1 {
            opreste("--fel canale: un singur --export (channels/messages.json)");
        }
        let (sha, j) = citeste_fisier(&exporturi[0]);
        shas.push(sha);
        let mut alte = Vec::new();
        for k in ["--canale", "--membri"] {
            let c = ia(k).unwrap_or_else(|| opreste(&format!("--fel canale cere {}", k)));
            let (s2, j2) = citeste_fisier(&c);
            shas_canale.push(s2);
            alte.push(j2);
        }
        let rut = ia("--rutine").map(|c| {
            let (s3, j3) = citeste_fisier(&c);
            shas_canale.push(s3);
            j3
        });
        let (c, v, vc) = citeste_canale(&j, &alte[0], &alte[1], rut.as_ref()).unwrap_or_else(|e| opreste(&e));
        drop(j);
        uneste(&mut conv, &mut vz, c, v, &mut ids);
        vcan = Some(vc);
    } else {
        for cale in &exporturi {
            let (sha, j) = citeste_fisier(cale);
            if shas.contains(&sha) {
                opreste(&format!("același fișier de export dat de două ori: {}", cale));
            }
            shas.push(sha);
            let (c, v) = if arbore { citeste_export_arbore(&j, &fa) } else { citeste_export(&j, &f) }.unwrap_or_else(|e| opreste(&e));
            drop(j);
            uneste(&mut conv, &mut vz, c, v, &mut ids);
        }
    }
    let sha_export = shas.join(",");
    let lasate = citeste_lista(&ia("--cuvinte-lasate"));
    let vechi = citeste_lista(&ia("--validare-veche"));
    let toate = match ia("--alegere").as_deref() {
        None | Some("proiecte") => false,
        Some("toate") => true,
        Some(_) => opreste("--alegere e proiecte sau toate"),
    };
    let (lexicon, lex_sha) = match ia("--lista-cuvinte") {
        None => (None, String::new()),
        Some(c) => {
            let b = std::fs::read(&c).unwrap_or_else(|_| opreste("nu pot citi --lista-cuvinte"));
            let t = std::str::from_utf8(&b).unwrap_or_else(|_| opreste("--lista-cuvinte nu e UTF-8"));
            let l = Lexicon::din_text(t);
            if l.forme.is_empty() {
                opreste("--lista-cuvinte e goală");
            }
            (Some(l), sha_hex(&b))
        }
    };
    let n_lex = lexicon.as_ref().map(|l| l.forme.len()).unwrap_or(0);
    let fara_format = a.iter().any(|x| x == "--fara-format");
    let r = ruleaza_cu(&conv, &lasate, &vechi, &Optiuni { toate, lexicon, fara_format });

    let (mut j_inv, mut j_val, mut j_dep) = (String::new(), String::new(), String::new());
    let (mut j_inv_v, mut j_val_v) = (String::new(), String::new());
    let mut motive: BTreeMap<&str, (usize, usize)> = BTreeMap::new(); // (mesaje, cuvinte)
    let mut motive_d: BTreeMap<&str, (usize, usize)> = BTreeMap::new(); // 0.5.0: doar mesajele dictate
    for m in MOTIVE {
        motive.insert(m, (0, 0));
        motive_d.insert(m, (0, 0));
    }
    let mut sita_n: BTreeMap<&str, (usize, usize)> = SITA_VOCE.iter().map(|k| (*k, (0usize, 0usize))).collect();
    let (mut dict_m, mut dict_w) = (0usize, 0usize);
    let (mut inv_vm, mut inv_vw, mut inv_vc, mut val_vm, mut val_vw) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let mut luate_al: BTreeMap<&str, usize> = BTreeMap::new();
    let mut val_de_ce_v: BTreeMap<&str, usize> = BTreeMap::new();
    let (mut inv_m, mut inv_w, mut inv_c, mut val_m, mut val_w) = (0usize, 0usize, 0usize, 0usize, 0usize);
    let mut val_de_ce: BTreeMap<&str, usize> = BTreeMap::new();
    // 0.4.0: felurile lui P_CHEIE (doar numărate; judecata nu se schimbă)
    let mut fel_ch: Vec<(&str, usize, usize, usize)> = FELURI_CHEIE.iter().map(|k| (*k, 0usize, 0usize, 0usize)).collect();
    // 0.7.0: semnele mesajelor `D_FORMAT` (un mesaj poate avea mai multe)
    let mut semne_f: Vec<(&str, usize, usize)> = SEMNE_FORMAT.iter().map(|k| (*k, 0usize, 0usize)).collect();
    let mut raport = String::from(
        "Raportul extragerii mesajelor tale (rețeta text-adrian-chat). Aici nu e niciun text: doar ce s-a luat și de ce.\n\
         Textele sunt în invatare/adrian.jsonl, DOAR-PENTRU-MASURARE/adrian.jsonl și deoparte/adrian.jsonl.\n\n",
    );
    for (ci, c) in conv.iter().enumerate() {
        let al = r.alegeri[ci];
        let _ = writeln!(raport, "{}  {}  mesaje ale tale: {}", id_conv_scurt(&c.id), al.nume(), c.oameni.len());
        for m in r.mesaje.iter().filter(|m| m.conv == ci) {
            let w = cuvinte(&m.text);
            if m.voce {
                dict_m += 1;
                dict_w += w;
                if let Some(s) = m.sita {
                    let e = sita_n.get_mut(s).unwrap();
                    e.0 += 1;
                    e.1 += w;
                }
                if let Some(x) = m.motiv {
                    let e = motive_d.get_mut(x).unwrap();
                    e.0 += 1;
                    e.1 += w;
                }
            }
            if m.motiv.is_none() {
                *luate_al.entry(al.nume()).or_insert(0) += 1;
            }
            match m.motiv {
                Some(x) => {
                    let e = motive.get_mut(x).unwrap();
                    e.0 += 1;
                    e.1 += w;
                    if x == "D_FORMAT" {
                        for (i, z) in semne_f.iter_mut().enumerate() {
                            if m.format & (1 << i) != 0 {
                                z.1 += 1;
                                z.2 += w;
                            }
                        }
                    }
                    if x == "P_CHEIE" {
                        let fc = fel_cheie(&m.text).unwrap_or("TOKEN");
                        if let Some(z) = fel_ch.iter_mut().find(|z| z.0 == fc) {
                            z.1 += 1;
                            z.2 += w;
                            if m.semn_lipit {
                                z.3 += 1;
                            }
                        }
                    }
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
                None if m.voce => {
                    let dest = if m.validare.is_some() { &mut j_val_v } else { &mut j_inv_v };
                    dest.push_str("{\"id\": ");
                    scrie_sir(dest, &m.id);
                    dest.push_str(", \"raft\": \"adrian-chatgpt-voce\", \"eticheta\": \"dictat de Adrian, transcris de o mașină\", \"text\": ");
                    scrie_sir(dest, &m.text);
                    dest.push_str("}\n");
                    if let Some(v) = m.validare {
                        val_vm += 1;
                        val_vw += w;
                        *val_de_ce_v.entry(v).or_insert(0) += 1;
                        let _ = writeln!(raport, "    {}  LUAT (DICTAT), LA VALIDARE ({})", m.id, v);
                    } else {
                        inv_vm += 1;
                        inv_vw += w;
                        inv_vc += m.text.chars().count();
                        let _ = writeln!(raport, "    {}  LUAT (DICTAT)", m.id);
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
    scrie(format!("{}/invatare/voce.jsonl", iesire), j_inv_v.as_bytes());
    scrie(format!("{}/DOAR-PENTRU-MASURARE/voce.jsonl", iesire), j_val_v.as_bytes());
    scrie(format!("{}/validare.txt", iesire), j_lista.as_bytes());
    scrie(format!("{}/raport.txt", iesire), raport.as_bytes());

    // 0.7.0: comparația cu o rulare veche (doar numere): fiecare mesaj scris luat acum, căutat după id în ieșirea veche.
    let fata = ia("--iesire-veche").map(|d| {
        let mut vechi_m: BTreeMap<String, (u8, String)> = BTreeMap::new();
        let mut n_vechi = [0usize; 2];
        for (fel, nume) in [(0u8, "invatare"), (1u8, "DOAR-PENTRU-MASURARE")] {
            let cale = format!("{}/{}/adrian.jsonl", d, nume);
            let t = std::fs::read_to_string(&cale).unwrap_or_else(|_| opreste(&format!("nu pot citi {}", cale)));
            for r in t.lines().filter(|r| !r.trim().is_empty()) {
                let j = pachet_kronos::json::citeste(r).unwrap_or_else(|e| opreste(&e));
                let id = match j.cheie("id") { Some(Json::Text(x)) => x.clone(), _ => opreste("ieșirea veche: rând fără id") };
                let tx = match j.cheie("text") { Some(Json::Text(x)) => x.clone(), _ => opreste("ieșirea veche: rând fără text") };
                n_vechi[fel as usize] += 1;
                vechi_m.insert(id, (fel, sha_hex(tx.as_bytes())));
            }
        }
        let (mut la_fel, mut mutate, mut schimbate, mut noi) = (0usize, 0usize, 0usize, 0usize);
        for m in r.mesaje.iter().filter(|m| m.motiv.is_none() && !m.voce) {
            let fel = if m.validare.is_some() { 1u8 } else { 0u8 };
            match vechi_m.get(&m.id) {
                None => noi += 1,
                Some((f0, h)) if *h != sha_hex(m.text.as_bytes()) => {
                    let _ = f0;
                    schimbate += 1
                }
                Some((f0, _)) if *f0 != fel => mutate += 1,
                Some(_) => la_fel += 1,
            }
        }
        let scoase = n_vechi[0] + n_vechi[1] - la_fel - mutate - schimbate;
        format!(
            "{{\"vechi_invatare\": {}, \"vechi_validare\": {}, \"la_fel\": {}, \"mutate\": {}, \"schimbate\": {}, \"noi\": {}, \"scoase\": {}}}",
            n_vechi[0], n_vechi[1], la_fel, mutate, schimbate, noi, scoase
        )
    });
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
    if arbore {
        // 0.3.0 (doar la forma „arbore”; forma „listă” iese ca în 0.2.0)
        let _ = writeln!(
            o,
            "  \"export_fisiere\": {}, \"conversatii_repetate\": {}, \"noduri_copii_din_parinte\": {},",
            vz.fisiere, vz.conversatii_repetate, vz.copii_din_parinte
        );
    }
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
    o.push_str("},\n  \"P_CHEIE_fel\": {");
    for (i, (k, m, w, l)) in fel_ch.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {{\"mesaje\": {}, \"cuvinte\": {}, \"cu_semne_lipit\": {}}}", k, m, w, l);
    }
    let _ = writeln!(o, "}},\n  \"invatare\": {{\"mesaje\": {}, \"cuvinte\": {}, \"caractere\": {}}},", inv_m, inv_w, inv_c);
    let _ = write!(o, "  \"validare\": {{\"mesaje\": {}, \"cuvinte\": {}, \"de_ce\": {{", val_m, val_w);
    for (i, (k, n)) in val_de_ce.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {}", k, n);
    }
    let forma = if canale {
        String::from("{\"fel\": \"canale\", \"mesaje\": \"claude_code_cloud[]\", \"fir\": \"thread_root_message_id\", \"om\": \"author_account_uuid = owner (memberships)\", \"text\": \"text\"}")
    } else if arbore {
        format!(
            "{{\"fel\": \"arbore\", \"conversatii\": \"{}\", \"noduri\": \"{}\", \"rol\": \"{}\", \"om\": \"{}\", \"continut\": \"{}\", \"tipuri_text\": \"{}\", \"parti\": \"{}\"}}",
            fa.conversatii, fa.noduri, fa.rol, fa.om, fa.continut, fa.tipuri_text.join(","), fa.parti
        )
    } else {
        format!(
            "{{\"conversatii\": \"{}\", \"mesaje\": \"{}\", \"vorbitor\": \"{}\", \"om\": \"{}\", \"continut\": \"{}\", \"tip_text\": \"{}\"}}",
            f.conversatii, f.mesaje, f.vorbitor, f.om, f.continut, f.tip_text
        )
    };
    let _ = writeln!(
        o,
        "}}}},\n  \"lista_validare\": {},\n  \"cuvinte_lasate_adaugate\": {},\n  \"forma\": {},",
        lista.len(),
        lasate.len(),
        forma
    );
    // 0.5.0: cheile noi (doar numere): alegerea, cele luate pe fel de alegere, motivele mesajelor dictate, sita vocii,
    // ieșirea vocii
    let _ = writeln!(o, "  \"alegere\": \"{}\",", if toate { "toate" } else { "proiecte" });
    o.push_str("  \"luate_pe_alegere\": {");
    for (i, (k, n)) in luate_al.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {}", k, n);
    }
    let _ = writeln!(o, "}},\n  \"dictate\": {{\"mesaje\": {}, \"cuvinte\": {}}},", dict_m, dict_w);
    o.push_str("  \"motive_dictate\": {");
    for (i, (k, (m, w))) in motive_d.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {{\"mesaje\": {}, \"cuvinte\": {}}}", k, m, w);
    }
    o.push_str("},\n  \"sita_voce\": {");
    for (i, k) in SITA_VOCE.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let (m, w) = sita_n[k];
        let _ = write!(o, "\"{}\": {{\"mesaje\": {}, \"cuvinte\": {}}}", k, m, w);
    }
    let _ = writeln!(
        o,
        "}},\n  \"sita_voce_reguli\": {{\"prag_cunoscute\": {}, \"lista_cuvinte_forme\": {}, \"lista_cuvinte_sha256\": \"{}\"}},",
        PRAG_CUNOSCUTE, n_lex, lex_sha
    );
    let _ = writeln!(o, "  \"invatare_voce\": {{\"mesaje\": {}, \"cuvinte\": {}, \"caractere\": {}}},", inv_vm, inv_vw, inv_vc);
    let _ = write!(o, "  \"validare_voce\": {{\"mesaje\": {}, \"cuvinte\": {}, \"de_ce\": {{", val_vm, val_vw);
    for (i, (k, n)) in val_de_ce_v.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {}", k, n);
    }
    o.push_str("}},\n");
    // 0.7.0: D_FORMAT (semnele, pragurile), canalele, comparația cu rularea veche
    o.push_str("  \"D_FORMAT_semne\": {");
    for (i, (k, m, w)) in semne_f.iter().enumerate() {
        if i > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "\"{}\": {{\"mesaje\": {}, \"cuvinte\": {}}}", k, m, w);
    }
    let _ = writeln!(
        o,
        "}},\n  \"D_FORMAT_reguli\": {{\"oprita\": {}, \"randuri_lista\": {}, \"bucati_cod_scurt\": {}, \"sageti\": {}, \"semne_raport\": {}}},",
        fara_format, RANDURI_LISTA, BUCATI_COD_SCURT, SAGETI, SEMNE_RAPORT.len()
    );
    if let Some(vc) = &vcan {
        let _ = write!(
            o,
            "  \"canale\": {{\"fisiere_sha256\": \"{}\", \"canale\": {}, \"fire\": {}, \"conturi_owner\": {}, \"mesaje\": {}, \"cu_cont\": {}, \"cu_agent\": {}, \"fara_autor\": {}, \"rutine\": {}, \"cuvinte_owner\": {}, \"excluse\": {{",
            shas_canale.join(","), vc.canale, vc.fire, vc.conturi_owner, vc.mesaje, vc.cu_cont, vc.cu_agent, vc.fara_autor, vc.rutine, vc.cuvinte_owner
        );
        for (i, (k, n)) in vc.excluse.iter().enumerate() {
            if i > 0 {
                o.push_str(", ");
            }
            let _ = write!(o, "\"{}\": {}", k, n);
        }
        o.push_str("}},\n");
    }
    if let Some(x) = &fata {
        let _ = writeln!(o, "  \"fata_de_iesirea_veche\": {},", x);
    }
    let _ = writeln!(
        o,
        "  \"sha256\": {{\"invatare_jsonl\": \"{}\", \"validare_jsonl\": \"{}\", \"deoparte_jsonl\": \"{}\", \"validare_txt\": \"{}\", \"invatare_voce_jsonl\": \"{}\", \"validare_voce_jsonl\": \"{}\"}}\n}}",
        sha_hex(j_inv.as_bytes()),
        sha_hex(j_val.as_bytes()),
        sha_hex(j_dep.as_bytes()),
        sha_hex(j_lista.as_bytes()),
        sha_hex(j_inv_v.as_bytes()),
        sha_hex(j_val_v.as_bytes())
    );
    scrie(format!("{}/numaratori.json", iesire), o.as_bytes());
    print!("{}", o);
}
