//! e25-revizie-os, runda a cincea, trecerea 8: probe pe procesor pentru OS `fa2e17d0` (P6-605 L2 + L5, P6-606).
//! Doar logica izolata; nimic din nucleu nu ruleaza aici. Codul de mai jos e scris de noi; `recipe_arch` reface regula
//! din `kernel/src/shell/antrenare_mini.rs` (P6-605) ca sa fie incercata cu cititorul adevarat al retetei (`KronosArgs`).
use gpu_compute::run_loop::KronosArgs;
use gpu_compute::train::{Arch, Recipe, M513};
use nvidia_ga104::model_mare as mm;
use nvidia_ga104::train_step::{self as ts, Plan};

const LAYERS: [usize; 2] = [12, 16];

/// Regula lui `recipe_arch_513` (P6-605), aceeasi ordine a verificarilor.
fn recipe_arch(cmd: &str, base: &Arch) -> Result<Arch, String> {
    let k = KronosArgs::from_command(cmd).map_err(|e| format!("{:?}", e))?;
    if (k.capete, k.n_emb, k.context) != (base.heads as u64, base.n_emb as u64, base.ctx as u64) {
        return Err(String::from("alte capete / E / context"));
    }
    let layers = k.straturi as usize;
    if !LAYERS.contains(&layers) {
        return Err(format!("{} straturi", layers));
    }
    Ok(Arch { layers, ..*base })
}

fn mib(x: u64) -> f64 {
    x as f64 / (1u64 << 20) as f64
}

/// Ce socoteste `need(b)` din P6-208 (gpu_i14.rs, blocul `--lot-513`): arena planului rezident + zona lansarilor.
fn need(a: Arch, b: usize, tl: usize, tiles3: bool) -> (u64, u64) {
    const PAGE: u64 = 4096;
    let x = vec![0u32; b * tl];
    let base = nvidia_ga104::mmu::VA_BASE;
    let pl = if tiles3 { Plan::new_tiles3(a, b, tl, &x, base).unwrap() } else { Plan::new(a, b, tl, &x, base).unwrap() };
    let r = pl.resident().unwrap();
    let n = r.launches_per_step(Recipe::AdamW513);
    (r.bytes().next_multiple_of(PAGE), (n as u64 * ts::SLOT_TC.max(ts::SLOT)).next_multiple_of(PAGE))
}

fn main() {
    let mut all = true;
    let mut row = |name: &str, ok: bool, what: String| {
        all &= ok;
        println!("{:<44} {}  {}", name, if ok { "DA" } else { "NU" }, what);
    };

    // 1. L2: forma din reteta, cu cititorul adevarat. Comenzile ca `comanda_windows` (doar optiunile diferite de implicite).
    let base = M513;
    let c = |opts: &str| format!("python laborator_date.py --reteta 1 --k 4 --lot 12 --adunare 2 {}", opts);
    let cases: [(&str, String, Option<usize>); 10] = [
        ("reteta A (implicit 12 straturi)", c(""), Some(12)),
        ("--straturi 12 scris", c("--straturi 12"), Some(12)),
        ("--straturi 16 (B, drumul W)", c("--straturi 16"), Some(16)),
        ("--straturi 16 apoi 12 (ultima castiga)", c("--straturi 16 --straturi 12"), Some(12)),
        ("--straturi 20 refuzat", c("--straturi 20"), None),
        ("--straturi 24 refuzat", c("--straturi 24"), None),
        ("--capete 16 refuzat", c("--straturi 16 --capete 16"), None),
        ("--n-emb 1024 refuzat", c("--straturi 16 --n-emb 1024"), None),
        ("--context 1024 refuzat", c("--straturi 16 --context 1024"), None),
        ("optiune necunoscuta refuzata", c("--straturi=16"), None),
    ];
    for (name, cmd, want) in cases.iter() {
        let got = recipe_arch(cmd, &base).map(|a| a.layers).ok();
        row(name, got == *want, format!("asteptat {:?}, iese {:?}", want, got));
    }
    let no_reteta = recipe_arch("python laborator_date.py --straturi 16", &base).is_err();
    row("fara --reteta refuzat", no_reteta, String::new());

    // 2. P6-208: randul `lot 3 x .. (--lot-513 3): arena ...` e socotit pe `train::M513` (12 straturi), inaintea lui L2.
    //    Ce scrie azi la o rulare de 16 straturi fata de ce ar trebui sa scrie.
    for &(tl, faza) in &[(128usize, "faza pe bucati"), (512usize, "faza pe simboluri")] {
        let (a12, z12) = need(M513, 3, tl, true);
        let (a16, z16) = need(Arch { layers: 16, ..M513 }, 3, tl, true);
        let lower = a12 < a16 && (a16 - a12) as f64 / a16 as f64 >= 0.15;
        row(
            &format!("P6-208 lot 3 x {} ({}): 12 < 16 cu >= 15 %", tl, faza),
            lower,
            format!("randul de azi: arena {:.0} MiB + zona {:.0} KiB; al modelului de 16: {:.0} MiB + {:.0} KiB (lipsesc {:.0} MiB, {:.0} %)",
                mib(a12), z12 as f64 / 1024.0, mib(a16), z16 as f64 / 1024.0, mib(a16 - a12), 100.0 * (a16 - a12) as f64 / a16 as f64),
        );
    }
    // Poarta L5 (aceeasi functie ca in nucleu), ca reper: ea vede forma de 16.
    let b = mm::budget(mm::arch(16), 3, 8, true).unwrap();
    println!("{:<44} --  poarta L5 la 16 x 768, 3 x 8, zone comune: {:.0} MiB (arena {:.0}, acc {:.0}, zonele {:.0})", "reper", mib(b.total()), mib(b.arena), mib(b.acc), mib(b.zones));

    // 3. P6-606: banda (MARGIN 16, GLYPH_H 10; titlul de 4 ori, celelalte 2 randuri de 2 ori) pe un ecran cu cursorul pe ultimul
    //    rand: fiecare rand nou muta tot ecranul in sus cu CELL_H = (GLYPH_H + 1) * 2 = 22 px. Cati pixeli din literele
    //    titlului (randurile 1..7 ale glifei, y = 16 + 4*gy ... ) mai raman pe ecran dupa k randuri.
    let (margin, gh, cell) = (16i64, 10i64, 22i64);
    let title_top = margin + 4; // randul 0 al glifei e gol
    let title_bot = margin + 8 * 4; // randul 7 inclus
    let height = margin + (gh + 2) * 4 + 2 * (gh + 2) * 2 + margin;
    let mut gone_at = 0;
    for k in 0..=8 {
        let vis = (title_bot - cell * k) - (title_top - cell * k).max(0);
        let vis = vis.max(0);
        if vis == 0 && gone_at == 0 {
            gone_at = k;
        }
        println!("{:<44} --  dupa {} randuri pe ecran: {} / {} px din inaltimea titlului", "P6-606 banda (cursorul pe ultimul rand)", k, vis, title_bot - title_top);
    }
    row("P6-606: titlul dispare dupa cel mult 3 randuri", gone_at > 0 && gone_at <= 3, format!("dispare la {} randuri; banda are {} px = {:.1} randuri", gone_at, height, height as f64 / cell as f64));

    println!("{}", if all { "TOATE DA" } else { "NU TOATE DA" });
}
