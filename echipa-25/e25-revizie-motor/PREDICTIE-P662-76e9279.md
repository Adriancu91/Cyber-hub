# PREDICTIE-P662-76e9279 — proba de 24 × 768 (drumul M), scrisă înaintea oricărei cifre de pe placă

`e25-revizie-motor`, sesiunea 61, 28 dec 2026, 23:32 (ora României). Nicio rulare a probei nu exista când am scris. Pragurile nu se schimbă după cifre.
Rândul și lista: `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (sha256 `5d1531d6…`). Heap-ul = rândul `heap-ul … din N MiB mapati` din `…-procesorul-513.txt`.

## A. Pe candidatul lui `76e9279` (fără reparația T57)
Rămâne predicția din `PF4-RAPORT.md` §4, neschimbată: rândul 1 N între 7.100 și 7.800 (70 %); rândul 2: PANIC / `INTRERUPT` la primul punct sau N peste 7.900 (55 % că una din ele).
În plus: `punct.ck` 117.064 la fel la ambele capete chiar și cu PANIC (95 %); nimic scris în afară de `punct-proba.ck` (și, la PANIC, cel mult un `punct-proba.ck.nou`, șters la pornirea următoare de `recover`) (95 %).

## B. Pe un candidat cu reparația T57 (`echipa-25/e25-revizie-os/reparatii-5/T57/reparatie.diff`)
| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| H-1 | rândul 1, heap după pași | N între 4.900 și 6.400 MiB | DA, 70 % |
| H-2 | rândul 2, heap după pași | N ≤ 7.300 MiB și niciun PANIC / `INTRERUPT` | DA, 85 % |
| H-3 | punctele | fiecare `punct de control dupa pasul … recitit` (nicio `EROARE`), `inceputul` fiecărui punct sub 0,5 s (era ~4,9 s, R60-2) | DA, 80 % |
| H-4 | durata recitirii unui punct de 2.095 MiB | în bandă 15–60 s (citire câte 4 MiB, fără decodare) | DA, 65 % |
| H-5 | sumele | `punct.ck` la fel la capete; `proba: …/punct-proba.ck: pasul 4000` | DA, 90 % |
