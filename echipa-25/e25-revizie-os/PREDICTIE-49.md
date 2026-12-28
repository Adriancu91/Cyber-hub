# Predicția 49 — trecerea 51, scrisă înaintea socotelii pe procesor (2026-12-28 11:14)

Ce socotesc: arena pe care o numără verificarea lotului (`gpu_i14.rs` r. 15559–15600, `need(6)`: `Plan::new_tiles3` + `with_mm_tile` + `with_colsum_split`, `resident().bytes()`), pe biblioteca Cyber-GPU `367721c`, la 12 și la 16 straturi, T = 128 și T = 512.

1. La 12 straturi: T = 128 → **2.119 MiB**, T = 512 → **4.689 MiB** (cele două rânduri văzute pe placă). 85 %.
2. La 16 straturi: T = 512 → între 5.900 și 6.050 MiB (aproape de planul de 5.985 al porții). 75 %.
3. La 16 straturi, T = 128 → mai mare decât 2.119 (cu ~500 MiB). 85 %.
4. Deci rândul `lot 6 x 128 … arena 2119 MiB` din A3 / A4 (16 straturi, `--mareste-16`) e cifra de 12 straturi: verificarea lotului nu vede forma mărită. 85 %.
5. Și cu cifra de 16 straturi lotul 6 ar încăpea (arena + zona + 256 ≤ 7.474) la T = 512, cu ~1,2 GiB rezervă. 80 %.
