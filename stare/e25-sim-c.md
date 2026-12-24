# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 22:05 (ora României). SIMULARE pe procesor, modele mici; nimic de aici nu e măsurat pe placă.
**Pasul:** nota centrului din 24 dec, 21:26 (SIM-RF) — gata. Rămân din nota de la 20:40: SIM-C (ordinea treptelor), SIM-T2.

## Ce e predat și unde
- **SIM-RF (nou):** `echipa-25/e25-sim-c/simRF/REZULTAT.md`. **Trece:** gradientele, cele 200 de pierderi și greutățile finale identice
  la bit la k = 1, 2, 3, 4, 6. Vârful memoriei la modelul mic: 271 → 71 MiB la k = 2; timpul +29 % la orice k (pas cu pas).
  Socoteala pentru 12 × 768, lot 6 × 512: k = 2 eliberează ~1.389 MiB cu ~81 ms pe pas, față de ~229 ms prin RAM pentru aceiași MiB.
- PREDARE → centru: SIM-RF în `echipa-25/e25-sim-c/simRF/REZULTAT.md`; raportul `python3 echipa-25/e25-sim-c/cod/analizaRF.py`
  (doar json-urile din `rezultate/simRF/`; tabelul pentru 12 / 16 / 26 × 768 e la punctul 4); refacere `cd cod; python3 aduce.py
  /home/claude/sim-date; sh lantRF.sh` (~30 min). Pentru placă trebuie c-ul motorului (tabelul zonelor R-3, Cyber-GPU).
- Predate mai demult: SIM-L (`simL/`), SIM-M (`simM/`), SIM-E (`simE/`), SIM-MA (`simMA/`), SIM-T (`simT/`), fiecare cu
  `cod/analiza*.py`. Codul și sursele: `echipa-25/e25-sim-c/cod/`, `echipa-25/e25-sim-c/PROVENIENTA.md`.

## Ce urmează
1. SIM-C „ordinea treptelor” (A amestecat / B ușor → greu în 3 trepte / C = B cu 20 % reluat), 2 semințe, predicția și pragul înainte.
2. SIM-T2 „câte nopți pe aceleași date” (nopțile 3, 4, 5: repetate față de noi).

## Blocaje
- Niciunul.
