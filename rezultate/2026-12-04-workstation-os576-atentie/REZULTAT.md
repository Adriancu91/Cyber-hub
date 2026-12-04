# os-576 — atenția proprie: `--pas-atentie-v5` (A1) și `--pas-atentie-v6` (A2) — workstation, 4 dec 2026

Pornit ~07:12 (centru). Jurnale: `rezultate/os-automat/2026-12-04/gpu-jurnal-429/430/431.txt`. Lot 6, date reale, aceeași pornire. 3 rânduri (limita), un singur martor.

| Rând | us pe pas | simboluri/s | dS pe v5 / v6 | față de martor |
|---|---|---|---|---|
| martor `--pas-q8` (429) | 77 689 | 39 542 | 0 / 0 | — |
| `--pas-atentie-v5` (430) | 77 380 | 39 700 | 1 / 0 | **−0,31 ms** |
| `--pas-atentie-v6` (431) | 78 545 | 39 111 | 0 / 1 | **+0,86 ms** (+1,17 față de v5) |

- Pierderea la pasul 1: 10 190 la toate trei (aceleași numere). Temperatura max 52 / 46 / 45 °C, niciun `kw 0x20`.
- Prezis: v5 −0,3…−0,9 ms (A1-3) → **la marginea de jos**; v6 −0,3…−1,3 față de v5 → **invers: mai lent cu 1,17 ms**.
- Martorul nu are `-wq` (os-576 nu-l face încă implicit).

**Verdict:**
- **v5: probabil DA, de confirmat** — −0,31 ms e chiar pe pragul 0,3 și avem un singur martor (zgomotul martorilor a fost 0,03–0,29 ms). Confirmare: martor `-wq` / `-wq -v5` / martor `-wq` (pus pe placă 08:15).
- **v6: NU** în forma asta — a doua calculare a lui dP costă mai mult decât scrierea + citirea din memorie. Pentru Cyber-GPU: de ce (registre / ocupare / bucla dublă)?

## Confirmare v5 peste `-wq` (pornit 08:17; jurnale 433/434/435)

| Rând | us pe pas | simboluri/s | față de Windows |
|---|---|---|---|
| martor `--pas-q8 --pas-q8-wq` (433) | 76 176 | 40 327 | 103,1 % |
| **`… -wq --pas-atentie-v5` (434)** | **75 381** | **40 752** | **104,2 %** |
| martor `--pas-q8 --pas-q8-wq` (435) | 75 992 | 40 425 | 103,3 % |

- v5: **−0,70 ms** față de media martorilor (76 084); zgomotul martorilor 0,18 ms. Pierderea 10 190 la toate trei; `dS pe v5 = 1` doar pe rândul 434; `q8_wq = 3` pe toate.
- `-wq` confirmat a doua oară (martorii 40 327 / 40 425, ~103,2 %).

**Verdict final: v5 = DA → implicit** (≥ 0,3 ms). **Record nou: 40 752 simb/s = 104,2 % din Windows + PyTorch** (`--pas-q8 --pas-q8-wq --pas-atentie-v5`). v6 rămâne NU.
