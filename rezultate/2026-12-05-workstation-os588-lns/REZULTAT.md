# os-588 — `--pas-q8-lns` peste `-wqa` + `-cst` — workstation, 5 dec 2026

Pornit de K2 după S159 pasul 0 (~00:45). Jurnale `rezultate/os-automat/2026-12-05/gpu-jurnal-455/456/457.txt`.

| Rând | us pe pas | simboluri/s | lansări q8 |
|---|---|---|---|
| martor `… -wqa -cst` (455) | 71 714 | 42 836 | 494 |
| **`… --pas-q8-lns` (456)** | **74 376** | **41 303** | **470** |
| martor (457) | 71 615 | 42 896 | 494 |

- **+2,71 ms (mai LENT)** față de media martorilor (71 665), deși lansările scad 494 → 470. Pierderea 10 190 la toate trei (aceleași numere). Martori între ei 99 µs.

**Verdict: NU.** Pentru Cyber-GPU: `ln_back_res_cs` pare mult mai lent decât perechea pe care o înlocuiește (de verificat în profil).
