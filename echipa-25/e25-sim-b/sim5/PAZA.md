# SIM-5 · Paza liniei de bază — semnalul și diagnosticul

## Semnalul (2026-12-23 ~20:30, din rulări, înaintea oricărei comparații între felurile de mărire)
La aceiași pași, **L8-s1 (8 × 256) e mai slab decât S4-s1 (4 × 256)**: pasul 300: 2,7090 față de 2,6626; 600: 2,5135 față de 2,4424;
900: 2,3844 față de 2,3225 (biți/octet, `rezultate/sim5/S4-s1.json`, `L8-s1.json`). Pierderea scade lin la ambele; partea a doua a
pazei („cea mare nu iese mai slabă decât cea mică la aceiași pași”) **pică**. Același semn se vede și în cifrele SIM-2 ale lui e25-sim-a
(la 1.050 de pași: 6 × 256 2,3006, 4 × 256 2,2721; la 1.650: 2,1491 față de 2,1400) — citit din json-urile lor, nerulat de mine.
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

## Diagnosticul — ce a ieșit (2026-12-23 ~21:15; `rezultate/sim5/paza/*.json`, `cod/diag5.py`)
| rularea (600 de pași) | 150 | 300 | 450 | 600 | partea pașilor cu norma > 1 (pe sute de pași) |
|---|---|---|---|---|---|
| D4 = 4 × 256, rețeta de azi | 2,8916 | 2,6626 | 2,5301 | 2,4424 | 0,35 0,47 0,31 0,40 0,47 0,67 |
| D8 = 8 × 256, rețeta de azi | 2,9039 | 2,7090 | 2,5873 | 2,5135 | 0,40 0,36 0,21 0,10 0,15 0,24 |
| D8-fara = 8 × 256, fără tăiere | 3,1857 | 2,8829 | 2,7704 | 2,6930 | 0,26 0,01 0,03 0,02 0,02 0,00 |
| D8-lr = 8 × 256, lr 5e-4 | 2,9875 | 2,7595 | 2,6357 | 2,5568 | 0,47 0,60 0,50 0,67 0,65 0,78 |
- D4 și D8 refac la bit S4-s1 și L8-s1 → bucla de diagnostic e aceeași cu cea a probei.
- **Tăierea nu e cauza:** fără ea e mult mai rău (+0,18 la 600); norma trece de 1 mai ales în primii 100 de pași (până la 4,3), iar acele
  câteva salturi necontrolate strică pornirea. Predicția mea („D8-fara ≈ D8”) a fost **greșită**.
- **lr prea mare nu e cauza:** lr 5e-4 e mai rău (+0,043 la 600). Predicția mea („D8-lr mai bun”) a fost **greșită**.
- **Nicio greșeală de cod găsită** (pornirea greutăților: std 0,02, ieșirile ramurilor 0,02/√(2·straturi), poziții 0,02, ca la e25-sim-a;
  am urmărit adunarea straturilor de două ori). Probabil (nedovedit): la loturi atât de mici (2.048 de simboluri) și puțini pași, modelul
  adânc pornește mai încet; diferența scade pe drum (+0,046 la 300, +0,062 la 900, +0,047 la 1.200, +0,024 la 1.650).
- Paza, cum am scris-o în `PREDICTIE.md` (la ≤ 1.675 de pași), **rămâne picată**. Nu schimb nici rețeta, nici pragul după cifre.
  **Brațele Gs, Gsr, Gz nu se rulează până nu hotărăște centrul.**

## Verificarea de după — PREDICȚIE (scrisă înaintea rulării)
L8-s1 dus până la 3.000 de pași (aceeași rețetă, în două bucăți de 1.500, cu stare salvată): cred că L8 trece sub S4 între pașii
2.000 și 3.000 și ajunge la 3.000 la **1,975–2,000** (S4: 2,0062). Șansa să fie sub S4 la 3.000: ~60 %. Asta n-ar schimba paza scrisă;
ar spune doar dacă modelul mare e mai bun „mai târziu”.

## Verificarea de după — ce a ieșit (2026-12-23 21:45; `rezultate/sim5/paza/L8-s1-3000.json`)
| pas | 1.500 | 1.800 | 2.100 | 2.400 | 2.700 | 3.000 |
|---|---|---|---|---|---|---|
| S4-s1 (4 × 256) | 2,1684 | 2,1197 | 2,0819 | 2,0529 | 2,0267 | 2,0062 |
| L8-s1 (8 × 256) | 2,1945 | 2,1405 | 2,0942 | 2,0541 | 2,0316 | **1,9989** |
- Modelul mare trece sub cel mic **abia între pașii 2.700 și 3.000** (la 3.000: −0,0073). Predicția (1,975–2,000, trecere între 2.000 și
  3.000) a fost corectă. Deci modelul mare învață cum trebuie, doar mai încet la început; la bugetul fișei (L8 = 1.675 de pași) e încă în
  partea lentă.
- Ce înseamnă pentru SIM-5 (**probabil**, nemăsurat): comparația dintre felurile de mărire (Gs, Gsr, Gz între ele) nu e atinsă de asta;
  comparația cu L8 la 1.675 de pași măsoară tocmai pornirea lentă a modelului mare (ce vrea mărirea să ocolească), deci un câștig al
  mărite­lor față de L8 ar putea fi mai mare decât la un buget mai lung.
- Aștept centrul să hotărască: (1) rulez Gs, Gsr, Gz la bugetul fișei, cu paza notată ca picată; sau (2) alt buget, scris dinainte.
