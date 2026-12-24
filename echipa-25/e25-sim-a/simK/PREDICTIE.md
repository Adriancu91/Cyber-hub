# SIM-K — predicția (scrisă 2026-12-24 21:50, ora României, înaintea oricărei cifre)

SIMULARE pe procesor (2 fire), model mic scris de noi. Pragul e al centrului (nota din 24 dec 21:26), copiat neschimbat:
**trece dacă simbolurile sunt aceleași și (1) e de cel puțin 3 ori mai rapid la 200 de simboluri.**

## Ce rulez
- Modelul: forma din `cod/model.py` (poziții învățate, LayerNorm înainte, GELU, cap legat), **4 × 256, context 512**,
  antrenat de la zero pe Wikipedia în română (aceleași date ca la SIM-1, `cod/aduce.py`), ~15 minute; dacă rămâne timp, și **8 × 256**.
  Modelele de la probele vechi au fereastra 128, deci nu ajung la 512: de aceea antrenez unul nou.
- Începuturile: din proba nevăzută, de 56 și de 256 de simboluri; 200 de simboluri noi.
- **(0)** la fiecare simbol nou, trecere întreagă prin tot contextul (capul doar pe ultima poziție, ca să fie cinstit față de (0)).
- **(1)** pe fiecare strat se țin cheile și valorile pozițiilor deja scrise (loc rezervat dinainte, pentru 512); simbolul nou
  rulează o singură poziție. Plus **(1c)**: aceeași memorie, dar lipită la fiecare simbol (copie a întregii memorii pe simbol),
  ca să se vadă cât costă felul acesta de a o ține.
- Alegerea: cel mai probabil; și T = 0,8 cu aceeași sămânță (același număr aleator pe pas, pentru (0) și (1)).
- Peste 512: (0-a) fereastra alunecă cu un simbol, trecere întreagă pe simbol (cum face azi `inferenta_bruta` după 512);
  (1-j) la context plin se păstrează ultimele 256 și se reface o dată memoria, apoi iar o poziție pe simbol.
  „Cât se pierde”: viteza și nota (biți pe octet) pe text nevăzut citit în flux, cu fiecare regulă de fereastră.

## Ce cred că iese
1. **Simbolurile:** la alegerea celui mai probabil, aceleași 200 din 200, la ambele începuturi (sigur aproape: diferențele
   sunt doar de rotunjire). La T = 0,8: tot aceleași; o abatere ar veni doar dacă un număr aleator cade fix pe o margine.
2. **Cea mai mare abatere a ieșirilor (logit):** ~1e-5 … 1e-4 pe 32 de biți; pe 64 de biți ~1e-12.
3. **Viteza (1) față de (0), pe simbol**, la 50 / 200 / 456 de simboluri deja scrise: ~×3 / ×8 / ×15
   (pe procesor, un simbol singur e dominat de costul fix al celor ~40 de operații mici, nu de înmulțiri).
   **Predicția: trece** (≥ ×3 la 200), cu o marjă destul de mare.
4. **Timpul pe simbol:** la (0) crește aproape liniar cu poziția; la (1) aproape plat (crește puțin, din atenție).
   (1c) e puțin mai lent ca (1) (copia e mică la 512), sub +20 %.
5. **Memoria lui (1):** 2 × straturi × context × lățime × octeți. 4 × 256 × 512 pe 32 de biți = 4 MiB pe un șir;
   la **12 × 768 × 512: 36 MiB pe 32 de biți, 18 MiB pe 16 biți**, pe un șir (× numărul de șiruri dintr-un lot).
6. **Fereastra plină:** (0-a) e exact „fereastra alunecă”, dar costă o trecere de 512 pe simbol; (1-j) e de ~×10 mai rapid,
   dar fiecare simbol vede doar 256–511 simboluri în loc de 511, deci nota e puțin mai slabă: **+0,005 … +0,02 biți/octet**.
   Cu poziții învățate (absolute), memoria nu se poate păstra când fereastra alunecă: toate pozițiile se schimbă.

**Notă 21:55 (înaintea cifrelor de viteză):** ora din titlu era scrisă greșit „21:55”; fișierul a urcat în hub la 21:50.
Antrenarea modelului: 900 de pași (lot 8 × 512), nu „~15 minute” cu mai mulți pași: 1.500 de pași ar fi ținut ~30 de minute,
peste bucata de 20 de minute. Nimic din predicție sau din prag nu se schimbă.
