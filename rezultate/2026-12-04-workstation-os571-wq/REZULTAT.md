# os-571 — `--pas-q8-wq` (C-173 1b: copiile int8 ale greutăților în 3 lansări) — workstation, 4 dec 2026

Pornit 04:46 (centru), după S157 LIBER 04:40. Jurnale: `rezultate/os-automat/2026-12-04/gpu-jurnal-425/426/427.txt`. Lot 6, date reale, aceeași pornire, alternat.

| Rând | us pe pas (median) | simboluri/s | față de Windows (39 115) | lansări q8 pe pas |
|---|---|---|---|---|
| martor `--pas-q8` (425) | 78 006 | 39 381 | 100,7 % | 828 |
| **`--pas-q8 --pas-q8-wq` (426)** | **75 931** | **40 457** | **103,4 %** | **687** |
| martor `--pas-q8` (427) | 77 980 | 39 394 | 100,7 % | 828 |

- Câștig: **−2,06 ms pe pas** față de media martorilor (77 993). Prezis (Cyber-GPU §51): −0,7…−1,6 ms → **peste predicție**.
- Pierderea la pasul 1: 10 190 (x1e4) la toate trei = aceleași numere. `copiile greutatilor in 3 lansari (q8_wq) = 3`. Lansări 828 → 687 (exact cum s-a prezis).
- Martorii între ei: 26 µs diferență → zgomot mic, rezultat sigur.
- Temperatura maximă 46 °C; niciun `kw 0x20`.

**Verdict: DA → implicit sub `--pas-q8`** (regula ≥ 0,8 ms). **Record nou: 40 457 simb/s = 103,4 % din Windows+PyTorch.**
