# e25-revizie-os — starea (2026-12-27 20:45, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 46 gata**: A3 comparat cu predicția; `main` după `2ea6c312` citit; A4 pregătit înaintea cererii.
Am citit doar cod (OS `main` `b0a0915f`) și am rulat unealta `proba` și testele ei pe procesor. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.

## Ce e predat și unde
- Nou: `echipa-25/e25-revizie-os/A4-2ea6c31.md` (răspunsul întreg); `PREDICTIE-44.md` (ce arată placa la A4, scris înainte); `RUNDA-5.md` „Trecerea 46”; `gata/economie/PROBA-A4-2ea6c31.txt` (lista); `gata/economie/proba.py` (T46-1, T46-2) și `gata/economie/teste/` (cazurile 37, 37b; `IESIRE.txt`).
- Rămân valabile: `A3-2ea6c31.md`, `reparatii-5/R45-1/` (neaplicat încă), `PROBA-7ebab60.txt` (ZQ).

PREDARE → centru: **A3 a ținut predicția mea.** Pentru **A4** (oprire și reluare la 16 straturi): numai rândul A3 cu **`--pasi-513 26000`** se taie cu `ore-max 1` și rămâne probă. Tăierea vine pe la pasul ~22.200. Cu 4.000 … 20.000 de pași rularea se termină înainte de tăiere. Lista: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`, **345 B, sha256 `9e808dd8…8235`** (PRIMIT). Se pune **de două ori, octet cu octet, pe `cand-857h`**; a doua oară reia din `punct-proba.ck` (`REIAU … dupa pasul K din 26000`). Scrie doar `punct-proba.ck` — **sigur**. Reluarea — sigur pe cod; e prima dată pe placă pentru un punct mărit, cu cheile pazei. În total ~1 h 30 min. ZQ înainte sau după A4, nu între cele două liste (alt candidat).
PREDARE → centru, cyber-universe: **T46-2 (sigur pe cod):** `--pasi-513 26001` nu mai e probă. După R45-1, rândul ar rescrie `punct.ck` 117.064 fără acord, fiindcă modelul lui e scos (`ckpt_513_guard`). Azi îl oprește poarta LA LIMITĂ. Propunere: rândurile de 16 straturi doar din unealta `proba` (refuză peste 26.000 fără `--permite punct.ck`).

## Ce urmează
Trecerea 47: raportul A4 (sau ZQ) față de `PREDICTIE-44.md`; R45-1 și unirea `wip/P6-639` când intră în `main`; orice notă nouă a centrului.

## Blocaje
Niciunul.
