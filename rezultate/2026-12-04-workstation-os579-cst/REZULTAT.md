# os-579 — `--pas-q8-cst` (C-173 1a pasul 2, `colsum_tab`) — workstation, 4 dec 2026

Pornit ~14:27 (centru). Jurnale `rezultate/os-automat/2026-12-04/gpu-jurnal-441/442/443.txt` (ciclu `ciclu-auto-20261204-1500.txt` pentru rândul nou).

| Rând | us pe pas | simboluri/s | lansări q8 |
|---|---|---|---|
| martor `--pas-q8` (441) | 75 641 | 40 612 | 687 |
| **`--pas-q8 --pas-q8-cst` (442)** | **— (oprit)** | — | — |
| martor `--pas-q8` (443) | 75 486 | 40 696 | 687 |

- Rândul `-cst` **nu a dat cifre**: pasul de antrenare s-a oprit cu `antrenare mini pe placa: oprita: argument invalid: profil: v10 cu alt numar de lansari decat profilul` (verificarea internă a profilului v10 vede alt număr de lansări decât așteaptă — probabil `colsum_tab` nu e numărat în profil). Lanțul în rest: „toti pasii au trecut”, placa sănătoasă (max 40 °C în acel rând, niciun `kw 0x20`), martorii normali.
- Martorii confirmă implicitele: ~75,6 ms (înainte de `-wqa`).

**Verdict: FĂRĂ REZULTAT — de reparat** (OS / Cyber-GPU: numărarea lui `colsum_tab` în profilul v10 sau verificarea din `-cst`). Se reface după reparare.
