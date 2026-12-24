# SIM-R3 · Cât text de conversație trebuie — PREDICȚIA și regulile, scrise înainte de orice cifră (24 dec 2026, ora din commit)

**SIMULARE pe procesor.** Sarcina: nota centrului din 24 dec 11:42, punctul (2). Codul: `cod/simR2.py` neschimbat (are deja
`--felie-treceri` și `--felie-parte`), `cod/lantR2.sh`; datele ca la SIM-R2 (Wikipedia `cod/aduceR.py`, felia `cod/aduceT.py`,
aceleași sume SHA-256 ca în `date/MANIFEST.json` și `date/MANIFEST-T.json`, verificate azi).

## 0. Abaterea de la notă, scrisă înainte de cifre: 8× nu încape
Felia ocupă 10 % din poziții = 6.080 de ferestre văzute. 1× = textul lui f16 (380 de ferestre, 16 treceri). **8× ar cere 3.040 de
ferestre de conversație nevăzută de probă, dar textul feliei din Tatoeba în română are doar 2.242** (289.301 simboluri; restul de
6.700 de propoziții e proba feliei și nu se atinge). Cel mai mult text cu număr întreg de treceri: **3 treceri = 2.026 de ferestre =
5,33×**. Nu amestec altă sursă (ar schimba „felul feliei” față de proba ei). Deci treptele sunt **1×, 2×, 4×, 5,33×**, iar brațul
de 20 % folosește tot textul de 5,33× (6 treceri în loc de cele 4 ale lui „20 % la 8×”). Scris la Blocaje pentru centru.

## 1. Brațele (3.800 de pași × 16 ferestre, programul lr ca la SIM-R2: încălzire 100, cosinus până la 10 %)
| braț | felia | text felie | treceri | semințe | de unde |
|---|---|---|---|---|---|
| **f16** (1×) | 10 % | 380 ferestre | 16 | 1, 2 | SIM-R2, deja rulat |
| **f8** (2×) | 10 % | 760 | 8 | 1 | nou |
| **f4** (4×) | 10 % | 1.520 | 4 | 1 | SIM-R2, deja rulat |
| **f3** (5,33×, capătul de sus) | 10 % | 2.026 | 3 | 1, 2 | nou |
| **f6x20** (20 %, text 5,33×) | 20 % | 2.026 | 6 | 1 | nou |
| a (fără felie, doar pentru comparație) | — | — | — | 1, 2 | SIM-R2 |
Toate brațele noi rulează pe 2 fire, ca brațele SIM-R2, pe rând, după ce se termină SIM-Z.

## 2. Notele (la pasul 3.800)
**Nota nevăzută** = biți pe octet pe proba feliei (Tatoeba nevăzut, 640 de ferestre). **Diferența „pe de rost”** = proba feliei −
textul feliei (primele 380 de ferestre ale textului feliei, văzute de toate brațele). Raportez și proba Wikipedia.

## 3. Pragul (din nota centrului, neschimbat) și cum îl citesc
> **„Mai mult text ajută” cât timp fiecare dublare scade nota nevăzută cu peste 2 × zgomotul.**

**Zgomotul** = cel mai mare dintre |f16-s1 − f16-s2| și |f3-s1 − f3-s2| pe nota nevăzută (cele două capete). Dublările măsurate:
1× → 2× (f8 − f16) și 2× → 4× (f4 − f8); la fiecare: „ajută” dacă scade nota cu peste 2 × zgomotul, altfel „nu mai ajută de aici”.
Treapta 4× → 5,33× nu e o dublare: o raportez (f3 − f4) și scriu „încă ajută la +33 % text” doar dacă scade cu peste 2 × zgomotul;
altfel „nedovedit” — nu înseamnă că 8× nu ar ajuta. f8 și f4 au o singură sămânță: scris la verdict.
**Felia de 20 %** (nu are prag de la centru; îl scriu eu acum): față de f3 (același text), „pe conversație ajută” dacă nota nevăzută
scade cu peste 2 × zgomotul; separat, costul pe proba Wikipedia (f6x20 − f3), citit cu zgomotul Wikipedia din SIM-R2 (0,0034, prag
0,0067). Nu dau un verdict „merită” peste cele două: e o alegere de cântărit, a centrului.

## 4. Paza liniei de bază
- Codul și mașina refac SIM-R2: f16-s1 pornit din nou trebuie să dea la pasul 250 **aceeași notă la ultima cifră** (2,750146634777253);
  altfel accept ±0,002 și scriu abaterea; peste, mă opresc și caut.
- Toate brațele noi: nota pe proba Wikipedia scade la fiecare notare (fără urcări peste 0,005).
- O singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## 5. Ce cred că iese (predicția)
Din SIM-R2: f16 1,833 nevăzut (+0,668 pe de rost), f4 1,722 (+0,122). Zgomotul pe nota nevăzută: **0,004–0,010**.
- **f8:** nevăzut **1,76–1,79**, pe de rost **+0,30 … +0,45**. Dublarea 1→2: −0,04 … −0,07, **ajută**.
- Dublarea 2→4 (f4 − f8): **−0,04 … −0,07**, **ajută**.
- **f3:** nevăzut **1,69–1,71**, pe de rost **+0,05 … +0,10**; 4 → 5,33: −0,01 … −0,03, cred **„încă ajută”**.
- **f6x20:** nevăzut **1,60–1,65** (mai bun decât f3 cu ~0,06–0,10: „pe conversație ajută”), pe de rost +0,15 … +0,25; proba
  Wikipedia mai rea decât f3 cu **+0,015 … +0,030** (Wikipedia de 10 % mai puțină, cum a arătat brațul m din SIM-R2).
- Proba Wikipedia la f8 și f3: între f16 (1,906) și a (1,881), cu atât mai bine cu cât felia e mai variată.

## 6. Ce nu va spune proba
Nimic despre Kronos sau despre placă: model de 4 mil. parametri, o rulare scurtă, felia e Tatoeba (propoziții scurte), cel mult
0,08 simboluri pe parametru în felie. Nu spune nimic despre 8× (n-a încăput) și nici despre feliile de alte feluri. Spune doar, la mic,
până unde mai mult text de conversație (la aceiași pași) scade nota pe conversația nevăzută.

## 7. Abatere tehnică (adăugată la 15:17, după cifrele lui f8 și înaintea cifrelor lui f3 și f6x20)
La f3, 6.080 de poziții nu se împart exact la 3 treceri (3 × 2.026 = 6.078): prima pornire a căzut cu eroare. Reparat în
`cod/simR2.py`: ultimele 2 poziții vin dintr-o a patra amestecare a aceluiași text (deci 3,001 treceri); la f6x20, 6 × 2.026 = 12.156,
plus 4 (6,002 treceri). Pentru f16, f8, f4 fluxul e identic cu cel vechi (verificat: aceleași șiruri). Predicția și pragul nu se schimbă.
