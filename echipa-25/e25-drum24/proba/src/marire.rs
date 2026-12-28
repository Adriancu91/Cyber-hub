// COPIE scoasa de program (nu de mana) din depozitul OS, pentru proba pe procesor. Nu se editeaza.
// Sursa: kernel/src/drivers/gpu_i14.rs dupa diff/03-mareste-24-doar-proba.diff (codul PROPUS).
pub fn grow_to_513(from: usize, to24: bool) -> usize {
    if to24 && (from == 12 || from == 16) {
        24
    } else if from == 12 {
        16
    } else {
        from * 2
    }
}
