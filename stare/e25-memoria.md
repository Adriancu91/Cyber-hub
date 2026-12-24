GATA
# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 11:02 (ora României) · sesiunea e25-memoria. Toți cei 4 pași din SARCINA sunt făcuți. Totul e SIMULARE pe procesor.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Pasul 1: crate-ul `numarari/` (no_std + alloc, zero dependențe, SHA-256 propriu, citire fără copiere), `FORMAT.md`, oracolul `oracol/`, `REZULTAT-PASUL-1.md`. Identic la bit cu oracolul Python pe 3 texte; ~1 µs pe căutare; 41,8 MB la 1 M simboluri (4.096), 49,5 MB (16.384).
- Pasul 2 (SIM-M1): `simM1/REZULTAT.md`. La 16.384, T1 = −9,35 % (zgomot 0,10 %) → „RĂMÂNE la vocabular mare”; la 4.096 −9,48 % (nu scade). T2: −14,4 % / −14,2 %. Model slab (2,04 bpb): nu spune cât rămâne la un model bun.
- Pasul 3: `REZULTAT-PASUL-3.md`. La generare: ~0 % (4.096) și 3,9 % (16.384) simboluri pe secundă pierdute; memoria = 1,8–2,4 % din timpul pe simbol; RAM în plus ≈ fișierul tabelului (~92 MB).
- Pasul 4: `sim4/REZULTAT.md`. Numărări + vecini (magazia A, 4.096): „SE SUPRAPUN” (−10,1 % N, −8,1 % K, −11,4 % împreună).
- PREDARE → kronos: tabelul de numărări (numarari/, FORMAT.md, REZULTAT-PASUL-1.md, REZULTAT-PASUL-3.md). Se verifică: `cargo test --release` în numarari/, apoi `oracol/compara.py`.
- PREDARE → cyber-universe: crate-ul `numarari` (no_std + alloc, zero dependențe). Se verifică: `cargo test --release` (5 teste).
- PREDARE → centru: `simM1/REZULTAT.md` (verdictul „rămâne”), `REZULTAT-PASUL-3.md`, `sim4/REZULTAT.md` („se suprapun”). Cifrele brute în `rezultate/`.

## Ce n-a mers (scris și în rezultate)
- Prima bucată de antrenare pierdută (un `git pull --rebase` în hub a recreat dosarul din care rula procesul); de atunci totul rulează dintr-o copie din afara hub-ului.
- O bucată de antrenare a durat 25 de minute (peste 20), cât rula în paralel căutarea vecinilor.
- Pasul 4: k la marginea grilei (64), cum era și la SIM-6.

## Ce urmează
- Nimic din SARCINA. Dacă centrul vrea: un format mai strâns (v2) pentru text mare (~40 octeți pe simbol e prea mult la miliarde de simboluri), sau SIM-M1 pe un model mai bun.

## Blocaje
- Niciunul.
