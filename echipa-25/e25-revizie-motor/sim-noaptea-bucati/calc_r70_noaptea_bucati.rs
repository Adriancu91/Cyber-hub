//! R70 (e25-revizie-motor, sesiunea 70; local only, not pushed). CALCUL on the host with the library: the PATCH phase
//! of the night (6 x 128 x K 4, 4 micro-batches): from how many distinct ids a batch's staging passes the night's old
//! spacing (38 400 / 38 912 B rounded to 4 KiB = 40 960 B). Calibrated first on today's MEASURED patch stagings of the
//! 24-layer probe (3 x 128 x K 4, report ciclu-auto-20261230-0050 rows 283-294). Nothing runs on the board.
use nvidia_ga104::batch_ram;
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::Plan;

const VA: u64 = nvidia_ga104::mmu::VA_BASE;
const ARENA: u64 = VA + (1 << 30);

fn windows(c: usize, b: usize, n: usize, k: usize) -> Vec<u32> {
    let mut w = vec![0u32; b * (n + 1) * k];
    for t in 0..b {
        for i in 0..n * k {
            w[t * (n + 1) * k + i] = ((t * n * k + i) % c) as u32;
        }
    }
    w
}

fn plan(layers: usize, b: usize) -> Plan {
    Plan::new_patches_resident_tiles3(mm::arch(layers), b, 128, 4, &windows(700, b, 128, 4), ARENA)
        .unwrap()
        .with_colsum_split()
        .with_fused_back()
        .with_fused_gelu()
        .with_fused_gelu_fwd()
        .with_fused_res_fwd()
}

fn st(p: &Plan, c: usize) -> (u64, u64) {
    let b = p.batch;
    let w = windows(c, b, 128, 4);
    let v = batch_ram::via_ram_patches(&p.rebatch_patches(&w).unwrap(), &w, 0).unwrap();
    (v.staging.len() as u64, (v.loss_at.0 + v.loss_at.1) as u64)
}

#[test]
fn r70() {
    let p24 = plan(24, 3);
    // MEASURED today (distinct = dst length, staging, loss end)
    let seen = [(544, 18944, 18688), (746, 20480, 20224), (786, 20992, 20736), (425, 17920, 17664), (820, 20992, 20736), (721, 20480, 20224), (483, 18432, 18176), (447, 17920, 17664)];
    let mut ok = 0;
    for (c, s, e) in seen {
        let g = st(&p24, c);
        println!("calibrare 24 x 768 3 x 128: {c} -> {:?} (MASURAT {s} / {e})", g);
        if g == (s, e) { ok += 1; }
    }
    println!("calibrare: {ok} / {}", seen.len());
    println!("staging_len_max 24 x 768 3 x 128 = {}", batch_ram::staging_len_max(&p24).unwrap());
    for layers in [12usize, 16] {
        let p = plan(layers, 6);
        let t: Vec<(usize, u64, u64)> = (1..=6 * 128 * 4).map(|c| { let (s, e) = st(&p, c); (c, s, e) }).collect();
        for need in [38_400u64, 38_912] {
            let cs: Vec<usize> = t.iter().filter(|r| r.1 == need).map(|r| r.0).collect();
            println!("{layers} straturi 6 x 128: tranzitul {need} B la {:?}...{:?} distincte", cs.first(), cs.last());
        }
        let old = 40_960u64;
        let over = t.iter().find(|r| r.2 > old).map(|r| (r.0, r.1, r.2));
        let over_s = t.iter().find(|r| r.1 > old).map(|r| (r.0, r.1, r.2));
        let max = batch_ram::staging_len_max(&p).unwrap();
        println!("{layers} straturi 6 x 128: spatiul vechi {old}: capatul pierderilor peste el de la {over:?}; tranzitul peste el de la {over_s:?}; staging_len_max {max} -> spatiul nou {}", max.next_multiple_of(4096));
    }
}
