# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 23:40 (ora României). SIMULARE pe procesor, modele mici; nimic de aici nu e măsurat pe placă.
**Pasul:** SIM-RF (nota 21:26) și SIM-C (nota 20:40, p. 1) — gata. Rămâne SIM-T2 (nota 20:40, p. 2).

## Ce e predat și unde
- **SIM-RF (nou):** `echipa-25/e25-sim-c/simRF/REZULTAT.md`. **Trece:** gradientele, cele 200 de pierderi și greutățile finale identice
  la bit la k = 1, 2, 3, 4, 6. Vârful memoriei la modelul mic: 271 → 71 MiB la k = 2; timpul +29 % la orice k (pas cu pas).
  Socoteala pentru 12 × 768, lot 6 × 512: k = 2 eliberează ~1.389 MiB cu ~81 ms pe pas, față de ~229 ms prin RAM pentru aceiași MiB.
- PREDARE → centru: SIM-RF în `echipa-25/e25-sim-c/simRF/REZULTAT.md`; raportul `python3 echipa-25/e25-sim-c/cod/analizaRF.py`
  (doar json-urile din `rezultate/simRF/`; tabelul pentru 12 / 16 / 26 × 768 e la punctul 4); refacere `cd cod; python3 aduce.py
  /home/claude/sim-date; sh lantRF.sh` (~30 min). Pentru placă trebuie c-ul motorului (tabelul zonelor R-3, Cyber-GPU).
- **SIM-C (nou):** `echipa-25/e25-sim-c/simC/REZULTAT.md`. După prag (2 semințe) B și C **bat** A (−0,012; 2z = 0,009);
  sămânța 3, adăugată după, arată zgomot mai mare (~0,008): B e mai bun pe toate 3 semințele (−0,011), C nu adaugă nimic.
  Câștigul apare abia în treapta grea, care cade peste răcire: probabil e al răcirii, nu al ordinii. Propun SIM-C2.
- PREDARE → centru: SIM-C în `echipa-25/e25-sim-c/simC/REZULTAT.md`; tabelul `python3 echipa-25/e25-sim-c/cod/analizaC.py`
  (doar `rezultate/simC/*.json`); refacere `cd cod; python3 aduce.py /home/claude/sim-date; bash lantC.sh A:1 A:2 B:1 B:2 C:1 C:2` (~55 min).
- Predate mai demult: SIM-L (`simL/`), SIM-M (`simM/`), SIM-E (`simE/`), SIM-MA (`simMA/`), SIM-T (`simT/`), fiecare cu
  `cod/analiza*.py`. Codul și sursele: `echipa-25/e25-sim-c/cod/`, `echipa-25/e25-sim-c/PROVENIENTA.md`.

## Ce urmează
1. SIM-T2 „câte nopți pe aceleași date” (nopțile 3, 4, 5: repetate față de noi).
2. Dacă centrul vrea: SIM-C2 (amestecat, dar treimea grea în răcire), ca să despartă ordinea de răcire.

## Blocaje
- Niciunul.
