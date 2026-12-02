# os-553 — capul modelului pe calculul f16 (F4c `--pas-v10-cap`, F4d `--pas-v10-cap-x16`), lot 6, date reale

Pornit de centru 10:59. Jurnale `ciclu-auto-20261202-1118 / -1133 / -1148`, `gpu-jurnal-361/362/363`. Toate 3 rândurile au trecut.

| Rând | Pas placă (median) | simb/s | Lansări | Pierderea pas 1 / pas 10 |
|---|---|---|---|---|
| 1: martor `--pas-v10` | 108,21 ms | 28 388 | 432 | 1,0106 / 1,9417 |
| 2: `--pas-v10-cap` | 106,17 ms | 28 935 | 433 | 1,0106 / 1,9417 |
| 3: **`--pas-v10-cap --pas-v10-cap-x16`** | **105,95 ms** | **28 994** | 433 | 1,0106 / 1,9417 |

- **Aceleași pierderi** pe toate trei → calculul rămâne cel corect (calea f16, cea verificată față de S141).
- Capul pe f16: **−2,05 ms** (prezis −1,5…+0,5: mai bine). `xent_h16`: încă −0,22 ms (prezis −0,3…−0,5: aproape).
- **Nou record pe calea corectă (aceleași numere): 28 994 simb/s** (înainte 28 525, os-545) = 74 % din Windows + PyTorch.
