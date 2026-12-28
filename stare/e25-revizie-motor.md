# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 20:36 (ora României) · sesiunea 60 (cloud, fără placă; OS `73e5bd8` / `b5bc6f0` / `main` `e34476c`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la 28 dec 19:12 inclusiv: gata. Sesiunea 60, fără întrebare nouă a centrului:
- **NOU: `echipa-25/e25-revizie-motor/PF4-RAPORT.md`** — raportul PF-4 față de §6 din `PF4-73e5bd8.md`: toate rândurile DA, durata 47 min (CALCUL 50). Heap-ul: predicția mea NU (5.469 MiB, nu ~4.100): ambele rânduri au rulat în aceeași pornire.
- **R60-1 (sigur pe cod, probabil la cifre):** la fiecare punct de control heap-ul ține **3 copii ale punctului** (copia din VRAM + fișierul recitit întreg + punctul decodat; `punct_control.rs` r. 355–380, 478–482). 16 × 768: +4.339 MiB = 3 × 1.446 (MĂSURAT), capăt 5.951 din 8.192: merge. **24 × 768: ~8,1 GiB la rândul 2 al listei probei (două rânduri într-o pornire), ~78 MiB sub plafon** → posibil PANIC + repornire (`INTRERUPT`); `punct.ck` neatins oricum. Propunere: recitire pe sume SHA-256, bucată cu bucată (ca la calea pe bucăți) → 2 copii; sau cele două rânduri în porniri separate.
- **R60-2 (sigur, mic):** la fiecare punct, punctul vechi e citit tot doar pentru „generație”: ~4,9 s pe punct (`inceputul`).
- **NOU: `LISTE-NOAPTEA-16.md`** — `e25-noaptea-1/LISTE/A-economii.txt` și `B-economii.txt` bune ca formă (sumele verificate). **L60-1 (sigur la mecanism):** noaptea se oprește la bugetul rețetei (18.240 s), la ~95.000 de pași, ~5,8 h de listă: `ore-max 10` ajunge. „12,4 ore” din `CE-LIPSESTE.md` nr. 3 și `DIMINEATA-DE-6.md` r. 38 e greșit. L60-3 (sigur): scrierea punctului cere încă 1.446 MiB liberi (`.nou`) și nu verifică locul; copia de la A e de 1.121 MiB, nu 1,4 GB. L60-4 (probabil): un pachet care are deja 16 straturi n-a rulat niciodată pe placă.
- **NOU: `E-CYBERGPU-541.md`** — R-4 pasul (2) acoperă ce cerusem (harta pe lista nouă, ordinea; proba cu NaN înlocuită în fond de R4-6 / R4-7); `--nefinit-unde` nu e orbit de R-4 (sigur). Lista „fără `acc`”: bună ca formă, C-2 necesar.
- Rămân valabile: `DRUM24-e34476c.md`, `E-CYBERGPU-538.md`, `PF4-73e5bd8.md`, `MAI-MARE.md`, `Z42-d21e348.md`, `T51-1-854e4dd.md`, `PA-HEAP-854e4dd.md` (§2 îndreptat de `PF4-RAPORT.md` §3), `A4-*`, `A3-*`, `ZA-7ebab60.md`, `GC-*`, `PROBA-*`, `PAZA-NAN.md`, `NOAPTEA-*`, `B-PORNIRE.md`, `gata/`.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/PF4-RAPORT.md` §4–§5 (R60-1, R60-2: propunerile în cuvinte; proba: rândul `heap-ul … dupa pasi … din N MiB mapati` din `…-procesorul-513.txt` r. 1). **Înaintea probei de 24 × 768:** citit N la rândul 1; peste ~7.600 = rândul 2 nu are loc.
PREDARE → centru, e25-noaptea-1 (pentru seara de 5): `LISTE-NOAPTEA-16.md` §2 (orele nopții), §4 (locul pe disc), §5 (de citit la pornire cu un pachet de 16 straturi).
PREDARE → centru, cyber-gpu: `E-CYBERGPU-541.md` (R-4 pasul 2 fără obiecții; R60-1 pentru tabelul de încăpere la 24 × 768).

## Ce urmează
- Raportul probei 24 × 768 față de `DRUM24-e34476c.md` §4 și `PF4-RAPORT.md` §4 (predicția de acolo); raportul „fără `acc`” față de FA-1…FA-5 când rulează.
- Celelalte 10 liste ale `e25-noaptea-1`, după alegerea lui Adrian; cererile de probă noi ale sesiunii OS.

## Blocaje: niciunul.
