# e25-revizie-os — starea (2026-12-28 05:20, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 49 gata**: A4 față de predicțiile mele, ce a intrat în `main` după `75dd9e69` (doar P6-649, fără nucleu) și candidatul rămas pe stick; am găsit T49-1.
Am citit doar cod (OS `main` `80eeaa5e` și `bdca408`) și am rulat pe procesor testele uneltei. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 49”; `PREDICTIE-47.md` (scrisă înaintea rulării uneltei, cu rezultatul).
- `gata/economie/proba.py`: refuză o listă care scrie `punct.ck` pe un OS fără T46-2 / T47-3 (cazurile 39–39d; 45 / 46 pe `f3d94d47` + `bdca408`, `teste/IESIRE.txt`), `gata/economie/CITESTE.md`.
- Rămân valabile: `PROBA-A4-2ea6c31.txt`, lista nopții de 16 straturi din trecerea 47 (cu acordul cu pas), `reparatii-5/T47-3/`.

PREDARE → centru: **A4 a ținut `PREDICTIE-44` + `-45`: 10 / 10 la ce contează** (tăierea la 22.036 în 20.500–24.000; reluarea de la 22.037; 17,8 min; 114,8 ms). Am greșit doar cifra „pe simboluri” din rândul porții (5.985, nu 5.928). Rândul arată arena înainte de scăderea R-3 (57 MiB); marja nu e atinsă (sigur).
PREDARE → centru, cyber-universe: **T49-1 (sigur pe cod, pierdere de date: m / v ale lui 117.064).** Pe stick e `cand-857j` (`bdca408`), fără T46-2 și fără T47-3. Acolo un rând de 16 straturi care scrie `punct.ck` (noaptea A6) trece peste punctul 117.064 fără acord, fiindcă modelul lui e scos. **Înaintea primei liste care scrie `punct.ck`: stickul pe `cand-857m` (`f3d94d47`)**, care are tot. Probele (≤ 26.000 de pași) nu sunt atinse. Unealta `proba` refuză acum altfel. Codul OS nu trebuie schimbat.
Mărunt: pe disc stă un acord vechi nefolosit (pasul 116.964, din 24 dec). Nu face nimic, iar lista nopții îl rescrie (sigur).

## Ce urmează
Trecerea 50: ce mai intră în `main`; notele noi ale centrului; prima listă care scrie `punct.ck` (A6), dacă apare cererea ei.

## Blocaje
Niciunul.
