// e25-revizie-motor, sesiunea 21 (2026-12-25): `dead_zones::check` pe cele 4 lanțuri ale adunării pe 4, la forma nopții. Cod scris de noi.
// Se lipește la capătul lui `crates/nvidia-ga104/tests/calc_c210_r3_zone_moarte.rs` (Cyber-GPU `d52979c`), după o singură schimbare locală
// în acel fișier: `step` își ia lista dintr-o funcție nouă `step_l(plan, list, after)` (corpul neschimbat; `step` o cheamă cu
// `step_mixed`). Rulare: `cargo test -p nvidia-ga104 --test calc_c210_r3_zone_moarte e25_ -- --nocapture`. Nu se trimite în depozitul lor.
// Lanțurile, ca OS-ul (`gpu_i14.rs` r. 19452-19475, `49ad128`): A0 pe zona de lot A0 cu g = acc, A1 / A2 pe zonele lor de lot, G pe plan;
// fiecare cu `step_mixed_accum(…, S, 4)` și cu tot lanțul de împachetare al lui T517. SIMULARE pe procesor: doar gazda, doar liste.

use nvidia_ga104::grad_accum::Accum;

const N: usize = 4;

/// The plan of chain `j` (0 … N-2 = A0 … A2, N-1 = G), as the OS builds it (`micro_plan_513`, `pa.g = acc.acc` for A0).
fn e25_chains(p: &Plan) -> (Accum, Vec<Plan>, u64) {
    let acc = Accum::new(p, N).unwrap();
    let two = p.clone().with_batch_slots().unwrap().slot(1).unwrap();
    let b = two.batch_area();
    let lo = [b.tok, b.tgt, b.seg_tok.off, b.seg_tok.dst, b.seg_tok.rows, b.loss_rows, b.res].into_iter().min().unwrap();
    let bytes = (b.res + 64 - lo).next_multiple_of(256);
    let first = acc.end.next_multiple_of(256);
    let mut out = Vec::new();
    for j in 0..N - 1 {
        let at = first + j as u64 * bytes;
        let m = |x: u64| x - lo + at;
        let mut q = p.clone();
        q.tok = m(b.tok);
        q.tgt = m(b.tgt);
        q.seg_tok = ts::SegVas { off: m(b.seg_tok.off), dst: m(b.seg_tok.dst), rows: m(b.seg_tok.rows), count: q.seg_tok.count };
        q.loss_rows = m(b.loss_rows);
        q.res = m(b.res);
        if j == 0 {
            q.g = acc.acc;
        }
        out.push(q);
    }
    out.push(p.clone());
    (acc, out, first + (N as u64 - 1) * bytes)
}

fn e25_list(p: &Plan) -> Vec<MixedLaunch> {
    let opt = AdamW::new(&[], 1e-3, 0.9, 0.999, 1e-8, 0.1);
    let l = p.step_mixed_accum(Recipe::AdamW513, &opt, 1, ts::LOSS_SCALE_513, N).unwrap();
    ts::attn_fwd_tc_list(ts::attn0_tc_list(ts::attn_tc_list(l).unwrap()).unwrap()).unwrap()
}

/// Per chain: Ok(check's answer), or Err(the packing's own refusal, word for word: the chain could not be built).
fn e25_check_all(p: &Plan, after: u64, what: &str) -> Vec<Result<Result<dz::Scan, Violation>, String>> {
    let d = p.dead_zones().unwrap();
    let (_, chains, _) = e25_chains(p);
    let mut out = Vec::new();
    for (j, c) in chains.iter().enumerate() {
        let name = if j == N - 1 { String::from("G") } else { format!("A{j}") };
        let c2 = c.clone();
        let built = std::panic::catch_unwind(move || step_l(&c2, e25_list(&c2), after));
        let s = match built {
            Ok(s) => s,
            Err(e) => {
                let msg = e.downcast_ref::<String>().cloned().unwrap_or_else(|| String::from("?"));
                println!("E25 {what} lantul {name}: LANTUL NU SE FACE (impachetarea refuza): {msg}");
                out.push(Err(msg));
                continue;
            }
        };
        let r = dz::check(&s.zone, ZONE, &s.qmds, &tables(&s), &d, &[O16]);
        println!("E25 {what} lantul {name}: {} QMD-uri; check: {}", s.qmds.len(), match &r { Ok(x) => format!("TRECE {x:?}"), Err(v) => v.line() });
        out.push(Ok(r));
    }
    out
}

#[test]
fn e25_accum4_chains_checked() {
    let a = plan_513().resident().unwrap();
    let b = a.clone().with_dead_zones_out(GUARD).unwrap();
    let (acc_a, ch_a, end_a) = e25_chains(&a);
    let (acc_b, ch_b, end_b) = e25_chains(&b);
    println!("E25 arena azi [{:#x}, {:#x}), acc {:#x}, capatul loturilor A {:#x}", a.base, a.base + a.bytes(), acc_a.acc, end_a);
    println!("E25 arena R-3 [{:#x}, {:#x}), acc {:#x}, capatul loturilor A {:#x}; acc coboara cu {} MiB", b.base, b.base + b.bytes(), acc_b.acc, end_b, (acc_a.acc - acc_b.acc) >> 20);
    // The zones after the arena at one address for both (as T517), above both ends.
    let after = up_mib(end_a.max(end_b));
    // A1, A2, A3
    let rs = e25_check_all(&b, after, "R-3");
    let a1 = rs.iter().all(|r| matches!(r, Ok(Ok(_))));
    let a2 = rs.iter().all(|r| matches!(r, Ok(Ok(s)) if s.quiet == 1));
    let a3 = rs.iter().all(|r| matches!(r, Ok(Ok(s)) if s.qmds == 487));
    // A4: chain by chain, today's list vs R-3's: equal words, or today's word moved (arena by T517's map, acc + areas A by the drop).
    let m = Map::of(&a, &b);
    let drop = acc_a.acc - acc_b.acc;
    let mv = |x: u64| if x >= acc_a.acc && x < end_a { x - drop } else { m.map(x) };
    let mut a4 = true;
    for j in 0..N {
        let (sa, sb) = (step_l(&ch_a[j], e25_list(&ch_a[j]), after), step_l(&ch_b[j], e25_list(&ch_b[j]), after));
        let mut into = Vec::new();
        let mut bad = 0usize;
        let same_q = sa.qmds == sb.qmds;
        let mut cmp = |xa: &[u8], xb: &[u8], into: &mut Vec<usize>, tab: bool| {
            let mut i = 0;
            while i + 8 <= xa.len().min(xb.len()) {
                let x = u64::from_le_bytes(xa[i..i + 8].try_into().unwrap());
                let y = u64::from_le_bytes(xb[i..i + 8].try_into().unwrap());
                if x != y {
                    if mv(x) != y {
                        bad += 1;
                    } else if y >= m.guard && y < m.guard + m.ld + m.lw {
                        into.push(if tab { usize::MAX } else { i });
                    }
                }
                i += 8;
            }
        };
        cmp(&sa.zone, &sb.zone, &mut into, false);
        for ((_, xa), (_, xb)) in tables(&sa).into_iter().zip(tables(&sb)) {
            cmp(xa, xb, &mut into, true);
        }
        let ok = same_q && sa.zone.len() == sb.zone.len() && bad == 0 && into.len() == 2 && !into.contains(&usize::MAX);
        println!("E25 A4 lantul {j}: aceleasi QMD-uri {same_q}; cuvinte care nu sunt mutarea: {bad}; in fereastra: {into:?} -> {}", da(ok));
        a4 &= ok;
    }
    // A5 … A8: the guard window at the start of acc, then at the start of area A0 (both after the R-3 arena).
    let mut z5 = Vec::new();
    // B (session 20): the window at the end of today's arena (the plan before R-3) = inside acc of the R-3 plan, past its start.
    let old_end = (a.base + a.bytes()).next_multiple_of(256);
    for (name, guard) in [("inceputul lui acc", acc_b.acc), ("inceputul zonei de lot A0", acc_b.end.next_multiple_of(256)), ("capatul arenei vechi (B)", old_end)] {
        match a.clone().with_dead_zones_out(guard) {
            Err(e) => {
                println!("E25 Z-5 fereastra la {name} ({guard:#x}): REFUZATA de with_dead_zones_out ({e:?})");
                z5.push((false, false, false));
            }
            Ok(c) => {
                assert_eq!(Accum::new(&c, N).unwrap().acc, acc_b.acc, "acc la aceeasi adresa");
                println!("E25 Z-5 fereastra la {name} ({guard:#x}): PRIMITA de with_dead_zones_out");
                let r = e25_check_all(&c, after, name);
                // "refused" = by check or by the packing itself (both before step 1, both visible); "passes" = check says yes.
                z5.push((true, !matches!(r[0], Ok(Ok(_))), matches!(r[N - 1], Ok(Ok(_)))));
            }
        }
    }
    let (a5, a6, a7) = z5[0];
    let a8 = z5[1] == (true, true, true);
    println!("E25 cazul B (in acc, dupa inceputul lui): primita {}, A0 refuzat {}, G trece {}", da(z5[2].0), da(z5[2].1), da(z5[2].2));
    println!(
        "E25 A1 {} | A2 {} | A3 {} | A4 {} | A5 {} | A6 {} | A7 {} | A8 {}",
        da(a1), da(a2), da(a3), da(a4), da(a5), da(a6), da(a7), da(a8)
    );
}
