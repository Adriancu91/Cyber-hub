# os-553 — combinațiile (pornit 15:48; `gpu-jurnal-373/374/375`), lot 6, date reale. Toate 3 rândurile au trecut.

| Rând | Pas placă | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| 1: tot f16 (`--pas-v10-cap --pas-v10-cap-x16 --pas-v10-cap-o16`) | 105,35 ms | 29 160 | 1,0106 / 1,9417 |
| 2: `--pas-q8 --pas-q8-v2 --pas-q8-v10` | **83,86 ms** | **36 632** | 1,0190 / 1,9513 |
| 3: tot f16 + `--pas-v10-opt` | 105,61 ms | 29 087 | 1,0106 / 1,9417 |

- Tot f16: a treia pornire la 105,2–105,6 ms → **~29 150 simb/s pe calea corectă, stabil**.
- q8 + v2 + v10: încă −0,2 ms (cel mai rapid pas pe 8 biți: 36 632 simb/s, 94 % din Windows). Tot record-candidat (C-172 / S152).
- `--pas-v10-opt` nici cu capul nu ajută (+0,26 ms) → de lăsat deoparte (sau de reparat de Cyber-GPU).
