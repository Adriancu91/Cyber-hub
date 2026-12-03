# os-561 — `--pas-q8-v3` (`q8_cols_t_v3`) cu capul pe f16, lot 6, date reale — **prima depășire a Windows + PyTorch**

Pornit de centru 07:08; `gpu-jurnal-393/394/395`, `ciclu-auto-20261203-0729/-0745/-0800`. Toate 3 rândurile au trecut.

| Rând | Pas placă | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| martor `--pas-q8 --pas-q8-v2 --pas-q8-v10 --pas-q8-cap` | 81,55 ms | 37 670 | 1,0190 / 1,9513 |
| **`--pas-q8 --pas-q8-v3 --pas-q8-v10 --pas-q8-cap`** | **77,85 ms** | **39 461** | 1,0190 / 1,9513 |
| martor | 81,23 ms | 37 816 | 1,0190 / 1,9513 |

- Aceleași pierderi (aceleași numere; calea pe 8 biți e verificată Q3 = DA). `q8_cols_t_v3` 6,51 ms (v2 ~9,85; prezis 6,8–8,6 → mai bine). Pasul **−3,54 ms** față de media martorilor (prezis −1…−3: mai bine).
- **39 461 simb/s > 39 115 (Windows + NVIDIA + PyTorch, aceeași placă, același model, același lot) = 100,9 %.** De confirmat într-o a doua pornire (programată).

## A doua pornire (08:12; `gpu-jurnal-397`): **78,08 ms = 39 345 simb/s (100,6 % din Windows)**, aceleași pierderi → **depășirea Windows CONFIRMATĂ** în două porniri (39 461 / 39 345).
