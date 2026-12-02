# os-553 — `--pas-q8-v2` (`q8_cols_t_v2`) între martori `--pas-q8`, lot 6, date reale

Pornit de centru 09:59. Jurnale `ciclu-auto-20261202-1019 / -1033 / -1048`, `gpu-jurnal-357/358/359`. **Toate 3 rândurile au trecut** (fără E10 de data asta).

| Rând | Pas placă (median) | simb/s | `q8_cols_t` (144 lansări) | Pierderea pas 1 / pas 10 |
|---|---|---|---|---|
| 1: martor `--pas-q8` | 87,14 ms | 35 253 | 12,57 ms | 1,0190 / 1,9513 |
| 2: **`--pas-q8 --pas-q8-v2`** | **84,32 ms** | **36 433** | **9,86 ms** | 1,0190 / 1,9513 |
| 3: martor `--pas-q8` | 86,88 ms | 35 359 | 12,53 ms | 1,0190 / 1,9513 |

- **E6 DA**: aceleași pierderi (aceleași numere ca v1).
- **E5 parțial**: −2,7 ms pe pas față de media martorilor (prezis −4…−7). `q8_cols_t` −2,7 ms (12,55 → 9,86).
- 36 433 simb/s = **93 % din Windows + PyTorch** — dar tot pasul pe 8 biți, deci **tot record-candidat** până la reparația Q3 (abaterea de oracol e aceeași, v2 nu schimbă numerele).

## A doua citire (umplutura 12:59, `gpu-jurnal-370`)
- `--pas-q8 --pas-q8-v2`: **84,07 ms = 36 541 simb/s**, aceleași pierderi (1,0190 / 1,9513) → viteza confirmată. Tot record-candidat (verdictul Q3 așteaptă C-172).
