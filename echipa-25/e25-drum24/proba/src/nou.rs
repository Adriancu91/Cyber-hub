// COPIE scoasa de program (nu de mana) din depozitul OS, pentru proba pe procesor. Nu se editeaza.
// Sursa: acelasi fisier dupa diff/01-forma-proba.diff (codul PROPUS).
use gpu_compute::train::{self as train, Arch};

pub const RECIPE_LAYERS_513: [usize; 2] = [12, 16];
pub const RECIPE_LAYERS_513_PROBE: [usize; 2] = [20, 24];

pub fn recipe_arch_513(json: &str, base: &Arch, probe: bool) -> Result<Arch, String> {
    let k = gpu_compute::run_loop::KronosArgs::from_command(super::antrenare_reteta::comanda_windows(json)?).map_err(|e| format!("reteta.json: {}", e))?;
    if (k.capete, k.n_emb, k.context) != (base.heads as u64, base.n_emb as u64, base.ctx as u64) {
        return Err(format!(
            "modelul retetei ({} straturi, {} capete, E {}, context {}) nu are capetele, E si contextul celui de pe placa ({} capete, E {}, context {})",
            k.straturi, k.capete, k.n_emb, k.context, base.heads, base.n_emb, base.ctx
        ));
    }
    let layers = k.straturi as usize;
    if !RECIPE_LAYERS_513.contains(&layers) && !(probe && RECIPE_LAYERS_513_PROBE.contains(&layers)) {
        // The words of a row that is not a probe are the old ones, to the letter (C-216).
        return Err(format!(
            "modelul retetei are {} straturi; pe placa doar {} sau {} (peste 16 x {} cere „da”-ul lui Adrian, C-205){}",
            layers, RECIPE_LAYERS_513[0], RECIPE_LAYERS_513[1], base.n_emb,
            if probe { format!("; intr-o proba si {} sau {} (C-216)", RECIPE_LAYERS_513_PROBE[0], RECIPE_LAYERS_513_PROBE[1]) } else { String::new() }
        ));
    }
    Ok(Arch { layers, ..*base })
}

pub fn recipe_arch_513_probe_self_test() -> Result<String, String> {
    let base = train::M513;
    let json = |opts: &str| format!("{{\"reteta\": 0, \"comanda_windows\": \"python laborator_date.py --reteta 0 {}\"}}", opts);
    let l = |n: usize, probe: bool| recipe_arch_513(&json(&format!("--straturi {}", n)), &base, probe).map(|a| a.layers);
    let old = |n: usize| format!("modelul retetei are {} straturi; pe placa doar 12 sau 16 (peste 16 x 768 cere „da”-ul lui Adrian, C-205)", n);
    let taken = [l(12, true) == Ok(12), l(16, true) == Ok(16), l(20, true) == Ok(20), l(24, true) == Ok(24)];
    let refused = [
        l(20, false) == Err(old(20)),
        l(24, false) == Err(old(24)),
        l(28, false) == Err(old(28)),
        l(28, true) == Err(format!("{}; intr-o proba si 20 sau 24 (C-216)", old(28))),
        l(32, true).is_err(),
        recipe_arch_513(&json("--straturi 24 --capete 8"), &base, true).is_err(),
        recipe_arch_513(&json("--straturi 24 --context 256"), &base, true).is_err(),
    ];
    if taken.iter().all(|x| *x) && refused.iter().all(|x| *x) {
        Ok(String::from("forma din reteta pe un rand-proba (C-216, SIMULARE): in proba 12, 16, 20, 24 straturi primite, 28 si 32 refuzate; fara proba 20, 24 si 28 refuzate cu textul vechi; alte capete, alt context refuzate si in proba: MERGE"))
    } else {
        Err(format!("forma din reteta pe un rand-proba (C-216, SIMULARE): GRESIT (primite {:?}, refuzate {:?})", taken, refused))
    }
}
