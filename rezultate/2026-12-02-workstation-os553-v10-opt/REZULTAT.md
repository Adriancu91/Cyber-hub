# os-553 — F3d `--pas-v10-opt` (opt_step_h16) între martori v10 + rândurile de verdict în raport (P6-311)

Pornit de centru 09:05 (placa liberă, S151 programat de preferință noaptea). Jurnale `ciclu-auto-20261202-0924 / -0939 / -0940`, `gpu-jurnal-353/354/355`. Date reale, lot 6 × 512.

| Rând | Pas placă (median) | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| 1: martor `--pas-v10` | 108,11 ms | 28 416 | 1,0106 / 1,9417 |
| 2: `--pas-v10 --pas-v10-opt` | 108,32 ms | 28 361 | 1,0106 / 1,9417 (aceleași) |
| 3: martor `--pas-v10` | — | — | **nu a rulat**: „oprit la i7-citit (1452 scrieri)” la al 3-lea test din pornire (tipul E10) |

- **`--pas-v10-opt` merge corect** (aceleași pierderi; `opt_step_h16` 5,28 ms = 4,8 % din pas; pornirea: 13 `f16_copy` trimise o dată, 12,7 ms) **dar nu câștigă**: +0,21 ms (prezis −0,2…−0,35). Contorul arată tot 432 lansări pe pas (prezis 412) — de văzut la OS / Cyber-GPU dacă cele 13 copii chiar au ieșit din pas.
- **P6-311 merge**: rândurile „fata de oracolul S141” apar acum în raport (4 apariții), raportul nu mai e tăiat.
- **E10 încă există**: al 3-lea test din aceeași pornire a picat la i7-citit. Regula „rândul important primul” rămâne.
- Fără oprire termică; cererea de viteză urcată (verdict 1).
