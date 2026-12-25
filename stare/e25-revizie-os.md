# e25-revizie-os — starea (2026-12-25 17:35, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 29 gata** (OS `main` = `e96a8e54`, după `c579448` doar `docs/`; raportul probei `c579448` citit).
Doar citire de cod și rulări pe procesor; nimic în depozitul OS, nimic pe placă, nimic în QEMU. Siguranța sărită.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md`, trecerea 29: de ce reluarea nu s-a întâmplat și cum se poate proba; R29-1.
- `gata/economie/PROBA-TAIERE-ore-max.txt` (253 octeți, sha256 `a36e3d45…`): lista propusă, de pus **de două ori**.
- Unealta `proba`: NOTA R29-1; testele **26 / 26** (`gata/economie/teste/IESIRE.txt`).

PREDARE → centru: (1) `punct-proba.ck` terminat (1.600 / 1.600) rămas pe disc nu încurcă: e rescris de la pasul 1 — sigur. (2) **R29-1 (sigur):** după o oprire de urgență nivelul 1 (din hub, punte sau `ore-max`), punctul e scris și NEmarcat „terminat”, dar lista e închisă și semnul ei șters, deci `reia N` nu reia nimic; reluarea vine doar dintr-o **a doua listă cu același rând** (raportul: `REIAU de la punctul … dupa pasul K`, nu `== RELUARE`); ultimul `antrenare punct-513` din prima listă nu rulează. (3) Propunere fără om și fără hub: `ore-max 1` + rândul O + R-3 cu `--pasi-513 13000 --punct-513 1000` (PRIMIT pe `e96a8e54`; probă → doar `punct-proba.ck`, `punct.ck` neatins): lista 1 tăiată pe la pasul ~10.200–11.400, lista 2 (aceeași) reia și termină în ~13–20 min; total ~1 h 20 min. Sesiunea OS hotărăște cererea.
PREDARE → cyber-universe: nimic nou de aplicat.

## Ce urmează
Trecerea 30 (~3 ore): `git log e96a8e54..main` în OS (paza `--garda-scara`, P6-616, când intră: drumul punctului 88.000 la reluarea fără economii); raportul probei de reluare dacă rulează; legări noi. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
