// e25-revizie-motor, sesiunea 20 (2026-12-25): proba Z-5 pe codul R-3 al Cyber-GPU (`d52979c`). Cod scris de noi.
// Se lipește la capătul lui `crates/nvidia-ga104/tests/sim_c210_m2_p_comun.rs` (folosește uneltele acelui fișier) și se
// rulează local: `cargo test -p nvidia-ga104 --test sim_c210_m2_p_comun z5_ -- --nocapture`. Nu se trimite în depozitul lor.
// Harnașamentul are capul f32 și eroarea veche `xent`, care numesc `dlogits`; ca să nu se amestece cu ele, iau cuvintele din
// constantele lansărilor TRIMISE cu paza departe (GUARD3) și mă uit doar la cele care cad în `acc`: exact ce ar vedea `check`
// dacă fereastra ar sta acolo, în afară de câmpurile lui `dlogits` (care pe lanțul nopții sunt doar 0x38 al erorii tăcute).
fn z5_cbuf_words(zone: &[u8], qmds: &[u64]) -> Vec<(usize, usize, u64)> {
    use nvidia_rm570::regs::qmd_v03_00 as q;
    let mut out = Vec::new();
    for (k, &qva) in qmds.iter().enumerate() {
        let off = (qva - ZONE) as usize;
        let mut w = [0u32; 64];
        for (i, c) in zone[off..off + 256].chunks(4).enumerate() {
            w[i] = u32::from_le_bytes(c.try_into().unwrap());
        }
        let cva = u64::from(q::NVC6C0_QMDV03_00_CONSTANT_BUFFER_ADDR_LOWER(0).get(&w))
            | u64::from(q::NVC6C0_QMDV03_00_CONSTANT_BUFFER_ADDR_UPPER(0).get(&w)) << 32;
        let size = (q::NVC6C0_QMDV03_00_CONSTANT_BUFFER_SIZE_SHIFTED4(0).get(&w) as usize) << 4;
        let co = (cva - ZONE) as usize;
        let cb = &zone[co..co + size];
        let mut i = 0;
        while i + 8 <= cb.len() {
            let mut b = [0u8; 8];
            b.copy_from_slice(&cb[i..i + 8]);
            out.push((k, i, u64::from_le_bytes(b)));
            i += 4;
        }
    }
    out
}

#[test]
fn z5_guard_window_and_acc() {
    let g = plan_of(Kind::Gelu, false);
    let r = g.clone().with_dead_zones_out(GUARD3).unwrap();
    let win = r.dead_zones().unwrap().saved();
    let acc = Accum::new(&r, 4).unwrap();
    let (a0, a1) = (acc.acc, acc.acc + 4 * r.n_params as u64);
    println!("Z5: arena R-3 [{:#x}, {:#x}), acc [{a0:#x}, {a1:#x}) = {} octeti, fereastra {} octeti", r.base, r.base + r.bytes(), a1 - a0, win);
    // A, B: primeste with_dead_zones_out o fereastra in acc?
    let old_end = (g.base + g.bytes()).div_ceil(256) * 256;
    for (name, guard) in [("A inceputul lui acc", a0), ("B capatul arenei vechi", old_end)] {
        let ok = g.clone().with_dead_zones_out(guard).is_ok();
        let inside = guard >= a0 && guard < a1;
        println!("Z5 {name}: paza {guard:#x}, in acc: {}, with_dead_zones_out: {}", if inside { "DA" } else { "NU" }, if ok { "PRIMITA" } else { "REFUZATA" });
    }
    // C: cuvintele trimise care cad in acc, pe listele celor 4 micro-loturi
    let opt = AdamW::new(&initial(), LR, 0.9, 0.999, 1e-8, 0.1);
    let mut hits: Vec<u64> = Vec::new();
    for i in 0..4 {
        let list = acc.micro_mixed_shared(&r, i, Recipe::AdamW513, &opt, 1, S).unwrap();
        let (zone, qmds) = ts::pack_mixed_gelu(&list, prog_va, TC, TCG, ZONE).unwrap();
        let ws: Vec<_> = z5_cbuf_words(&zone, &qmds).into_iter().filter(|&(_, _, x)| x >= a0 && x < a1).collect();
        println!("Z5 C micro {i}: {} QMD-uri, {} cuvinte in acc: {:?}", qmds.len(), ws.len(), ws.iter().map(|&(k, at, x)| (k, at, x - a0)).collect::<Vec<_>>());
        hits.extend(ws.iter().map(|w| w.2));
    }
    hits.sort_unstable();
    hits.dedup();
    let mut pts = vec![a0];
    pts.extend(hits.iter().copied().filter(|&x| x > a0));
    pts.push(a1);
    let (mut best, mut at) = (0u64, a0);
    for w in pts.windows(2) {
        if w[1] - w[0] > best {
            best = w[1] - w[0];
            at = w[0];
        }
    }
    // o fereastra [x, x + win) e nevazuta de check (pentru acc) daca nu contine niciun cuvant numit
    let free = best.saturating_sub(4) >= win; // de la at + 4 (dupa cuvantul numit), pana la urmatorul
    println!("Z5 C: {} adrese distincte in acc; cel mai mare gol {best} octeti de la acc + {}; fereastra {win}: {}", hits.len(), at - a0, if free { "INCAPE NEVAZUTA" } else { "NU incape" });
}

// A doua probă (aceeași sesiune): ce se întâmplă cu fereastra când alt `with_*` vine DUPĂ R-3.
#[test]
fn z5_slots_after_r3() {
    let g = plan_of(Kind::Gelu, false);
    let r = g.clone().with_dead_zones_out(GUARD3).unwrap();
    let tight = (r.base + r.bytes()).div_ceil(1 << 21) << 21;
    let r2 = g.clone().with_dead_zones_out(tight).unwrap();
    match r2.clone().with_batch_slots() {
        Ok(s) => {
            let (g0, gl) = s.dead_zones().unwrap().window();
            let end = s.base + s.bytes();
            println!("Z5 S: paza {g0:#x} (+{gl}), arena dupa al doilea loc [{:#x}, {end:#x}): se ating: {}", s.base, if g0 < end { "DA" } else { "NU" });
        }
        Err(e) => println!("Z5 S: with_batch_slots refuza: {e:?}"),
    }
    let rr = g.clone().with_dead_zones_out(GUARD3).unwrap().with_recompute();
    println!("Z5 R: with_recompute dupa R-3: {:?}", rr.map(|p| p.dead_zones()));
}
