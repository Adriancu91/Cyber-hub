// COPIE scoasa de program (nu de mana) din depozitul OS, pentru proba pe procesor. Nu se editeaza.
// Sursa: kernel/src/shell/antrenare_mini.rs la main e34476c (codul de AZI).
use gpu_compute::train::Arch;

pub const RECIPE_LAYERS_513: [usize; 2] = [12, 16];

pub fn recipe_arch_513(json: &str, base: &Arch) -> Result<Arch, String> {
    let k = gpu_compute::run_loop::KronosArgs::from_command(super::antrenare_reteta::comanda_windows(json)?).map_err(|e| format!("reteta.json: {}", e))?;
    if (k.capete, k.n_emb, k.context) != (base.heads as u64, base.n_emb as u64, base.ctx as u64) {
        return Err(format!(
            "modelul retetei ({} straturi, {} capete, E {}, context {}) nu are capetele, E si contextul celui de pe placa ({} capete, E {}, context {})",
            k.straturi, k.capete, k.n_emb, k.context, base.heads, base.n_emb, base.ctx
        ));
    }
    let layers = k.straturi as usize;
    if !RECIPE_LAYERS_513.contains(&layers) {
        return Err(format!(
            "modelul retetei are {} straturi; pe placa doar {} sau {} (peste 16 x {} cere „da”-ul lui Adrian, C-205)",
            layers, RECIPE_LAYERS_513[0], RECIPE_LAYERS_513[1], base.n_emb
        ));
    }
    Ok(Arch { layers, ..*base })
}
