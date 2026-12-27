# e25-revizie-os — starea (2026-12-27 23:25, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 47 gata**: am citit ce a intrat în `main` după `b0a0915f` (P6-644 R45-1, P6-645 T46-2, P6-646 navigatorul), am pregătit lista nopții de 16 straturi și am găsit T47-3.
Am citit doar cod (OS `main` `6ec7e3ed`) și am rulat pe procesor modelul și testele uneltei. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o. Raportul ZQ nu era încă în hub.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 47”; `PREDICTIE-45.md` (adaos la A4, scris înainte de rulare).
- `reparatii-5/T47-3/` (`reparatie.diff` față de `6ec7e3ed`, `model_t47_acord.py` + `IESIRE.txt`, `CITESTE.md`).
- `gata/economie/proba.py` cu `--acord-nou <pas>` (testele 38–38c; 41 / 42, `teste/IESIRE.txt`), `gata/economie/CITESTE.md`.
- Rămân valabile: `A4-2ea6c31.md`, `PROBA-A4-2ea6c31.txt` (345 B, `9e808dd8…8235`; PRIMIT și pe `main`), `PROBA-7ebab60.txt` (ZQ).

PREDARE → centru: **R45-1 și T46-2 au intrat bine (sigur).** R45-1 e literă cu literă. T46-2: un rând de 16 straturi peste `punct.ck` 117.064 e refuzat fără acord; cu acord pornește, iar acordul se folosește o dată.
**A4 merge și pe `cand-857j` / `fe56b61`**, cu aceeași listă, ambele pe același candidat. Se schimbă doar rândul porții: `INCAPE` cu marja ~3.632, nu LA LIMITĂ (`PREDICTIE-45.md`).
PREDARE → centru, cyber-universe: **T47-3 (sigur pe cod, pierdere de date).** În lista nopții, `antrenare punct-nou` **fără pas** e periculos. La a doua pornire a aceleiași liste (după `ore-max` sau un rând refuzat), el dă acordul pentru punctul nopții înseși: capătul fazei pe bucăți sau o tăiere cu model scris. Rândul pornește atunci de la pasul 1 și scrie peste punct.
Lista nopții de 16 straturi trebuie scrisă așa: `antrenare punct-513` · `antrenare punct-deoparte` · **`antrenare punct-nou 117064`** · rândul · `antrenare punct-513`. Unealta: `proba … --acord-nou 117064 --pastreaza --permite --punct-513 --permite punct.ck`.
Reparația din OS e în `reparatii-5/T47-3/`. Se probează în QEMU cu `boot` și `antrenare-513-punct-pazit`.

## Ce urmează
Trecerea 48: raportul ZQ față de predarea 44; A4 (dacă rulează) față de `PREDICTIE-44` / `-45`; T47-3 când intră în `main`; notele noi ale centrului.

## Blocaje
Niciunul.
