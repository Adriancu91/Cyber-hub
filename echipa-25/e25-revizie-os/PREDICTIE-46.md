# PREDICTIE-46 — trecerea 48 (2026-12-28 02:20): al doilea adaos la `PREDICTIE-44.md`, scris înaintea oricărei rulări A4

`PREDICTIE-44.md` și `PREDICTIE-45.md` rămân neschimbate. De la 00:46 `main` are P6-647 (T47-3, `1bf21e7`, `cand-857l`)
și P6-648 (ZERO-ACC unit, `2c84d39`; încă fără candidat). Lista A4 e tot `gata/economie/PROBA-A4-2ea6c31.txt` (345 B, `9e808dd8…8235`), fără `antrenare punct-nou`.

**Dacă A4 rulează pe `cand-857l` (are P6-647, n-are P6-648):** nimic nu se schimbă față de `PREDICTIE-45.md`. T47-3 atinge doar comanda `antrenare punct-nou`, iar lista A4 n-o are. Cred: DA (95 %).

**Dacă A4 rulează pe un candidat cu P6-648 (ZERO-ACC):**
11. Apare rândul `zona acc a adunarii (… MiB) = 0 din urcarea arenei, fara a doua scriere prin fereastra VRAM (P6-639, ZERO-ACC)` pe faza pe bucăți la 16 straturi, iar rândul nu e refuzat. Cred: DA (90 %). Mărimea e 478–484 MiB (la 12 straturi era 373 MiB, iar cele 4 straturi noi adaugă ~108 MiB). Cred: DA (70 %).
12. Pregătirea pasului 1 pe procesor ia sub 1 s, nu ~85 s. Cred: DA (85 %).
13. `liber dupa arena` rămâne cel de la A3, 4.020 ± 10 MiB, fiindcă zona `acc` era deja în arenă. Cred: DA (85 %).
14. Cu `ore-max 1`, tăierea vine cu ~700 de pași mai târziu decât fără P6-639 (cele ~85 s câștigate / ~115 ms pe pas). Cred: DA (60 %).

Condiția rămâne aceeași: ambele liste pe **același** candidat. Pe orice candidat, A4 scrie numai `punct-proba.ck`.
