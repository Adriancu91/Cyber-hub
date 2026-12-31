// e25-revizie-motor, sesiunea 78: proba pe procesor a lui reteta.json + index.json ale lui Kronos (31 dec 11:15)
// prin cele doua cai de citire ale OS-ului de pe main e87269aa: biblioteca pachet_kronos::noapte::verifica
// (antrenare verifica-pachet) si gpu_compute::run_recipe::KronosArgs (antrenare pachet / copiaza-pachet / --start-pachet).
// Scris de noi. Startul si fisierele mari nu sunt aici: sumele lor se iau din reteta, ferestre.bin e facut pe loc
// cu antetul si numaratorile pe grupe din reteta (verifica doar ca reteta e la fel cu ele, nu fisierul adevarat).
use pachet_kronos::json::{self, Json};
use pachet_kronos::kfe1::Ferestre;
use pachet_kronos::noapte::{self, Asteptari, Fisier, Intrare};
use pachet_kronos::sha256::sha256_hex;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let ret = std::fs::read(&a[1]).unwrap();
    let ix = std::fs::read(&a[2]).unwrap();
    let j = json::citeste(std::str::from_utf8(&ret).unwrap()).unwrap();
    // ferestre.bin facut din reteta: grupele, numaratorile, inceputurile la capatul de jos al fiecarei surse
    let grupe: Vec<String> = match j.cheie("grupe") { Some(Json::Lista(v)) => v.iter().map(|x| x.ca_text().unwrap().to_string()).collect(), _ => panic!("grupe") };
    let surse = match j.cheie("surse") { Some(Json::Lista(v)) => v.clone(), _ => panic!("surse") };
    let pg = j.cheie("ferestre").unwrap().cheie("pe_grupe").unwrap();
    let (mut inc, mut gr) = (Vec::new(), Vec::new());
    for (gi, g) in grupe.iter().enumerate() {
        let n = pg.cheie(g).unwrap().ca_i64().unwrap();
        let s = surse.iter().find(|s| s.cheie("nume").and_then(|x| x.ca_text()) == Some(g.as_str())).unwrap();
        let lo = s.cheie("inceput").unwrap().ca_i64().unwrap();
        for _ in 0..n { inc.push(lo); gr.push(gi as u8); }
    }
    let f = Ferestre { pasi: 196607, adunare: 4, lot: 6, context: 512, k: 4, nume_grupe: grupe.clone(), inceputuri: inc, grupe: gr };
    let fb = f.scrie().unwrap();
    // fisierele: sumele din reteta.sha256 + reteta.json si index.json cu sumele lor adevarate
    let mut fis: Vec<Fisier> = Vec::new();
    if let Some(Json::Obiect(kv)) = j.cheie("sha256") {
        for (n, h) in kv { fis.push(Fisier { nume: n.clone(), marime: 1, sha256: h.ca_text().unwrap().to_string() }); }
    }
    let ix_sha = sha256_hex(&ix);
    let ix_in_reteta = fis.iter().find(|x| x.nume == "index.json").map(|x| x.sha256.clone());
    println!("index.json: sha256 adevarat {}, in reteta.sha256 {:?} -> {}", ix_sha, ix_in_reteta, if ix_in_reteta.as_deref() == Some(ix_sha.as_str()) { "LA FEL" } else { "DIFERIT" });
    fis.retain(|x| x.nume != "index.json");
    fis.push(Fisier { nume: "index.json".into(), marime: ix.len() as u64, sha256: ix_sha.clone() });
    fis.push(Fisier { nume: "reteta.json".into(), marime: ret.len() as u64, sha256: sha256_hex(&ret) });
    let mut sume = String::new();
    for x in &fis { sume.push_str(&format!("{}  {}\n", x.sha256, x.nume)); }
    fis.push(Fisier { nume: "SHA256SUMS".into(), marime: sume.len() as u64, sha256: sha256_hex(sume.as_bytes()) });
    let i = Intrare { fisiere: fis, subdosare: vec![], sume: Some(sume.as_bytes()), ferestre: Some(&fb), reteta: Some(&ret), index: Some(&ix),
                      start_antet: None, start_nefinite: None,
                      asteptari: Asteptari { forma: Some((16, 768)), vocabular: Some(16384), pasi: Some(196607), ..Default::default() } };
    let r = noapte::verifica(&i);
    println!("== biblioteca (antrenare verifica-pachet, fara start): {} ==", if r.bun() { "BUN" } else { "REFUZAT" });
    for b in &r.bune { println!("  bun     {}", b); }
    for b in &r.atentie { println!("  ATENTIE {}", b); }
    for b in &r.refuzuri { println!("  REFUZ   {}", b); }
    // a doua cale: comanda_windows citita ca in kernel/src/shell/antrenare_reteta.rs (prima aparitie a cheii, pana la ghilimele)
    let t = std::str::from_utf8(&ret).unwrap();
    let key = "\"comanda_windows\"";
    println!("== KronosArgs (antrenare pachet / copiaza-pachet / --start-pachet) ==");
    println!("  aparitii ale cheii in text: {}", t.matches(key).count());
    let at = t.find(key).unwrap();
    let rest = t[at + key.len()..].trim_start().strip_prefix(':').unwrap().trim_start().strip_prefix('"').unwrap();
    let cmd = &rest[..rest.find('"').unwrap()];
    println!("  comanda: {} (are \\: {})", cmd, cmd.contains('\\'));
    let k = gpu_compute::run_recipe::KronosArgs::from_command(cmd).unwrap();
    let c = gpu_compute::run_loop::RunConfig::from_kronos(&k);
    println!("  {:?}", k);
    println!("  buget {} s, bucati {} s, incalzire {} s, racire {} s, varf {}, micro {}, lot {}, ctx {}, k_bucata {}",
             c.budget_s, c.patch_s, c.lr.warmup_s, c.lr.cooldown_s, c.lr.peak, c.micro, c.batch, c.ctx, k.k_bucata());
    let w = gpu_compute::kfe1::Windows::parse(&fb).unwrap();
    println!("  check_windows: {:?}", k.check_windows(&w).map_err(|e| format!("{:?}", e)));
    // rata la capatul rularii, dupa pasii ceruti (CALCUL cu vitezele PF-4 ale lui Kronos: 114,7 / 349,1 ms pe pas)
    let (tb, ts, nb) = (0.1147f64, 0.3491f64, (c.patch_s / 0.1147).floor());
    for pasi in [170000f64, 180000.0, 196607.0] {
        let tt = if pasi <= nb { pasi * tb } else { c.patch_s + (pasi - nb) * ts };
        let tt = tt.min(c.budget_s);
        println!("  --pasi-513 {}: capatul la ceasul {:.0} s ({:.1} min din {}), rata {:.3e} = {:.1} % din varf",
                 pasi, tt, tt / 60.0, c.budget_s / 60.0, c.lr.at(tt, c.budget_s), 100.0 * c.lr.at(tt, c.budget_s) / c.lr.peak);
    }
    println!("  pasi pe bucati in {} s: {} ; pe simboluri pana la buget: {:.0}", c.patch_s, nb, (c.budget_s - c.patch_s) / ts);
}
