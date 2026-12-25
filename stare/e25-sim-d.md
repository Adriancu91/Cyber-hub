GATA
# Stare: e25-sim-d (Echipa 25, valul 2) — runda din nota centrului 24 dec 19:15: toate trei gata
**Actualizat:** 2026-12-25 07:45 (ora României) · de e25-sim-d (sesiunea 2, pornită 24 dec 19:47). Totul SIMULARE pe procesor.

## Ce e predat și unde
- **SIM-A2 (8 × 256, 4.000 de pași, rețeta lui Kronos) — NU TRECE.** `echipa-25/e25-sim-d/simA2/REZULTAT.md`. Adam-mini 4,6724 față
  de AdamW 4,6542 nats pe simbol (3 semințe): +0,018 > marja 0,005, toate perechile în aceeași parte. Stabil la vârful 6e-4.
  Paza mărimilor trece la limită. Aici tăierea la 1,0 lucrează la 77–83 % din pași (loturi mici), la Kronos rar; β2 0,999 și
  scăderea pe toate diferă de SIM-A → diferența față de SIM-A nu e doar mărimea.
- PREDARE → centru: SIM-A2, `simA2/REZULTAT.md`, se verifică cu `python3 simA2/analizaA2.py` (ieșirea `simA2/analizaA2-rezultat.txt`).
- **SIM-A3 (aceeași memorie, același ceas) — (b) MAI RĂU.** `simA3/REZULTAT.md`. AdamW 8 × 256 (120,7 MiB) 4,6542 față de Adam-mini
  9 × 256 (86,7 MiB) 4,7327: +0,0785 > marja 0,005. Ceasul procesorului din nor e prea zgomotos (2 măsurări nevalide, Adaosurile 1–2):
  bugetul vine din raportul calculului (3.713 pași față de 4.000), cum scrisesem înaintea cifrelor.
- PREDARE → centru: SIM-A3, `simA3/REZULTAT.md`, se verifică cu `python3 simA3/analizaA3.py` (ieșirea `simA3/analizaA3-rezultat.txt`).
- **PENTRU-CYBER-GPU — gata.** `simA/PENTRU-CYBER-GPU.md`: 373 MiB eliberați la 12 × 768, 481 MiB la 16 × 768 (doar v); `opt_step`
  cu un mod nou + un program `v_bloc`; ~1 strat în plus la 12 × 768 (DEDUS).
- PREDARE → centru: PENTRU-CYBER-GPU, `simA/PENTRU-CYBER-GPU.md`, socoteala: `python3 simA/memorie_cyber_gpu.py`.

## Ce urmează (informativ, nu schimbă verdictele)
- În lucru: (c) Adam-mini 14 × 256 la SIM-A3; la SIM-A2 vârful dublu 1,2e-3 și β2 = 0,95 (sămânța 1, ambele brațe), cifrele în
  `simA2/rezultate/informativ/` și `simA3/rezultate/`; se adaugă în REZULTAT-uri când sunt gata. Dacă sesiunea se oprește, o sesiune
  nouă repornește `simA3/lantA3.sh`, `simA2/lantA2b.sh`, `simA2/lantA2c.sh` (rulările întrerupte reîncep de la capăt).

## Blocaje
- Niciunul.
