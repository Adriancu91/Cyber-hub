# SIM-5 · Felurile de mărire 4 → 8 — REZULTAT

**Varianta (2), bugetul lung (2026-12-24 06:50, ora României): rulată întreagă; ambele praguri ale fișelor PICĂ — rămâne regula de azi (Gz).**
Varianta (1) (oprită la pază, 23 dec) e păstrată neschimbată mai jos, cu cifrele ei.

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic, Wikipedia RO (CC BY-SA 4.0). Condițiile și pragurile: `PREDICTIE.md` (neschimbate);
bugetul și paza variantei 2: `PREDICTIE-2.md` (scris înaintea cifrelor). Cifrele: `rezultate/sim5/v2/*.json`; se refac cu `python3 cod/raport5b.py`
(din `echipa-25/e25-sim-b/`); rularea: `cod/lant5b.sh`. L8-s2 a fost rulat de a doua sesiune e25-sim-b (`cod/lant5b-invers.sh`, aceleași comenzi;
pe ambele mașini baza de 300 de pași și L8-s1 au ieșit identice la bit).

## Paza liniei de bază (varianta 2) — TRECE
- Nota scade lin la toate brațele (cea mai mare urcare între două note: +0,007).
- **L8-s1 e sub S4-s1 la 3.000 (−0,007), 3.500 (−0,011) și 4.000 (−0,017)**; la 4.020: 1,9404 (S4 nu are notă la 4.020; marja de 0,005 cerută
  am verificat-o la 4.000, ultima notă comună — scris în `cod/paza5b.py` înainte de rulare).
- Baza de 300 de pași reface S4-s1 la bit (2,662644); L8-s1 reface la bit vechiul L8-s1 (2,1945 la 1.500, 1,9989 la 3.000).

## Tabelul la T = 7.200 de pași mici (biți pe octet pe proba nevăzută, 640 de ferestre; mai mic = mai bine)
| braț | pași cu 8 straturi | la T | imediat după mărire | +100 de pași după mărire |
|---|---|---|---|---|
| L8-s1 (8 × 256 de la zero) | 4.020 | 1,9404 | — | — |
| L8-s2 | 4.020 | 1,9344 | — | — |
| **Gz** (regula de azi: copie cu ieșirile la zero, printre) | 300 mici + 3.852 | **1,9139** | 2,6626 (+0,0000) | 2,5773 |
| Gs (stivă întreagă) | 300 mici + 3.852 | 1,9155 | 2,7737 (**+0,1110**) | 2,5832 |
| Gsr (stivă + rampă, φ = 150) | 300 mici + 3.852 | 1,9191 | 2,6626 (+0,0000) | 2,5774 |
| S4-s1 (4 × 256, martor fără prag) | — | ~1,88 (1,8872 la 7.000; 1,8757 la 7.500) | — | — |

Zgomotul |L8-s1 − L8-s2| = 0,0060 → 2 × zgomotul = 0,0121. Media L8 = 1,9374.

## Verdictul după pragurile fișelor (neschimbate)
- **Stivă (Gs): PICĂ.** Gs e mai bun decât L8 cu 0,022 (peste 2 × zgomotul), dar **nu e mai bun decât Gz** (+0,0016, în zgomot) → rămâne regula de azi.
  Cât strică mărirea la Gs: +0,111 biți pe octet imediat, refăcut în ~25 de pași.
- **Stivă + rampă (Gsr): (a) TRECE** (nota după mărire = cea dinainte, exact), **(b) PICĂ**: Gsr nu e mai slab decât Gs peste 2 × zgomotul (+0,0036),
  dar nu e mai bun decât Gz (+0,0051, adică puțin mai slab, în zgomot).
- Fără prag: toate trei felurile de mărire sunt mai bune decât 8 × 256 de la zero cu ~0,02 (de ~3,5 ori zgomotul), dar **niciunul nu-l ajunge pe
  4 × 256 lăsat mic** la același timp (~1,88): la bugetul acesta, modelul mic rămâne cel mai bun.

## Față de ce am crezut (`PREDICTIE-2.md`)
- L8 la 4.020: am prezis 1,945–1,965 → 1,934–1,940 (puțin mai bine). Zgomotul: prezis 0,002–0,008 → 0,006 (potrivit).
- Gs: am prezis un salt de +0,3 … +1,5 și Gs mai bun decât Gz cu 0,003–0,015 → saltul a fost doar +0,11, iar Gs **nu** e mai bun decât Gz. **Greșit.**
- Șansele: Gs ~30 %, Gsr (b) ~25 % → ambele au picat. Gz „cam ca L8 (±0,01)” → greșit: Gz e mai bun decât L8 cu 0,024.

## Ce n-a mers / limite
- O singură sămânță la brațele mărite (ca în fișe); diferențele dintre Gz, Gs și Gsr (0,002–0,005) sunt toate sub zgomotul măsurat la L8.
- Bucățile au durat 10–17 minute; mașina din cloud și-a schimbat viteza pe drum (0,42–0,57 s pe pas mare). Bugetele sunt în pași, deci viteza nu schimbă cifrele.
- Reluarea unui model mărit din bucăți: verificată la bit pe Gz (24 de pași dintr-o dată = 12 + 12); la Gsr rampa se termină în prima bucată (150 < 1.284), după care blocul cu rampă e la fel ca unul obișnuit.

## Ce nu spune proba
Nimic despre placă sau Kronos (12 → 24 de straturi, alte mărimi, ore de antrenare); o singură sămânță la brațele mărite; lr constant, fără răcire.
Spune doar că, la acest model mic și la acest buget, nici stiva, nici stiva cu rampă nu bat regula de azi.

---

# Varianta (1) — păstrată neschimbată (23 dec)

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
