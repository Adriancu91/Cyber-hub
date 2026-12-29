# Proba-24 a patra (reparația tranzitului micro-loturilor) — 30 dec 2026, 00:33–01:35

**Candidat:** `cand-908e` = `e4c4413` (P6-680: A socoteala pe procesor + B spațiul micro-loturilor = cel mai mare tranzit al formei). **Lista:** `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 o., `5d1531d6…7f96`, neschimbată), „sigur” de la ambele revizii. **Temei:** DECIZII 30 dec 00:33 (sub aprobarea lui Adrian din 24 dec 21:21; C-216). Scris de centru la 01:43.

Surse: `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0050.txt` (rândul 1), `…-0124.txt` (rândul 2); raportul brut `D:\auto\raport-20261230-0038.txt` (doar citit).

## Pe scurt
**24 × 768 (183.086.592 greutăți) a rulat 4.000 / 4.000 pași, pe ambele faze, fără nicio oprire a plăcii.** Pasul 11, la care se oprea, trece. Niciun `MMU_FAULT_QUEUED`, niciun `RC_TRIGGERED`, niciun „placa nu a terminat”.

## Ce a ieșit (MĂSURAT)

| | Rândul 1 — faza pe bucăți | Rândul 2 — faza pe simboluri (reluare din punctul probei) |
|---|---|---|
| Pași | 1 … 1.257 (capătul fazei la 300 s, `--trecere-proba 300`) | 1.258 … 4.000 |
| Lotul | 3 × 128 × 8 loturi | 3 × 512 × 8 loturi |
| Pasul întreg, median | **237,7 ms** (51.696 simboluri/s) | **566,9 ms** (21.676 simboluri/s; DEDUS înainte: 597 ms) |
| Liber după arenă | 3.042 MiB | **1.079 MiB** |
| Poarta | bucăți 4.510 MiB → ÎNCAPE (marja 2.706) | simboluri 6.384 MiB → ÎNCAPE (marja 832), liber MĂSURAT 7.473 |
| Tranzitul micro-loturilor (P6-680) | spațiul fiecăruia 28.672 B (cel mai mare al formei 26.880; vechi 20.480); verificarea pe pas DA | spațiul fiecăruia 40.960 B (cel mai mare 37.376; vechi 32.768); verificarea pe pas DA |
| Pierderea | 7,3962 → 5,0376 (ferestre de 50: 7,00 … 5,16) | ferestre de 50: 2,87 → 2,19 … 2,35; ultimul sfert 2,3425 |
| Rezultatul rândului | TRECE; 1.257 / 1.257 | TRECE; 4.000 / 4.000 |

De știut despre pierdere: cele două faze o măsoară pe unități diferite (bucăți, apoi simboluri), deci saltul 5,2 → 2,9 la trecere nu e învățare. Proba arată că forma rulează și încape; cât de bine învață se judecă pe o rulare lungă, cu rețeta nopții.

## Socoteala pe procesor (rândul A, P6-680) față de regula scrisă înainte (Cyber-GPU 549 / 551)

- Pasul 11: distincte 574 / 498 / **786** / 565 / 431 / 668 / 657 / 613; tranzit 18.944 / 18.432 / **20.992** / … B → al treilea micro-lot (numărat de la 0: micro-lotul 2) e primul din 0…5 peste 20.480 B. **PRE-1: DA**, exact cum a fost scris.
- Pașii 1–10, micro-loturile 0…5: niciunul peste 20.480 B (cel mult 20.480). **PRE-3 (inf.): DA.** De știut: la pasul 1 micro-lotul al șaptelea (numărat de la 0: 6) are 20.992 B — în afara șirului 0…5 al regulii; de judecat de Cyber-GPU.
- **RP-1** (pasul 11 trece, ≥ 100 de pași fără defect MMU): **DA** (4.000). **RP-2** (`spatiul fiecaruia 28672 B`, verificarea pe pas): **DA**. **RP-3** (pasul 236,2 ms ± 1 %): **DA** (237,7; +0,6 %). **RP-4a** (`punct.ck` neatins): **DA**. RP-4b (inf.): `punct-proba.ck` rescris — semn bun.
- Regula de confirmare a cauzei (PRE-1 DA și RP-1 DA): îndeplinită. Verdictul îl scrie Cyber-GPU.

## Disc

`punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete ([1/4] și [4/4]). `punct-proba.ck`: era pasul 8.000 al probei PF-4 (`b384a116…08f4`); acum e pasul 4.000 al acestei probe, 24 × 768 (`b468e68c…b91f`) — scris de probă, cum spunea lista. Nimic altceva scris.
