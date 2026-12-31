# Proba de 200 de pași pe pachetul nou `linia_noua_16x768` — prima trecere, 31 dec 2026

Scris de centru, 31 dec 09:54. Candidat `cc24ac5` (`cand-908k`), lista `integrare/cyber-universe/C-216/LISTA-PROBA-200-PACHET-NOU.txt` (397 o., `54262ede…fb54`), pornită 09:35; raportul brut `raport-20261231-0939.txt` (60.533 o.), ciclul `rezultate/os-automat/2026-12-31/ciclu-auto-20261231-0949-refuzat.txt`. „sigur” × 2 (`e25-revizie-os` trecerea 77, `e25-revizie-motor` P717).

**Verdictul probei: placa NU a rulat — pachetul a fost REFUZAT la un singur punct, de paza scrisă pentru asta (RO72-1).** MĂSURAT:

| rând | ce s-a citit | |
|---|---|---|
| [1/5] `copiaza-pachet` | 43 de fișiere din `SHA256SUMS`, 1.513.518.986 o. copiați în 274,8 s (~5 MB/s), fiecare cu „SHA-256 bun”; 38 de bucăți (suma = `index.json`); apoi `REFUZAT: pachetul de pe disc nu trece verificarea: reteta.json: lipseste comanda_windows; SHA256SUMS scos` | REFUZ |
| [2/5] `verifica-pachet … --forma 16x768` (de pe stick, 267,8 s) | bun `SHA256SUMS` 43 / 43; bun `index.json` 482.623.688 simboluri, 38 de bucăți; bun `ferestre.bin` 196.607 pași × 4 × 6 = 4.718.568 ferestre; bun `start_f32.kgr` 16 × 768, 12 capete, context 512, vocabular 16.384, 126.383.616 parametri, toate numerele finite; **`REFUZ reteta.json: lipseste argumente`** → `REFUZAT: 1 motive` | REFUZ |
| [3/5], [5/5] `punct-513` | `punct.ck` pasul 117064, `20a67755…1c8c` la ambele capete; `punct-proba.ck` pasul 4000, `b468e68c…b91f`, neatins | DA |
| [4/5] rândul plăcii | `NU A RULAT: pachetul noptii REFUZAT de antrenare verifica-pachet (RO72-1); nimic trimis` | paza a lucrat |

**Ce lipsește:** în `reteta.json` câmpurile pe care le citește OS-ul (`argumente`, `comanda_windows`; poate și altele — verificarea spune un motiv pe fișier). Restul pachetului e bun. După probă `/disk/antrenare/pachet` nu are un pachet întreg (`SHA256SUMS` scos, cum e scris); pachetele vechi sunt pe stick. Nimic scris în `punct-513`. Pe stick rămâne `cand-908k`.
