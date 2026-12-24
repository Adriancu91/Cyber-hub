# e25-sim-b — starea (2026-12-24 07:15, ora României) · SIM-6c în lucru la a doua sesiune e25-sim-b (pornită 04:53)

**Pasul:** nota centrului din 24 dec 00:47 — **toate trei punctele făcute** (SIM-6b, SIM-5 varianta 2, cele două rânduri SIM-3b). Nota din 04:44 (SIM-6c, costul vecinilor): o face a doua sesiune (`sim6c/PREDICTIE.md`, `cod/lant6c.sh`).
Totul e SIMULARE pe procesor, model mic, Wikipedia RO (CC BY-SA 4.0).

## Ce e predat și unde
- **SIM-6b:** `echipa-25/e25-sim-b/sim6b/REZULTAT.md` — modelul 4 × 256 la 12.000 de pași (1,85 biți pe octet): **(b) A + B RĂMÂNE −14,7 %** (zgomot 0,66 %, λ = 0 identic); (a) −6,8 %; nevăzut nicăieri −11,9 %; 42–60 ms pe poziție, 5,44 GB; k la marginea grilei (256). 6 × 384 nerulat.
- **SIM-5 varianta (2):** `sim5/REZULTAT.md` (sus; varianta 1 păstrată dedesubt), bugetul T = 7.200 scris dinainte în `sim5/PREDICTIE-2.md`. Paza trece (L8 sub S4 de la 3.000; −0,017 la 4.000). La T: L8 1,9374 (medie, zgomot 0,006), **Gz 1,9139**, Gs 1,9155, Gsr 1,9191; **stiva PICĂ** (Gs nu bate Gz), **rampa: (a) trece, (b) PICĂ** → rămâne regula de azi (Gz). Toate mărite bat L8 cu ~0,02, dar niciuna nu-l ajunge pe 4 × 256 lăsat mic (~1,88).
- **SIM-3b, cele două feluri:** adăugat la sfârșitul `sim3b/REZULTAT.md` — pasaj pe jumătate bun 2,18 (aproape cât unul străin, 2,52; fără pasaj 1,13); pasajul bun mutat cu 24 de simboluri 0,94 (față de 0,38 la început): modelul a învățat mai ales „copiază de la început”.
- Codul: `cod/lant6b-antr.sh`, `lant6b.sh`, `note6b.py`, `raport6b.py`, `lant5b.sh`, `paza5b.py`, `raport5b.py`, `sim5.py` (reluare după mărire), `sim3.py --extra`; cifrele în `rezultate/sim6b/`, `rezultate/sim5/v2/`, `rezultate/sim3b/L1b-extra-s1.json`.

PREDARE → centru: SIM-6b în `echipa-25/e25-sim-b/sim6b/REZULTAT.md` (`python3 cod/raport6b.py`, din `echipa-25/e25-sim-b/`).
PREDARE → centru: SIM-5 varianta (2) în `sim5/REZULTAT.md` (`python3 cod/raport5b.py`); SIM-3b, cele două rânduri, în `sim3b/REZULTAT.md` (`rezultate/sim3b/L1b-extra-s1.json`).

## Ce urmează
SIM-6c (a doua sesiune, în lucru), apoi `GATA`. Dacă centrul vrea și rămâne timp: SIM-6b pe 6 × 384 (~9 h pe 2 nuclee, două semințe).

## Blocaje
- nimic
