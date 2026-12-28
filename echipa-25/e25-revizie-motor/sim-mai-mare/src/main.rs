// e25-revizie-motor, sesiunea 57, 2026-12-28: C-215 (C) "mai mare". Cat ocupa pe placa fiecare forma, pe ambele faze
// ale noptii, si cat ar tine pasul. Metoda e a Cyber-GPU (T535, `calc_c210_poarta_pe_faze.rs`), largita de noi la alte
// forme; zonele dupa formula din `model_mare.rs` (constantele MASURATE de acolo, copiate aici ca numere, cu sursa).
// Nimic de aici nu ruleaza pe placa: e socoteala pe procesor (CALCUL) si judecata (DEDUS).
use gpu_compute::train::Arch;
use nvidia_ga104::grad_accum::Accum;
use nvidia_ga104::train_step::Plan;
use nvidia_ga104::mmu::VA_BASE;

const KIB: u64 = 1024;
const MIB: u64 = 1 << 20;
const ARENA: u64 = VA_BASE + (1 << 30);
const GUARD: u64 = VA_BASE + (256 << 30); // fereastra de paza a lui R-3, departe de tot (inventata, ca la T535)
const RESERVE: i64 = 256; // DECIZII 25 nov 11:55
const AT_LIMIT: i64 = 512; // C-209

// zonele de dupa arena, MASURATE la #513 lot 6 (model_mare.rs r. 58-72)
const Q8_513_KIB: u64 = 163 * KIB;
const HEAD16_513_KIB: u64 = 28 * KIB;
const CST_FIXED_513_KIB: u64 = 9_830;
const LAUNCH_ZONE_KIB: u64 = 3 * KIB;
const HEAD_DY_PER_SEQ_KIB: u64 = 16 * KIB;
const LAYER_ZONES_PER_SEQ_513_KIB: u64 = 11_530;
const LP_513: u128 = 12 * 768 * 768;
const LE_513: u128 = 12 * 768;

fn scale(kib: u64, num: u128, den: u128) -> u64 { ((kib as u128 * num) / den) as u64 }

fn arch(layers: usize, e: usize) -> Arch { Arch { vocab: 16_384, ctx: 512, n_emb: e, heads: e / 64, layers } }

fn zones(a: &Arch, batch: u64) -> u64 {
    let (l, e) = (a.layers as u128, a.n_emb as u128);
    let lp = l * e * e;
    let le = l * e;
    // la E != 768 capul f16 creste cu vocab x E (model_mare scaleaza cu e / 768)
    (scale(Q8_513_KIB, lp, LP_513) + scale(HEAD16_513_KIB, e, 768) + scale(CST_FIXED_513_KIB, le, LE_513) + LAUNCH_ZONE_KIB
        + batch * (HEAD_DY_PER_SEQ_KIB + scale(LAYER_ZONES_PER_SEQ_513_KIB, le, LE_513))) * KIB
}

fn token_plan(a: Arch, b: usize, mv_ram: bool) -> Result<Plan, String> {
    let x: Vec<u32> = (0..b as u32 * 512).map(|i| (i * 7919) % 16_384).collect();
    let p = if mv_ram { Plan::new_tiles3_mv_ram(a, b, 512, &x, ARENA) } else { Plan::new_tiles3(a, b, 512, &x, ARENA) };
    let p = p.map_err(|e| format!("{e:?}"))?;
    Ok(p.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu().with_fused_gelu_fwd().with_fused_res_fwd())
}

fn patch_plan(a: Arch, b: usize) -> Result<Plan, String> {
    let w: Vec<u32> = (0..b * 129 * 4).map(|i| ((i * 7919) % 16_384) as u32).collect();
    let p = Plan::new_patches_resident_tiles3(a, b, 128, 4, &w, ARENA).map_err(|e| format!("{e:?}"))?;
    Ok(p.with_colsum_split().with_fused_back().with_fused_gelu().with_fused_gelu_fwd().with_fused_res_fwd())
}

struct Need { tok: u64, pat: u64, acc: u64, params: usize, tok_mv_ram: Option<u64> }

// tok = ce tine faza pe simboluri (arena dupa R-8 + R-3, + acc + zone; zonele comune, deci fara copii)
// pat = ce tine faza pe bucati (arena dupa R-3, + acc + zone), ca poarta R45-1 / P-A
fn need(a: Arch, b: usize, n: usize) -> Result<Need, String> {
    let t = token_plan(a, b, false)?;
    let params = t.n_params;
    let acc = Accum::new(&t, n).map_err(|e| format!("{e:?}"))?.extra_bytes();
    let saved = t.clone().with_folded_p().map_err(|e| format!("{e:?}"))?.with_dead_zones_out(GUARD).map_err(|e| format!("{e:?}"))?;
    let z = zones(&a, b as u64);
    let tok = saved.bytes() + acc + z;
    let p = patch_plan(a, b)?;
    let pr3 = p.with_dead_zones_out(GUARD).map_err(|e| format!("{e:?}"))?;
    let pat = pr3.bytes() + acc + z;
    // M-1 (starea AdamW in RAM-ul gazdei), doar pe faza pe simboluri; daca planul nu primeste economiile, None
    let tok_mv_ram = token_plan(a, b, true).ok().and_then(|m| {
        let acc_r = Accum::new_ram(&m, n).ok()?.extra_bytes();
        let s = m.with_folded_p().ok()?.with_dead_zones_out(GUARD).ok()?;
        Some(s.bytes() + acc_r + z)
    });
    Ok(Need { tok, pat, acc, params, tok_mv_ram })
}

fn verdict(free: i64, bytes: u64) -> (i64, &'static str) {
    let m = free - RESERVE - bytes.div_ceil(MIB) as i64;
    (m, if m < 0 { "NU INCAPE" } else if m < AT_LIMIT { "LA LIMITA" } else { "INCAPE" })
}

// ---- pasul (DEDUS): faza pe simboluri dupa step_us din model_mare.rs (noaptea 7 scalata cu aritmetica),
// generalizat la E; faza pe bucati dupa cele doua masuratori (12 L: 91,442 ms, P626 1320; 16 L: 116,084 ms, A4 0350).
const STEP_513_US: f64 = 273_295.0;
const STEP_FIXED_513_US: f64 = 5_525.0 + 1_624.0 + 173.0;
const CHAIN_FIXED_US: f64 = 11_170.0;
const CHAIN_PER_SEQ_US: f64 = 9_880.0;
const COPY_BYTES_PER_US: f64 = 400_000.0;
fn params_f(a: &Arch) -> f64 { let e = a.n_emb as f64; a.layers as f64 * (12.0 * e * e + 13.0 * e) + (a.vocab as f64 + a.ctx as f64) * e + 2.0 * e }
fn flops_tok(a: &Arch) -> f64 { let e = a.n_emb as f64; 6.0 * (a.layers as f64 * 12.0 * e * e + a.vocab as f64 * e) + 12.0 * a.layers as f64 * a.ctx as f64 * e }
fn step_tok_ms(a: &Arch, b: usize, n: usize, acc: u64) -> f64 {
    let m = arch(12, 768);
    let fixed = STEP_FIXED_513_US * params_f(a) / params_f(&m);
    let whole = fixed + (STEP_513_US - STEP_FIXED_513_US) * flops_tok(a) / flops_tok(&m);
    let chain = (CHAIN_FIXED_US + CHAIN_PER_SEQ_US * b as f64) / (CHAIN_FIXED_US + CHAIN_PER_SEQ_US * 6.0);
    let rest = (whole - fixed) * chain * n as f64 / 4.0;
    (fixed + rest + 2.0 * acc as f64 / COPY_BYTES_PER_US) / 1e3
}
// pe bucati: linia prin cele doua masuratori, la E 768: 17,33 + 6,1605 ms pe strat. La E 1024: banda [la fel, partea pe strat x (E/768)^2]
fn step_pat_ms(a: &Arch) -> (f64, f64) {
    let per_layer = (116.084 - 91.442) / 4.0;
    let base = 91.442 - 12.0 * per_layer;
    let k = (a.n_emb as f64 / 768.0).powi(2);
    (base + per_layer * a.layers as f64, base + per_layer * a.layers as f64 * k)
}

fn main() {
    // liberul inaintea arenei: 8 GB MASURAT; 24 / 48 GB DEDUS = memoria - (8192 - 7474) - heap-ul GSP in plus (CALCUL Cyber-GPU: 127 -> 129 -> 131 MiB)
    let boards: [(&str, i64); 3] = [("8 GB (3070 Ti, MASURAT)", 7_474), ("24 GB (DEDUS)", 24_576 - 718 - 2), ("48 GB (DEDUS)", 49_152 - 718 - 4)];
    let shapes: [(usize, usize); 10] = [(12, 768), (16, 768), (20, 768), (24, 768), (28, 768), (32, 768), (16, 1024), (20, 1024), (24, 1024), (32, 1024)];
    let lots: [(usize, usize); 3] = [(6, 4), (3, 8), (12, 2)];
    println!("liberul: {:?}", boards.iter().map(|b| b.1).collect::<Vec<_>>());
    for (l, e) in shapes {
        let a = arch(l, e);
        for (b, n) in lots {
            match need(a, b, n) {
                Err(why) => println!("{l} x {e}, {b} x {n}: planul nu s-a putut face ({why})"),
                Ok(nd) => {
                    let (tp_lo, tp_hi) = step_pat_ms(&a);
                    let ts = step_tok_ms(&a, b, n, nd.acc);
                    // noaptea de azi: ceasul retetei 7.296 s pe bucati + 10.944 s pe simboluri (reteta Kronos, A3 r. 4498)
                    let tp = (tp_lo + tp_hi) / 2.0;
                    let steps = 7_296e3 / tp + 10_944e3 / ts;
                    // M-1: m si v urca si coboara la fiecare pas (model_mare::step_us_state, viteze MASURATE 12,4 / 13,5 GB/s)
                    let p8 = nd.params as f64 * 8.0;
                    let ts_m1 = ts + p8 / 12_400.0 / 1e3 + p8 / 13_500.0 / 1e3;
                    let sps = 12_288.0 / (ts / 1e3);
                    let mut s = format!("{l} x {e}, {b} x {n}: {:.1} M greutati; simboluri {} MiB, bucati {} MiB (acc {}), M-1 simboluri {}; pas simboluri ~{ts:.0} ms, bucati ~{tp_lo:.0}{} ms; noaptea ~{:.0} pasi = {:.0} M simboluri; pe simboluri {sps:.0} simb/s; M-1 pasul ~{ts_m1:.0} ms",
                        nd.params as f64 / 1e6, nd.tok.div_ceil(MIB), nd.pat.div_ceil(MIB), nd.acc / MIB,
                        nd.tok_mv_ram.map(|x| format!("{} MiB", x.div_ceil(MIB))).unwrap_or("-".into()),
                        if e != 768 { format!("..{tp_hi:.0}") } else { String::new() }, steps, steps * 12_288.0 / 1e6);
                    // placa urmatoare (DEDUS): pasul pe simboluri impartit la raportul SM-urilor (sus) si al benzii (jos);
                    // pe bucati doar partea placii (~24 %, A3) se scurteaza. SM si banda: raspuns_C-210_placa_noua.md (Cyber-GPU 534)
                    for (nm, smr, bwr) in [("3090", 82.0 / 48.0, 936.0 / 608.0), ("A5000", 64.0 / 48.0, 768.0 / 608.0), ("A6000", 84.0 / 48.0, 768.0 / 608.0)] {
                        let (fast, slow) = (ts / f64::max(smr, bwr), ts / f64::min(smr, bwr));
                        let pf = tp * (0.76 + 0.24 / f64::max(smr, bwr));
                        let ps = tp * (0.76 + 0.24 / f64::min(smr, bwr));
                        let st_fast = 7_296e3 / pf + 10_944e3 / fast;
                        let st_slow = 7_296e3 / ps + 10_944e3 / slow;
                        s += &format!("\n    pe {nm}: simboluri ~{fast:.0}..{slow:.0} ms, bucati ~{pf:.0}..{ps:.0} ms, noaptea ~{st_slow:.0}..{st_fast:.0} pasi");
                    }
                    for (name, free) in boards {
                        let (mt, wt) = verdict(free, nd.tok);
                        let (mp, wp) = verdict(free, nd.pat);
                        s += &format!("\n    {name}: simboluri {wt} ({mt:+}), bucati {wp} ({mp:+})");
                        if let Some(x) = nd.tok_mv_ram { let (mm, wm) = verdict(free, x); s += &format!(", M-1 simboluri {wm} ({mm:+})"); }
                    }
                    println!("{s}");
                }
            }
        }
    }
}
