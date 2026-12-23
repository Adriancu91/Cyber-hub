# SIM-5 · Felurile de mărire 4 → 8 — REZULTAT: **oprit la paza liniei de bază** (2026-12-23 ~21:50)

**SIMULARE pe procesor** (2 nuclee), model mic, Wikipedia RO (CC BY-SA 4.0). Condițiile și pragurile: `PREDICTIE.md`.
Diagnosticul pas cu pas: `PAZA.md`. Cifrele: `rezultate/sim5/*.json`, `rezultate/sim5/paza/*.json`; se refac cu `python3 cod/raport5.py`.

## Verdictul
**Niciun verdict pe pragurile fișelor (stivă, rampă): brațele Gs, Gsr, Gz nu s-au rulat.** Paza din `SIMULARI-COMUN.md` (și cum am
scris-o în `PREDICTIE.md`, înaintea cifrelor) cere ca modelul mare să nu fie mai slab decât cel mic la aceiași pași; aici **pică**,
deci m-am oprit și am căutat greșeala. N-am găsit una de cod; hotărârea de a merge mai departe e a centrului.

## Ce s-a rulat (biți pe octet pe proba nevăzută; mai mic = mai bine)
| pas | 300 | 600 | 900 | 1.200 | 1.500 | 1.650 | 3.000 |
|---|---|---|---|---|---|---|---|
| S4-s1 (4 × 256) | 2,6626 | 2,4424 | 2,3225 | 2,2346 | 2,1684 | 2,1400 | 2,0062 |
| L8-s1 (8 × 256) | 2,7090 | 2,5135 | 2,3844 | 2,2821 | 2,1945 | 2,1636 | 1,9989 |
L8-s1 la T (1.675 de pași, bugetul fișei): **2,1596**. L8-s2 (zgomotul) nu s-a rulat (era ultimul în lanț).

## Ce s-a aflat totuși
1. **Datele și codul sunt aceleași cu SIM-2:** S4-s1 reface la bit B0-s1 al lui e25-sim-a (2,8916 la 150, 2,0062 la 3.000).
2. **Modelul de 8 straturi e mai lent la început și trece înainte abia între pașii 2.700 și 3.000.** La bugetul fișei (1.675 de pași
   mari) e încă în partea lentă (+0,023 față de 4 straturi la 1.650).
3. **Nu e de vină tăierea gradientului** (fără ea: mult mai rău) **și nici lr-ul prea mare** (5e-4: mai rău). Ambele predicții ale mele
   despre cauză au fost greșite.
4. **Probabil (nemăsurat):** la fel și la SIM-2 al lui e25-sim-a — acolo, la 1.050 de pași, 6 × 256 (2,3006) e mai slab decât 4 × 256
   (2,2721), iar la 1.650 tot (2,1491 față de 2,1400), citit din json-urile lor. Deci câștigul „G mai bun decât L” din SIM-2 poate măsura în parte pornirea lentă a lui L.
5. Viteza pe mașina asta (din rulări): 4 straturi 0,325 s/pas, 8 straturi 0,685 s/pas (raport 2,11; o probă scurtă de 60 de pași
   dăduse 1,78; socoteala cercetașului: 1,79). Bugetele în pași ale fișei au rămas neschimbate.

## Ce n-a mers
- L8-s1 a durat 21 de minute (peste limita de 20 pe braț, din cauza notelor de pe drum); bucata a doua a verificării a fost tăiată în două.
- Rularea brațelor de mărire ar fi cerut ~55 de minute în plus; nu le-am pornit după ce paza a picat.

## Ce nu spune proba
Nimic despre felurile de mărire (nu s-au rulat). Nimic despre Kronos sau despre placă. Spune doar că, la acest model mic cu loturi de
2.048 de simboluri și lr constant, modelul de 2 ori mai adânc are nevoie de ~2.800 de pași ca să-l prindă pe cel mic.

## Ce propun centrului (de ales, cu bugetul scris dinainte)
(1) Gs, Gsr, Gz la bugetul fișei, cu paza notată „picată, fără greșeală de cod” lângă orice cifră; sau (2) un buget mai lung
(de exemplu T = 6.000 de pași mici), unde modelul mare a trecut deja de partea lentă, rulat în bucăți de ≤ 20 de minute.
