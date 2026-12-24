# SIM-R2 · Felia repetată — PREDICȚIA (scrisă 24 dec 2026, 08:50, înaintea oricărei cifre a brațelor)

**SIMULARE pe procesor**, model mic 4 × 256 (ca la SIM-R), aceeași mașină, brațele pe rând. Cerut de centru în nota din
`SARCINA.md` (24 dec, 05:18): cazul lui Kronos — 10 % din fiecare lot dintr-un text mic repetat de ~16 ori, restul text proaspăt.

## 1. Ce se rulează (fixat acum)
- **Bugetul:** 3.800 de pași × 16 ferestre de 129 = 60.800 de ferestre (7,84 mil. simboluri), lr ca la SIM-R (încălzire 100,
  cosinus până la 10 %). Cod: `cod/simR2.py`, textul feliei: `cod/aduceT.py`.
- **Textul mare:** Wikipedia în română, același ca la SIM-R (`cod/aduceR.py`, 24 MB), aceeași probă nevăzută de 640 de ferestre.
- **Felul feliei = conversație:** propoziții românești din **Tatoeba** (scrise de oameni, CC BY 2.0 FR; e și în felia de
  conversație propusă pentru Kronos). 27.516 propoziții, în blocuri de câte 100 la rând, blocurile amestecate (sămânța 25);
  primele blocuri = **proba feliei nevăzută** (6.700 de propoziții, 90.411 simboluri; folosesc 640 de ferestre), restul = textul
  feliei (20.816 propoziții, 289.301 simboluri = 2.242 de ferestre). Adresa, SHA-256: `date/MANIFEST-T.json`.
- **Felia în flux:** 10 % din pozițiile fluxului = **6.080 de ferestre**, împrăștiate uniform (în fiecare lot 1 sau 2 din 16).
  Restul de 54.720 de poziții = Wikipedia proaspătă, o singură trecere prin primele 54.720 de ferestre (90 % din text).
| braț | felia | text de felie | treceri prin felie | semințe |
|---|---|---|---|---|
| **a** | fără felie: tot Wikipedia, 60.800 de ferestre (fluxul exact al lui SIM-R a) | — | — | 2 |
| **f16** | 10 % în tot fluxul | 380 de ferestre (49 mii simboluri) | 16 | 2 |
| **f4** | 10 % în tot fluxul | 1.520 de ferestre (196 mii; primele 380 sunt felia lui f16) | 4 | 1 |
| **f16r** (opțional) | aceeași felie ca f16, dar doar în ultima treime a pașilor (30 % din pozițiile ei) | 380 | 16 | 1, dacă rămâne timp |
Ordinea: a-s1, f16-s1, a-s2, f16-s2, f4-s1, f16r-s1.
- **Notele** (la fiecare 250 de pași și la sfârșit, biți pe octet): proba Wikipedia nevăzută; **proba feliei** (Tatoeba nevăzut,
  640 de ferestre); **textul feliei** (cele 380 de ferestre ale lui f16, comune tuturor brațelor; la a sunt nevăzute);
  textul Wikipedia propriu (640 de ferestre fixe). **Diferența feliei** = proba feliei − textul feliei.

## 2. Pragurile (din nota centrului, neschimbate) și cum le citesc
- **„Felia strică textul mare”** dacă nota pe proba Wikipedia urcă peste 2 × zgomotul: **media f16 − media a > 2 × |a-s1 − a-s2|**.
  Raportez și f4 − a, f16r − a (o sămânță).
- **„Felia se învață pe de rost”** dacă diferența probă − text propriu a feliei trece de cea a brațului b din SIM-R:
  b la final = +0,2149 (s1) și +0,2118 (s2), **media +0,2133** (din `rezultate/simR/b-s*.json`). Citesc pe media celor 2
  semințe ale lui f16, la ultimul pas; f4 și f16r (o sămânță) le raportez față de același prag.
- În plus (nu intră în prag): diferența feliei la a (ambele mulțimi nevăzute) arată cât de diferite sunt cele două bucăți de
  Tatoeba de la sine; o dau alături, ca să se vadă cât din diferența lui f16 e învățare pe de rost.

## 3. Paza liniei de bază
- **a trebuie să refacă SIM-R a:** același cod de flux, aceeași sămânță, același PyTorch 2.16 → aștept **aceleași cifre**
  (1,8829 / 1,8795 la final; la pasul 0 proba e deja identică: 3,886964). Dacă diferă cu peste 0,002, mă opresc și caut.
- Nota lui a pe proba Wikipedia scade la fiecare notare (fără urcări > 0,005). O singură mărime de model.

## 4. Ce cred că iese
- **a:** identic cu SIM-R (1,8812 media); zgomotul 0,0034, deci pragul 0,0067.
- **f16 − a pe proba Wikipedia: +0,010 … +0,025** → „felia strică textul mare”: **da**, dar mai ales pentru că f16 vede cu
  10 % mai puțin Wikipedia, nu pentru că felia e repetată. **f4 − f16 pe Wikipedia: în ±0,005** (repetarea feliei nu atinge mult
  textul mare). Încredere medie.
- **Diferența feliei la f16: +0,30 … +0,60** (16 treceri prin 49 de mii de simboluri, pe 4,2 mil. parametri) → „se învață pe de
  rost”: **da**. f4: +0,08 … +0,20 (sub prag). La a: în ±0,03.
- **Proba feliei:** a (n-a văzut conversație) cea mai slabă, ~2,3–2,6; f4 cea mai bună; f16 între ele, mai aproape de f4.
- **f16r:** pe Wikipedia în ±0,005 față de f16; felia învățată pe de rost cel puțin la fel de tare ca la f16 (aceleași 16 treceri,
  strânse). Încredere mică.

## 5. Ce nu va spune proba
Nimic despre Kronos mare sau despre placă: model de 4 mil. parametri, o singură rulare scurtă (nu nopți la rând), felia de aici are
49 de mii de simboluri, nu mărimea feliei lui Kronos, iar „conversația” e Tatoeba (propoziții scurte), nu toată felia propusă.
Brațul a nu vede deloc conversație, deci a − f16 amestecă două lucruri (mai puțin Wikipedia și felia repetată); f4 față de f16
le desparte doar pe jumătate.

## 6. Adăugat la 09:47 — brațul diagnostic m (după cifrele finale ale lui a-s1 și f16-s1, înaintea oricărei cifre a lui m)
Ca să despart „10 % mai puțin Wikipedia” de „felia repetată ca atare”: **m-s1** = exact fluxul lui f16-s1, dar ferestrele feliei
**nu intră în pierdere** (lotul are 14–15 ferestre Wikipedia, felia nu se învață deloc; `simR2.py --mascat`). Nu intră în niciun
prag. Rulez după f16r-s1, dacă rămâne timp. Am văzut deja: f16-s1 − a-s1 = +0,023 pe proba Wikipedia.
**Predicția:** m − a = **+0,008 … +0,018** (cea mai mare parte din cost vine din lipsa textului), deci f16 − m = **+0,005 … +0,015**
(felia repetată costă și ea ceva pe textul mare). Încredere mică.
