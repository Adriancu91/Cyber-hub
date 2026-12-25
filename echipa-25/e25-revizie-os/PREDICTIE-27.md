# Predicția trecerii 27 — scrisă 2026-12-25 ~11:14, înaintea oricărei rulări

OS `main` tot `738dd068` (nemișcat de la trecerea 26); legările integratorului neschimbate de la 06:57.
Pe placă rulează de la 11:09 proba „dovada la bit M / Z / O + R-3” pe `cand-834e` = `3c7a01ab` (4 rânduri × 200 de pași).

P1. `proba.py` cu `8da513c:M,Z,O 3c7a01a:Z-R3 --pe 3c7a01a` dă o listă cu toate 4 rândurile PRIMIT, `ceas 30`, `antrenare punct-513` la capete (90 %).
P2. Rândul (O) (`--zone-comune --greutati-o-data`, fără `--punct-513`) NU e atins de R25-1: pornește de la pasul 1 (`start = 0`, `k == 0` e chiar primul pas) — sigur după drumul citit la trecerea 25 (85 %).
P3. Niciunul din cele 4 rânduri nu scrie, nu redenumește și nu șterge nimic în `/disk/antrenare/punct-513/` (fără `--punct-513`: `ckpt_every = 0`), la fel ca la trecerile 22 și 24 (95 %).
P4. Codul de pe `cand-834e` = cel citit la trecerea 24 (`3c7a01a`), la octet: `git diff 3c7a01a cand-834e` gol (95 %).
