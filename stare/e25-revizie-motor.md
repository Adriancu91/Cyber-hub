# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 12:47 (ora României) · sesiunea 8 (cloud, fără placă; doar citire de rapoarte și de cod)

## Rundele 1–4 gata. Runda a cincea: (1), (4) gata; nota 10:10 făcută; nota 11:42 făcută; (3) partea 1 gata, partea 2 după A2.
0. **Sesiunea 8 — nota 11:42:**
   - **`M1-BLOCAT.md`:** M-1 (Q-23) **n-a scris nimic prin construcție** (sigur): proba nu cheamă niciodată `auto::progress` („pe parcurs”) și nu împinge ceasul,
     deci tace până la capăt și ceasul de 60 min a repornit la ~11:29. O placă înțepenită nu tace o oră (fiecare trimitere are 2 s; sigur). Cifrele `agent veghe`
     (placa lucra, memoria neschimbată 42 min, heap-ul nu crește ca la 26 × 768) → **probabil proba încă lucra**, de 5–10 ori mai lent decât socoteala (~4 s pe pas la 12 × 768?).
     Locul timpului pierdut nu se vede din citire. Ecranul la distanță: probabil fără legătură (doar încetinește rândurile de jurnal prin lacătul consolei).
     Propuneri P1–P4: rânduri „pe parcurs” la fiecare formă și la 25 de pași, ceas 120 sau proba în două rânduri, rutina jurnalului ca la #513.
   - **`NOAPTEA-A2.md` îndreptat:** A2 = **Q-25 pe `cand-801k`** (ca noaptea 1), notarea = Q-26. A2-2 cade; rândul 8 (amprenta datelor, P6-599) **nu apare** pe 801k (sigur, din istoria git);
     rândul 12 nu e în listă. **Urmare în `B-PORNIRE.md`:** verificarea 3 a lui B se face față de sumele din `SHA256SUMS` S230 (`a9e175fd…`, `fb5501ec…`), nu față de raportul lui A2.
1. Rămân valabile din sesiunea 7: `PREDICTIE-MEMORIA.md` (P1–P8), `B-PORNIRE.md` § „Perechea (a)” (DP pe S230, dosarul B cu 6 fișiere).

PREDARE → cyber-universe (prin centru): `M1-BLOCAT.md` P1–P3 înaintea reluării lui M-1 (altfel o nouă tăiere lasă iar raportul gol); se verifică: rândurile „pe parcurs” apar în raport.
PREDARE → centru: `B-PORNIRE.md` îndreptarea verificării 3 (sumele S230, nu raportul lui A2); `NOAPTEA-A2.md` § „Îndreptarea din 12:45”.
PREDARE → centru: `NOAPTEA-A2.md` (foaia de citire a lui A2, cu rândurile 8 și 12 îndreptate). → kronos: A2-1 (pentru S233).

## Ce urmează
- (3) `NOAPTEA-A2.md` partea 2 după capătul lui Q-25 (A2) și al lui Q-26 (notarea).
- (2) Memoria lui 16 × 768 din cifre MĂSURATE: abia după reluarea lui M-1 / M-2 (amânate, `placa/coada-os-amanate.md`).

## Blocaje: niciunul.
