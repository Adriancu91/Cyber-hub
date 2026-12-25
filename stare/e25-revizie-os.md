# e25-revizie-os — starea (2026-12-25 20:25, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 30 gata** (OS `main` = `b9451173`; nota centrului 18:30 despre proba pazei, cererea `0bdc50d`).
Doar citire de cod și rulări pe procesor; nimic în depozitul OS, nimic pe placă, nimic în QEMU. Siguranța sărită.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/GARDA-0bdc50d.md`: răspunsul la nota 18:30, cu rândurile de cod.
- `echipa-25/e25-revizie-os/gata/economie/PROBA-0bdc50d.txt`: ieșirea uneltei `proba` cu lista (264 octeți, sha256 `5ab37fac…`, LF).
- `echipa-25/e25-revizie-os/RUNDA-5.md`, trecerea 30; unealta `proba` reparată (R30-1, R30-2), testele **29 / 29** (`gata/economie/teste/IESIRE.txt`).

PREDARE → centru: la `0bdc50d`, rândul `… --faza-bucati --garda-scara --nefinit-unde`: (1) **nu atinge** nimic în `/disk/antrenare/punct-513/` — la pornire, la refacere, la `ore-max`, la capăt — **sigur**; (2) pasul refăcut la S / 2 pornește din **aceleași w, m, v** (tăietura chiar înaintea lui `opt_step`, singurul care le scrie; `acc` și norma suprascrise; același pas AdamW și aceeași rată) — **sigur**; (3) cuvântul 1/(S·n) e **rescris și citit înapoi** la fiecare schimbare a lui S (în jos și în sus) și verificat cu pragul din lista făcută la același S — **sigur**; (4) lista: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`; `ore-max 1` e de ajuns pentru G1–G4 (~2.400 de pași) și arată în plus urcarea lui S înapoi la 16.384 pe la 92.290; ultimul `antrenare punct-513` nu rulează (oprire de `ore-max`, nu stricăciune).
PREDARE → centru: unealta `proba` ar fi refuzat azi lista pazei (R30-1: compara cu proba reluată din `punct-proba.ck`); reparată.
PREDARE → cyber-universe: nimic nou de aplicat (P6-616, P6-617, P6-618 citite; nimic cu pierdere de date).

## Ce urmează
Trecerea 31 (~3 ore): raportul probei pazei, dacă rulează (față de G1–G4 și de `GARDA-0bdc50d.md`); `git log b9451173..main` în OS; legări noi. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
