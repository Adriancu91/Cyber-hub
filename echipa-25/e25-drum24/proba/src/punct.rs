// COPIE scoasa de program (nu de mana) din depozitul OS, pentru proba pe procesor. Nu se editeaza.
// Sursa: kernel/src/drivers/gpu_i14.rs la main e34476c (locul punctului de control, P6-471).
pub const CKPT_513_DIR: &str = "/disk/antrenare/punct-513";
pub const CKPT_513_PATH: &str = "/disk/antrenare/punct-513/punct.ck";
const CKPT_513_DIR_SIM: &str = "/tmp/punct-513";
pub const CKPT_513_PATH_SIM: &str = "/tmp/punct-513/punct.ck";
pub const CKPT_513_PROBE_PATH: &str = "/disk/antrenare/punct-513/punct-proba.ck";
pub const CKPT_513_PROBE_PATH_SIM: &str = "/tmp/punct-513/punct-proba.ck";

pub fn ckpt_513_place(board: bool, probe: bool) -> (&'static str, &'static str) {
    match (board, probe) {
        (true, false) => (CKPT_513_DIR, CKPT_513_PATH),
        (true, true) => (CKPT_513_DIR, CKPT_513_PROBE_PATH),
        (false, false) => (CKPT_513_DIR_SIM, CKPT_513_PATH_SIM),
        (false, true) => (CKPT_513_DIR_SIM, CKPT_513_PROBE_PATH_SIM),
    }
}
