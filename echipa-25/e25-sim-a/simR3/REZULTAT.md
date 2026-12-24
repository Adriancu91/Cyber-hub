# SIM-R3 · Cât text de conversație trebuie — REZULTATUL (24 dec 2026, 16:58)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), brațele pe rând, pe 2 fire, ca la SIM-R2. Predicția și pragul:
`simR3/PREDICTIE.md` (în hub la 11:54, înaintea cifrelor; §7, abaterea tehnică a lui f3, la 15:17, înaintea cifrelor lui f3 și f6x20).
Toate brațele: 3.800 de pași × 16 ferestre; felia = conversație românească din Tatoeba (CC BY 2.0 FR), restul Wikipedia (CC BY-SA 4.0).
Cifrele: `rezultate/simR3/*.json` (noi) și `rezultate/simR2/*.json` (f16, f4, a); tabelele le scrie `python3 cod/analizaR3.py`.

## Pe scurt
**Mai mult text de conversație ajută până la 4× și apoi se oprește, la felia de 10 %.** De la 1× la 2× nota pe conversația
nevăzută scade cu −0,083, de la 2× la 4× cu −0,028 (ambele peste pragul de 0,011); de la 4× la 5,33× doar −0,003 (nedovedit).
Învățarea pe de rost scade la fiecare treaptă (+0,668 → +0,270 → +0,122 → +0,085). **8× n-a încăput** (Tatoeba în română e prea mic),
deci nu știu ce face o dublare întreagă după 4×; la 5,33× nu se mai vede nimic.
**Felia de 20 % (același text de 5,33×) ajută mult pe conversație (−0,076) și costă pe Wikipedia (+0,023).** Când textul ajunge,
pârghia nu mai e textul feliei, ci partea ei din pași.

## Tabelul (biți pe octet la pasul 3.800; mai mic = mai bine)
| braț | text felie | treceri | proba Wikipedia | **conversația nevăzută** | textul feliei | **pe de rost** |
|---|---|---|---|---|---|---|
| a (fără felie; s1 / s2) | — | — | 1,8829 / 1,8795 | 2,342 / 2,354 | 2,351 / 2,371 | −0,009 / −0,018 |
| **f16** 1× (s1 / s2) | 380 ferestre | 16 | 1,9062 / 1,9057 | 1,8313 / 1,8353 → **1,8333** | 1,182 / 1,148 | **+0,668** |
| **f8** 2× (s1) | 760 | 8 | 1,8992 | **1,7500** | 1,480 | **+0,270** |
| **f4** 4× (s1) | 1.520 | 4 | 1,8956 | **1,7219** | 1,600 | **+0,122** |
| **f3** 5,33× (s1 / s2) | 2.026 | 3,001 | 1,8980 / 1,8999 | 1,7220 / 1,7164 → **1,7192** | 1,637 / 1,631 | **+0,085** |
| **f6x20** felie 20 %, 5,33× (s1) | 2.026 | 6,002 | 1,9214 | **1,6460** | 1,469 | **+0,177** |

**Zgomotul** = cel mai mare dintre |f16-s1 − f16-s2| = 0,0041 și |f3-s1 − f3-s2| = 0,0056 → **0,0056**; 2 × zgomotul = **0,0113**.

## Verdictul, după pragul scris dinainte
- **1× → 2×:** 1,7500 − 1,8333 = **−0,0833** → **ajută**.
- **2× → 4×:** 1,7219 − 1,7500 = **−0,0281** → **ajută**.
- **4× → 5,33×** (nu e o dublare): 1,7192 − 1,7219 = **−0,0027** → **nedovedit** (nu înseamnă că 8× n-ar ajuta).
- Doar pe sămânța 1 (aceeași sămânță la toate treptele): 1,8313 → 1,7500 → 1,7219 → 1,7220: aceleași verdicte; ultima treaptă e 0,0000.
- f8 și f4 au o singură sămânță; diferențele lor (−0,083, −0,028) sunt de 15 și 5 ori zgomotul.
- **Felia de 20 %** față de f3-s1 (același text, aceeași sămânță): conversația nevăzută **−0,0759** → **„pe conversație ajută”**;
  proba Wikipedia **+0,0234** (peste pragul Wikipedia de 0,0067: **costă**); pe de rost +0,177 față de +0,085. Cât cântărește
  câștigul față de cost e alegerea centrului; eu nu dau un verdict peste cele două.

## Ce s-a mai văzut (în afara pragului)
- **Proba Wikipedia** e aproape aceeași la toate feliile de 10 % (1,896 … 1,906): mai variată e felia, puțin mai bine (f16 1,906, f8
  1,899, f4 1,896, f3 1,899); diferența f4 − f3 (−0,003) e în zgomot. Felia de 20 % costă cât a costat la SIM-R2 scoaterea a 10 %
  din Wikipedia (brațul m: +0,027), deci, **probabil**, din nou locul luat, nu repetarea.
- **Pe drum** (conversația nevăzută, sămânța 1): la pasul 2.000 f8 1,898, f3 1,886, f6x20 1,803; la 3.000 1,784 / 1,768 / 1,686.
  f6x20 e înainte de la primele note; la f3 diferența față de f4 rămâne mică pe tot drumul.
- **De ce se oprește la 4×, probabil:** la 4 treceri felia aproape nu se mai învață pe de rost (+0,12, sub pragul +0,21 al brațului b
  din SIM-R), deci mai mult text nu mai are ce repara; ce mai ajută e mai multă conversație în pași (f6x20).

## Paza liniei de bază
- **Codul și mașina refac SIM-R2 la bit:** f16-s1 pornit din nou dă la pașii 0, 250 și 500 exact notele din `rezultate/simR2/f16-s1.json`
  (`rezultate/simR3/paza-f16-s1.json`) ✔.
- Toate brațele noi: proba Wikipedia scade la fiecare notă (cea mai mare „urcare” −0,0001 … −0,0014; prag 0,005) ✔.
- Reparația din §7 nu schimbă f16, f8, f4 (aceleași șiruri, verificat). O singură mărime de model. Nicio greșeală găsită.

## Predicția față de ce a ieșit
| ce | prezis | ieșit | |
|---|---|---|---|
| zgomotul | 0,004–0,010 | 0,0056 | ✔ |
| f8 nevăzut / pe de rost | 1,76–1,79 / +0,30 … +0,45 | 1,750 / +0,270 | ✘ (puțin mai bine decât credeam) |
| 1→2 / 2→4 | −0,04 … −0,07 ajută / −0,04 … −0,07 ajută | −0,083 / −0,028 | verdicte ✔, cifrele ✘ (prima mai mare, a doua mai mică) |
| f3 nevăzut / pe de rost | 1,69–1,71 / +0,05 … +0,10 | 1,719 / +0,085 | ✘ / ✔ |
| 4 → 5,33 | −0,01 … −0,03, „încă ajută” | −0,003, „nedovedit” | ✘ |
| f6x20 nevăzut / față de f3 | 1,60–1,65 / −0,06 … −0,10 | 1,646 / −0,076 | ✔ |
| f6x20 pe de rost / Wikipedia față de f3 | +0,15 … +0,25 / +0,015 … +0,030 | +0,177 / +0,023 | ✔ |

## Ce n-a mers / abateri
- **8× n-a încăput:** textul feliei din Tatoeba are 2.242 de ferestre, 8× cere 3.040 (scris în `PREDICTIE.md` §0, înaintea cifrelor).
  Treapta de sus e 5,33×; felia de 20 % a avut 6 treceri, nu 4.
- **f3 a căzut la prima pornire** (6.080 nu se împarte la 3); reparat, 3,001 treceri (§7, înaintea cifrelor lui f3).
- f8, f4, f6x20: o sămânță. Mediile amestecă trepte cu 2 semințe și cu una; pe sămânța 1 singură iese la fel.

## Ce NU spune proba
Nimic despre Kronos mare sau despre placă. Model de 4 mil. parametri, o rulare scurtă (nu nopți la rând), felia e Tatoeba (propoziții
scurte, cel mult 261 de mii de simboluri, 0,06 simboluri pe parametru). La Kronos raportul text/parametri e altul, deci pragul „4×”
nu se mută ca cifră. Se mută doar sensul, **în simulare**: mai mult text de conversație ajută cât timp felia e încă învățată pe de
rost (aici, până pe la 4 treceri); de acolo, mai mult ajută o felie mai mare, cu prețul textului mare pe care îl înlocuiește.

## Refacerea
`python3 cod/aduceR.py /home/claude/sim-date`, `python3 cod/aduceT.py /home/claude/sim-date` (aceleași sume SHA-256),
`bash cod/lantR3.sh` (paza + cele 4 brațe, ~2,5 h pe 2 nuclee), `python3 cod/analizaR3.py`. Determinist.
