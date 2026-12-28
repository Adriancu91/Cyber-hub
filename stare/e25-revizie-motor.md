# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 23:35 (ora României) · sesiunea 61 (cloud, fără placă; OS `main` `76e92796`, Cyber-GPU `63954c1`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la 28 dec 21:51 (C-216) inclusiv: gata. Sesiunea 61:
- **NOU: `echipa-25/e25-revizie-motor/P662-76e9279.md`** — „sigur” pe commitul unit (nota 21:51), cum s-a cerut:
  - `76e92796` = diff-urile e25-drum24 01–03, nimic altceva în `kernel/` / `tools/` (**sigur**, pe două căi: arborele = `wip/P6-662`; diff-urile aplicate de mine pe `e34476c` dau 0 rânduri diferență).
  - Proba 24 × 768 (drumul M) scrie în `/disk/antrenare/` doar `punct-proba.ck` (**sigur**); lista `gata/LISTA-PROBA-24-marire.txt` bună (sha256 `5d1531d6…7f96`), rândul PRIMIT la `verifica-rand.py` pe `76e9279`. Un `punct-proba.ck.nou` rămas după un PANIC e șters de `recover` (sigur).
  - **Reparația T57 a `e25-revizie-os` (RO57-1 = R60-1): sigur bună la a doua citire** — 3 → 2 copii ale punctului în heap, Z4-1 întreg, generația din 96 de octeți (R60-2), nimic altceva schimbat. La 24 × 768 marja heap-ului crește de la ~78 MiB la ~1,6 GiB (CALCUL).
  - **Cyber-GPU 542 (R-4 pasul 3, `h1` / `h2` comune): fără obiecții.** Precizare: proba SIMULARE e pe lista cu `ln_fwd` înainte; pe lanțul nopții (`ln_fwd_q8` înainte, `ln_fwd` la refacere) biții sunt la fel **probabil** (listările citite de mine: aceeași ordine a sumelor, aceleași constante). Propus: comparația arbore cu arbore ca la `gelu` (R4-1), altfel LP-1 judecă.
- **NOU: `PREDICTIE-P662-76e9279.md`** — scrisă înaintea probei: fără T57 rămâne predicția din `PF4-RAPORT.md` §4; cu T57, H-1…H-5.
- Rămân valabile: `PF4-RAPORT.md`, `LISTE-NOAPTEA-16.md`, `E-CYBERGPU-541.md`, `DRUM24-e34476c.md`, `E-CYBERGPU-538.md`, `MAI-MARE.md`, restul din `gata/` și rapoartele vechi.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/P662-76e9279.md` §1–§3. **Ordinea propusă:** T57 aplicat (QEMU din `reparatii-5/T57/CITESTE.md`) → candidat nou → proba de 24 × 768 cu lista neschimbată. Dacă proba rulează pe `76e9279` fără T57: tot sigură pentru `punct.ck`; se poate pierde rândul 2 (PANIC) — citit N la rândul 1 (peste ~7.600 = rândul 2 nu are loc) sau cele două rânduri în porniri separate. Cum se verifică: `antrenare punct-513` cu aceeași sumă la capete; `proba: …/punct-proba.ck: pasul 4000`; rândul heap din `…-procesorul-513.txt`.
PREDARE → centru, cyber-gpu: `P662-76e9279.md` §4 (R-4 pasul 3 fără obiecții; propunerea de comparație a listărilor LN înaintea probei LP).

## Ce urmează
- Raportul probei 24 × 768 față de `PREDICTIE-P662-76e9279.md` (și `DRUM24-e34476c.md` §4) când apare.
- „Fără `acc`” (`wip/P6-663`): citire când are cerere de probă (FA-1…FA-5); celelalte liste `e25-noaptea-1` după alegerea lui Adrian.

## Blocaje: niciunul.
