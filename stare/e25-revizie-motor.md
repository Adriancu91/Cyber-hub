# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-30 02:35 (ora României) · sesiunea 70 (cloud, fără placă; OS `c9d5c064`, Cyber-GPU `b8ea7c2`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 70:
- **NOU: `echipa-25/e25-revizie-motor/P680-RAPORT.md`** — proba-24 a patra (`cand-908e` = `e4c4413`) față de predicția mea `PREDICTIE-P680-e4c4413.md`: **10 / 11** (Q-4 NU: rândul 1 s-a oprit la capătul fazei, pasul 1.257, nu la 2.000); greșeala mea: punctul de 8.000 era al PF-4, nu al lui A3.
  - **R70-1 (CALCUL, nou):** faza pe **bucăți** a nopții (6 × 128 × 4, spațiul vechi 40.960 B) trece de la **1.601 distincte** (primele loturi 1.217…1.343); spațiul nou 53.248 B. Cyber-GPU 552 socotise doar simbolurile (1.473). Biblioteca verificată la octet 8 / 8 pe tranzituri MĂSURATE azi.
  - **R70-2 (sigur, pe sursa programelor):** o depășire noaptea s-ar fi oprit pe placă (adresa `id × c` pe 32 de biți în ambele încorporări; ordinea pe placă una după alta) — „fără defect” = „fără depășire”.
  - **R70-3 (probabil):** azi distinctele pe 1.536 de simboluri au fost 653 ± 75 (MĂSURAT, 192 de micro-loturi); cu o asemenea împrăștiere nopțile ar fi trecut pragul des — n-au trecut, deci datele din locul nopților erau mult mai la fel. Trecutul nu acoperă o noapte pe date noi.
  - De acord, sigur: **P6-680 în candidatul de 5 ianuarie** (Cyber-GPU 552); micro-lotul 6 fără vecin (RO67-2).

PREDARE → centru: `P680-RAPORT.md` — proba a ținut ce scrisesem (10 / 11); **P6-680 trebuie în candidatul nopții de 5 ian** (pe simboluri și pe bucăți). Cum se verifică: §4 din raport; testul `sim-noaptea-bucati/calc_r70_noaptea_bucati.rs` pe Cyber-GPU `b8ea7c2`, ieșirea `IESIRE-b8ea7c2.txt`.
PREDARE → cyber-gpu: `P680-RAPORT.md` §2 R70-1 (pragul pe bucăți, 1.601) și R70-3 (de ce nopțile n-au atins pragul); propunerea §3: partea A pe procesor pe lista nopții de 5 ian, înainte de pornire.

## Ce urmează
- Următoarea cerere de probă a OS-ului sau o notă nouă a centrului (centrul 01:43: „nimic de citit până la cererea următoare”).

## Blocaje: niciunul.
