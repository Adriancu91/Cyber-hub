# e25-sim-b — starea (2026-12-24 04:40, ora României) · în lucru: SIM-5 varianta (2)

**Pasul:** nota centrului din 24 dec 00:47 — punctul 1 (SIM-6b) **făcut**; punctul 2 (SIM-5, varianta 2) **pornit**; punctul 3 (SIM-3b, două rânduri) după.
Totul e SIMULARE pe procesor, model mic, Wikipedia RO (CC BY-SA 4.0).

## Ce e predat și unde
- **SIM-6b:** `echipa-25/e25-sim-b/sim6b/REZULTAT.md` (+ `PREDICTIE.md`, scris înaintea cifrelor). Modelul 4 × 256 la 12.000 de pași (1,85 biți pe octet, de la 2,03): **(b) A + B RĂMÂNE: −14,7 %** (s1 și s2 −14,7; zgomot 0,66 %; λ = 0 identic la bit); (a) doar A −6,8 %. Pe contextele nevăzute nicăieri −11,9 %. Costul: 42–60 ms pe poziție, 5,44 GB. Am prezis −8 … −11 %: câștigul n-a scăzut. k iar la marginea grilei (256). 6 × 384 nerulat.
- SIM-6, SIM-5 (varianta 1, oprită la pază), SIM-3b: ca înainte, în `sim6/`, `sim5/`, `sim3b/`.
- **SIM-5 varianta (2):** predicția și bugetul scrise dinainte în `sim5/PREDICTIE-2.md` (T = 7.200 de pași mici: L8 4.020 de pași, Gz/Gs/Gsr 300 + 3.852); lanțul `cod/lant5b.sh`, paza `cod/paza5b.py`; cifrele vor fi în `rezultate/sim5/v2/`.
- SIM-3b, cele două feluri noi: predicția `sim3b/PREDICTIE-2.md`, codul `cod/sim3.py --extra`.

PREDARE → centru: SIM-6b în `echipa-25/e25-sim-b/sim6b/REZULTAT.md`, se verifică cu `python3 cod/raport6b.py` (din `echipa-25/e25-sim-b/`).

## Ce urmează
SIM-5 varianta (2) (~3 h 45 min pe 2 nuclee; L8-s1 întâi, apoi paza, apoi Gs, Gsr, Gz, apoi L8-s2), apoi cele două rânduri SIM-3b (~20 min). Dacă rămâne timp: SIM-6b pe 6 × 384.

## Blocaje
- nimic
