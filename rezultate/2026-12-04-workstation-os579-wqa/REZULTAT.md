# os-579 — `--pas-q8-wqa` (C-173 1a pasul 1: dY și X ale perechilor dX / dW pe q8) — workstation, 4 dec 2026

Pornit 13:20 (centru). Jurnale `rezultate/os-automat/2026-12-04/gpu-jurnal-437/438/439.txt`. Lot 6, date reale, aceeași pornire. Martorul `--pas-q8` include acum implicit `-wq` + `-atentie-v5`.

| Rând | us pe pas | simboluri/s | față de Windows (39 115) | lansări q8 pe pas |
|---|---|---|---|---|
| martor `--pas-q8` (437) | 75 409 | 40 737 | 104,1 % | 687 |
| **`--pas-q8 --pas-q8-wqa` (438)** | **72 792** | **42 202** | **107,9 %** | **591** |
| martor `--pas-q8` (439) | 75 422 | 40 730 | 104,1 % | 687 |

- Câștig: **−2,62 ms pe pas** față de media martorilor (75 416). Prezis −1,0…−3,5 ms → în interval. Martorii între ei: 13 µs (zgomot foarte mic). Martorul confirmă implicitele (prezis 75,3–75,7 ms).
- Pierderea la pasul 1: 10 190 la toate trei. `perechi dX / dW pe q8_wq = 48`, lansări q8 687 → 591 (exact ca predicția).

**Verdict: DA → implicit** (≥ 0,8 ms). **Record nou: 42 202 simb/s = 107,9 % din Windows + PyTorch.**
