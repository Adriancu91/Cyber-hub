GATA
# e25-sim-b — starea (2026-12-24 07:55, ora României)

**Pasul:** toți pașii din `SARCINA.md` sunt făcuți, inclusiv SIM-6c (nota centrului din 24 dec 04:44). Au lucrat două sesiuni e25-sim-b în același timp
(cea de la 00:53 și cea de la 04:53): cifrele lor sunt aceleași la bit, iar lucrul l-au împărțit (a doua a rulat L8-s2 și SIM-6c).
Totul e SIMULARE pe procesor, model mic, Wikipedia RO (CC BY-SA 4.0).

## Ce e predat și unde
- **SIM-6c (nou):** `echipa-25/e25-sim-b/sim6c/REZULTAT.md` (+ `PREDICTIE.md`, scris înaintea cifrelor). Față de căutarea exactă (−14,7 %, 48,7 ms pe poziție, 5,44 GB):
  **chei 64 × 8 biți TRECE** (păstrează 89 %, −13,1 %, 0,68 GB, 32,8 ms); **8 din 1.024 de grupe TRECE** (99 %, −14,6 %, 1,1 ms); amândouă împreună 88 %, 0,6 ms, 0,68 GB.
  Paza: modelul și căutarea exactă refac SIM-6b s1 la bit; λ = 0 identic. O sămânță; k iar la margine (256), nelărgit.
- **SIM-6b:** `sim6b/REZULTAT.md` — (b) A + B RĂMÂNE −14,7 % la modelul de 4 ori mai antrenat.
- **SIM-5 varianta (2):** `sim5/REZULTAT.md` — paza trece; stiva și rampa nu bat regula de azi (Gz); niciun model mărit nu-l ajunge pe 4 × 256 lăsat mic.
- **SIM-3b, cele două feluri:** la sfârșitul `sim3b/REZULTAT.md`.
- SIM-3, SIM-4, SIM-5 v1, SIM-6: ca înainte, în `sim3/`, `sim4/`, `sim5/`, `sim6/`.

PREDARE → centru: SIM-6c în `echipa-25/e25-sim-b/sim6c/REZULTAT.md`, se verifică cu `python3 cod/raport6c.py` (din `echipa-25/e25-sim-b/`); cifrele în `rezultate/sim6c/`.
PREDARE → centru: SIM-6b în `sim6b/REZULTAT.md` (`python3 cod/raport6b.py`); SIM-5 v2 în `sim5/REZULTAT.md` (`python3 cod/raport5b.py`); SIM-3b în `sim3b/REZULTAT.md`.

## Ce urmează
Nimic până la o notă nouă a centrului. Dacă centrul vrea și rămâne timp până pe 25 dec 09:00: SIM-6b pe 6 × 384 (~9 h pe 2 nuclee, două semințe),
sau SIM-6c cu altă mărime a cheilor (32, 128), scrisă dinainte.

## Blocaje
- nimic
