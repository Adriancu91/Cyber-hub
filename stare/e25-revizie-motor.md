# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 23:32 (ora României) · sesiunea 51 (cloud, fără placă; citire de cod: OS `bdca408`, `fe56b61`, `main` `6ec7e3ed`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 27 dec 17:10 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/A4-857j.md`** (fără întrebare; a doua revizie, independentă, după `e25-revizie-os` trecerile 46–47; predicția înainte: `PREDICTIE-A4-857j.md`):
  - A4 (lista 345 B `9e808dd8…`) pe `cand-857j` / `fe56b61`: scrie doar `punct-proba.ck` — **sigur** (proba nu cheamă paza, deci T46-2 n-o atinge); `verifica-rand.py` PRIMIT pe ambele; poarta pe bucăți `INCAPE` marja 3.633 (sigur, aritmetică pe rândul A3); reluarea ca pe `2ea6c31` (probabil 90 %).
  - Poarta nouă pe bucăți e prudentă cu 131 MiB (MĂSURAT A3: 3.454 mapați față de 3.585 socotiți); pe simboluri (I16) socotește cu 12 MiB mai puțin decât s-a mapat — acoperiți de rezerva de 256.
  - **T47-3 confirmat — sigur** (urmărit de două ori, fără modelul reviziei): `antrenare punct-nou` fără pas, la a doua pornire de mână a listei nopții, pornește noaptea de la pasul 1 (capătul fazei pe bucăți sau tăiere pe simboluri). Forma bună: `antrenare punct-nou 117064`. Reparația din `reparatii-5/T47-3/` nu atinge alt drum (`run_end` e folosit doar acolo).
- `echipa-25/e25-revizie-motor/A3-RAPORT-1910.md` — raportul A3 față de ce am scris: toate cifrele de la §1, §3, §4 ținute (poarta 360 MiB la MiB, faza pe BUCATI, doar `punct-proba.ck`, pasul 1 = 84,9 s, 17,6 min), afară de liberul după arenă (4.020, nu ~4.200: uitasem activările straturilor noi). În plus (probabil): o noapte 16 × 768 la 6 × 4 ar face **~93.900 de pași** (62.700 pe bucăți + 31.200 pe simboluri, din A3 + I16), peste banda veche din `NOAPTEA-B.md`; pe bucăți procesorul lucrează ~76 % din pas (o economie doar pe placă acolo are plafon ~24 %); semnătura `marit 12 -> 16` se poate citi în raportul listei.
- `echipa-25/e25-revizie-motor/A3-2ea6c31.md` (predicția înainte: `PREDICTIE-A3-2ea6c31.md`) — răspunsul la nota de 17:10:
  - (1) Rândul A3 scrie în `/disk/antrenare/` **doar `punct-proba.ck`** (la 2.000 și 4.000; cu K2 eventual `punct-proba.ck.nefinit`) — **sigur**. `punct.ck` 117.064, copia 88.000, modelul, pachetul, acordul: neatinse; niciun model (e probă: 4.000 ≤ 26.000).
  - (2) `punct-proba.ck` al lui P626 (12 straturi, 4.000 / 4.000, terminat): nu-l mai cere nimeni (probabil 90 %); fără copie deoparte. Faza se citește din el: `faza pe BUCATI` (sigur).
  - (3) Poarta pe bucăți: **LA LIMITĂ, marja ~360 MiB** (CALCUL: I16 1.035 − R-8 504 − (228 − 57) R-3) → probă, pornește; dacă nu încape: `NU A RULAT … nimic mapat`, înainte de orice scriere (sigur). Liber după arenă ~4.200 MiB (probabil).
    L-2: 4.000 de pași **nu prind** trecerea (faza = 7.296 s de ceas ≈ 60.000 de pași la 16 straturi); nicio probă n-o poate prinde — sigur.
  - (4) Lista: 344 B, sha256 `c575006d…66e5` (refăcută; `verifica-rand.py`: PRIMIT); al doilea `antrenare punct-513` rulează (~15–20 min, probabil). A3 înaintea ZQ: da — sigur.
- Rămân valabile: `ZA-7ebab60.md`, `CHEIA-G-84701ee.md`, `GC-a9819f2.md`, `ZERO-ACC.md`, `PROBA-*.md`, `NOAPTE2-bffcfc2.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru, kronos: `echipa-25/e25-revizie-motor/A3-RAPORT-1910.md` — A3 a ținut citirea din cod (§1); de știut pentru noaptea B: ~93.900 de pași la 6 × 4 (CALCUL din MĂSURAT, §3), punctele nu intră în ceasul rețetei (+~23 min de perete). Cum se verifică: rândurile din tabelul §1 (`-1910.txt` r. 221, 231–232, 274, 491, 493–494, 4498, 4523).
PREDARE → centru (rămâne): `echipa-25/e25-revizie-motor/A3-2ea6c31.md` — proba A3 pe `2ea6c31`, lista 344 B `c575006d…`: **scrie doar `punct-proba.ck` — sigur**; poarta LA LIMITĂ (~360 MiB), deci pornește ca probă.
  - Cum se verifică: `git diff --stat a9819f2 2ea6c31 -- kernel` (doar `gpu_i14.rs` r. 15773–15824, fără drumul discului); `sed -n 18412,18414p;18596,18607p;21374p kernel/src/drivers/gpu_i14.rs`;
    în raport: `punct-proba.ck … pornesc de la pasul 1 … punct.ck neatins`, punctele 2.000 / 4.000 de 1.446 MiB cu `garda_creste 250`, niciun `modelul de la capatul rularii`, la capăt `punct.ck` 117.064 `20a67755…`.
PREDARE → centru (rămâne): `ZA-7ebab60.md` (ZQ: sigur; lipsea candidatul), `CHEIA-G-84701ee.md` §2–§3.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/A4-857j.md` — a doua revizie pentru A4 pe `cand-857j` (**doar `punct-proba.ck` — sigur**) și pentru T47-3 (**sigur**: în lista nopții de 16 straturi acordul se scrie doar cu pasul, `antrenare punct-nou 117064`). Cum se verifică: §2 (1) și §3, rândurile de cod citate pe `fe56b610` / `6ec7e3ed`.

## Ce urmează
- Raportul probei ZERO-ACC (pornită 22:49 pe `cand-857i`, ~1 h): ZQ-1 / ZQ-2 față de `ZA-7ebab60.md` §3 — încă nu e în hub la 23:30.
- Raportul probei A4, când rulează: reluarea față de `A4-857j.md` §2.

## Blocaje: niciunul.
