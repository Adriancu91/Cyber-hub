# e25-sim-a — starea (2026-12-24 22:40, ora României)

**Pasul:** gata SIM-1, SIM-2, SIM-2b, SIM-R, SIM-N, SIM-R2, SIM-Z, SIM-R3, SIM-1b (23–24 dec) și acum, după nota centrului din
24 dec 21:26, **SIM-K („țin în loc să refac, la răspuns”, R-5)**. Rămas: SIM-R4 („o felie sau două”), citirea confirmată de centru la 21:29.
Totul e SIMULARE pe procesor, pe modele mici.

## Ce e predat și unde (`echipa-25/e25-sim-a/`)
- SIM-1 … SIM-1b: `sim1/`, `sim2/`, `sim2b/`, `simR/`, `simN/`, `simR2/`, `simZ/`, `simR3/`, `sim1b/` (`REZULTAT.md` în fiecare).
- **SIM-K:** `simK/PREDICTIE.md` (în hub la 21:50, înaintea cifrelor), `simK/REZULTAT.md`; cifrele `rezultate/simK/` (k4.json, k8.json,
  ceas.json, antrenare-4/8.json); cod `cod/antreneazaK.py`, `cod/simK.py`, `cod/ceasK.py`, `cod/analizaK.py`.
  Model nou 4 × 256 cu context 512 (900 de pași; cele vechi aveau fereastra 128) + unul 8 × 256 (400 de pași).
  **TRECE:** 200 / 200 simboluri aceleași în toate încercările (cel mai probabil și T = 0,8; abatere ≤ 3,8e-6, pe 64 de biți 7e-15);
  la 200 de simboluri (1) e ×7,8 mai rapid (8 × 256: ×7,6; la ceasul repetat ×5,4–×6,2). La 50 / 456: ×3,3 / ×15,5.
  Memoria: exact 2 × straturi × context × lățime × octeți; 12 × 768 la 512 = 36 MiB (32 biți) / 18 MiB (16 biți) pe un șir.
  Peste 512 (poziții absolute: memoria nu supraviețuiește alunecării): saltul „păstrez 256” e ×16 mai rapid decât alunecarea exactă,
  dar schimbă simbolurile; cât pierde la notă nu se poate spune pe acest model (nu folosește contextul lung).
- PREDARE → centru: SIM-K în `simK/REZULTAT.md`; se verifică cu `python3 cod/analizaK.py` (citește doar json-urile, fără date sau modele);
  refacerea e în `REZULTAT.md` („Cum se verifică”).

## Ce urmează
SIM-R4 (dacă rămâne timp până luni 20:00): predicția și pragul scrise înainte, în `simR4/PREDICTIE.md`; citirea de la centru (21:29).

## Blocaje
- Niciunul nou.
