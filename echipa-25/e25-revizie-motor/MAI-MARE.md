# C-215 (C), „mai mare”: ce forme încap pe 8 / 24 / 48 GB și ce lucruri puse deoparte ar ajuta la un model mai mare

e25-revizie-motor, sesiunea 57, 2026-12-28 15:45–15:55 (ora României). Cloud, fără placă. **Doar hârtie: nimic de aici nu e pentru noaptea de 5 ianuarie și nimic nu intră în cod.**
Predicția, scrisă înainte: `PREDICTIE-MAI-MARE.md` (commit `c96425a`, 15:45). Socoteala: `sim-mai-mare/` (programul nostru; folosește biblioteca Cyber-GPU `8099672` ca dependență, neschimbată). Ieșirea întreagă: `sim-mai-mare/IESIRE.txt`; toate tabelele: `sim-mai-mare/TABEL.txt`.
Etichete: **MĂSURAT** = cifră din raportul plăcii; **CALCUL** = planul bibliotecii (aceeași funcție pe care o folosește OS-ul la poartă); **DEDUS** = judecată, neprobată; **NECUNOSCUT**.

## 1. Pe scurt (pentru rezumatul lui Adrian)
- **Pe placa de azi (8 GB), 16 × 768 e cea mai mare formă cu lotul de azi (6 × 4).** Cu lotul 3 × 8 (aceleași 24 de ferestre pe pas, pasul cu ~15 % mai lent) încap pe hârtie și **20 × 768 (155 M greutăți)** și **24 × 768 (183 M)**; 16 × 1.024 e la limită; 28 × 768 și tot ce e mai mare **nu încap**. (CALCUL)
- **Pe 24 GB încap toate formele cerute, până la 32 × 1.024 (420 M greutăți), cu lotul de azi și cu marje de 6–17 GB.** Pe 48 GB încap toate de două ori. (CALCUL pe un liber DEDUS)
- **Mai mare = mai puțini pași pe noapte:** o noapte de ~5 h face ~93.600 de pași la 16 × 768, ~62.400 la 24 × 768 (pe 8 GB, 3 × 8), ~34.400 la 32 × 1.024 (pe 24 GB). (DEDUS din pașii MĂSURAȚI)
- **O placă mai rapidă ajută doar pe jumătate din noapte:** în faza pe bucăți procesorul ține ~76 % din pas (MĂSURAT la A3), deci acolo placa nouă câștigă puțin. Cel mai mare câștig pentru o placă nouă e pe procesor, nu pe placă.

## 2. Cum am socotit și cum am verificat
- Poarta e cea din OS (P-A / R45-1): **pe simboluri** = arena planului pe simboluri − R-8 − R-3 + `acc` + zonele; **pe bucăți** = arena planului pe bucăți − R-3 + `acc` + zonele; zonele comune la toate. Marja = liber − rezerva 256 − ce ține; sub 512 = LA LIMITĂ (pragurile din `model_mare.rs`, neschimbate). Metoda e a Cyber-GPU (T535), lărgită de noi la alte forme.
- **Verificarea pe cifre de pe placă (sigur, de două ori: rândul din raport și ieșirea programului):**
  - 16 × 768 pe bucăți: programul dă **+3.631**; raportul A4 scrie `INCAPE (marja 3631 MiB)` (`ciclu-auto-20261228-0350.txt` r. 255) — la MiB.
  - 12 × 768 pe bucăți: arena + `acc` = 2.437 în program; placa a ales `arena aleasa 2436 MiB` (`ciclu-auto-20261226-1320.txt` r. 214).
  - 16 × 768 pe simboluri: **+1.033**; Cyber-GPU (T536) dă +1.035 — încă nemăsurat pe placă (PF-4).
  - Pasul pe simboluri 16 × 768: ~356 ms din formulă; MĂSURAT 351,1 ms (I16). Pe bucăți: linia prin 91,4 ms (12 straturi, P626) și 116,1 ms (16 straturi, A4 r. 1240) = ~17,3 ms + ~6,2 ms pe strat.
- **Liberul:** 8 GB = 7.474 MiB (MĂSURAT). 24 GB ≈ 23.856, 48 GB ≈ 48.430 (DEDUS: memoria − aceiași 718 MiB luați azi − heap-ul GSP mai mare cu 2 / 4 MiB, după Cyber-GPU 534). ECC pornit pe A5000 / A6000 ar lua o parte (NECUNOSCUT cât); marjele de mai jos sunt atât de mari încât nu schimbă nimic, afară de un singur rând (§4).
- **E 1.024:** planul se face (CALCUL), dar programele lanțului nu sunt verificate la această lățime (C-205), iar biblioteca refuză azi orice altă lățime decât 768 și peste 24 de straturi (`model_mare.rs` r. 45 și 93–105, sigur). Deci 28 / 32 de straturi și E 1.024 sunt „linie nouă”, nu doar o cifră.

## 3. Placa de azi (8 GB, liber 7.474 MiB)
Ce ține placa pe fiecare fază (MiB) și marja peste rezervă; cea mai bună formă a fiecărui rând e îngroșată.

| Forma | Greutăți | Lotul | Pe simboluri | Pe bucăți | Pasul simb. / buc. (DEDUS) | Pași pe noapte |
|---|---|---|---|---|---|---|
| 12 × 768 (azi) | 98 M | **6 × 4** | 4.826 → ÎNCAPE +2.392 | 2.804 → +4.414 | ~275 / ~91 ms | ~119.500 |
| 16 × 768 (noaptea nouă) | 126 M | **6 × 4** | 6.185 → ÎNCAPE +1.033 | 3.587 → +3.631 | ~356 / ~116 ms | ~93.600 |
| 20 × 768 | 155 M | 6 × 4 | 7.544 → **NU ÎNCAPE −326** | 4.370 → +2.848 | ~437 / ~141 ms | (~76.900) |
| 20 × 768 | 155 M | **3 × 8** | 5.407 → ÎNCAPE +1.811 | 3.820 → +3.398 | ~504 / ~141 ms | ~73.600 |
| 24 × 768 | 183 M | **3 × 8** | 6.386 → ÎNCAPE +832 | 4.511 → +2.707 | ~597 / ~165 ms | ~62.400 |
| 28 × 768 | 211 M | 3 × 8 | 7.365 → **NU ÎNCAPE −147** | 5.202 → +2.016 | ~691 / ~190 ms | — |
| 32 × 768 | 240 M | 3 × 8 | 8.344 → **NU ÎNCAPE −1.126** | 5.892 → +1.326 | ~784 / ~215 ms | — |
| 16 × 1.024 | 219 M | 3 × 8 | 6.912 → **LA LIMITĂ +306** | 5.204 → +2.014 | ~697 / ~116–193 ms | (~62.900, doar ca probă) |
| 20 × 1.024 | 269 M | 3 × 8 | 8.481 → **NU ÎNCAPE −1.263** | 6.389 → +829 | ~859 ms | — |
| 24 × 1.024, 32 × 1.024 | 320 / 420 M | orice | NU ÎNCAP (−2.832 / −5.970 la 3 × 8) | NU ÎNCAP | — | — |

- Lotul 12 × 2 (mai puține adunări, pas mai scurt cu ~8 %) **nu încape pe simboluri la nicio formă, nici la 12 × 768** (−358). Pe 8 GB rămâne închis.
- **Faza pe simboluri e mereu cea strâmtă** (de 1,4–1,7 ori mai mult decât pe bucăți). Pe bucăți încape tot până la 20 × 1.024 (acolo doar la 3 × 8).
- **Marja de la 24 × 768 (+832) e reală, dar mică:** zonele sunt DEDUSE ±10 % (~±60 MiB aici), iar la a doua antrenare dintr-o pornire liberul e mai fărâmițat. Ar trece ca probă întâi.
- Pasul pe bucăți la E 1.024: banda e între „ca la 768” (dacă procesorul rămâne frâna) și „partea pe strat × 1,78” (dacă placa devine frâna). NECUNOSCUT care dintre ele.

## 4. Placa următoare (24 GB / 48 GB)
- **24 GB (3090 / 3090 Ti / A5000):** toate formele încap la 6 × 4, cu marja cea mai mică **+6.090 MiB la 32 × 1.024**. Lotul 12 × 2 încape până la 24 × 1.024 (+3.628); la 32 × 1.024 × 12 × 2 lipsesc 2.552 (singurul rând pe care ECC sau o eroare de ±10 % l-ar putea schimba: oricum nu încape). CALCUL pe liber DEDUS.
- **48 GB (A6000):** toate, cu ≥ +22.000 MiB. Pentru formele cerute **48 GB nu aduce nimic în plus față de 24 GB** (doar loc pentru forme și mai mari sau loturi mai mari, DEDUS).
- **Pași pe noapte pe placa nouă (DEDUS):** pasul pe simboluri împărțit la raportul SM-urilor (82 / 64 / 84 față de 48) sau al benzii (936 / 768 / 768 față de 608 GB/s; cifrele din `raspuns_C-210_placa_noua.md`), după ce „48” e scos din socoteli. Pe bucăți se scurtează doar partea plăcii (~24 %).

| Forma (lotul) | 3070 Ti azi | 3090 | A5000 | A6000 |
|---|---|---|---|---|
| 16 × 768 (6 × 4) | 93.600 | 115.900–122.300 | 105.000–107.800 | 105.000–123.800 |
| 24 × 768 (12 × 2; pe 8 GB 3 × 8) | 62.400 | 83.400–88.100 | 75.300–77.400 | 75.300–89.200 |
| 16 × 1.024 (12 × 2) | (doar probă) | 81.800–85.900 | 74.500–76.400 | 74.500–87.000 |
| 24 × 1.024 (12 × 2) | nu încape | 56.300–59.200 | 51.400–52.700 | 51.400–59.900 |
| 32 × 1.024 (6 × 4) | nu încape | 41.800–43.800 | 38.200–39.200 | 38.200–44.300 |

- Simboluri pe noapte = pași × 12.288. Simboluri pe greutate într-o noapte: 16 × 768 ~9,1; 24 × 768 ~4,2 (8 GB) / ~5,6–5,9 (3090); 32 × 1.024 ~1,2–1,3 (3090). CALCUL. **Cât text trebuie ca să nu învețe pe de rost e partea lui Kronos**; eu dau doar pașii.

## 5. Lucrurile puse deoparte: de la ce mărime ar începe să aducă ceva
| Lucrul (unde e scris) | Azi | De la ce mărime aduce | De ce | Etichetă |
|---|---|---|---|---|
| **R-4 „refac în loc să țin”** (`act` din `u`, apoi LN; Cyber-GPU `C-210_ECONOMIA_MOTORULUI.md` §6) | nelegat | **20 × 768 pe 8 GB**: `act` (−720 MiB) + LN (−360) acoperă cei 326 lipsă la 6 × 4, pentru ~+25 ms → ~462 ms față de 504 la 3 × 8: **~8 % mai iute** | memorie → lotul rapid | CALCUL memoria, DEDUS timpul |
| R-4 la 24 × 768 pe 8 GB | — | **nu aduce**: `act` + LN = 1.296 < 1.685 lipsă; tot stratul refăcut (+21 %) e mai lent decât 3 × 8 | — | DEDUS |
| **M-1 starea AdamW în RAM** (`PROBE-1.md` M-1, blocată de lipsa de RAM sub 4 GiB; `adam_ram`) | blocat | **doar 28 × 768 și 32 × 768 pe 8 GB** (3 × 8: +1.466 / +704), cu pasul +38 % (691 → 952 ms la 28 × 768); pe 24 / 48 GB nu e nevoie la nicio formă cerută | m și v urcă și coboară la fiecare pas (12,4 / 13,5 GB/s MĂSURAT) | CALCUL memoria, DEDUS timpul |
| **VITEZA nr. 5, fără `acc`** (`stare/cyber-gpu.md`, predată OS, oprită implicit; n-am verificat dacă a rulat) | predat | crește cu modelul: −482 MiB la 16 straturi, −590 la 20, −698 la 24 (**îndreptat 28 dec 19:20:** −434 / −542 / −650; tabelul de simboluri rămâne, `E-CYBERGPU-538.md`), −1.603 la 32 × 1.024; pe 8 GB, împreună cu R-4, face loc la 20 × 768 la 6 × 4 cu marjă bună | `acc` = 4 B pe greutate | CALCUL |
| **Lotul 12 × 2** (mai puține adunări; Cyber-GPU T516) | închis pe 8 GB | **doar pe 24 GB**: −8 % la pas la toate formele (16 × 768: 329 față de 356 ms) | mai multă memorie de activări, mai puține lanțuri | CALCUL memoria, DEDUS timpul (lanțul la lot 12 e în afara măsurătorilor, 2–6) |
| **Lucrul procesorului în faza pe bucăți** (pregătirea pasului ~58 ms, trimiterea părților ~28,7 ms; `A3-RAPORT-1910.md` §3) | nelegat, neprobat | **la orice mărime, dar mai ales pe placa nouă**: pe 3090 faza pe bucăți la 16 × 768 rămâne ~105 ms, din care ~87 ms procesor | placa nouă nu-l scurtează | DEDUS |
| **E 1.024 în loc de mai multe straturi** (C-205) | neverificat | la același număr de greutăți costă cam la fel pe pas (16 × 1.024: 219 M la 605 ms; 24 × 768: 183 M la 518 ms ≈ aceeași rată pe greutate), dar cere programe verificate la altă lățime | lățimea = forme noi de programe | CALCUL memoria, DEDUS timpul |
| **Două plăci** (Cyber-GPU 534 §3) | nu acum | după o placă de 24 GB probată; sub ×2 | schimbul prin RAM | DEDUS (al lor) |
| **E-1 (sărim peste textul învățat)** | amânat „după Kronos-ul mărit” (`PROBE-1.md`) | NECUNOSCUT — învățarea e a lui Kronos | — | NECUNOSCUT |
| Harta greutății, ieșirea ieftină, stiva / rampa la mărire (`PROBE-1.md`, „Ce a ieșit”) | n-au trecut | nu le-aș redeschide pentru mărime: au picat pe criteriul lor, nu din lipsă de mărime | — | — |
| R-3, R-8, zonele comune, VITEZA nr. 4 | deja în noapte | — (sunt în cifrele de mai sus) | — | — |

## 6. Predicția față de ce a ieșit
- MM-1 **pe jumătate NU:** 20 × 768 la 6 × 4 nu încape (−326, DA), dar la 3 × 8 încape larg (+1.811), nu „cel mult la limită”.
- MM-2 **NU:** 24 × 768 încape la 3 × 8 (+832), 16 × 1.024 e la limită (+306). Subestimasem R-3 + R-8 + 3 × 8 împreună.
- MM-3 DA · MM-4 DA (+10.242 la 24 × 1.024) · MM-5 DA (și pe 24 GB) · MM-6 DA (437 / 518 / 605 ms, în ±15 %).
- MM-7 **NU:** 24 × 768 face cu ~30–33 % mai puțini pași, nu 35–40 % (pe bucăți pasul crește mai încet decât aritmetica).
- **4 / 7.** Pragurile n-au fost schimbate.

## 7. Ce oprește azi o formă mai mare în cod (citit, nimic de schimbat acum)
- **OS, sigur (urmărit de două ori: funcția și testul ei):** o rulare din pachet primește doar 12 sau 16 straturi × E 768, 12 capete, context 512; orice altă formă e refuzată după nume, înainte de orice plan sau mapare (`shell/antrenare_mini.rs` r. 1188 și 1194–1207, chemată din `drivers/gpu_i14.rs` r. 15532; testul `recipe_arch_513_self_test` refuză 20 de straturi). Comentariul de acolo: peste 16 × 768 trebuie „da”-ul lui Adrian (C-205). Mărirea știe doar 12 → 16 (`gpu_i14.rs` r. 15794–15804). Cod OS citit: `c8d2cb7`.
- **Biblioteca, sigur:** `model_mare::check_shape` primește doar E 768 și 1–24 de straturi (r. 45, 93–105); poarta OS o cheamă (`gpu_i14.rs` r. 16323), deci și ea ar refuza 28 / 32 de straturi.
- Deci pentru oricare formă din §3–§4 trebuie, pe rând: hotărârea lui Kronos + „da”-ul lui Adrian, lista formelor din OS lărgită, limita bibliotecii lărgită și, la E 1.024, programele verificate în SIMULARE. Nicio slăbiciune: refuzurile sunt curate (nimic trimis).

## 8. Nevăzut
- Nicio cifră de forme noi nu e MĂSURATĂ; marjele sub ~300 MiB le spune doar o probă. Pasul la E 1.024, la lotul 12 × 2 și pe plăcile GA102 e DEDUS.
- Faza pe bucăți la 3 × 8: pasul luat egal cu cel de la 6 × 4 (nemăsurat). Fără constatare de siguranță.
