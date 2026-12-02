# os-553 — F4e `--pas-v10-cap-o16` (eroarea pe `xent_o16`), lot 6, date reale

Pornit de centru 11:53. Jurnale `ciclu-auto-20261202-1213 / -1229 / -1244`, `gpu-jurnal-365/366/367`. Toate 3 rândurile au trecut.

| Rând | Pas placă (median) | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| 1: martor `--pas-v10-cap --pas-v10-cap-x16` | 106,03 ms | 28 972 | 1,0106 / 1,9417 |
| 2: **`… --pas-v10-cap-o16`** | **105,40 ms** | **29 147** | 1,0106 / 1,9417 |
| 3: martor (din nou) | 105,98 ms | 28 987 | 1,0106 / 1,9417 |

- Aceleași numere ca oracolul S141 (calea corectă). **−0,60 ms** față de media martorilor (prezis −0,3…−0,5). Eroarea: `xent_h16` 1,66 ms → `xent_o16` 1,25 ms.
- **Record pe calea corectă: 29 147 simb/s** = 74,5 % din Windows + PyTorch (39 115). Martorii de 105,98–106,03 confirmă și 28 994 de la 11:48.

## Confirmarea (umplutura 12:59, `gpu-jurnal-369/371`, aceeași pornire cu un rând q8-v2 între)
- Tot f16 (`--pas-v10-cap --pas-v10-cap-x16 --pas-v10-cap-o16`): **105,22 ms = 29 197 simb/s** și 105,60 ms (29 089); aceleași pierderi (1,0106 / 1,9417). → **Recordul pe calea corectă confirmat: ~29 100–29 200 simb/s.**
