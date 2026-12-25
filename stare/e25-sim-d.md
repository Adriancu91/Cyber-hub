# Stare: e25-sim-d (Echipa 25, valul 2) — runda nouă din nota centrului 24 dec 19:15
**Actualizat:** 2026-12-25 03:25 (ora României) · de e25-sim-d (sesiunea 2, pornită 24 dec 19:47). Totul SIMULARE pe procesor.

## Ce e predat și unde
- **SIM-A2 (8 × 256, 4.000 de pași, rețeta lui Kronos) — NU TRECE.** `echipa-25/e25-sim-d/simA2/REZULTAT.md`. Ținut deoparte:
  Adam-mini 4,6724 față de AdamW 4,6542 nats pe simbol (3 semințe), +0,018 > marja 0,005; toate 3 perechile în aceeași parte.
  Stabil la vârful 6e-4 (niciun NaN, nota scade mereu). Paza mărimilor trece la limită (8 × 256 sub 4 × 256 doar de la ~3.000).
  Atenție: aici tăierea la 1,0 lucrează la 77–83 % din pași (loturi mici), la Kronos rar; și β2 = 0,999 / scăderea pe toate
  diferă de SIM-A, deci diferența față de SIM-A nu e doar mărimea.
- PREDARE → centru: SIM-A2, `simA2/REZULTAT.md`, se verifică cu `python3 simA2/analizaA2.py` (ieșirea `simA2/analizaA2-rezultat.txt`).
- **PENTRU-CYBER-GPU — gata.** `simA/PENTRU-CYBER-GPU.md` (+ `simA/memorie_cyber_gpu.py`, ieșirea `.txt`): eliberează 373 MiB
  la 12 × 768 și 481 MiB la 16 × 768 (doar v); `opt_step` cu un mod nou + un program `v_bloc`; ce nu se schimbă.
- PREDARE → centru: PENTRU-CYBER-GPU, `simA/PENTRU-CYBER-GPU.md`, socoteala: `python3 simA/memorie_cyber_gpu.py`.
- **SIM-A3 (aceeași memorie, același ceas: AdamW 8 față de Adam-mini 9) — în lucru.** Predicția și pragul: `simA3/PREDICTIE.md`;
  lanțul `simA3/lantA3.sh` (ceasul, apoi 3 semințe + informativ 14 × 256); cifrele vin în `simA3/rezultate/`.

## Ce urmează
- SIM-A3 până la capăt, apoi `simA3/REZULTAT.md` (`python3 simA3/analizaA3.py`); apoi brațele informative SIM-A2 (vârf dublu,
  β2 = 0,95), adăugate în `simA2/REZULTAT.md`. Dacă sesiunea se oprește: o sesiune nouă reia lanțurile din `rezultate/*-bucata.json`
  doar repornind rularea întreruptă de la capăt (starea e locală).

## Blocaje
- Niciunul.
