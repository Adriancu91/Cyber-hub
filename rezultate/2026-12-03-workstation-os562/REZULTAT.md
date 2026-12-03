# os-562 (10:19; `gpu-jurnal-405/406/407`), lot 6, date reale. Toate 3 rândurile au trecut.
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| `--pas-q8` implicit (v2 + v10 + cap) | 81,27 ms | 37 798 | 1,0190 |
| `--pas-q8 --pas-q8-v3` | **77,92 ms** | **39 427** | 1,0190 |
| `--pas-v10 --pas-v10-cap-r --pas-v10-opt2` | 104,69 ms | 29 342 | 1,0106 |
- q8 implicit în banda prezisă (80,9–81,5). **q8-v3: a treia citire peste Windows** (39 461 / 39 345 / 39 427). Calea f16 cu toate: **29 342 simb/s**, record pe f16 (75 %).
- Urmează os-563 (v3 + cap-r implicite, `--pas-q8-rcm`), CI în lucru.
