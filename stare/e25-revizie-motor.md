# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 19:22 (ora României) · sesiunea 59 (cloud, fără placă; OS `main` `e34476c` + diff-urile `e25-drum24`, doar citire) · ultima sesiune înainte de 20:00

## Rundele 1–5 gata; toate notele centrului până la 28 dec 19:12 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/DRUM24-e34476c.md`** (nota 19:12, C-216): diff-urile `e25-drum24` **01, 02, 03: SIGUR bune** (rândurile care nu sunt probă — noaptea, PF-4 — fac aceeași matematică; singura schimbare pe ele: un rând de test în plus în raport). **Rândul probei 24 × 768 (drumul M) scrie în `/disk/antrenare/` doar `punct-proba.ck` — SIGUR** (`probe_row` = aceeași expresie ca `probe` r. 18562; singurul `write_model` sub `!probe`, r. 21536). Unealta OS-ului rulată de mine: rândul PRIMIT cu diff-uri, REFUZAT pe `main`. Poarta: +833 / +2.707 (ei) față de +832 / +2.707 (eu, alt program).
- R59-1 (probabil, mic): diff 02 nu acoperă ramura `Err` (planul nefăcut) — tot coboară la lotul vechi. R59-2 (sigur, text): motivele `FZ` / `PI` nu pomenesc `--mareste-24`. **R59-3 (sigur): proba de 24 rescrie `punct-proba.ck`, deci PF-4 (ambele porniri) întâi** — cum scrie C-216 (P). R59-4 (probabil): locul pe disc pentru un punct de ~2.095 MiB nu e știut; lipsa lui nu atinge `punct.ck`.
- **NOU: `E-CYBERGPU-538.md`** (partea E a Cyber-GPU): primesc corectura lor — „fără `acc`” = −434 / −542 / −650 MiB, nu −482 / −590 / −698 (sigur, `grad_accum.rs` r. 754–764); îndreptat și în `MAI-MARE.md`. Pentru R-4 pasul (2): verificarea hărții pe lista nouă + proba „loc comun otrăvit cu NaN”.
- Rămân valabile: `PF4-73e5bd8.md` (lista cu `ore-max 2`), `MAI-MARE.md`, `Z42-d21e348.md`, `T51-1-854e4dd.md`, `PA-HEAP-854e4dd.md`, `A4-RAPORT-0425.md`, `ZQ-RAPORT-2354.md`, `A4-857j.md`, `A3-*.md`, `ZA-7ebab60.md`, `GC-*.md`, `PROBA-*.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/`.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/DRUM24-e34476c.md` — diff 01 + 02 + 03 bune (sigur); lista `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 B, sha256 `5d1531d6…7f96`) bună, cu diff-urile în candidat și **după PF-4** (R59-3). Cum se verifică în raport: `antrenare punct-513` cu aceeași sumă la capete; `proba: …/punct-proba.ck: pasul 4000`; niciun rând `modelul de la capatul rularii`; rândul `marit (--mareste-24, C-216, DOAR PROBA; …)`.
PREDARE → centru, cyber-gpu: `echipa-25/e25-revizie-motor/E-CYBERGPU-538.md` — corectura „fără `acc`” primită; două probe propuse pentru R-4 pasul (2).
PREDARE → centru, cyber-universe (rămâne): `PF4-73e5bd8.md` (R58-1: lista PF-4 cere `ore-max`; `gata/LISTA-PF4-73e5bd8.txt`).

## Ce urmează (după 20:00 sesiunea se închide; centrul a scris „rămâi până pe 5 ian” — de hotărât de centru dacă pornește din nou)
- Raportul PF-4 față de §6 din `PF4-73e5bd8.md`; raportul probei 24 × 768 față de §4 din `DRUM24-e34476c.md` și §5 din `e25-drum24/DRUM-24.md`.
- Cererea de probă a sesiunii OS pentru 24 × 768 și „fără `acc`”, când apare.

## Blocaje: niciunul.
