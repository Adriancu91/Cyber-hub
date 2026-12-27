# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-27 08:31 (ora României) · **de:** agentul `examene` (cloud, sesiunea 25)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: notele centrului 27 dec 02:17 și
  07:07 (R4 pentru Kronos de la zero + examenul mic de conversație) — **făcute, propunerile mai jos**.
- **(1) R4 după S245** (`examene/r4/zero/README.md`): linia de azi = R4 „doar scris”, închis, nu mai lipsește nimic.
  Linia de la zero: amestecul fixat + `surse_zero.json` → regula nouă fixată → `scurgeri_zero.py` o dată → dacă
  R4-EN ≥ 40, pașii 7–8 (notarea). Fără placă, fără altă descărcare.
- **(2) Ce din R4 se potrivește cu textul de acum:** R4-EN-RO (12, text de citit + 4 variante) — da, cel mai bine;
  R4-BAC-RO (5) parțial; R4-EN-MAT (45) și R4-BAC-MAT (3) slab (aștept aproape de ghicit). Principala are 45 / 57 la
  matematică: R4 rămâne reper păzit; „crește româna?” se citește întâi din CM-1 și din fișierele lui Adrian puse deoparte.
- **Pre-înregistrarea scurgerilor pentru linia de la zero** (`examene/r4/zero/PREINREGISTRARE_ZERO.md`, scrisă înaintea
  oricărei cifre a liniei noi; regula veche neatinsă): data doar de la sursele web; formula comună (amprentă în ≥ 3
  grupuri) nu scoate itemul; anul iese doar la ≥ 2 itemi cu bucăți proprii. `scurgeri_zero.py` (zero-1.0), **11 / 11
  teste** (cu contra-proba regulii vechi); cele 7 programe R4 neatinse (sumele 7 / 7). Predicția: R4-EN rămâne ≥ 40.
- **(3) CM-1, examenul mic de conversație** (`examene/conversatie-mica/PROPUNERE.md`): CM-O Oracolul ≥ 2023 (~20–30),
  CM-C Cafeneaua ≥ 2023 (300 după sumă), CM-X XQuAD ro (≥ 300, paragrafe întregi); principala CM-D = O + C, biți pe
  octet pe răspunsul omului; martor = modelul 513. Programe: construire, scurgeri, notare, scoaterea din set pe text
  (pentru TUF / `aduna_set`); **12 / 12 teste**. Praguri propuse: crește r ≤ 0,97; ghicitul meu „parțial”.
PREDARE → centru / kronos: **R4 zero** — `examene/r4/zero/` (`scurgeri_zero.py` `ad85bd83…624e`, `test_scurgeri_zero.py`
  `297438a1…09ac`, `SHA256SUMS`); regula se fixează în pre-înregistrarea liniei noi, doar când planul devine sarcină.
PREDARE → centru / kronos / biblioteca: **CM-1** — `examene/conversatie-mica/` (`SHA256SUMS`, 5 programe;
  `construieste_cm.py` `62605286…2650`). Biblioteca: firele CM-1 ies din `conversatie-ro` cu `scoate_din_set.py`.
PREDARE → kronos (neschimbat): **CTX-1** `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- Nimic până nu răspunde centrul / Kronos. Dacă CM-1 e primit: rularea lui `construieste_cm.py` pe workstation (din
  fișierele S227, câteva secunde) și numerele în hub; apoi pragurile în pre-înregistrarea Kronos.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (programe, diagnostic, regula zero), conversatie-2, CM-1.

## De ce are nevoie de la ceilalți
- **Kronos (prin centru):** da / nu la regula zero și la CM-1; `surse_zero.json` când e amestecul liniei noi.
- **Biblioteca (prin centru):** dacă CM-1 e primit, scoaterea firelor lui din `conversatie-ro` înaintea oricărui set.

## Blocaje / nevoie de Adrian
- Niciunul. Aștept centrul: licențele Wikipedia / XQuAD de recitit înaintea primei notări CM-1 (azi nu s-au deschis).
