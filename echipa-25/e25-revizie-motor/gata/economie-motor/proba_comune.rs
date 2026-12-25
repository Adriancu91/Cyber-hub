
// ---- e25-revizie-motor, sesiunea 22 (2026-12-25): Z-5 cu zonele comune (P6-600). Cod scris de noi. ----
// Lanțurile ca OS-ul cu `--zone-comune` (`gpu_i14.rs` r. 19438-19475, `49ad128`): toate pe zonele și tabelele planului,
// A0 … A(n-2) pe zona lor de lot (`micro_plan_513`), iar A0 scrie în `g` (nu în `acc`: `if j == 0 && !shared_on`).
// `acc = g` (copia motorului de copiere) și `adunare:acc` / `adunare:final` sunt împachetate separat de OS: nu intră în listă.
// SIMULARE pe procesor: doar gazda, doar liste de comenzi.

use nvidia_ga104::grad_accum::Accum;

fn da(b: bool) -> &'static str {
    if b { "DA" } else { "NU" }
}

fn plan_of(layers: usize, batch: usize) -> Plan {
    let arch = train::Arch { layers, ..train::M513 };
    let inputs: Vec<u32> = (0..batch as u32 * 512).map(|i| (i * 7919) % 16_384).collect();
    Plan::new_tiles3(arch, batch, 512, &inputs, ARENA)
        .unwrap()
        .with_mm_tile()
        .with_colsum_split()
        .with_fused_back()
        .with_fused_gelu()
        .with_fused_gelu_fwd()
        .with_fused_res_fwd()
        .resident()
        .unwrap()
}

/// Chains A0 … A(n-2) (own batch areas, g = plan.g: the shared zones) and G. Returns (acc, chains, end of the areas A).
fn chains_shared(p: &Plan, n: usize) -> (Accum, Vec<Plan>, u64) {
    let acc = Accum::new(p, n).unwrap();
    let two = p.clone().with_batch_slots().unwrap().slot(1).unwrap();
    let b = two.batch_area();
    let lo = [b.tok, b.tgt, b.seg_tok.off, b.seg_tok.dst, b.seg_tok.rows, b.loss_rows, b.res].into_iter().min().unwrap();
    let bytes = (b.res + 64 - lo).next_multiple_of(256);
    let first = acc.end.next_multiple_of(256);
    let mut out = Vec::new();
    for j in 0..n - 1 {
        let at = first + j as u64 * bytes;
        let m = |x: u64| x - lo + at;
        let mut q = p.clone();
        q.tok = m(b.tok);
        q.tgt = m(b.tgt);
        q.seg_tok = ts::SegVas { off: m(b.seg_tok.off), dst: m(b.seg_tok.dst), rows: m(b.seg_tok.rows), count: q.seg_tok.count };
        q.loss_rows = m(b.loss_rows);
        q.res = m(b.res);
        out.push(q);
    }
    out.push(p.clone());
    (acc, out, first + (n as u64 - 1) * bytes)
}

fn list_of(p: &Plan, n: usize) -> Vec<MixedLaunch> {
    let opt = AdamW::new(&[], 1e-3, 0.9, 0.999, 1e-8, 0.1);
    let l = p.step_mixed_accum(Recipe::AdamW513, &opt, 1, ts::LOSS_SCALE_513, n).unwrap();
    ts::attn_fwd_tc_list(ts::attn0_tc_list(ts::attn_tc_list(l).unwrap()).unwrap()).unwrap()
}

/// One chain: Ok(Step and check's answer) or Err(the packing's refusal).
fn build(c: &Plan, n: usize, after: u64) -> Result<(Step, Result<dz::Scan, Violation>), String> {
    let c2 = c.clone();
    let hook = std::panic::take_hook();
    std::panic::set_hook(Box::new(|_| {}));
    let r = std::panic::catch_unwind(move || step_l(&c2, list_of(&c2, n), after));
    std::panic::set_hook(hook);
    match r {
        Ok(s) => {
            let d = c.dead_zones().unwrap();
            let k = dz::check(&s.zone, ZONE, &s.qmds, &tables(&s), &d, &[O16]);
            Ok((s, k))
        }
        Err(e) => Err(e.downcast_ref::<String>().cloned().unwrap_or_else(|| String::from("?"))),
    }
}

/// The proposed interval check (`R3-COD.md` §2): the window [g, g + len) against every area the step maps.
fn window_free(g: u64, len: u64, mapped: &[(u64, u64, &str)]) -> Result<(), String> {
    for &(a, b, name) in mapped {
        if g < b && a < g + len {
            return Err(format!("fereastra [{g:#x}, {:#x}) atinge {name} [{a:#x}, {b:#x})", g + len));
        }
    }
    Ok(())
}

struct Case {
    name: String,
    accepted: bool,
    all_pass: bool,
    first_refusal: String,
    same_as_far: bool,
    interval: Result<(), String>,
}

fn run_form(layers: usize, batch: usize, n: usize, grid_mib: u64) -> (Vec<Case>, u64, u64, u64) {
    let a = plan_of(layers, batch);
    let far = a.clone().with_dead_zones_out(GUARD).unwrap();
    let (acc, ch_far, end_a) = chains_shared(&far, n);
    let d = far.dead_zones().unwrap();
    let wlen = d.dlogits_bytes + d.dwide_bytes;
    let after = up_mib(end_a);
    println!(
        "E25 forma {layers} x 768, lot {batch}, adunarea pe {n}: arena R-3 [{:#x}, {:#x}), acc [{:#x}, {:#x}) = {:.1} MiB, zonele de lot A pana la {:#x}, fereastra {:.1} MiB, zonele de dupa de la {:#x}",
        far.base, far.base + far.bytes(), acc.acc, acc.end, (acc.end - acc.acc) as f64 / MIB, end_a, wlen as f64 / MIB, after
    );
    // The far-guard chains: the reference (must all pass).
    let mut far_steps = Vec::new();
    for (j, c) in ch_far.iter().enumerate() {
        let (s, k) = build(c, n, after).unwrap_or_else(|e| panic!("departe, lantul {j}: {e}"));
        assert!(k.is_ok(), "departe, lantul {j}: {:?}", k.err().map(|v| v.line()));
        far_steps.push(s);
    }
    println!("E25   fereastra departe ({GUARD:#x}): {} lanturi, check TRECE pe toate, {} QMD-uri pe lant", ch_far.len(), far_steps[0].qmds.len());
    let mapped = |aa: &Accum| {
        vec![
            (far.base, far.base + far.bytes(), "arena"),
            (aa.acc, aa.end, "acc"),
            (aa.end, end_a, "zonele de lot A"),
            (after, after + (2u64 << 30), "zonele de dupa arena (wq, dyx, cst, pmax, f16)"),
        ]
    };
    let old_end = (a.base + a.bytes()).next_multiple_of(256);
    let mut guards: Vec<(String, u64)> = vec![
        (String::from("inceputul lui acc"), acc.acc),
        (String::from("acc + 1 MiB"), acc.acc + (1 << 20)),
        (String::from("capatul arenei vechi (B)"), old_end),
    ];
    let mut off = grid_mib << 20;
    while acc.acc + off < end_a {
        guards.push((format!("grila acc + {} MiB", off >> 20), acc.acc + off));
        off += grid_mib << 20;
    }
    let mut out = Vec::new();
    for (name, g) in guards {
        let interval = window_free(g, wlen, &mapped(&acc));
        let c = match a.clone().with_dead_zones_out(g) {
            Err(e) => Case { name, accepted: false, all_pass: false, first_refusal: format!("with_dead_zones_out: {e:?}"), same_as_far: false, interval },
            Ok(p) => {
                assert_eq!(Accum::new(&p, n).unwrap().acc, acc.acc, "acc la aceeasi adresa");
                let (_, chs, _) = chains_shared(&p, n);
                let mut all = true;
                let mut first = String::new();
                let mut same = true;
                for (j, c) in chs.iter().enumerate() {
                    match build(c, n, after) {
                        Err(e) => {
                            all = false;
                            if first.is_empty() {
                                first = format!("lantul {j}, impachetarea: {e}");
                            }
                            same = false;
                        }
                        Ok((s, k)) => {
                            if let Err(v) = &k {
                                all = false;
                                if first.is_empty() {
                                    first = format!("lantul {j}, check: {}", v.line());
                                }
                            }
                            // C7: word for word as the far-guard chain, except words equal to far-window addresses moved.
                            let f = &far_steps[j];
                            let mv = |x: u64| if x >= GUARD && x < GUARD + wlen { x - GUARD + g } else { x };
                            let cmp = |xa: &[u8], xb: &[u8]| {
                                xa.len() == xb.len()
                                    && xa.chunks(8).zip(xb.chunks(8)).all(|(p, q)| {
                                        p.len() < 8 || {
                                            let x = u64::from_le_bytes(p.try_into().unwrap());
                                            let y = u64::from_le_bytes(q.try_into().unwrap());
                                            x == y || mv(x) == y
                                        }
                                    })
                            };
                            let mut ok = f.qmds == s.qmds && cmp(&f.zone, &s.zone);
                            for ((_, xa), (_, xb)) in tables(f).into_iter().zip(tables(&s)) {
                                ok &= cmp(xa, xb);
                            }
                            same &= ok;
                        }
                    }
                }
                Case { name, accepted: true, all_pass: all, first_refusal: first, same_as_far: same, interval }
            }
        };
        println!(
            "E25   fereastra la {} ({:#x}): primita {} | toate lanturile trec {} | la fel ca departe (afara de adresa ferestrei) {} | verificarea pe intervale: {}{}",
            c.name,
            g,
            da(c.accepted),
            da(c.all_pass),
            da(c.same_as_far),
            match &c.interval { Ok(()) => String::from("PRIMESTE"), Err(e) => format!("REFUZA ({e})") },
            if c.first_refusal.is_empty() { String::new() } else { format!(" | primul refuz: {}", c.first_refusal) }
        );
        out.push(c);
    }
    let far_ok = window_free(GUARD, wlen, &mapped(&acc)).is_ok();
    println!("E25   verificarea pe intervale, fereastra departe: {}", if far_ok { "PRIMESTE" } else { "REFUZA" });
    assert!(far_ok);
    (out, acc.end - acc.acc, wlen, grid_mib)
}

#[test]
fn e25_z5_shared_zones() {
    let (c12, acc12, w12, g12) = run_form(12, 6, 4, 8);
    let (c16, acc16, w16, g16) = run_form(16, 3, 8, 8);
    let quiet = |cs: &[Case], g: u64| cs.iter().filter(|c| c.name.starts_with("grila") && c.accepted && c.all_pass).count() as u64 * g;
    let c1 = c12[0].accepted && c12[0].all_pass;
    let c2 = c12[1].accepted && c12[1].all_pass;
    let c3 = c12[2].accepted && !c12[2].all_pass && c12[2].first_refusal.starts_with("lantul 0, impachetarea");
    let c4 = c16[0].accepted && c16[0].all_pass;
    let (q12, q16) = (quiet(&c12, g12), quiet(&c16, g16));
    let c5 = q12 >= 140 && q16 >= 280;
    let c6 = c12.iter().chain(c16.iter()).filter(|c| c.accepted && c.all_pass).all(|c| c.interval.is_err())
        && c12[..3].iter().chain(c16[..3].iter()).all(|c| c.interval.is_err());
    let c7 = c12.iter().chain(c16.iter()).filter(|c| c.accepted && c.all_pass).all(|c| c.same_as_far);
    println!("E25 locuri tacute pe grila: 12 x 768 ~{q12} MiB (acc {:.0} MiB, fereastra {:.0}); 16 x 768 ~{q16} MiB (acc {:.0} MiB, fereastra {:.0})", acc12 as f64 / MIB, w12 as f64 / MIB, acc16 as f64 / MIB, w16 as f64 / MIB);
    println!("E25 C1 {} | C2 {} | C3 {} | C4 {} | C5 {} | C6 {} | C7 {}", da(c1), da(c2), da(c3), da(c4), da(c5), da(c6), da(c7));
}
