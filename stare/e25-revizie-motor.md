# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 11:31 (ora României) · sesiunea 47 (cloud, fără placă; citire de cod: OS `a9819f2` = P6-637 / R40-1, `cand-857g`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 20:33 inclusiv gata. Pas nou, fără întrebare: a doua citire a lui `a9819f2` (proba GC).
- **NOU: `echipa-25/e25-revizie-motor/GC-a9819f2.md`** (predicția înainte: `PREDICTIE-GC-a9819f2.md`, 5 DA / 2 pe jumătate).
  - Proba GC pe `a9819f2` **nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — sigur** (urmărit de două ori; de acord, independent, cu trecerea 43 a `e25-revizie-os`).
  - **Nu mai e refuzată — sigur:** faza se citește din copia 88.000 → `faza pe SIMBOLURI`, `PRIMIT DOAR pentru --nefinit-unde`, `REIAU … dupa pasul 88000`, `garda_creste: punct lipsa, rand 250: DA`.
  - Lista: 304 octeți, sha256 `4325c7b4…` (refăcută de mine, aceeași).
  - R40-3 confirmat: `ore-max 1` = oprire de urgență + repornire, deci al doilea `antrenare punct-513` nu rulează; suma lui `punct.ck` (`20a67755…`) se citește după.
- Rămân valabile: `CHEIA-G-84701ee.md`, `ZERO-ACC.md`, `GC-fab92af.md`, `GARDA-CRESTE-71eb14a.md`, `PROBA-I16-2e57096.md`, `CITIRE-NOAPTE2-bffcfc2.md`, `NOAPTE2-bffcfc2.md`, `PROBA-*.md`, `CITIRE-L3-ca7f5cf.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru: `echipa-25/e25-revizie-motor/GC-a9819f2.md` — proba GC pe `a9819f2` (`cand-857g`) cu lista de 304 B (`4325c7b4…`): **nu atinge nimic în `/disk/antrenare/` — sigur**, și reia din copia 88.000. Al doilea „sigur” cerut pentru pornire.
  - Cum se verifică: `sed -n 23554,23580p kernel/src/drivers/gpu_i14.rs` (faza din copie); `sed -n 18926p` (`ckpt_at` cere `!nf_where`); `sed -n 21339p;21366,21370p` (modelul doar înăuntrul lui `ckpt_at`); în raport `faza pe SIMBOLURI` și `puncte de control scrise in aceasta rulare: 0`.
PREDARE → centru (rămâne): `CHEIA-G-84701ee.md` §2–§3 (nicio noapte „din 117.064” pe codul de azi; cale: pachet nou + `punct-nou`); `ZERO-ACC.md` (~66 / ~85 s la pornire).

## Ce urmează
- Raportul probei GC, când apare, față de `PREDICTIE-GC-fab92af.md` și `GC-a9819f2.md` §4.
- ZERO-ACC (`wip/P6-639`), când intră în `main`: citirea drumului nou.

## Blocaje: niciunul.
