// e25-revizie-motor, 2026-12-28: cat RAM (memoria procesorului) cere poarta P-A (OS `854e4dd`, P6-652)
// cand construieste pe gazda planul de simboluri de dupa trecere. Un numarator de alocari in jurul
// alocatorului sistemului; aceeasi constructie ca in `gpu_i14.rs` r. 16343-16350 (forma placii, 16 x 768).
use std::alloc::{GlobalAlloc, Layout, System};
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::Plan;
use nvidia_ga104::mmu::{VA_BASE, VA_SIZE};

struct Count;
static NOW: AtomicUsize = AtomicUsize::new(0);
static PEAK: AtomicUsize = AtomicUsize::new(0);
static BIGGEST: AtomicUsize = AtomicUsize::new(0);
unsafe impl GlobalAlloc for Count {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        let n = NOW.fetch_add(l.size(), SeqCst) + l.size();
        PEAK.fetch_max(n, SeqCst);
        BIGGEST.fetch_max(l.size(), SeqCst);
        System.alloc(l)
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) { NOW.fetch_sub(l.size(), SeqCst); System.dealloc(p, l) }
    unsafe fn realloc(&self, p: *mut u8, l: Layout, new: usize) -> *mut u8 {
        if new > l.size() { let n = NOW.fetch_add(new - l.size(), SeqCst) + new - l.size(); PEAK.fetch_max(n, SeqCst); } else { NOW.fetch_sub(l.size() - new, SeqCst); }
        BIGGEST.fetch_max(new, SeqCst);
        System.realloc(p, l, new)
    }
}
#[global_allocator]
static A: Count = Count;
const KIB: f64 = 1024.0;
fn mib(x: usize) -> f64 { x as f64 / KIB / KIB }

fn main() {
    let guard = VA_BASE + VA_SIZE;
    for (layers, bsz) in [(16usize, 6usize), (12, 6), (16, 3)] {
        let a = mm::arch(layers);
        for (r3, r8) in [(true, true), (false, false)] {
            let base = NOW.load(SeqCst);
            PEAK.store(base, SeqCst);
            BIGGEST.store(0, SeqCst);
            {
                let zeros = vec![0u32; bsz * a.ctx];
                let first = Plan::new_tiles3(a, bsz, a.ctx, &zeros, VA_BASE).unwrap();
                let after_new = NOW.load(SeqCst) - base;
                let pl = first.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu();
                let pl = if r3 { pl.with_dead_zones_out(guard).unwrap() } else { pl };
                let pl = if r8 { pl.with_folded_p().unwrap() } else { pl };
                let held = NOW.load(SeqCst) - base;
                let (s3, s8) = (pl.dead_zones().map_or(0, |d| d.saved()), pl.folded_p_saved());
                drop(pl);
                let left = NOW.load(SeqCst) - base;
                println!("{} straturi, lot {}, R-3 {} R-8 {}: dupa Plan::new_tiles3 {:.2} MiB; planul gata (tinut) {:.2} MiB; varful {:.2} MiB; cea mai mare alocare {:.2} MiB; dupa drop {} o; (R-3 {:.0} MiB, R-8 {:.0} MiB in VRAM, doar cifre)",
                    layers, bsz, r3, r8, mib(after_new), mib(held), mib(PEAK.load(SeqCst) - base), mib(BIGGEST.load(SeqCst)), left - zeros.len() * 4, s3 as f64 / 1048576.0, s8 as f64 / 1048576.0);
            }
        }
    }
    // planul pe bucati (rularea de acum, R45-1), pentru comparatie: acelasi numarator
    let a = mm::arch(16);
    let (bsz, k) = (6usize, 4usize);
    let tl = a.ctx / k;
    let base = NOW.load(SeqCst);
    PEAK.store(base, SeqCst);
    let z = vec![0u32; bsz * (tl + 1) * k];
    let pl = Plan::new_patches_resident_tiles3(a, bsz, tl, k, &z, VA_BASE).unwrap();
    let pl = pl.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu().with_dead_zones_out(guard).unwrap();
    println!("bucati 16 straturi lot 6 K 4: planul tinut {:.2} MiB (cu x0 {:.2} MiB), varful {:.2} MiB", mib(NOW.load(SeqCst) - base - z.len() * 4), mib(z.len() * 4), mib(PEAK.load(SeqCst) - base));
    drop(pl);
}
