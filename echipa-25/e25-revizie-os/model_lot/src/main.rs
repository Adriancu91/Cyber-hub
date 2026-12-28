// e25-revizie-os, trecerea 51: the arena the batch check counts (`gpu_i14.rs` r. 15559-15600, `need(6)`), redone on the
// host from the library alone (Cyber-GPU 367721c, the OS's pinned version): Plan::new_tiles3 + mm_tile + colsum_split,
// resident(), bytes(); the launch zone and the 256 MiB reserve against the largest free piece (7 474 MiB, measured).
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::Plan;
use gpu_compute::train::Recipe;
use nvidia_ga104::mmu::VA_BASE;
const MIB: u64 = 1 << 20;
const PAGE: u64 = 1 << 16;
fn main() {
    let m513 = gpu_compute::train::M513;
    let a12 = mm::arch(12);
    println!("mm::arch(12) == train::M513: {}", format!("{:?}", a12) == format!("{:?}", m513));
    for layers in [12usize, 16] {
        let a = mm::arch(layers);
        for tl in [128usize, 512] {
            let b = 6usize;
            let x = vec![0u32; b * tl];
            for (mt, cs) in [(false, false), (true, false)] {
                let p0 = Plan::new_tiles3(a, b, tl, &x, VA_BASE).unwrap();
                let p0 = if mt { p0.with_mm_tile() } else { p0 };
                let p0 = if cs { p0.with_colsum_split() } else { p0 };
                println!("   (varianta mm_tile {} colsum {}: arena {} MiB)", mt, cs, p0.resident().unwrap().bytes().next_multiple_of(PAGE) / MIB);
            }
            let pl = Plan::new_tiles3(a, b, tl, &x, VA_BASE).unwrap().with_mm_tile().with_colsum_split();
            let r = pl.resident().unwrap();
            let n = r.launches_per_step(Recipe::AdamW513);
            let arena = r.bytes().next_multiple_of(PAGE);
            println!("{} straturi, lot 6 x {}: arena {} MiB, lansari pe pas {}, arena + 256 MiB = {} MiB din 7474 -> {}",
                layers, tl, arena / MIB, n, (arena + (256 << 20)) / MIB, if arena + (256 << 20) <= 7474 * MIB { "incap" } else { "NU INCAPE" });
        }
    }
}
