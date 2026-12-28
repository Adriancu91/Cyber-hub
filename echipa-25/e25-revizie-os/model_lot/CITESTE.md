# model_lot — trecerea 51 (e25-revizie-os)

Socoteala, pe procesor, a arenei pe care o numără **verificarea lotului** din OS (`kernel/src/drivers/gpu_i14.rs` r. 15559–15600, `need(6)`):
`Plan::new_tiles3` + `with_mm_tile` + `with_colsum_split`, `resident()`, `bytes()` rotunjit la pagină, plus rezerva de 256 MiB, față de
cea mai lungă bucată liberă măsurată pe placă (7.474 MiB). Biblioteca: Cyber-GPU `367721c` (aceeași cu care e legat OS-ul `main` `31519f45`).

Rulare: în `Cargo.toml` pui calea clonei `cyber-gpu` la `367721c`, apoi `cargo run --release`. Ieșirea: `IESIRE.txt`.
Ce arată: la 12 straturi 2.119 MiB (T = 128) — cifra văzută pe placă în **toate** rândurile `lot 6 x 128`, și în A3 / A4, care erau de 16 straturi;
la 16 straturi ar fi 2.713 (T = 128) și 5.986 (T = 512). SIMULARE / CALCUL pe procesor, nimic pe placă.
