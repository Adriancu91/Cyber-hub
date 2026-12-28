# model_pa — socoteala porții P-A (`wip/P6-652`), refăcută pe procesor din biblioteca Cyber-GPU

Ce face: construiește pe gazdă planul pe simboluri 16 × 768 lot 6 (rescrierile drumului rapid, R-3, R-8) și planul pe bucăți
(T = 128, K = 4, R-3), apoi `model_mare::budget` + `preflight` cu liberul măsurat 7.474 MiB, ca poarta din `gpu_i14.rs`
r. 16333–16388 pe `854e4dd`. Patru variante pe simboluri (cu / fără R-3, cu / fără R-8) și una pe bucăți.

Cum se rulează: clonă `Adriancu91/cyber-gpu` la `367721c` (commitul din `kernel/Cargo.toml` al OS-ului); în `Cargo.toml` pui calea
clonei în locul lui `<clona cyber-gpu la 367721c>`; `cargo run --release`. Ieșirea din 28 dec 08:18: `IESIRE.txt`.
Doar CALCUL pe procesor; nimic pe placă, nimic în QEMU. Cod scris de noi.
