// e25-revizie-os, trecerea 50: the P-A gate's arithmetic (wip/P6-652) redone on the host from the library alone.
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::Plan;
use nvidia_ga104::mmu::{VA_BASE, VA_SIZE};
const MIB: u64 = 1 << 20;
fn margin(f: mm::Fit) -> i64 { match f { mm::Fit::Fits { margin_mib } | mm::Fit::AtLimit { margin_mib } => margin_mib, mm::Fit::NoFit { missing_mib } => -missing_mib } }
fn word(f: mm::Fit) -> &'static str { match f { mm::Fit::Fits{..} => "INCAPE", mm::Fit::AtLimit{..} => "LA LIMITA", mm::Fit::NoFit{..} => "NU INCAPE" } }
fn main() {
    let (layers, bsz, n, free) = (16usize, 6usize, 4usize, mm::VRAM_FREE_MEASURED_MIB);
    let a = mm::arch(layers);
    let guard = VA_BASE + VA_SIZE;
    for (r3_on, r8_on) in [(true, true), (true, false), (false, true), (false, false)] {
        let z = vec![0u32; bsz * a.ctx];
        let pl = Plan::new_tiles3(a, bsz, a.ctx, &z, VA_BASE).unwrap();
        let b0 = pl.bytes();
        let pl = pl.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu();
        let b1 = pl.bytes();
        let pl = if r3_on { pl.with_dead_zones_out(guard).unwrap() } else { pl };
        let pl = if r8_on { pl.with_folded_p().unwrap() } else { pl };
        let (r3, r8) = (pl.dead_zones().map_or(0, |d| d.saved()), pl.folded_p_saved());
        let mut bt = mm::budget(a, bsz, n, true).unwrap();
        let before = bt.arena;
        bt.arena = bt.arena.saturating_sub(r3 + r8);
        let f = mm::preflight(&bt, free);
        println!("simboluri R-3 {} R-8 {}: plan {} MiB (dupa rescrieri {} MiB, real dupa R-3/R-8 {} MiB); budget arena {} MiB - R-3 {:.1} - R-8 {:.1} = {} MiB, total {} MiB -> {} marja {} ; may_start(noapte)={}",
            r3_on, r8_on, b0 / MIB, b1 / MIB, pl.bytes() / MIB, before / MIB, r3 as f64 / MIB as f64, r8 as f64 / MIB as f64, bt.arena / MIB, bt.total() / MIB, word(f), margin(f), mm::may_start(f, false));
    }
    // the patch phase (R45-1): arena = the patch plan's bytes, T = 128, K = 4, R-3 on
    let k = 4usize;
    let tl = a.ctx / k;
    let z = vec![0u32; bsz * (tl + 1) * k];
    let pl = Plan::new_patches_resident_tiles3(a, bsz, tl, k, &z, VA_BASE).unwrap();
    let pl = pl.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu();
    let pl = pl.with_dead_zones_out(guard).unwrap();
    let mut b = mm::budget(a, bsz, n, true).unwrap();
    b.arena = pl.bytes();
    let f = mm::preflight(&b, free);
    println!("bucati: arena {} MiB, total {} MiB -> {} marja {}", b.arena / MIB, b.total() / MIB, word(f), margin(f));
}
