//! e25-drum24, proba pe procesor (SIMULARE / CALCUL pe gazda; nimic pe placa, nimic in depozitul OS).
//! A = lista formelor (pasul 2): codul de AZI fata de codul PROPUS, ambele copii scoase de program din fisierele OS.
//! B = regula probei si locul punctului (pasul 2): o forma mare primita => punctul doar in punct-proba.ck.
//! C = lotul 3 x 8 (pasul 3): verificarea `--lot-513` si poarta `model_mare`, cu biblioteca placii la revizia nucleului
//!     (367721c), pe lantul planului new_tiles3 + mm_tile + colsum_split + fused_back + fused_gelu + R-3 + R-8; liber MASURAT 7 474 MiB.
mod antrenare_reteta;
mod azi;
mod nou;
mod punct;

use gpu_compute::train::{self as train, Arch};
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::{self as ts, Plan};
use gpu_compute::train::Recipe;

const PROBE_MAX: usize = 26_000; // ciclu::TRAIN_513_STEPS_NO_CKPT_MAX (valoarea de pe placa a TRAIN_513_PROBE_MAX)
const FREE_MIB: u64 = 7_474; // MASURAT (model_mare::VRAM_FREE_MEASURED_MIB)
const PAGE: u64 = 4096;
const ARENA_RESERVE: u64 = 256 << 20;
const DEAD_GUARD_513: u64 = nvidia_ga104::mmu::VA_BASE + nvidia_ga104::mmu::VA_SIZE;

fn json(opts: &str) -> String {
    format!("{{\"reteta\": 0, \"comanda_windows\": \"python laborator_date.py --reteta 0 {}\"}}", opts)
}

/// The one rule of the probe, as written in gpu_i14.rs (r. 16422, 18519 and, in the diff, `probe_row`).
fn probe_row(long: bool, steps_ask: usize) -> bool {
    long && steps_ask <= PROBE_MAX
}

fn mib(b: u64) -> u64 {
    b >> 20
}

fn main() {
    let base = train::M513;
    let mut bad = 0usize;
    let mut check = |name: &str, ok: bool| {
        println!("  [{}] {}", if ok { "DA" } else { "NU" }, name);
        if !ok {
            bad += 1;
        }
    };

    println!("== A. Lista formelor: azi fata de propus (E 768, 12 capete, context 512) ==");
    println!("  straturi | azi            | propus, rand obisnuit | propus, rand-proba");
    let mut same_plain = true;
    for l in [1usize, 8, 12, 16, 20, 24, 28, 32] {
        let j = json(&format!("--straturi {}", l));
        let a0 = azi::recipe_arch_513(&j, &base).map(|a| a.layers);
        let n0 = nou::recipe_arch_513(&j, &base, false).map(|a| a.layers);
        let n1 = nou::recipe_arch_513(&j, &base, true).map(|a| a.layers);
        same_plain &= a0 == n0;
        let w = |r: &Result<usize, String>| match r {
            Ok(n) => format!("primit ({})", n),
            Err(_) => String::from("REFUZAT"),
        };
        println!("  {:>8} | {:<14} | {:<21} | {}", l, w(&a0), w(&n0), w(&n1));
    }
    for o in ["--straturi 24 --capete 8", "--straturi 24 --context 256", "--straturi 20 --n-emb 1024", "--capete 8", "--context 256"] {
        let j = json(o);
        let a0 = azi::recipe_arch_513(&j, &base).map(|a| a.layers);
        let n0 = nou::recipe_arch_513(&j, &base, false).map(|a| a.layers);
        let n1 = nou::recipe_arch_513(&j, &base, true).map(|a| a.layers);
        same_plain &= a0 == n0;
        println!("  `{}`: azi {}, propus obisnuit {}, propus proba {}", o, if a0.is_ok() { "primit" } else { "REFUZAT" }, if n0.is_ok() { "primit" } else { "REFUZAT" }, if n1.is_ok() { "primit" } else { "REFUZAT" });
        check(&format!("`{}` refuzat si pe un rand-proba", o), n1.is_err() || !o.contains("straturi"));
    }
    check("A1: pe un rand care NU e proba, raspunsul propus = raspunsul de azi la toate formele (Ok la fel, textul refuzului octet cu octet)", same_plain);
    let l = |n: usize, p: bool| nou::recipe_arch_513(&json(&format!("--straturi {}", n)), &base, p).map(|a| a.layers);
    check("A2: pe un rand-proba 20 si 24 de straturi sunt primite", l(20, true) == Ok(20) && l(24, true) == Ok(24));
    check("A3: pe un rand-proba 12 si 16 raman primite", l(12, true) == Ok(12) && l(16, true) == Ok(16));
    check("A4: 28 si 32 de straturi refuzate si pe un rand-proba", l(28, true).is_err() && l(32, true).is_err());
    check("A5: fara proba 20 si 24 refuzate", l(20, false).is_err() && l(24, false).is_err());
    println!("  textul de azi la 24 de straturi : {}", azi::recipe_arch_513(&json("--straturi 24"), &base).unwrap_err());
    println!("  propus, rand obisnuit, 24       : {}", l(24, false).unwrap_err());
    println!("  propus, rand-proba, 28          : {}", l(28, true).unwrap_err());
    let st = nou::recipe_arch_513_probe_self_test();
    println!("  testul nou din diff: {:?}", st);
    check("A6: testul nou din diff (`recipe_arch_513_probe_self_test`) spune MERGE", st.as_ref().is_ok_and(|s| s.ends_with("MERGE")));

    println!("\n== B. Regula probei si locul punctului (pe placa) ==");
    println!("  pasii randului | proba? | 24 de straturi | punctul scris in");
    let mut only_probe_file = true;
    for (long, steps) in [(false, 0usize), (true, 10), (true, 4_000), (true, 26_000), (true, 26_001), (true, 170_000), (true, 600_000)] {
        let p = probe_row(long, steps);
        let shape = l(24, p);
        let place = punct::ckpt_513_place(true, p).1;
        if shape.is_ok() {
            only_probe_file &= place == punct::CKPT_513_PROBE_PATH && p;
        }
        println!("  {:>14} | {:<6} | {:<14} | {}", if long { format!("{}", steps) } else { String::from("(fara --pasi-513)") }, if p { "da" } else { "nu" }, if shape.is_ok() { "primit" } else { "REFUZAT" }, if shape.is_ok() { place } else { "- (nimic: randul nu ruleaza)" });
    }
    check("B1: de cate ori 24 de straturi e primit, randul e proba si punctul e punct-proba.ck (niciodata punct.ck)", only_probe_file);
    check("B2: la 26 001 de pasi (primul rand care nu mai e proba) 24 de straturi e refuzat", l(24, probe_row(true, 26_001)).is_err());

    println!("\n== C. Lotul 3 x 8 pe forma mare (CALCUL cu biblioteca 367721c; liber MASURAT {} MiB) ==", FREE_MIB);
    println!("  C1. Verificarea `--lot-513` (gpu_i14.rs r. 15574-15585): arena planului + zona lansarilor + rezerva 256 MiB <= liberul");
    println!("      straturi | lot x T   | arena MiB | zona KiB | incape?");
    let mut lot_ok_24 = true;
    for (layers, b, t) in [(16usize, 6usize, 128usize), (16, 6, 512), (20, 6, 512), (20, 3, 128), (20, 3, 512), (24, 6, 512), (24, 3, 128), (24, 3, 512)] {
        let a = Arch { layers, ..base };
        let x = vec![0u32; b * t];
        let r = Plan::new_tiles3(a, b, t, &x, nvidia_ga104::mmu::VA_BASE).map(|p| p.with_mm_tile().with_colsum_split()).and_then(|p| p.resident());
        match r {
            Ok(r) => {
                let n = r.launches_per_step(Recipe::AdamW513);
                let arena = r.bytes().next_multiple_of(PAGE);
                let zone = (n as u64 * ts::SLOT_TC.max(ts::SLOT)).next_multiple_of(PAGE);
                let fits = arena.saturating_add(zone).saturating_add(ARENA_RESERVE) <= FREE_MIB << 20;
                if layers == 24 && b == 3 {
                    lot_ok_24 &= fits;
                }
                println!("      {:>8} | {:>2} x {:<4} | {:>9} | {:>8} | {}", layers, b, t, mib(arena), zone >> 10, if fits { "incap" } else { "NU INCAPE -> azi: revine la lotul vechi 2" });
            }
            Err(e) => println!("      {:>8} | {:>2} x {:<4} | planul nu se face: {:?}", layers, b, t, e),
        }
    }
    check("C1: la 24 x 768 lotul 3 trece verificarea `--lot-513` pe ambele faze (T 128 si T 512)", lot_ok_24);

    println!("  C2. Poarta (gpu_i14.rs r. 16349-16436): model_mare::budget(arch(L), lot, adunari, zone comune) - R-3 - R-8, preflight, may_start");
    println!("      forma, lotul        | budget MiB | R-3 | R-8 | tine MiB | verdictul fazei pe simboluri | porneste ca proba / ca noapte");
    let mut gate = alloc_gate();
    for (layers, b, n) in [(16usize, 6usize, 4usize), (20, 6, 4), (20, 3, 8), (24, 6, 4), (24, 3, 8)] {
        let a = Arch { layers, ..base };
        let x = vec![0u32; b * a.ctx];
        let tok = Plan::new_tiles3(a, b, a.ctx, &x, nvidia_ga104::mmu::VA_BASE)
            .map(|p| p.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu())
            .and_then(|p| p.with_dead_zones_out(DEAD_GUARD_513))
            .and_then(|p| p.with_folded_p());
        let (r3, r8) = match &tok {
            Ok(t) => (t.dead_zones().map_or(0, |d| d.saved()), t.folded_p_saved()),
            Err(e) => {
                println!("      (planul cu R-3 + R-8 nu se face la {} x 768, lot {}: {:?}; economiile luate 0)", layers, b, e);
                (0, 0)
            }
        };
        match mm::budget(mm::arch(layers), b, n, true) {
            Ok(mut bg) => {
                let before = bg.arena;
                bg.arena = bg.arena.saturating_sub(r3 + r8);
                let fit = mm::preflight(&bg, FREE_MIB);
                let says = match fit {
                    mm::Fit::Fits { margin_mib } | mm::Fit::AtLimit { margin_mib } => format!("{} (marja {} MiB)", fit.word(), margin_mib),
                    mm::Fit::NoFit { missing_mib } => format!("{} (lipsesc {} MiB)", fit.word(), missing_mib),
                };
                println!("      {:>2} x 768, {:>2} x {} | {:>10} | {:>3} | {:>3} | {:>8} | {:<28} | {} / {}", layers, b, n, mib(before + bg.acc + bg.zones), mib(r3), mib(r8), mib(bg.total()), says, if mm::may_start(fit, true) { "da" } else { "nu" }, if mm::may_start(fit, false) { "da" } else { "nu" });
                gate.push((layers, b, n, fit));
            }
            Err(e) => println!("      {:>2} x 768, {:>2} x {} | budget refuzat: {:?}", layers, b, n, e),
        }
    }
    println!("  C3. Poarta pe faza pe bucati (R45-1, gpu_i14.rs r. 16364-16371): arena = planul pe bucati (T 128, K 4, R-3 scos), + acc + zonele");
    println!("      forma, lotul        | arena bucati MiB | tine MiB | verdictul fazei pe bucati");
    let mut patch = Vec::new();
    for (layers, b, n) in [(16usize, 6usize, 4usize), (20, 3, 8), (24, 3, 8)] {
        let a = Arch { layers, ..base };
        let x = vec![0u32; b * (a.ctx / 4 + 1) * 4]; // batch x (n + 1) x K windows' symbols, as `build_patches` asks
        let pl = Plan::new_patches_resident_tiles3(a, b, a.ctx / 4, 4, &x, nvidia_ga104::mmu::VA_BASE)
            .map(|p| p.with_mm_tile().with_colsum_split().with_fused_back().with_fused_gelu())
            .and_then(|p| p.with_dead_zones_out(DEAD_GUARD_513));
        match (pl, mm::budget(mm::arch(layers), b, n, true)) {
            (Ok(pl), Ok(mut bg)) => {
                bg.arena = pl.bytes();
                let fit = mm::preflight(&bg, FREE_MIB);
                let mg = match fit {
                    mm::Fit::Fits { margin_mib } | mm::Fit::AtLimit { margin_mib } => margin_mib,
                    mm::Fit::NoFit { missing_mib } => -missing_mib,
                };
                println!("      {:>2} x 768, {:>2} x {} | {:>16} | {:>8} | {} (marja {} MiB)", layers, b, n, mib(bg.arena), mib(bg.total()), fit.word(), mg);
                patch.push((layers, mg));
            }
            (pl, bg) => println!("      {:>2} x 768, {:>2} x {} | nu se face: planul {:?}, budget {:?}", layers, b, n, pl.err(), bg.err()),
        }
    }
    let pm = |l: usize| patch.iter().find(|x| x.0 == l).map_or(i64::MIN, |x| x.1);
    println!("      control: 16 x 768 la 6 x 4 pe bucati da marja {} MiB; raportul placii A4 scrie `INCAPE (marja 3631 MiB)` (MASURAT, dupa MAI-MARE.md par. 2)", pm(16));
    check("C3a: controlul 16 x 768 la 6 x 4 pe bucati cade in 3631 +- 5 MiB", (3626..=3636).contains(&pm(16)));
    check("C3b: planul pe bucati se construieste la 20 si 24 de straturi (lot 3, K 4) si poarta spune INCAPE (marja >= 512)", pm(20) >= 512 && pm(24) >= 512);

    println!("  C4. Lista de ferestre a pachetului (antrenare_mini.rs r. 1313-1315, `window_starts_513`; regula copiata de mana, 2 randuri)");
    let windows_ok = |wb: usize, wacc: usize, numar: usize, per_step: usize| {
        let same = (wb, wacc) == (numar, per_step);
        let split = numar > 0 && per_step > 1 && wb % numar == 0 && wb * wacc == numar * per_step;
        same || split
    };
    for (numar, per) in [(12usize, 2usize), (6, 4), (3, 8), (2, 4), (2, 1), (4, 6)] {
        println!("      ferestre.bin lot 12 x adunare 2, rularea lot {} x {} pe pas: {}", numar, per, if windows_ok(12, 2, numar, per) { "primit" } else { "REFUZAT" });
    }
    check("C4: lista pachetului de azi (lot 12 x adunare 2) e primita la 3 x 8 si refuzata la lotul vechi 2 (x 4 sau x 1)", windows_ok(12, 2, 3, 8) && !windows_ok(12, 2, 2, 4) && !windows_ok(12, 2, 2, 1));

    let m = |l: usize, b: usize, n: usize| gate.iter().find(|g| (g.0, g.1, g.2) == (l, b, n)).map(|g| g.3);
    let margin = |f: Option<mm::Fit>| match f {
        Some(mm::Fit::Fits { margin_mib }) | Some(mm::Fit::AtLimit { margin_mib }) => margin_mib,
        Some(mm::Fit::NoFit { missing_mib }) => -missing_mib,
        None => i64::MIN,
    };
    let c16 = margin(m(16, 6, 4));
    println!("      control: 16 x 768 la 6 x 4 da marja {} MiB; raportul asteptat al noptii spune 1035 +- 40 (LISTA-NOPTII, Cyber-GPU T536)", c16);
    check("C2a: controlul 16 x 768 la 6 x 4 cade in 1035 +- 40 MiB (lantul simplu al probei = lantul noptii, in limita asta)", (995..=1075).contains(&c16));
    check("C2b: 24 x 768 la 3 x 8 e primit de model_mare::budget (biblioteca 367721c, fara schimbare) si poarta spune INCAPE", matches!(m(24, 3, 8), Some(mm::Fit::Fits { .. })));
    check("C2c: 20 x 768 la 3 x 8: poarta spune INCAPE", matches!(m(20, 3, 8), Some(mm::Fit::Fits { .. })));
    check("C2d: 20 si 24 x 768 la 6 x 4: poarta spune NU INCAPE (refuz curat inainte de orice mapare)", matches!(m(20, 6, 4), Some(mm::Fit::NoFit { .. })) && matches!(m(24, 6, 4), Some(mm::Fit::NoFit { .. })));
    check("C2e: 28 de straturi: model_mare::budget refuza (limita bibliotecii ramane 24)", mm::budget(mm::arch(28), 3, 8, true).is_err());

    println!("\n== D. Marirea (pasul 4): harta bibliotecii 367721c (model_mare::grow_map, Spread) ==");
    for (from, to) in [(12usize, 16usize), (16, 24), (12, 24), (16, 20), (12, 20), (20, 24)] {
        match mm::grow_map(from, to, mm::Placement::Spread) {
            Ok(map) => {
                let w: Vec<String> = map.iter().map(|m| match m {
                    Ok(l) => format!("{}", l + 1),
                    Err(b) => format!("nou({})", b + 1),
                }).collect();
                println!("  {:>2} -> {:>2}: {}", from, to, w.join(" "));
            }
            Err(e) => println!("  {:>2} -> {:>2}: REFUZAT de biblioteca: {:?}", from, to, e),
        }
    }
    let os_to = |from: usize| if from == 12 { 16 } else { from * 2 }; // gpu_i14.rs r. 15835 (and r. 15573)
    println!("  tinta scrisa azi in OS (`--mareste-16`): 12 -> {}, 16 -> {}, 2 -> {} (modelul mic din SIMULARE)", os_to(12), os_to(16), os_to(2));
    check("D1: biblioteca stie 16 -> 24 si 12 -> 24 printre (Spread), fara schimbare", mm::grow_map(16, 24, mm::Placement::Spread).is_ok() && mm::grow_map(12, 24, mm::Placement::Spread).is_ok());
    check("D2: OS-ul de azi n-ar da 24 din 16 (tinta scrisa = dublul: 32); pe placa oricum refuza o reteta deja marita", os_to(16) == 32);
    // The first writing of this check expected 16 -> 20 refused too; the library takes it (16 / 4 = 4, exact). Kept as a fact.
    check("D3: 12 -> 20 nu se poate printre (12 / 8 nu e exact); 16 -> 20 si 20 -> 24 se pot", mm::grow_map(12, 20, mm::Placement::Spread).is_err() && mm::grow_map(16, 20, mm::Placement::Spread).is_ok() && mm::grow_map(20, 24, mm::Placement::Spread).is_ok());

    println!("\n{}", if bad == 0 { "TOATE VERIFICARILE: DA" } else { "VERIFICARI CU NU (vezi mai sus)" });
    if bad != 0 {
        println!("numar de NU: {}", bad);
    }
}

fn alloc_gate() -> Vec<(usize, usize, usize, mm::Fit)> {
    Vec::new()
}
