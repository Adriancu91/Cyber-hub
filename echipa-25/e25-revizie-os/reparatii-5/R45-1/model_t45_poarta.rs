// e25-revizie-os T45 (local only, never pushed): the gate of the grown model on the patch phase (OS 2ea6c31,
// gpu_i14.rs r. 16290-16340), today and with R45-1, on the free memory measured at I16 and P626 (7 474 MiB).
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::Plan;
#[test]
fn t45() {
    let free_mib = 7474u64;
    let (bsz, n, k) = (6usize, 128usize, 4usize);
    let w: Vec<u32> = (0..bsz * (n + 1) * k).map(|i| ((i * 7919) % 16384) as u32).collect();
    let guard = nvidia_ga104::mmu::VA_BASE + nvidia_ga104::mmu::VA_SIZE;
    for layers in [12usize, 16] {
        let a = mm::arch(layers);
        let b0 = mm::budget(a, bsz, 4, true).unwrap();
        let p = Plan::new_patches_resident_tiles3(a, bsz, n, k, &w, nvidia_ga104::mmu::VA_BASE).unwrap().with_fused_gelu();
        let full = p.bytes();
        let pd = p.with_dead_zones_out(guard).unwrap();
        let r3 = pd.dead_zones().map_or(0, |d| d.saved());
        let r8 = pd.folded_p_saved();
        // today: the token arena of the budget minus the patch plan's R-3 and R-8
        let mut today = b0.clone();
        today.arena = today.arena.saturating_sub(r3 + r8);
        let f_today = mm::preflight(&today, free_mib);
        // R45-1: the patch plan's own arena
        let mut fixed = b0.clone();
        fixed.arena = pd.bytes();
        let f_fixed = mm::preflight(&fixed, free_mib);
        println!("T45 {} straturi: plan bucati {} MiB, R-3 {} MiB, R-8 {} MiB, dupa {} MiB", layers, full >> 20, r3 >> 20, r8 >> 20, pd.bytes() >> 20);
        println!("T45   azi:    arena {} + acc {} + zone {} = {} MiB -> {} ({:?}); proba porneste: {}; noaptea porneste: {}",
            today.arena >> 20, today.acc >> 20, today.zones >> 20, today.total() >> 20, f_today.word(), f_today, mm::may_start(f_today, true), mm::may_start(f_today, false));
        println!("T45   R45-1:  arena {} + acc {} + zone {} = {} MiB -> {} ({:?}); proba porneste: {}; noaptea porneste: {}",
            fixed.arena >> 20, fixed.acc >> 20, fixed.zones >> 20, fixed.total() >> 20, f_fixed.word(), f_fixed, mm::may_start(f_fixed, true), mm::may_start(f_fixed, false));
    }
    // the free memory at which today's gate would let the night start on the patch phase (margin >= AT_LIMIT_MIB)
    let a = mm::arch(16);
    let p = Plan::new_patches_resident_tiles3(a, bsz, n, k, &w, nvidia_ga104::mmu::VA_BASE).unwrap().with_fused_gelu().with_dead_zones_out(guard).unwrap();
    let mut today = mm::budget(a, bsz, 4, true).unwrap();
    today.arena = today.arena.saturating_sub(p.dead_zones().map_or(0, |d| d.saved()));
    let need = (7000u64..10000).find(|f| mm::may_start(mm::preflight(&today, *f), false)).unwrap();
    println!("T45 azi, noaptea la 16 straturi pe bucati porneste abia cu liber MASURAT >= {} MiB (masurat la I16 / P626: {} MiB)", need, free_mib);
}
