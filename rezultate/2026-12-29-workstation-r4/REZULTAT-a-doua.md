# Proba a doua R-4 (act-comun și act-comun + ln-comun, 16 × 768) — 29 dec 2026, 21:33–21:55

**Candidat:** `cand-908d` = `10e4396` (P6-676 + P6-677). **Lista:** `integrare/cyber-gpu/C-216/LISTA-PROPUSA-R4-impreuna.txt` (843 o., `b32bd62a…614c3ae`), „sigur” de la ambele revizii. **Temei:** DECIZII 29 dec 21:33 (sub aprobarea lui Adrian din 24 dec 21:21). Scris de centru la 21:59.

Surse: `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-2144.txt` (I16), `…-2149.txt` (V-R4), `…-2154.txt` (V-R4LN); raportul brut `D:\auto\raport-20261229-2138.txt` (doar citit).

## Ce a ieșit (MĂSURAT)

| | I16 (martor) | V-R4 (`--act-comun`) | V-R4LN (`--act-comun --ln-comun`) |
|---|---|---|---|
| Pași | 200 / 200 | 200 / 200 | 200 / 200 |
| Suma pierderilor și normelor (RP-1) | `b1e75b686157278d` | `b1e75b686157278d` | `b1e75b686157278d` |
| Suma cu greutățile de la capăt | `e212f0c14e9f9797` | `e212f0c14e9f9797` | `e212f0c14e9f9797` |
| Liber după arenă | 1280 MiB | 1837 MiB (**+557**) | 2107 MiB (**+827**) |
| Rândurile de economie | — | `act comun: DA, -540,0 MiB, refaceri 15` | `act comun: DA …` + `ln comun: DA, -270,0 MiB, refaceri 30` |
| `-pmax` | 32 producători / 32 perechi; zona 19.592 KiB | **17 / 17**; zona 2.312 KiB | **17 / 17**; zona 2.312 KiB |
| Comenzile unui pas | 124.080 o. din 128 KiB | 126.960 o. din 128 KiB | 132.720 o. din 1024 KiB |
| Pasul întreg, median | 347,9 ms | 361,6 ms (+3,9 %) | 370,0 ms (+22,1 ms, +6,4 %) |

Aceleași sume la toate trei = aceiași biți: cele 200 de pierderi, normele și greutățile de la capăt sunt identice cu martorul.

## Față de regula scrisă înainte (Cyber-GPU 548)

| Regula | Așteptat | Ieșit |
|---|---|---|
| R4P′-1 V-R4 la bit | 90 % | **DA** |
| R4P′-2 liber +557 ± 2 MiB | 85 % | **DA** (+557) |
| R4P′-3 `-pmax` 17 / 17, 2.312 ± 8 KiB | 90 % | **DA** |
| RL-1 V-R4LN la bit | 85 % | **DA** |
| RL-2 liber +827 ± 3 MiB | 80 % | **DA** (+827) |
| RL-3 ambele rânduri de economie + `-pmax` 17 / 17 | 85 % | **DA** |
| RL-5 (inf.) pasul +23,4 ± 5 ms | — | +22,1 ms |

Pe regula scrisă: **act trece** (R4P′-1…3 DA) și **perechea trece** (RL-1…3 DA). Verdictul îl scrie Cyber-GPU.

De știut: e prima rulare de 200 de pași pe zona de comenzi de 1 MiB (rândul V-R4LN) și a mers întreagă (revizia motorului, R68-3).

## Disc

`punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete ([1/5] și [5/5]); `punct-proba.ck` pasul 8000, `b384a116…08f4`, neatins. **Nimic scris.**
