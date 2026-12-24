# DP-DISEARA — citirea rândurilor DP de la 18:01–18:09 și cum se pot rula pe S230

**Data:** 2026-12-24 18:50 (ora României) · sesiunea 14 · doar citire de rapoarte și de cod, în cloud (SIMULARE / citire, nimic pe placă).
**Citit:** `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1801.txt`, `-1804`, `-1807`, `-1809`; OS `ca2d946` (candidatul rândurilor) și `be9219b` (`--nefinit-unde`).

## 1. Ce s-a întâmplat: niciun rând DP n-a rulat (sigur)
| raport | rândul | rândul din raport | ce scrie |
|---|---|---|---|
| `1801` | (r) 6 × 4, 20 de pași | r. 216 | `--ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); … nimic trimis` |
| `1804` | (b) 6 × 4, 200, `--mareste-16` | r. 201 | la fel |
| `1807` | (m) 3 × 8, 20 | r. 202 | la fel |
| `1809` | (a) 3 × 8, 200, `--mareste-16` | r. 201 | la fel |

- **De ce:** pachetul de pe disc e S230, cu faza pe bucăți. Fără `--faza-bucati`, `--ferestre-pachet` merge doar pe un pachet fără bucăți: `shell/antrenare_mini.rs:1393-1395` (pe `ca2d946`) refuză orice rețetă cu K ≠ 1. Rândurile DP au fost scrise pentru pachetul K-C1 / 1.9 (fără bucăți); pe S230 nu pot trece. **Sigur** (rândul din cod = textul din raport, de 4 ori).
- **Punctul 88.000:** neatins. Refuzul vine înaintea oricărei mapări sau trimiteri. În cele 4 rapoarte nu apare niciun rând `punctele de control`, `REIAU` sau `modelul de la capatul`. **Sigur.**
- **Restul rapoartelor e curat:** lanțul generării trece (3213 scrieri, abaterea logit-urilor 1,6e-5), antrenarea mini TRECE. VRAM liber 7474 MiB la fiecare rând. Arena pentru 12 × 768 e un CALCUL al planului, nu o măsurătoare: 4689 MiB la 6 × 512 și 3093 MiB la 3 × 512 (r. 214 / 199 / 200 / 199).
- **Greșeala mea:** în `PUNCT-88000.md` („O notă mică”) am scris că rândurile vor rula pe S230, doar cu alți biți. Nu am urmărit verificarea lui K din `package_windows_513`. Corect: pe S230 nu rulează deloc. Răspunsul despre punct rămâne valabil.

## 2. Cum se pot rula pe S230 fără să atingă nimic
**Varianta A (propunerea mea): scoți `--ferestre-pachet` din cele 4 rânduri.** Restul rămâne neschimbat:
- (r) `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 20 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune`
- (b) la fel, cu `--pasi-513 200` și ` --mareste-16` la capăt
- (m) `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 3 --pasi-513 20 --rata-kronos --start-pachet --adunare-loturi-8 --zone-comune`
- (a) la fel, cu `--pasi-513 200` și ` --mareste-16` la capăt

De ce merge:
- **Forma rândului.** `shell/ciclu.rs:1085-1135`: doar `--faza-bucati` și `--pierderi-ferestre` cer `--ferestre-pachet`. `--zone-comune` cere rulare lungă și `--pas-q8-adunare-2`. `--mareste-16` cere `--zone-comune` și `--start-pachet`. **Sigur.**
- **Mărirea.** `drivers/gpu_i14.rs:15561-15576` refuză doar 4 cazuri: `--date-reale`, lipsa startului din pachet, rularea scurtă, faza pe bucăți și lipsa zonelor comune. Ferestrele nu sunt cerute. **Sigur.**
- **Datele.** Fără ferestre, pașii iau datele lui Kronos de pe disc, cu sămânța 0 (`gpu_i14.rs:15528-15536` → `antrenare_mini.rs:334-361`; datele sintetice dacă discul nu le are). Sunt doar citite. Pozițiile se trag câte una pe fereastră (`date_bucati.rs:321-326`). Deci pasul 1 are aceleași 24 de ferestre, în aceeași ordine, la 6 × 4 și la 3 × 8. DP-1 (b) față de (r) și (a) față de (r) își păstrează sensul. Probabil (am urmărit drumul o dată).
- **Startul.** `package_start_513` (`antrenare_mini.rs:1151-1184`) citește `start_f32.kgr` al lui S230 și verifică forma 12 × 768. Nu se uită la K. A2 a pornit din el. **Sigur.**
- **Punctul și pachetul.** Prima încuietoare din `PUNCT-88000.md` rămâne: fără `--punct-513`, punctele sunt oprite. Rândurile au 20 / 200 de pași, deci sunt și probe. Pachetul e doar citit. **Sigur.**
- **Ce se pierde:** biții pasului 1 nu vor fi cei ai unui rând pe ferestrele S230 și nici cei ai rândului (r) de la `8890844`. Compari doar rândurile aceleiași seri între ele. Pentru DP (mărirea calculează aceeași funcție, memoria, viteza) ferestrele nu contează.

**Varianta B (nu o recomand): adaugi `--faza-bucati`.** Forma cere atunci `--punct-513 M` (`ciclu.rs:1103-1108`). Pe placă, `--mareste-16` se refuză „nu cu faza pe bucati” (`gpu_i14.rs:15569-15570`), deci (b) și (a) tot nu rulează. (r) și (m) ar rula doar faza pe bucăți: 128 de poziții în loc de 512 (`gpu_i14.rs:15273`). Memoria lor nu e cea a lui B. Punctul rămâne neatins (proba scrie în `punct-proba.ck`), dar măsurătoarea nu mai e cea cerută.

**Varianta C (nu): alt pachet pe disc** (`antrenare copiaza-pachet` cu un pachet fără bucăți). Rescrie S230 pe disc, adică exact ce trebuie să rămână pentru A2.

**Pentru B, de ținut minte (sigur, același rând din cod):** pe `ca2d946`, mărirea în OS nu se poate face împreună cu faza pe bucăți. Brațul B pe ferestrele S230 (K = 4) nu poate porni pe drumul O. Rămâne drumul W (startul 16 × 768 adus din Windows, L2 / L5 în `fa2e17d`). Asta se potrivește cu `B-PORNIRE.md` („drumul O refuză faza pe bucăți”).

## 3. Predicția mea pentru varianta A (scrisă înaintea rulării)
- Toate 4 trec de poartă și rulează, fără `NU A RULAT`: 85 %.
- DP-1 (b): biții pierderii pasului 1 = cei din (r): 80 %. DP-1 (a): |Δ| ≤ 1e-5 față de (r): 85 %.
- Poarta măririi: 6 × 4 nu dă `NU INCAPE` (`INCAPE` sau `LA LIMITA`): 80 %. 3 × 8 dă `INCAPE`: 85 %.
- DP-3, fără ne-numere în 200 de pași: 90 %. Riscul de NaN e mic la 200 de pași, din punctul de start al pachetului.

## 4. Rândul `--nefinit-unde` (`be9219b`) și punctul 88.000 (sigur)
Am citit și rândul probei (a) din „CERERE DE PROBĂ: be9219b”, cu `--punct-513 4000` și 170.000 de pași (o rulare care contează):
- Singurul loc care scrie un punct sau modelul de la capăt e blocul de la `gpu_i14.rs:20226` (`if ckpt_at(…)`). Pe `be9219b`, `ckpt_at` (r. 18455) cere `!nf_where`. Deci cu `--nefinit-unde` nu se scrie nici punct, nici model, la niciun pas, nici la o oprire. Cealaltă cale (tăierea simulată, r. 20221) e oprită pe placă: `ckpt_cut = 0` (r. 18083). Am urmărit drumul de două ori.
- Reluarea din 88.000 doar citește. Dacă reluarea ar fi refuzată, paza (`ckpt_513_guard`) oprește rularea înainte de primul pas: punctul nu are model scos și nu există acord.
- **Rândul care o dovedește:** `--nefinit-unde: puncte de control scrise in aceasta rulare: 0 (asteptat 0; …)` (r. 20519-20524). Și `antrenare punct-513` la început și la capăt, cu același sha256.
- Aceeași concluzie ca nota Cyber-GPU (`integrare/cyber-gpu/C-210/nota-OS_C-210_nota1801_scara.md`). Am citit-o după ce urmărisem codul.
