# os-588 — `--pas-q8-csw` peste `-wqa` + `-cst` — workstation, 4→5 dec 2026

Pornit ~23:21 (centru). Jurnale `rezultate/os-automat/2026-12-04/gpu-jurnal-451/452.txt`, `2026-12-05/gpu-jurnal-453.txt`.

| Rând | us pe pas | simboluri/s | lansări q8 |
|---|---|---|---|
| martor `… -wqa -cst` (451) | 71 690 | 42 851 | 494 |
| **`… -cst --pas-q8-csw` (452)** | **71 643** | **42 879** | **446** |
| martor (453) | 71 588 | 42 912 | 494 |

- Diferență față de media martorilor (71 639): **+0,004 ms — niciun câștig**, deși lansările scad 494 → 446. Martori între ei 102 µs. Pierderea 10 190 la toate trei.

**Verdict: NU (< 0,1 ms) → nu intră.** Pentru Cyber-GPU: cele 48 de lansări scoase par să fi fost deja suprapuse / ieftine; câștigul a fost mâncat de programul nou (`q8_wmax_cs`).
