# SIM-2b · Paza liniei de bază (23 dec 2026, ~20:40) — SIMULARE pe procesor

Cerută de `SIMULARI-COMUN.md` (centru, 19:25) înaintea oricărei comparații.

## 1. Reproducerea — TRECE
Rularea de aplatizare F (`rezultate/sim2b/F.json`, sămânța 1, codul nou `cod/sim2b.py`, mașina de azi) față de B0-s1 din SIM-1 (`rezultate/sim1/B0-s1.json`, alt cod, altă mașină):

| pas | F | B0-s1 | diferență |
|---|---|---|---|
| 0 | 3,886964 | 3,886964 | 0 |
| 750 | 2,379406 | 2,379406 | 0 |
| 1.500 | 2,168407 | 2,168407 | 0 |
| 2.250 | 2,068176 | 2,068176 | 0 |
| 3.000 | 2,006211 | 2,006211 | 0 |

Identic până la a 6-a zecimală (pragul era ≤ 0,002). Datele, vocabularul și alegerea ferestrelor sunt deci aceleași ca în SIM-1/SIM-2.

## 2. Scăderea lină — TRECE (până la pasul 3.250)
Nota scade la fiecare măsurare (la 250 de pași), fără niciun salt în sus. Se urmărește mai departe în `F.json` până la aplatizare.

## 3. Două mărimi la aceiași pași — trece doar pe jumătate (citit strict: NU trece devreme)
Din SIM-2: L (6 × 256) și B0-s1 (4 × 256) au văzut **exact aceleași ferestre** (aceeași sămânță). Zgomotul = |B0-s1 − B0-s2| la același pas.

| pas | L (6 str.) | S (4 str.) | L − S | zgomot |
|---|---|---|---|---|
| 300 | 2,7080 | 2,6626 | +0,0453 | 0,0057 |
| 600 | 2,4938 | 2,4424 | +0,0515 | 0,0155 |
| 900 | 2,3555 | 2,3225 | +0,0330 | 0,0061 |
| 1.200 | 2,2576 | 2,2346 | +0,0230 | 0,0070 |
| 1.500 | 2,1786 | 2,1684 | +0,0102 | 0,0032 |
| 1.800 | 2,1265 | 2,1197 | +0,0068 | 0,0052 |
| 2.100 | 2,0825 | 2,0819 | +0,0006 | 0,0015 |

Citit strict, regula („cea mare nu iese mai slabă la aceiași pași”) **nu trece** în primii ~1.500 de pași: modelul mare e mai slab, peste zgomot. Diferența scade însă tot timpul și ajunge în zgomot la pasul 2.100.

**Am căutat greșeala** (citit `cod/model.py` de două ori): pozițiile pornesc cu abaterea 0,02, aceeași ca simbolurile (nu de 50 de ori mai mare); capul e legat de tabelul de simboluri, fără înmulțiri în plus; ieșirile reziduale pornesc cu 0,02/√(2·straturi); pozițiile, LayerNorm și deplasările sunt scoase din „weight decay”; atenția e cauzală, 4 capete de 64. **N-am găsit nicio greșeală.** Explicația probabilă (nedovedită): un model mai adânc, cu același lr și aceeași încălzire scurtă, pornește mai încet și abia apoi recuperează. Nu e tiparul unei greșeli care umflă un câștig (aici modelul mare e cel dezavantajat, nu avantajat).

**Ce înseamnă pentru SIM-2:** comparația G/L/S de la T (pasul 3.000) cade în zona unde L și S sunt deja egale pas cu pas, deci verdictul SIM-2 rămâne în picioare; dar faptul că L e mai slab decât S la timp egal vine **și** din pornirea mai lentă a modelului adânc, nu doar din costul pașilor.
**Ce înseamnă pentru SIM-2b:** G-a și G-b pornesc dintr-un model deja învățat, deci pornirea lentă a modelului adânc de la zero nu le privește direct. Le compar cu S și la aceiași pași, ca să se vadă și asta.
