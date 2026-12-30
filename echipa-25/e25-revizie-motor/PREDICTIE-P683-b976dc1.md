# PREDICTIE-P683-b976dc1 — cererea OS `b976dc1` (P6-680 pe forma nopții de 16 × 768), scrisă înaintea citirii codului

`e25-revizie-motor`, sesiunea 71, 30 dec 2026, ~05:29 (ora României). Când am scris, nu citisem diff-ul `e4c44138..b976dc1` și proba nu rulase (niciun raport nou în `rezultate/os-automat/2026-12-30/`). Citisem doar: cererea din `stare/cyber-universe.md` (04:58), lista `integrare/cyber-universe/C-216/LISTA-NOAPTE-P6-680.txt` (308 o., sha256 `f806fce2…c4b4`, verificat aici) și răspunsul Cyber-GPU 553 (`integrare/cyber-gpu/C-216/raspuns_C-216_R70_bucati.md`). Pragurile nu se schimbă după ce citesc.

## A. Disc (întrebarea pentru „sigur”)
| # | Ce | Predicția |
|---|---|---|
| D-1 | diff-ul `e4c4413..b976dc1` nu adaugă niciun drum nou de scriere, mutare sau ștergere pe disc | DA, 90 % |
| D-2 | rândul (fără `--punct-513`, cu `--rata-pe-pas`, 200 de pași) nu scrie nimic în `/disk/antrenare/`: nici `punct.ck`, nici `punct-proba.ck`, nici model | DA, 92 % |

## B. Ce e nou pentru placă
| # | Ce | Predicția |
|---|---|---|
| P-1 | aceleași programe, registre, comenzi; doar locul micro-loturilor 1…2 (pasul 77.824 B în loc de 61.440) | DA, 85 % |
| P-2 | partea A (pașii 1–12) rămâne doar pe procesor, înaintea pasului 1 și a ceasului rețetei | DA, 85 % |
| P-3 | singura schimbare de cod față de `e4c4413` în nucleu e textul rândului de capăt al părții A (RO67-2) și numărarea `dst` (RO66-1) | DA, 70 % |

## C. Ce iese pe placă (informativ; regula e a Cyber-GPU 551 / 552 / 553)
| # | Ce | Predicția |
|---|---|---|
| Q-1 | N-2: sumele RP-1 `b1e75b686157278d` / `e212f0c14e9f9797` neschimbate | DA, 92 % |
| Q-2 | N-3: `spatiul fiecaruia 77824 B`, verificarea DA | DA, 90 % |
| Q-3 | N-1: niciun micro-lot 0…2 peste 61.440 B pe pașii 1–12 | DA, 75 % |
| Q-4 | N-3b (553: `spatiul fiecaruia 53248 B` pe bucăți) **nu se poate citi din această probă**: rândul nu are `--faza-bucati` | DA (adică nu se poate), 85 % |
| Q-5 | pasul (3–10) în ±1 % de I16 / R-4 (aceeași formă, aceleași programe) | DA, 80 % |
</content>
</invoke>
