# Stare: e25-sim-d (Echipa 25, valul 2) — pasul (1) din listă gata; următorul: (1b) SIM-RSF-0
**Actualizat:** 2026-12-25 13:07 (ora României) · de e25-sim-d (sesiunea 2, pornită 24 dec 19:47). Totul SIMULARE pe procesor.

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

## Brațele informative (oprite de centru la 13:02; se terminaseră deja; nu schimbă verdictele)
- SIM-A3 (c) Adam-mini 14 × 256 (cât încape în aceeași memorie): 4,998, cu +0,346 peste AdamW 8 → mult mai rău (`simA3/REZULTAT.md`).
- SIM-A2, sămânța 1 (`simA2/rezultate/informativ/tabel.txt`): vârf dublu 1,2e-3 stabil și mai bun la ambele (AdamW 4,582), distanța
  Adam-mini +0,037; cu β2 = 0,95 distanța dispare (+0,001), dar ambele mult mai slabe (4,97) → pierderea vine cu β2 = 0,999 (un semn).

## Ce urmează (lista din notele centrului 25 dec 07:28, 09:55, 13:02)
- **Pasul următor: (1b) SIM-RSF-0**, doar numărat (fișa `idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §2), apoi (2) SIM-M16,
  (3) SIM-RF, (4) SIM-B „bucla”, (4b) SIM-RSF-1 doar dacă Pasul 0 trece, (4c) SIM-DI, (5) combinațiile fără Adam-mini (închis, R-2).
  O sesiune = un pas, cel mult ~3 ore.

## Blocaje
- Niciunul.
