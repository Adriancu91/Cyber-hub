//! e25-revizie-os, runda a cincea, trecerea 4: verificări pe procesor pentru P6-602 (`--adunare-loturi-8`, OS `ca2d9466`).
//! Logica e rescrisă de noi din cod (nu copiată): `antrenare_mini.rs` `window_starts_513` / `Loturi513::micro`,
//! `gpu_i14.rs` `n_parts_rec` (r. 17278) și `step_routine_513` (r. 3577), Cyber-GPU `253b531` `GEN_MAX_PENDING` = 64.
//! Nu e o reparație: arată că trei locuri care depind de numărul de micro-loturi țin la 8.

/// Fereastra j a micro-lotului m al pasului s, cum o ia OS-ul: indicele în ferestre.bin = (s · per_step + m) · numar + j.
fn os_window(s: usize, m: usize, j: usize, numar: usize, per_step: usize) -> usize {
    (s * per_step + m) * numar + j
}

/// Aceeași condiție de formă ca `window_starts_513` (lotul listei se împarte în loturi mai mici, același total pe pas).
fn shape_ok(list_lot: usize, list_acc: usize, numar: usize, per_step: usize) -> bool {
    let same = (list_lot, list_acc) == (numar, per_step);
    let split = numar > 0 && per_step > 1 && list_lot % numar == 0 && list_lot * list_acc == numar * per_step;
    same || split
}

fn windows_same(numar: usize, per_step: usize, steps: usize) -> bool {
    // Kronos: lot 12 × adunare 2, fereastra i = (pas × adunare + lot) × 12 + j.
    for s in 0..steps {
        let kronos: Vec<usize> = (0..2).flat_map(|l| (0..12).map(move |j| (s * 2 + l) * 12 + j)).collect();
        let os: Vec<usize> = (0..per_step).flat_map(|m| (0..numar).map(move |j| os_window(s, m, j, numar, per_step))).collect();
        if kronos != os {
            return false;
        }
    }
    true
}

/// Ce intră într-un pas cu adunare (zonele comune): n lanțuri de câte `n_launch` lansări, n − 1 `adunare:acc` și n − 1
/// copii ale pierderilor (lanțurile A0 … A(n−2)), copia `acc = g` după micro-lotul 0, `adunare:final` al lanțului G.
fn parts_needed(n: usize, n_launch: usize) -> usize {
    n * n_launch + (n - 1) + (n - 1) + 1 + 1
}
/// Ce rezervă OS-ul (gpu_i14.rs r. 17278, înainte de împărțirea la `split`).
fn parts_reserved(n: usize, n_launch: usize) -> usize {
    n * n_launch + 2 * n
}

fn main() {
    let mut all = true;
    let mut say = |name: &str, ok: bool, what: String| {
        println!("{:<34} {}  {}", name, if ok { "DA" } else { "NU" }, what);
        all &= ok;
    };
    for (numar, per) in [(12, 2), (6, 4), (3, 8)] {
        let ok = shape_ok(12, 2, numar, per) && windows_same(numar, per, 1000);
        say(&format!("ferestre {} x {} = Kronos 12 x 2", numar, per), ok, String::from("1000 de pasi, aceleasi 24 pe pas, aceeasi ordine"));
    }
    // Formele refuzate trebuie să rămână refuzate (lot 4 × 8 = 32 ≠ 24; lot 5 nu împarte 12).
    say("forma 4 x 8 refuzata", !shape_ok(12, 2, 4, 8), String::from("32 de ferestre pe pas"));
    say("forma 5 x 8 refuzata", !shape_ok(12, 2, 5, 8), String::from("5 nu imparte 12"));
    for n in [2usize, 4, 8] {
        for n_launch in [1usize, 300, 2500] {
            let (need, have) = (parts_needed(n, n_launch), parts_reserved(n, n_launch));
            say(&format!("parti jurnal n = {} (lansari {})", n, n_launch), need <= have, format!("nevoie {} , rezervat {} (rezerva {})", need, have, have as i64 - need as i64));
        }
    }
    const GEN_MAX_PENDING: u32 = 64;
    const HELD_MAX: u32 = 1024;
    for n in [2u32, 4, 8] {
        let max = GEN_MAX_PENDING.saturating_mul(n).clamp(GEN_MAX_PENDING, HELD_MAX);
        say(&format!("randuri in asteptare n = {}", n), max == GEN_MAX_PENDING * n, format!("{} (fara taiere la {})", max, HELD_MAX));
    }
    println!("{}", if all { "TOATE DA" } else { "CEL PUTIN UNA NU" });
}
