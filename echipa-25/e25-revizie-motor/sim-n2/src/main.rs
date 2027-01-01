// e25-revizie-motor, sesiunea 83: reteta noptii 2 a lui Kronos (1 ian 05:15) trecuta pe procesor prin cele doua citiri
// ale OS-ului de pe cc24ac5: pachet_kronos::noapte::verifica (antrenare verifica-pachet) si gpu_compute (29fecfc)
// KronosArgs / RunConfig / check_windows (copiaza-pachet, --start-pachet, --rata-kronos). Scris de noi.
// Pornim de la reteta.json al noptii 1 (forma OS, BUN pe 31 dec) si schimbam doar ce schimba reteta noptii 2;
// comanda_windows si setari_model sunt refacute cu functiile OS-ului (argv_din, setari_model), ferestre.bin e facut
// pe loc din antet + numaratorile pe grupe (nu e fisierul adevarat, nici startul).
use pachet_kronos::json::{self, Json};
use pachet_kronos::kfe1::Ferestre;
use pachet_kronos::noapte::{self, Asteptari, Fisier, Intrare};
use pachet_kronos::reteta;
use pachet_kronos::sha256::sha256_hex;

fn esc(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
fn scrie(j: &Json) -> String {
    match j {
        Json::Nul => "null".into(),
        Json::Bool(b) => if *b { "true".into() } else { "false".into() },
        Json::Int(i) => format!("{}", i),
        Json::Real(x) => { let s = format!("{:?}", x); s }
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
fn scoate(o: &mut Json, k: &str) {
    if let Json::Obiect(kv) = o { kv.retain(|(x, _)| x != k); }
}
fn ia<'a>(o: &'a mut Json, k: &str) -> &'a mut Json {
    match o { Json::Obiect(kv) => &mut kv.iter_mut().find(|(x, _)| x == k).unwrap().1, _ => panic!() }
}

struct Varianta { nume: &'static str, reteta: i64, minute_bucati: f64, k_antet: u8 }

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let ret1 = std::fs::read_to_string(&a[1]).unwrap();
    let ix = std::fs::read(&a[2]).unwrap();
    let pasi: u64 = 126500;
    let vs = [
        Varianta { nume: "B-KRONOS (reteta 0, fara bucati, antetul K = 4 al uneltei de amestec)", reteta: 0, minute_bucati: 0.0, k_antet: 4 },
        Varianta { nume: "B-K1 (reteta 0, antetul K = 1)", reteta: 0, minute_bucati: 0.0, k_antet: 1 },
        Varianta { nume: "A-SCURT (reteta 1, bucati 1 minut, K = 4)", reteta: 1, minute_bucati: 1.0, k_antet: 4 },
        Varianta { nume: "A-ZERO (reteta 1, bucati 0 minute, K = 4)", reteta: 1, minute_bucati: 0.0, k_antet: 4 },
    ];
    for v in &vs {
        println!("################ {} ################", v.nume);
        let mut j = json::citeste(&ret1).unwrap();
        // argumentele retetei noptii 2 (integrare/kronos/C-216/reteta_noaptea_2.json, blocul ceas)
        {
            let ar = ia(&mut j, "argumente");
            pune(ar, "reteta", Json::Int(v.reteta));
            pune(ar, "minute", Json::Real(720.0));
            pune(ar, "minute_bucati", Json::Real(v.minute_bucati));
            pune(ar, "samanta", Json::Int(20270101));
            pune(ar, "rata", Json::Real(0.0003));
            pune(ar, "incalzire_minute", Json::Real(36.0));
            pune(ar, "racire_minute", Json::Real(180.0));
            pune(ar, "iesire", Json::Text("lucru/linia_noua_16x768_n2".into()));
        }
        let ar = j.cheie("argumente").unwrap().clone();
        let cmd = format!("python -X utf8 unelte/laborator_date.py {}", reteta::argv_din(&ar).join(" "));
        pune(&mut j, "comanda_windows", Json::Text(cmd.clone()));
        let mut sm = reteta::setari_model(&ar).unwrap();
        // cale_tokenizer / dispozitiv: ca in reteta noptii 1
        let sm1 = json::citeste(&ret1).unwrap().cheie("setari_model").unwrap().clone();
        pune(&mut sm, "cale_tokenizer", sm1.cheie("cale_tokenizer").unwrap().clone());
        pune(&mut sm, "dispozitiv", sm1.cheie("dispozitiv").unwrap().clone());
        pune(&mut j, "setari_model", sm);
        let kb: i64 = if v.reteta == 1 { 4 } else { 1 };
        {
            let f = ia(&mut j, "faze");
            pune(f, "buget_secunde", Json::Real(720.0 * 60.0));
            if v.reteta == 1 { pune(f, "bucati_secunde", Json::Real(v.minute_bucati * 60.0)); } else { scoate(f, "bucati_secunde"); }
            pune(f, "k_bucata", Json::Int(kb));
            pune(f, "lungime_fereastra_bucati", Json::Int(512 + kb));
        }
        pune(&mut j, "pasi", Json::Int(pasi as i64));
        // pe_grupe: numaratorile noptii 1 scalate la 126.500 x 24 (doar ca sa fie un ferestre.bin de aceeasi forma)
        let grupe: Vec<String> = match j.cheie("grupe") { Some(Json::Lista(v)) => v.iter().map(|x| x.ca_text().unwrap().to_string()).collect(), _ => panic!() };
        let tot = pasi as i64 * 24;
        let pg1 = j.cheie("ferestre").unwrap().cheie("pe_grupe").unwrap().clone();
        let n1: Vec<i64> = grupe.iter().map(|g| pg1.cheie(g).unwrap().ca_i64().unwrap()).collect();
        let s1: i64 = n1.iter().sum();
        let mut n2: Vec<i64> = n1.iter().map(|x| x * tot / s1).collect();
        let dif = tot - n2.iter().sum::<i64>();
        let imax = (0..n2.len()).max_by_key(|&i| n2[i]).unwrap();
        n2[imax] += dif;
        {
            let fe = ia(&mut j, "ferestre");
            pune(fe, "pasi", Json::Int(pasi as i64));
            pune(fe, "ferestre", Json::Int(tot));
            pune(fe, "pe_grupe", Json::Obiect(grupe.iter().cloned().zip(n2.iter().map(|x| Json::Int(*x))).collect()));
        }
        let surse = match j.cheie("surse") { Some(Json::Lista(v)) => v.clone(), _ => panic!() };
        let (mut inc, mut gr) = (Vec::new(), Vec::new());
        for (gi, g) in grupe.iter().enumerate() {
            let s = surse.iter().find(|s| s.cheie("nume").and_then(|x| x.ca_text()) == Some(g.as_str())).unwrap();
            let lo = s.cheie("inceput").unwrap().ca_i64().unwrap();
            for _ in 0..n2[gi] { inc.push(lo); gr.push(gi as u8); }
        }
        let f = Ferestre { pasi: pasi as u32 as _, adunare: 4, lot: 6, context: 512, k: v.k_antet as _, nume_grupe: grupe.clone(), inceputuri: inc, grupe: gr };
        let fb = f.scrie().unwrap();
        // sha256: ferestre.bin si reteta.json cu sumele adevarate ale fisierelor facute aici
        let mut fis: Vec<Fisier> = Vec::new();
        let fb_sha = sha256_hex(&fb);
        {
            let sh = ia(&mut j, "sha256");
            pune(sh, "ferestre.bin", Json::Text(fb_sha.clone()));
        }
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
                          asteptari: Asteptari { forma: Some((16, 768)), vocabular: Some(16384), pasi: Some(pasi), ..Default::default() } };
        let r = noapte::verifica(&i);
        println!("  comanda_windows: {}", cmd);
        println!("== antrenare verifica-pachet (biblioteca, fara start): {} ==", if r.bun() { "BUN" } else { "REFUZAT" });
        for b in &r.atentie { println!("  ATENTIE {}", b); }
        for b in &r.refuzuri { println!("  REFUZ   {}", b); }
        println!("  ({} verificari bune)", r.bune.len());
        let k = match gpu_compute::run_recipe::KronosArgs::from_command(&cmd) {
            Ok(k) => k,
            Err(e) => { println!("== KronosArgs: REFUZAT {:?} ==", e); continue; }
        };
        let c = gpu_compute::run_loop::RunConfig::from_kronos(&k);
        let w = gpu_compute::kfe1::Windows::parse(&fb).unwrap();
        println!("== KronosArgs (copiaza-pachet / --start-pachet / --rata-kronos) ==");
        println!("  buget {} s, bucati {} s, incalzire {} s, racire {} s, varf {}, k_bucata {}", c.budget_s, c.patch_s, c.lr.warmup_s, c.lr.cooldown_s, c.lr.peak, k.k_bucata());
        println!("  check_windows: {:?}", k.check_windows(&w).map_err(|e| format!("{:?}", e)));
        // rata dupa ceas (CALCUL): la 1 s, 60 s, la capatul incalzirii, in mijloc, la inceputul racirii, la 43.000 s
        for t in [1.0f64, 60.0, 2160.0, 20000.0, 32400.0, 40000.0, 43000.0, 43199.0] {
            println!("  rata la ceasul {:>7} s: {:.4e} ({:.2} % din varf)", t, c.lr.at(t, c.budget_s), 100.0 * c.lr.at(t, c.budget_s) / c.lr.peak);
        }
    }
}
