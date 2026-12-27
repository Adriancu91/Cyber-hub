# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 17:35 (ora României) · sesiunea 49 (cloud, fără placă; citire de cod: OS `2ea6c31` = P6-641 A3, în `main`; Cyber-GPU `367721c`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 27 dec 17:10 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/A3-2ea6c31.md`** (predicția înainte: `PREDICTIE-A3-2ea6c31.md`) — răspunsul la nota de 17:10:
  - (1) Rândul A3 scrie în `/disk/antrenare/` **doar `punct-proba.ck`** (la 2.000 și 4.000; cu K2 eventual `punct-proba.ck.nefinit`) — **sigur**. `punct.ck` 117.064, copia 88.000, modelul, pachetul, acordul: neatinse; niciun model (e probă: 4.000 ≤ 26.000).
  - (2) `punct-proba.ck` al lui P626 (12 straturi, 4.000 / 4.000, terminat): nu-l mai cere nimeni (probabil 90 %); fără copie deoparte. Faza se citește din el: `faza pe BUCATI` (sigur).
  - (3) Poarta pe bucăți: **LA LIMITĂ, marja ~360 MiB** (CALCUL: I16 1.035 − R-8 504 − (228 − 57) R-3) → probă, pornește; dacă nu încape: `NU A RULAT … nimic mapat`, înainte de orice scriere (sigur). Liber după arenă ~4.200 MiB (probabil).
    L-2: 4.000 de pași **nu prind** trecerea (faza = 7.296 s de ceas ≈ 60.000 de pași la 16 straturi); nicio probă n-o poate prinde — sigur.
  - (4) Lista: 344 B, sha256 `c575006d…66e5` (refăcută; `verifica-rand.py`: PRIMIT); al doilea `antrenare punct-513` rulează (~15–20 min, probabil). A3 înaintea ZQ: da — sigur.
- Rămân valabile: `ZA-7ebab60.md`, `CHEIA-G-84701ee.md`, `GC-a9819f2.md`, `ZERO-ACC.md`, `PROBA-*.md`, `NOAPTE2-bffcfc2.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru: `echipa-25/e25-revizie-motor/A3-2ea6c31.md` — proba A3 pe `2ea6c31`, lista 344 B `c575006d…`: **scrie doar `punct-proba.ck` — sigur**; poarta LA LIMITĂ (~360 MiB), deci pornește ca probă.
  - Cum se verifică: `git diff --stat a9819f2 2ea6c31 -- kernel` (doar `gpu_i14.rs` r. 15773–15824, fără drumul discului); `sed -n 18412,18414p;18596,18607p;21374p kernel/src/drivers/gpu_i14.rs`;
    în raport: `punct-proba.ck … pornesc de la pasul 1 … punct.ck neatins`, punctele 2.000 / 4.000 de 1.446 MiB cu `garda_creste 250`, niciun `modelul de la capatul rularii`, la capăt `punct.ck` 117.064 `20a67755…`.
PREDARE → centru (rămâne): `ZA-7ebab60.md` (ZQ: sigur; lipsea candidatul), `CHEIA-G-84701ee.md` §2–§3.

## Ce urmează
- Raportul probei A3, când apare: față de `A3-2ea6c31.md` §1, §3, §5 (pasul măsurat la 16 straturi pe bucăți, poarta, liberul după arenă).
- Raportul probei ZERO-ACC: ZQ-1 / ZQ-2 față de `ZA-7ebab60.md` §3.

## Blocaje: niciunul.
