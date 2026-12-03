# os-558 — `--pas-q8-cap` (capul înapoi + eroarea pe f16 înainte de pasul pe 8 biți), K2 după S154 la 03:31; `gpu-jurnal-389/390/391`. Toate 3 rândurile au trecut.

| Rând | Pas placă | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| martor `--pas-q8 --pas-q8-v2 --pas-q8-v10` | 83,99 ms | 36 574 | 1,0190 / 1,9513 |
| **`… --pas-q8-cap`** | **81,13 ms** | **37 865** | 1,0190 / 1,9513 |
| martor | 83,94 ms | 36 597 | 1,0190 / 1,9513 |

- Aceleași pierderi → aceleași numere (calea pe 8 biți verificată Q3 = DA). **−2,84 ms** (prezis −2,3…−3,0: DA). **Record 37 865 simb/s = 96,8 % din Windows + PyTorch.**
