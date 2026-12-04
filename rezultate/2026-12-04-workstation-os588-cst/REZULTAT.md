# os-588 — `--pas-q8-cst` (C-173 1a pasul 2, profil reparat) — workstation, 4 dec 2026

Pornit 22:13 (centru). Jurnale `rezultate/os-automat/2026-12-04/gpu-jurnal-447/448/449.txt`. Lot 6, date reale, aceeași pornire.

| Rând | us pe pas | simboluri/s | față de Windows (39 115) | lansări q8 |
|---|---|---|---|---|
| martor `--pas-q8 --pas-q8-wqa` (447) | 72 973 | 42 097 | 107,6 % | 591 |
| **`… --pas-q8-cst` (448)** | **71 528** | **42 948** | **109,8 %** | **494** |
| martor (449) | 72 861 | 42 162 | 107,8 % | 591 |

- Câștig: **−1,39 ms** față de media martorilor (72 917); prezis −0,9…−1,3 → puțin peste. Martori între ei 112 µs.
- Pierderea la pasul 1: 10 190 la toate trei. `sume pe colsum_tab = 98` ✓. Lansări q8 591 → 494. De data asta fără oprire (profilul reparat).

**Verdict: DA → implicit** (≥ 0,8 ms). **Record nou: 42 948 simb/s = 109,8 % din Windows + PyTorch.**
