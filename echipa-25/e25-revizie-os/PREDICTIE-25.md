# Predicția trecerii 25 — scrisă 2026-12-25 09:35, înaintea citirii codului
OS `main` tot `017a301b` (nimic nou). Trecerea citește, ca al doilea cititor, constatările L-1 / L-3 ale lui `e25-revizie-motor`
(`gata/economie-motor/R3-LEGAT-OS.md`, 08:38) și nota Cyber-GPU 505 (`integrare/cyber-gpu/C-210/nota-OS_C-210_R3_zone_moarte.md`).
- P1. L-1 se confirmă: la o rulare reluată (k pornește de la `r.done`), `dead_now` e fals la toți pașii, `check` nu rulează, iar rândul de
  pornire scrie totuși „verificata”. **80 %.**
- P2. Azi L-1 nu se atinge pe nicio cerere: `--fara-zone-moarte` cu `--punct-513` care chiar reia (punct pe disc) nu apare în nicio CERERE de probă
  din hub. **85 %.** Gravitate: mărunt azi (paza tăcută, nimic scris greșit).
- P3. L-3 se confirmă: cuvântul e refuzat cu faza pe bucăți și în faza a doua, deci noaptea nu poate avea R-3. **90 %.**
- P4. Masca `--greutati-o-data` luată doar la `k == 0`: la o reluare cu cuvântul primul pas iese „NU A RULAT” (vizibil, nimic stricat). **70 %.**
- P5. O reparație mică (≤ 30 de rânduri) pentru L-1 compilează pe `017a301b` peste lanțul de patru, 0 erori noi. **75 %.**
- P6. Biblioteca legată de OS e tot `d52979c`; verificarea `dl < dw` a sesiunii Cyber-GPU 505 nu e încă în OS. **80 %.**
