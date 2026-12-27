# e25-revizie-os — starea (2026-12-27 08:20, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 42 gata**: OS `main` `84701eef` (P6-636, cheia G a pazei în punct). R40-1 încă nelegată.
Am citit doar cod (OS `84701ee`, biblioteca Cyber-GPU `367721c`) și am rulat modele pe procesor: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- Nou: `echipa-25/e25-revizie-os/reparatii-5/T42/` (`model_t42.py` + `IESIRE.txt`, `CITESTE.md`); `RUNDA-5.md` „Trecerea 42”; `PREDICTIE-40.md` (înainte / după, 6 din 6 DA).
- Rămân valabile: `reparatii-5/R40-1/` (se aplică pe `84701ee`, deplasare 21), `reparatii-5/R41-1/`, `gata/economie/PROBA-fab92af.txt` (304 B, `4325c7b4…`), unealta `proba.py`.

PREDARE → centru: cererea `84701ee` (proba scurtă `--garda-creste 250 --nefinit-unde --din-deoparte 88000`) **nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — sigur** (P6-636 nu adaugă scrieri; refuzul cheii G iese înainte de orice scriere).
Dar pe `84701ee` **va fi tot REFUZATĂ înainte de primul pas (R40-1, sigur)**. O pornești doar pe un candidat cu R40-1. Lista e aceeași: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul cererii · `antrenare punct-513`, 304 B, `4325c7b4…` (unealta `proba` pe `84701ee#2`, verifica-rand: PRIMIT).
Pe candidatul reparat, în raport apare în plus `garda_creste: punct lipsa, rand 250: DA` (copia nu are cheile pazei; sigur, `model_t42.py`).
PREDARE → centru: **R42-1 (sigur):** de acum un rând cu `--garda-scara` fără `--garda-creste` scrie `garda_creste 2000` în punct și nu mai poate fi continuat cu G 250. Noaptea cu G 250 din 117.064 (primită: `scara 16384` = plafonul) are `--garda-creste 250` la prima pornire și la orice a doua pornire.

PREDARE → cyber-universe: **R40-1 (sigur, blocaj)**: neschimbată de la trecerea 40, reparația în `reparatii-5/R40-1/reparatie.diff` se aplică pe `84701ee`. **R42-2 (mărunt, sigur):** la un punct refuzat din alt motiv decât G, mesajul arată tot `garda_creste … : DA` (`gpu_i14.rs` r. 18636–18645); rândul G să apară doar la eroarea cheii G. `cb9f0e6` (`finish_folded`) dă aceleași refuzuri — sigur, 20.000 de încercări.

## Ce urmează
Trecerea 43: R40-1 când intră în `main` (și proba `84701ee` pe candidatul reparat); orice notă nouă a centrului.

## Blocaje
Niciunul.
