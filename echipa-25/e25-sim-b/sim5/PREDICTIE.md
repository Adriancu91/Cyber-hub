# SIM-5 · Felurile de mărire 4 → 8 straturi la același buget — PREDICȚIE (scrisă 2026-12-23 20:00, înaintea oricărei cifre)

SIMULARE pe procesor (2 nuclee). Aceeași rețetă și același text ca SIM-2 (e25-sim-a): Wikipedia RO (CC BY-SA 4.0),
aceeași împărțire și același vocabular (`date/MANIFEST.json`, SHA-256 identic), modelul `cod/model.py` (preluat de la e25-sim-a),
lot 16, fereastră 128, AdamW (0,9 / 0,95, wd 0,1), lr 1e-3 cu încălzire 100 de pași, apoi constant (ca la SIM-2), tăiere la 1,0.
Nota: biți pe octet pe aceleași 640 de ferestre ale probei nevăzute.

## Brațele (bugetele scrise de cercetaș în `e25-cercetas/probe/crestere-rezultat.txt`, neschimbate)
T = timpul a 3.000 de pași ai modelului 4 × 256.
- **L8** (s1, s2): 8 × 256 de la zero, 1.675 de pași. Zgomotul = |L8-s1 − L8-s2| la T.
- Baza comună a mărite­lor: 4 × 256, sămânța 1, 300 de pași; apoi 1.507 pași cu 8 straturi:
  - **Gz** (regula de azi): după fiecare strat vechi i se pune o copie a lui i cu ieșirile (proj, out) la zero → ordinea 1,1′,2,2′,3,3′,4,4′.
  - **Gs** (stivă întreagă): 1,2,3,4,1′,2′,3′,4′ — copii adevărate, fără zerouri.
  - **Gsr** (stivă + rampă): ca Gs, dar ramurile straturilor noi (5–8) se înmulțesc cu c, c = 0 la mărire, urcă liniar la 1 în φ = 150 de pași.
- Alegeri făcute ACUM, înainte de cifre: stările AdamW ale straturilor vechi rămân, ale celor noi pornesc de la zero (la toate trei);
  lr-ul rămâne 1e-3 după mărire; aceleași loturi după mărire la toate trei (aceeași stare a alegerii).
- Martor fără prag (doar context și paza liniei de bază): **S4** = 4 × 256, sămânța 1, 3.000 de pași (din el se ia și baza de la pasul 300).

## Pragurile (copiate neschimbat din fișele cercetașului)
- Din `fise/C-stiva-intreaga.md`: „Gs mai bun decât L8 **și** decât Gz cu cel puțin 2 × zgomotul la T → regula „stivă” trece la placă
  (după G-1 și DP). Altfel: rămâne regula de azi. De raportat și: nota imediat după mărire la Gs (cât strică).”
- Din `fise/C-rampa-masca.md`: „**Prag (a):** imediat după mărire nota Gsr = nota dinainte (≤ 0,002, pragul G-1a). **Prag (b):** la T,
  Gsr nu e mai slab decât Gs cu mai mult de 2 × zgomotul, și e mai bun decât Gz cu cel puțin 2 × zgomotul → regula „stivă + rampă”
  devine regula de mărire propusă lui Kronos.”
- Citirea mea, scrisă acum: „mai bun decât L8” = față de media L8-s1 și L8-s2. Dacă zgomotul iese foarte mic (< 0,002), îl iau 0,002
  (cât e și pragul G-1a), ca să nu dau „dovedit” din a treia zecimală.

## Paza liniei de bază (SIMULARI-COMUN.md), înaintea comparației
(1) L8 și S4: nota scade lin (fără urcări mai mari de 0,01 între două note la rând după pasul 300);
(2) două mărimi: la aceiași pași (≤ 1.675), L8 nu e mai slab decât S4. Dacă vreuna pică → mă opresc și caut greșeala.
(3) S4 trebuie să refacă B0-s1 al lui e25-sim-a (2,0062 la 3.000) la ±0,01 — arată că datele și codul sunt aceleași.

## Ce cred că iese
- S4 la 3.000: 2,000–2,012 (reface SIM-2). L8 la T: 2,08–2,12; zgomotul 0,003–0,010.
- Gz la T: cam ca L8, cel mult cu 0,01 mai bun (cei 300 de pași mici ajută puțin).
- Gs: nota sare imediat după mărire cu **+0,3 până la +1,5** biți/octet, se reface în ~100–200 de pași; la T mai bun decât Gz cu 0,005–0,02.
- Gsr: (a) trece exact (diferență 0, ca la SIM-2); (b) la T aproape cât Gs (în zgomot).
- Șansa ca Gs să treacă pragul întreg (mai bun și decât L8, și decât Gz, cu 2 × zgomotul): **~35 %**; Gsr prag (b): **~30 %**.
- Toate brațele de 8 straturi rămân mai slabe la T decât S4 (modelul mic face mai mulți pași; ca la SIM-2).

## Ce nu va spune proba
Nimic despre placă sau despre Kronos (12 → 24, alte mărimi, ore de antrenare); o singură sămânță la brațele mărite; regimul e
„departe de saturat”, ca la SIM-2 (lr constant, fără răcire).
