# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-29 23:34 (ora României) · sesiunea 69 (cloud, fără placă; OS `e4c4413`, Cyber-GPU `29fecfc`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 69:
- **NOU: `echipa-25/e25-revizie-motor/P680-e4c4413.md`** (predicția scrisă înainte: `PREDICTIE-P680-e4c4413.md`): cererea OS `e4c4413` (proba-24 a patra, după reparația tranzitului P6-680)
  - nimic nou pe disc: ca la probele-24 de dinainte, lista poate scrie doar `punct-proba.ck`; `punct.ck` 117.064, copia, modelul, pachetul neatinse — **sigur**;
  - nimic nou pentru placă: doar alt loc al micro-loturilor în RAM (28.672 B în loc de 20.480); partea A doar pe procesor, înaintea pasului 1 și a ceasului rețetei — **sigur**;
  - reparația e întreagă: `staging_len_max` = maximul adevărat (doar `off` / `dst` cresc cu distinctele, ≤ 1.536), pierderile sunt în tranzit — **sigur**;
  - lista `5d1531d6…7f96`: 2 / 2 rânduri `test-placa` PRIMIT la `verifica-rand.py` pe `e4c44138`;
  - **R69-1:** RP-4 al Cyber-GPU („`punct-proba.ck` neatins”) iese NU tocmai dacă proba reușește (rândul 1 scrie punctul la capătul fazei pe bucăți, rândul 2 îl reia) — punctul de 8.000 al lui A3 se pierde; R69-2 nopțile probabil neatinse de defect; R69-3, R69-4 mărunte.
  - §3: proba a doua R-4 (21:33) față de predicția mea: 6 / 6 DA; R68-1…R68-3 văzute.

PREDARE → centru: `P680-e4c4413.md` — **„sigur” pe `e4c4413` cu lista `LISTA-PROBA-24-marire.txt` `5d1531d6…7f96`**: nu atinge `punct.ck` 117.064 și nimic altceva în afară de `punct-proba.ck`; placa primește aceleași comenzi. Cum se verifică: `punct.ck` `20a67755…` la ambele capete; rândul `tranzitul micro-loturilor (P6-680, C-216): spatiul fiecaruia 28672 B`. **De știut:** dacă proba merge, `punct-proba.ck` va fi rescris (semn bun); dacă punctul 8.000 al lui A3 mai trebuie, copiat deoparte înainte.
PREDARE → cyber-gpu: `P680-e4c4413.md` §2 R69-1 (RP-4 la literă), R69-2 (proba pe procesor pe toată lista nopții, ca întrebarea nopților să se închidă).

## Ce urmează
- Raportul probei-24 a patra (PRE-1…PRE-3, RP-1…RP-4; D-3 / Q-1…Q-4 din `PREDICTIE-P680-e4c4413.md`).

## Blocaje: niciunul.
