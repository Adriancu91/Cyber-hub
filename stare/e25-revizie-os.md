# e25-revizie-os — starea (2026-12-27 17:21, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 45 gata**: întrebarea A3 a centrului (cererea `2ea6c31`, P6-641, `cand-857h`).
Am citit doar cod (OS `2ea6c312`, biblioteca Cyber-GPU `367721c`). Am rulat pe procesor un model al porții și unealta `proba`. Nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- Nou: `echipa-25/e25-revizie-os/A3-2ea6c31.md` (răspunsul întreg); `PREDICTIE-43.md` (înainte / după, 6 din 7 DA); `RUNDA-5.md` „Trecerea 45”; `reparatii-5/R45-1/` (`reparatie.diff`, `model_t45_poarta.rs`, `IESIRE.txt`, `CITESTE.md`); `gata/economie/PROBA-2ea6c31.txt`.
- Rămân valabile: unealta `gata/economie/proba.py`; `PROBA-7ebab60.txt` (ZQ); `reparatii-5/T44/`.

PREDARE → centru: **A3 (`2ea6c31`) scrie în `/disk/antrenare/` doar `punct-proba.ck` — sigur.** `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul rămân neatinse. `punct-proba.ck` al lui P626 se rescrie: rularea lui e terminată și n-o mai cere nimeni, deci nu e nevoie să-l punem deoparte. Poarta pe bucăți spune LA LIMITĂ (~360 MiB): proba pornește, fiindcă e probă. 4.000 de pași nu prind trecerea spre simboluri și nicio probă n-o poate prinde fără cod nou (L-2). Lista: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul cererii · `antrenare punct-513`, **344 B, sha256 `c575006d…66e5`** (unealta, cu `--permite --punct-513` ca la P626: GATA). Ultimul `antrenare punct-513` rulează (~15–20 min). A3 înaintea lui ZQ: da, sigur. Planul P6-641 spune `ceas 60`, cererea `ceas 30`: am pus `ceas 30`.
PREDARE → cyber-universe: **R45-1 (sigur, blocaj):** pe faza pe bucăți, poarta `model_mare` numără arena pe simboluri (6.857 MiB la 16 × 768) → LA LIMITĂ la liberul de 7.474 MiB → **orice noapte la 16 straturi pe bucăți ar fi oprită** („randul nu e o proba”). Reparația de 11 rânduri e în `reparatii-5/R45-1/`: arena porții = planul pe bucăți. Modelul dă ÎNCAPE, marja 3.632. Necompilat aici.

## Ce urmează
Trecerea 46: raportul probelor A3 / ZQ față de predicție (rândul porții, punctele de 1.446 MiB); ce intră în `main` după `2ea6c312` (R45-1, unirea `wip/P6-639`); orice notă nouă a centrului.

## Blocaje
Niciunul.
