# SIM-5 · Paza liniei de bază — semnalul și diagnosticul

## Semnalul (2026-12-23 ~20:30, din rulări, înaintea oricărei comparații între felurile de mărire)
La aceiași pași, **L8-s1 (8 × 256) e mai slab decât S4-s1 (4 × 256)**: pasul 300: 2,7090 față de 2,6626; 600: 2,5135 față de 2,4424;
900: 2,3844 față de 2,3225 (biți/octet, `rezultate/sim5/S4-s1.json`, `L8-s1.json`). Pierderea scade lin la ambele; partea a doua a
pazei („cea mare nu iese mai slabă decât cea mică la aceiași pași”) **pică**. Același semn se vede și în cifrele SIM-2 ale lui e25-sim-a
(6 × 256 la 1.075 de pași 2,2934, 4 × 256 la 1.050 de pași 2,2721) — citit din json-urile lor, nerulat de mine.
S4-s1 reface exact B0-s1 al lui e25-sim-a (2,8916 la 150, 2,0062 la 3.000): datele și codul sunt aceleași; semnalul ține de rețetă sau de model.
Am oprit lanțul înaintea brațelor Gs, Gsr, Gz.

## Diagnosticul — PREDICȚIE (scrisă înaintea rulărilor de diagnostic)
Rulez `cod/diag5.py` (aceeași buclă și aceleași loturi ca `sim5.py`, plus norma gradientului înainte de tăiere), 600 de pași:
D4 = 4 × 256 rețeta de azi; D8 = 8 × 256 rețeta de azi (trebuie să refacă L8-s1 la bit); D8-fara = 8 × 256 fără tăierea gradientului;
D8-lr = 8 × 256 cu lr 5e-4.
- Cred că tăierea la 1,0 e activă aproape la fiecare pas la ambele mărimi (norma > 1), dar cu AdamW asta schimbă puțin → D8-fara ≈ D8 (±0,02).
- Cred că lr 1e-3 e prea mare pentru 8 straturi cu loturi atât de mici (2.048 de simboluri) → D8-lr mai bun decât D8 la 600 cu 0,02–0,06,
  poate chiar sub D4. Dacă da, cauza e rețeta (lr), nu o greșeală de cod.
- Dacă niciuna nu schimbă semnul, caut în cod (pornirea greutăților, cum se adună straturile).
