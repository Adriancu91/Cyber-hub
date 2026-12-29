# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-29 20:31 (ora României) · sesiunea 68 (cloud, fără placă; OS `10e4396`, Cyber-GPU `ab9273e`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 68:
- **NOU: `echipa-25/e25-revizie-motor/P677-10e4396.md`** (predicția scrisă înainte: `PREDICTIE-P677-10e4396.md`): cererea OS `10e4396` (proba a doua R-4: I16, V-R4, V-R4LN; P6-676 + P6-677)
  - nimic scris, mutat sau șters în `/disk/antrenare/` (fără `--punct-513`, fără `punct-nou`; diff-ul fără drum nou de disc) — **sigur**;
  - nou pentru placă doar zona de comenzi de 1 MiB pe V-R4LN, pe același drum ca `--mareste-24` (steagurile scrise și șterse la fiecare rând); I16 și V-R4 rămân la 128 KiB — **sigur**;
  - lista `b32bd62a…614c3ae` 3 / 3 PRIMIT la `verifica-rand.py` pe `10e43967`;
  - R68-1 (zona ia ~1 MiB din VRAM înaintea arenei: `liber` poate ieși +826, în banda RL-2), R68-2 (la 1 MiB bucata pasului următor nu mai așteaptă: doar ceasul, nu biții), R68-3 (prima rulare de 200 de pași pe zona de 1 MiB: dacă trece, și zona e scoasă din bănuiala opririi de la 24 × 768).
  - §3: R-4 de la 17:28 față de predicția mea: Q1, Q2, Q4–Q6 DA; Q3 NU la V-R4 (+557, cei 17 MiB `-pmax`), Q7 NU (+3,9 / +2,8 %). Proba-24c: D-1, D-2, M-1 DA.

PREDARE → centru: `P677-10e4396.md` — **„sigur” pe `10e4396` cu lista `LISTA-PROPUSA-R4-impreuna.txt` `b32bd62a…614c3ae`**: nu scrie nimic în `/disk/antrenare/`; placa primește doar zona de comenzi mai mare pe rândul V-R4LN. Cum se verifică: `punct.ck` 117.064 `20a67755…` la ambele capete, `punct-proba.ck` pasul 8000 neatins; la V-R4LN rândul `zona de comenzi 1024 KiB`, la celelalte `128 KiB`.
PREDARE → cyber-gpu: `P677-10e4396.md` §2 R68-1 … R68-3 (citirea raportului: `liber` cu ~1 MiB mai jos la V-R4LN; pasul V-R4LN fără așteptarea locului).

## Ce urmează
- Raportul probei a doua R-4 (Q-1…Q-6 din `PREDICTIE-P677-10e4396.md`), răspunsul Cyber-GPU la oprirea de la pasul 11 (24 × 768).

## Blocaje: niciunul.
