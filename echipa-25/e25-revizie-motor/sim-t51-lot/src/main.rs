// e25-revizie-motor, 2026-12-28: a doua citire a T51-1. Aceeasi constructie ca verificarea lotului din OS
// `gpu_i14.rs` r. 15566-15576 (pe `854e4dda`): plan cu lot zero, tiles3 + mm_tile + colsum_split, `resident()`,
// apoi arena rotunjita la pagina. Plus: cat RAM cere pe gazda (numarator de alocari) si cat lipseste fata de
// arena pe care rularea o mapeaza de fapt (zona acc a adunarii pe 4 micro-loturi = greutatile x 4 octeti).
use std::alloc::{GlobalAlloc, Layout, System};
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};
use gpu_compute::train::Recipe;
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::{self as ts, Plan};
use nvidia_ga104::mmu::VA_BASE;

struct Count;
static NOW: AtomicUsize = AtomicUsize::new(0);
static PEAK: AtomicUsize = AtomicUsize::new(0);
unsafe impl GlobalAlloc for Count {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 { let n = NOW.fetch_add(l.size(), SeqCst) + l.size(); PEAK.fetch_max(n, SeqCst); System.alloc(l) }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) { NOW.fetch_sub(l.size(), SeqCst); System.dealloc(p, l) }
    unsafe fn realloc(&self, p: *mut u8, l: Layout, new: usize) -> *mut u8 {
        if new > l.size() { let n = NOW.fetch_add(new - l.size(), SeqCst) + new - l.size(); PEAK.fetch_max(n, SeqCst); } else { NOW.fetch_sub(l.size() - new, SeqCst); }
        System.realloc(p, l, new)
    }
}
#[global_allocator]
static A: Count = Count;
const PAGE: u64 = 4096;

fn main() {
    for layers in [12usize, 16] {
        let a = mm::arch(layers);
        // greutatile, din rapoartele placii: 12 straturi `ciclu-auto-20261227-2354.txt`, 16 straturi `ciclu-auto-20261228-0350.txt`
        let weights: u64 = if layers == 12 { 98_032_128 } else { 126_383_616 };
        for tl in [128usize, 512] {
            let b = 6usize;
            let base = NOW.load(SeqCst);
            PEAK.store(base, SeqCst);
            let (arena, zone, n) = {
                let x = vec![0u32; b * tl];
                let pl = Plan::new_tiles3(a, b, tl, &x, VA_BASE).unwrap().with_mm_tile().with_colsum_split();
                let r = pl.resident().unwrap();
                let n = r.launches_per_step(Recipe::AdamW513);
                (r.bytes().next_multiple_of(PAGE), (n as u64 * ts::SLOT_TC.max(ts::SLOT)).next_multiple_of(PAGE), n)
            };
            let left = NOW.load(SeqCst) - base;
            let acc = weights * 4;
            if layers == 16 && tl == 128 { extra32(a); }
            println!("{} straturi, lot 6 x {}: verificarea ar scrie arena {} MiB, zona {} KiB ({} lansari); + acc {} MiB = {} MiB; RAM pe gazda: varf {:.2} MiB, dupa {} o",
                layers, tl, arena >> 20, zone >> 10, n, acc >> 20, (arena + acc) >> 20, (PEAK.load(SeqCst) - base) as f64 / 1048576.0, left);
        }
    }
}

// Cazul reteta de 16 straturi + `--mareste-16` (refuzat de marire, OS r. 15779-15781, dar DUPA verificarea lotului):
// cu reparatia T51-1 verificarea ar planifica 32 de straturi (a.layers * 2). Ce ar scrie?
fn extra32(a16: gpu_compute::train::Arch) {
    let a = gpu_compute::train::Arch { layers: 32, ..a16 };
    let x = vec![0u32; 6 * 128];
    let r = Plan::new_tiles3(a, 6, 128, &x, VA_BASE).map(|p| p.with_mm_tile().with_colsum_split()).and_then(|p| p.resident());
    match r {
        Ok(r) => println!("32 straturi (reteta 16 + --mareste-16, cu T51-1), lot 6 x 128: arena {} MiB -> {} 7474 MiB", r.bytes().next_multiple_of(PAGE) >> 20, if r.bytes().next_multiple_of(PAGE) + (256 << 20) <= 7474u64 << 20 { "incap in" } else { "NU INCAPE in" }),
        Err(e) => println!("32 straturi, lot 6 x 128: planul nu s-a putut face ({:?})", e),
    }
}
