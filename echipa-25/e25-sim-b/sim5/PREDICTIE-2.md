# SIM-5, varianta (2) · Felurile de mărire 4 → 8 la bugetul lung — PREDICȚIE (scrisă 2026-12-24 01:15, înaintea oricărei cifre a variantei 2)

SIMULARE pe procesor. Hotărârea centrului: notele din 23 dec 23:07 și 24 dec 00:47 (`SARCINA.md`). Restul condițiilor (rețeta, textul, brațele,
alegerile despre AdamW, pragurile fișelor, citirea mea a lui „mai bun decât L8” și zgomotul minim 0,002) rămân **exact** ca în `PREDICTIE.md`;
aici se schimbă doar bugetul. Cifrele vechi (varianta 1, oprită la pază) rămân separat în `REZULTAT.md` / `PAZA.md`.

## Bugetul, scris acum
Încrucișarea măsurată: L8-s1 trece sub S4-s1 între pașii 2.700 și 3.000 (`PAZA.md`). Centrul cere ca 8 × 256 să-l fi întrecut limpede pe
4 × 256 cu cel puțin 1.000 de pași înainte de capăt → L8 are nevoie de cel puțin ~4.000 de pași. Raportul de timp rămâne cel al fișei
(1.675 de pași mari = 3.000 de pași mici).
- **T = 7.200 de pași mici** (în loc de 6.000, care ar fi dat L8 doar 3.350 de pași, prea aproape de încrucișare).
- **L8** (s1, s2): 8 × 256 de la zero, **4.020 de pași**.
- **Gz, Gs, Gsr:** aceeași bază (4 × 256, sămânța 1, 300 de pași), apoi **3.852 de pași** cu 8 straturi ((7.200 − 300) × 1.675 / 3.000, rotunjit în jos ca în varianta 1).
- **S4** (martor): 4 × 256, sămânța 1 — curba până la 12.000 de pași vine din SIM-6b (aceeași rulare, la bit; verificat la pasul 3.000).
- Fiecare rulare tăiată în bucăți de cel mult ~1.350 de pași mari (~16 min), reluate din starea completă.

## Paza liniei de bază, pentru varianta 2 (scrisă acum)
(1) nota scade lin; (2) **L8-s1 e sub S4-s1 la fiecare notă de la pasul 3.000 până la 4.020** și la 4.020 cu cel puțin 0,005 biți pe octet.
L8-s1 se rulează primul; dacă (2) pică, mă opresc înaintea brațelor și raportez. (3) Baza de 300 de pași reface S4-s1 la bit.

## Ce cred că iese
- L8 la 4.020: **1,945–1,965**; S4 la 4.020: 1,96–1,975; zgomotul L8: 0,002–0,008.
- Gs: salt imediat după mărire (+0,3 … +1,5), refăcut în ~200 de pași; la T mai bun decât Gz cu 0,003–0,015.
- Gz la T: cam ca L8 (±0,01). Gsr: (a) trece exact; (b) aproape cât Gs.
- Șansa ca Gs să treacă pragul întreg: **~30 %**; Gsr prag (b): **~25 %**. (Mai mică decât în varianta 1: la buget lung, avantajul pornirii din model mic se șterge.)

## Ce nu va spune proba
Nimic despre placă sau Kronos; o singură sămânță la brațele mărite; lr constant, fără răcire.
