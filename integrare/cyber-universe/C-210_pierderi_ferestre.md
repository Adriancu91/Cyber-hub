# C-210 · Pierderea pe fiecare fereastră, scrisă în timpul antrenării din OS (P6-587)

**Pentru:** Kronos (harta greutății, E-1) și centrul (rândul nopții). **De la:** sesiunea OS, 2026-12-23.
**Răspunsul la întrebarea din `studiu/2026-12-23_programul-x10/PROBE-1.md` (E-1):** da. Motorul din OS scrie acum,
la cerere, pierderea fiecărei ferestre a unei rulări lungi #513, fără nimic nou pentru placa video.

## Cum se cere
Cuvântul `--pierderi-ferestre`, **ultimul** din rând, imediat după `--ferestre-pachet` (sau după `--faza-bucati`); nu cu `--ecran-ab`.
Oprit implicit: un rând fără el face exact ce făcea. Exemplu (rândul K-C1 + cuvântul; `tools/verifica-rand.py`: PRIMIT):
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --pierderi-ferestre`

## Ce se măsoară
Pierderea unei ferestre = media rândurilor ei de pierdere, exact cele din care placa face pierderea pasului (citite oricum
după fiecare pas, toate micro-loturile). Calculul e pe procesor; scrierea se face la fiecare punct de control (în timpul
pe care ceasul rețetei îl lasă deoparte) și la capăt, apoi fișierul se recitește și se compară. Cu adunarea pe același lot
(fără `--adunare-loturi`) nu se scrie: ar fi aceleași ferestre de două ori.

## Unde
`/disk/antrenare/pierderi-ferestre/<12 cifre hex = începutul sha256(semnătura punctului de control)>/`
(`proba-<…>` pentru o probă scurtă): `semnatura.txt` (semnătura întreagă) și câte un fișier `p<primul pas, 9 cifre>.kpf`.
O rulare reluată după o pană își rescrie bucata de după punctul ei de control, cu aceleași numere.

## Formatul KPF1 (little-endian)
| câmp | mărime |
|---|---|
| `"KPF1"` | 4 octeți |
| ferestre pe micro-lot (`--lot-513`) | u32 |
| micro-loturi pe pas (adunarea) | u32 |
| rânduri de pierdere pe fereastră (contextul; altul în faza pe bucăți) | u32 |
| primul pas (de la 1, ca în raport) | u64 |
| indexul în `ferestre.bin` al primei ferestre (`u64::MAX` = loturile nu vin dintr-o listă) | u64 |
| pași | u32 |
| pași × micro-loturi × ferestre pierderi | f32 fiecare |
| SHA-256 a tot ce e deasupra | 32 de octeți |

Pierderea cu numărul `n` (de la 0) din fișier este a ferestrei `inceput[prima + n]` din `ferestre.bin` — ordinea e chiar cea a
listei: `(pas · adunare + micro) · lot + j`. Mărime: 4 octeți pe fereastră (o noapte K-C1 ≈ 16 MiB).

## În raport
Un rând la capăt: `pierderea pe fereastra (--pierderi-ferestre, P6-587, C-210): <ferestre> ferestre in <N> fisiere (<KiB>) in <dosar>,
fiecare recitit la fel; cea mai grea … cea mai usoara …`. Dacă scrierea pică (disc plin): `OPRIT: <motiv> (antrenarea a mers mai departe)`.

## Probat
QEMU `kronos-gpu-antrenare-513-pierderi` (SIMULARE: 2 pași × 2 micro-loturi × 4 ferestre = 16 ferestre într-un fișier, recitit la fel);
forma rândului cu `tools/verifica-rand.py`. Commit-ul: în `stare/cyber-universe.md`.
