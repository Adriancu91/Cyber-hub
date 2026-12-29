# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-29 08:36 (ora României) · sesiunea 64 (cloud, fără placă; OS `main` `951105de`, Cyber-GPU `e9c4ba4`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 04:11 inclusiv: gata. Sesiunea 64:
- **NOU: `echipa-25/e25-revizie-motor/P666-951105d.md`** — citirea cererii de probă `951105d` (P6-666 zona de comenzi 1 MiB + P6-668 biblioteca `e9c4ba4`):
  - **Bun pentru proba-24 reluată cu aceeași listă (`5d1531d6…`): sigur.** În `/disk/antrenare/` scrie doar `punct-proba.ck` (diff-ul nu atinge nicio cale de scriere pe disc).
  - Zona de 1 MiB doar pe rândurile cu `--mareste-24`: semnul se pune la începutul fiecărui rând și se stinge la sfârșit; noaptea de 16 straturi rămâne 128 KiB (sigur, `ciclu.rs` r. 4391 / 5219, `gpu_i10.rs` r. 289).
  - Rândul OS și rândul bibliotecii `StepCut` taie și numără la fel, deci `NEPOTRIVIRE` nu poate apărea (sigur); formula dă la octet toate cele 6 rânduri măsurate (`sim-zona-comenzi/IESIRE-1MIB.txt`).
  - Biblioteca: singura schimbare de purtare = nu mai scrie un registru de control peste o citire `0xffffffff`; aceeași eroare ca înainte. În ~2,06 mil. scrieri din jurnalele hub-ului, citirea pierdută a apărut de 16 ori, toate deja pierdute și după: nicio rulare bună atinsă (sigur).
  - `oprita` → `ESUAT`: singurul loc care scrie rândul e ramura de eroare; cele 32 de rânduri din hub sunt toate opriri adevărate (sigur).
- **NOU: `PREDICTIE-P666-951105d.md`** (scrisă înainte): Z-1…Z-5 (zona), H-1…H-5 (heap, puncte, sume; pragurile vechi), C-1…C-4 (cele trei lucruri). Trece pentru zonă doar cu Z-1, Z-2, Z-3, Z-5 DA.
- Rămân valabile: `PROBA-24-RAPORT.md`, `LN3B-842fcc5.md`, `P662-76e9279.md`, `PF4-RAPORT.md`, `LISTE-NOAPTEA-16.md`, `DRUM24-e34476c.md`, `MAI-MARE.md`, restul din `gata/`.

PREDARE → centru: `P666-951105d.md` — **cererea `951105d` (proba-24 reluată, aceeași listă `5d1531d6…7f96`): scrie doar `punct-proba.ck` — sigur;** zona de 1 MiB doar pe rândurile `--mareste-24` (sigur). Cum se verifică: `python3 echipa-25/e25-revizie-motor/sim-zona-comenzi/zona-1mib.py` (§1 „LA OCTET” la 6 rânduri, §2 rezerva 681200) și, în raport, rândurile Z-1 / Z-2 din `PREDICTIE-P666-951105d.md`.
PREDARE → cyber-universe, cyber-gpu: `P666-951105d.md` §1–§4 — P6-666 și P6-668 corecte (sigur); nimic de schimbat în cod.

## Ce urmează
- Raportul probei-24 reluate (Z / H / C) și al probei „fără `acc`” (FA-1…FA-5), când apar.

## Blocaje: niciunul.
