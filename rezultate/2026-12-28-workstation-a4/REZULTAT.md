# Proba A4 — oprire și reluare la 16 × 768 (+ poarta pe faza pe bucăți, R45-1) — TRECE

Scris de centru, 28 dec 04:37. Pe placă, `cand-857j` (`bdca408`, P6-644), aceeași listă pornită de două ori (e25-revizie-os `PROBA-A4-2ea6c31.txt`, 345 B, sha256 `9e808dd8…8235`): `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul A3 cu `--pasi-513 26000` · `antrenare punct-513`.
- **Pornirea 1:** 28 dec 02:49–03:50 (tăiată de `ore-max 1`). **Pornirea 2:** 04:08–04:26 (1.069 s; 3 rulate, 0 refuzate).
Pornirile în DECIZII.md 28 dec 02:43 și 04:02. Predicțiile scrise înainte: `echipa-25/e25-revizie-os/PREDICTIE-44.md`, `-45.md`; `echipa-25/e25-revizie-motor/PREDICTIE-A4-857j.md`; cererea OS `bdca408`.
Rapoartele: `rezultate/os-automat/2026-12-28/ciclu-auto-20261228-0350*.txt` și `-0425*.txt`; raportul listei 2 `D:\auto\raport-20261228-0408.txt` (citit de centru).

## Ce s-a văzut (MĂSURAT)
- **Poarta pe bucăți (R45-1) — DA.** `poarta pe faza pe bucati (R45-1): arena planului pe bucati 2657 MiB (R-3 57,0 MiB scos deja) in locul celei pe simboluri 5985 MiB`; cerut 3.586 MiB (arena 2.657 + acc 482 + zonele 447), liber măsurat 7.474, rezerva 256 → **INCAPE, marja 3.631 MiB** (prezis 3.632 ± 40; pe `cand-857h` era LA LIMITA, 360). Liber după arenă 4.020 MiB (neschimbat față de A3). La fel la ambele porniri.
- **Pornirea 1 — DA.** `pornesc de la pasul 1 (punctul de pe disc e al altui rand … pasi 4000 …)` (punctul A3, rescris); **22.036 de pași, toți numere, 0 refaceri ale pazei**; 11 puncte la 2.000 … 22.000 + **punctul de la tăiere, pasul 22.036** (1.446 MiB, ~60 s fiecare, recitite); `OPRITA DE URGENTA … dupa pasul 22036 din 26000: pasul in lucru terminat, punctul de control scris dupa el; se poate relua de la punct`. 114,8 ms pe pas (median); placa 63 °C, 248,5 W.
- **Pornirea 2 — DA.** `REIAU de la punctul din /disk/antrenare/punct-513/punct-proba.ck (dupa pasul 22036 din 26000, pierderea 4.870519): greutatile urca cu arena, m si v imediat dupa, pasii continua de la 22037 cu aceleasi loturi`; punctul citit = cel scris la tăiere (sha256 `6141a111bc162093…`); paza reluată cu cheile ei (`22036 pasi buni … (creste la 250)`); pașii 22.037–26.000 toți numere, 0 refaceri; puncte la 24.000 și 26.000 (`garda_buni 26000, garda_refaceri 0, garda_creste 250`); 114,8 ms pe pas.
- **Pierderea merge lin peste reluare:** medie pe ultimul sfert la tăiere (16.528–22.036) 4,9565; la capăt (19.501–26.000) **4,9408**; pasul 22.036: 4,8705; pasul 26.000: 4,9230.
- **Discul — DA.** `punct.ck` la toate capetele: pasul 117.064, `oprita: buget`, sha256 `20a67755…1c8c`. `punct-proba.ck` la sfârșit: pasul 26.000 (sha256 `ddee147c…d398`). Niciun model scris. (Fișierul vechi de acord numește pasul 116.964: „nu se potrivește, nu face nimic”.)

## Verdict
**TRECE.** La 16 × 768, pe faza pe bucăți: o rulare oprită curat lasă un punct la pasul tăierii, iar a doua pornire a aceleiași liste o reia de acolo, cu paza și cheile ei, până la capăt. Poarta de încăpere pe bucăți spune acum ÎNCAPE (o noapte adevărată nu mai e refuzată la pornirea fazei pe bucăți).

## Ce NU spune proba
- Reluarea după o tăiere pe faza pe **simboluri** la 16 straturi și trecerea bucăți → simboluri (doar QEMU; pe placă le vede noaptea). Poarta e întrebată din nou la trecere (pe simboluri: marja 1.035 MiB la I16).
- Comparația la bit a pașilor de după reluare (rata merge după ceas: nu are martor).

## Starea plăcii după
Windows; stick `cand-857j`; `D:\auto\teste.txt` consumat; `laborator-ocupat` LIBER; `punct-proba.ck` = proba A4 terminată (se poate rescrie).
