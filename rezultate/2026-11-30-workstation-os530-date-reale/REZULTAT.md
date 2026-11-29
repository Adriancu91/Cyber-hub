# 30 nov 00:10 — nucleul os-530: cel mai bun pas (P3p) pe DATELE REALE ale lui Kronos — RECORD 28 187 simb/s, = PyTorch

- Rulat 30 nov ~00:15–00:50, `ceas 70`, nucleul os-530 (`22db121`), `--date-reale` (bucățile #651 de pe stick, greutățile #513 cu SHA-256 verificat, sămânța 1134, lr 5e-5). Sursa: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-0023/0037…`, `gpu-jurnal-264/265…`.

| rând | verdict față de oracolul PyTorch S141 | pasul 1 (S141) | ms pe pas placă | simb/s |
|---|---|---|---|---|
| (1) lot 2 P3p | **ACELEAȘI NUMERE** (pașii 1–10: pierderea ±1,2e-4, norma ±4,8e-4) | 1,0678 (1,067867) | 46,36 | 22 088 |
| (2) lot 6 P3p | **ACELEAȘI NUMERE** (pierderea ±4,2e-5, norma ±5,6e-4) | 1,010682 (1,010662) | **108,99** | **28 187** |
| (3) martor lot 6 `dw-lat` | ACELEAȘI NUMERE | | 109,46 | 28 064 |
| (4) lot 6 P3p repetat | **n-a rulat — E10** (`i7-citit: ESEC`, `gpu-jurnal-267.txt`, 122 KB, cu jurnalele GSP-RM din P6-283) | | | |

- **Record nou, și primul record făcut pe datele reale cu verdictul PyTorch trecut:** 108,99 ms = **28 187 simb/s ≈ 72 % din Windows** (~39 300). Până acum recordul (28 175, os-525) era pe loturi sintetice.

- P3p față de martor în aceeași pornire, pe date reale: **−0,47 ms** (pe loturi sintetice: −0,57). Același semn și aceeași mărime.
- **E10 a reapărut la rândul 4** — de data asta nucleul are jurnalele GSP-RM (P6-283), deci `gpu-jurnal-267.txt` e prima captură a cauzei. Pentru Cyber Universe.
