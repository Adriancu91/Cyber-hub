// e25-revizie-motor, sesiunea 84: reteta.json S267 al lui Kronos (1a630e6f..., forma OS, reteta 0), luat NESCHIMBAT,
// plus EXACT lista de schimbari din integrare/kronos/C-216/reteta_noaptea_2_A_scurt_kronos.md ("A-scurt"), trecut pe
// procesor prin cele doua citiri ale OS-ului de pe cc24ac5: pachet_kronos::noapte::verifica (antrenare verifica-pachet)
// si gpu_compute 29fecfc (KronosArgs, RunConfig, check_windows). Scris de noi.
// ferestre.bin e facut pe loc: antetul (pasi 126500, adunare 4, lot 6, context 512, K 4) si numaratorile pe grupe
// ADEVARATE din reteta S267 (pe_grupe); inceputurile nu sunt cele adevarate, deci suma lui e alta (o punem in reteta).
use pachet_kronos::json::{self, Json};
use pachet_kronos::kfe1::Ferestre;
use pachet_kronos::noapte::{self, Asteptari, Fisier, Intrare};
use pachet_kronos::reteta;
use pachet_kronos::sha256::sha256_hex;

fn esc(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c { '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"), c => o.push(c) }
    }
    o.push('"');
    o
}
fn scrie(j: &Json) -> String {
    match j {
        Json::Nul => "null".into(),
        Json::Bool(b) => if *b { "true".into() } else { "false".into() },
        Json::Int(i) => format!("{}", i),
        Json::Real(x) => format!("{:?}", x),
        Json::Text(t) => esc(t),
        Json::Lista(v) => format!("[{}]", v.iter().map(scrie).collect::<Vec<_>>().join(",")),
        Json::Obiect(kv) => format!("{{{}}}", kv.iter().map(|(k, v)| format!("{}:{}", esc(k), scrie(v))).collect::<Vec<_>>().join(",")),
    }
}
fn pune(o: &mut Json, k: &str, v: Json) {
    if let Json::Obiect(kv) = o {
        if let Some(p) = kv.iter_mut().find(|(x, _)| x == k) { p.1 = v; } else { kv.push((k.to_string(), v)); }
    }
}
fn ia<'a>(o: &'a mut Json, k: &str) -> &'a mut Json {
    match o { Json::Obiect(kv) => &mut kv.iter_mut().find(|(x, _)| x == k).unwrap().1, _ => panic!() }
}

fn dif(cale: &str, a: &Json, b: &Json, out: &mut Vec<String>) {
    match (a, b) {
        (Json::Obiect(x), Json::Obiect(y)) => {
            for (k, v) in x { match b.cheie(k) { Some(w) => dif(&format!("{}.{}", cale, k), v, w, out), None => out.push(format!("{}.{}: lipseste in fisierul gata", cale, k)) } }
            for (k, _) in y { if a.cheie(k).is_none() { out.push(format!("{}.{}: cheie noua in fisierul gata", cale, k)); } }
        }
        _ => if scrie(a) != scrie(b) { out.push(format!("{}: asteptat {} / in fisierul gata {}", cale, scrie(a), scrie(b))); }
    }
}

#[derive(Clone, Copy)]
struct Schimbari { reteta: bool, comanda: bool, faze_bs: bool, faze_k: bool, faze_lung: bool, sm_k: bool, sm_mb: bool }
const TOATE: Schimbari = Schimbari { reteta: true, comanda: true, faze_bs: true, faze_k: true, faze_lung: true, sm_k: true, sm_mb: true };

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let s267 = std::fs::read_to_string(&a[1]).unwrap();
    let ix = std::fs::read(&a[2]).unwrap();
    println!("intrarea: {} sha256 {}", a[1], sha256_hex(s267.as_bytes()));
    println!("index.json: sha256 {}", sha256_hex(&ix));
    let vs: [(&str, Schimbari); 7] = [
        ("V0: S267 asa cum e (reteta 0)", Schimbari { reteta: false, comanda: false, faze_bs: false, faze_k: false, faze_lung: false, sm_k: false, sm_mb: false }),
        ("V1: S267 + TOATA lista A-scurt a lui Kronos", TOATE),
        ("V2: ca V1, fara setari_model.minute_bucati (prima incercare a lui Kronos)", Schimbari { sm_mb: false, ..TOATE }),
        ("V3: ca V1, fara setari_model.k_bucata", Schimbari { sm_k: false, ..TOATE }),
        ("V4: ca V1, fara faze.bucati_secunde", Schimbari { faze_bs: false, ..TOATE }),
        ("V5: ca V1, fara faze.lungime_fereastra_bucati (ramane 513)", Schimbari { faze_lung: false, ..TOATE }),
        ("V6: ca V1, comanda_windows veche (--reteta 0)", Schimbari { comanda: false, ..TOATE }),
    ];
    let gata = a.get(3).map(|p| std::fs::read_to_string(p).unwrap());
    if let Some(g) = &gata { println!("fisierul gata: {} sha256 {}", a[3], sha256_hex(g.as_bytes())); }
    let mut asteptat_v1: Option<Json> = None;
    let mut lista: Vec<(String, Schimbari, bool)> = vs.iter().map(|(n, s)| (n.to_string(), *s, false)).collect();
    if gata.is_some() { lista.push(("VG: reteta.json GATA (S268), luat asa cum e; doar suma ferestre.bin inlocuita".into(), TOATE, true)); }
    for (nume, s, e_gata) in lista.iter() {
        println!("\n################ {} ################", nume);
        let mut j = json::citeste(&s267).unwrap();
        if *e_gata { j = json::citeste(gata.as_ref().unwrap()).unwrap(); }
        if s.reteta && !*e_gata {
            let ar = ia(&mut j, "argumente");
            pune(ar, "reteta", Json::Int(1));
            pune(ar, "minute_bucati", Json::Real(1.0));
        }
        if !*e_gata { if s.comanda { /* facut mai jos */ } }
        let ar = j.cheie("argumente").unwrap().clone();
        let cmd_nou = format!("python -X utf8 unelte/laborator_date.py {}", reteta::argv_din(&ar).join(" "));
        if s.comanda && !*e_gata { pune(&mut j, "comanda_windows", Json::Text(cmd_nou.clone())); }
        if !*e_gata {
            let f = ia(&mut j, "faze");
            if s.faze_bs { pune(f, "bucati_secunde", Json::Real(60.0)); }
            if s.faze_k { pune(f, "k_bucata", Json::Int(4)); }
            if s.faze_lung { pune(f, "lungime_fereastra_bucati", Json::Int(516)); }
        }
        if !*e_gata {
            let sm = ia(&mut j, "setari_model");
            if s.sm_k { pune(sm, "k_bucata", Json::Int(4)); }
            if s.sm_mb { pune(sm, "minute_bucati", Json::Real(1.0)); }
        }
        if *nume == vs[1].0 { asteptat_v1 = Some(j.clone()); }
        if *e_gata {
            let mut out = Vec::new();
            dif("", asteptat_v1.as_ref().unwrap(), &j, &mut out);
            println!("  fata de V1 (S267 + lista lui Kronos): {}", if out.is_empty() { "NICIO deosebire".to_string() } else { format!("{} deosebiri:", out.len()) });
            for o in &out { println!("    {}", o); }
        }
        // lista lui Kronos e completa? setari_model facuta de OS din argumente fata de cea editata
        if let (Ok(Json::Obiect(f)), Some(sm)) = (reteta::setari_model(&ar), j.cheie("setari_model")) {
            let mut dif = Vec::new();
            for (k, v) in &f {
                if k == "cale_tokenizer" || k == "dispozitiv" { continue; }
                match sm.cheie(k) { Some(x) if scrie(x) == scrie(v) => {}, x => dif.push(format!("{}: are {:?}, din argumente {}", k, x.map(scrie), scrie(v))) }
            }
            println!("  setari_model fata de cea facuta din argumente: {}", if dif.is_empty() { "la fel (chei si valori)".into() } else { dif.join("; ") });
        }
        let cmd = j.cheie("comanda_windows").unwrap().ca_text().unwrap().to_string();
        println!("  comanda_windows: {}", cmd);
        // ferestre.bin de aceeasi forma, cu numaratorile adevarate
        let grupe: Vec<String> = match j.cheie("grupe") { Some(Json::Lista(v)) => v.iter().map(|x| x.ca_text().unwrap().to_string()).collect(), _ => panic!() };
        let pg = j.cheie("ferestre").unwrap().cheie("pe_grupe").unwrap().clone();
        let surse = match j.cheie("surse") { Some(Json::Lista(v)) => v.clone(), _ => panic!() };
        let (mut inc, mut gr) = (Vec::new(), Vec::new());
        for (gi, g) in grupe.iter().enumerate() {
            let n = pg.cheie(g).unwrap().ca_i64().unwrap();
            let sr = surse.iter().find(|x| x.cheie("nume").and_then(|y| y.ca_text()) == Some(g.as_str())).unwrap();
            let lo = sr.cheie("inceput").unwrap().ca_i64().unwrap();
            for _ in 0..n { inc.push(lo); gr.push(gi as u8); }
        }
        println!("  ferestre facute: {} (reteta spune {})", inc.len(), j.cheie("ferestre").unwrap().cheie("ferestre").unwrap().ca_i64().unwrap());
        let f = Ferestre { pasi: 126500, adunare: 4, lot: 6, context: 512, k: 4, nume_grupe: grupe.clone(), inceputuri: inc, grupe: gr };
        let fb = f.scrie().unwrap();
        let fb_sha = sha256_hex(&fb);
        pune(ia(&mut j, "sha256"), "ferestre.bin", Json::Text(fb_sha.clone()));
        let mut fis: Vec<Fisier> = Vec::new();
        if let Some(Json::Obiect(kv)) = j.cheie("sha256") {
            for (n, h) in kv { fis.push(Fisier { nume: n.clone(), marime: 1, sha256: h.ca_text().unwrap().to_string() }); }
        }
        let ret = scrie(&j).into_bytes();
        fis.retain(|x| x.nume != "index.json" && x.nume != "ferestre.bin");
        fis.push(Fisier { nume: "index.json".into(), marime: ix.len() as u64, sha256: sha256_hex(&ix) });
        fis.push(Fisier { nume: "ferestre.bin".into(), marime: fb.len() as u64, sha256: fb_sha.clone() });
        fis.push(Fisier { nume: "reteta.json".into(), marime: ret.len() as u64, sha256: sha256_hex(&ret) });
        let mut sume = String::new();
        for x in &fis { sume.push_str(&format!("{}  {}\n", x.sha256, x.nume)); }
        fis.push(Fisier { nume: "SHA256SUMS".into(), marime: sume.len() as u64, sha256: sha256_hex(sume.as_bytes()) });
        let i = Intrare { fisiere: fis, subdosare: vec![], sume: Some(sume.as_bytes()), ferestre: Some(&fb), reteta: Some(&ret), index: Some(&ix),
                          start_antet: None, start_nefinite: None,
                          asteptari: Asteptari { forma: Some((16, 768)), vocabular: Some(16384), pasi: Some(126500), ..Default::default() } };
        let r = noapte::verifica(&i);
        println!("== antrenare verifica-pachet --forma 16x768 --pasi 126500 (biblioteca, fara start): {} ==", if r.bun() { "BUN" } else { "REFUZAT" });
        for b in &r.refuzuri { println!("  REFUZ   {}", b); }
        for b in &r.bune { println!("  bun     {}", b); }
        match gpu_compute::run_recipe::KronosArgs::from_command(&cmd) {
            Err(e) => println!("== KronosArgs: REFUZAT {:?} ==", e),
            Ok(k) => {
                let c = gpu_compute::run_loop::RunConfig::from_kronos(&k);
                let w = gpu_compute::kfe1::Windows::parse(&fb).unwrap();
                println!("== KronosArgs: buget {} s, bucati {} s, incalzire {} s, racire {} s, varf {}, k_bucata {}; check_windows {:?} ==",
                         c.budget_s, c.patch_s, c.lr.warmup_s, c.lr.cooldown_s, c.lr.peak, k.k_bucata(), k.check_windows(&w).map_err(|e| format!("{:?}", e)));
                for t in [1.0f64, 60.0, 61.0, 2160.0, 32400.0, 43199.0] {
                    println!("  rata la ceasul {:>7} s: {:.4e} ({:.2} % din varf)", t, c.lr.at(t, c.budget_s), 100.0 * c.lr.at(t, c.budget_s) / c.lr.peak);
                }
            }
        }
    }
}
