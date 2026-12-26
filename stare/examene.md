# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-26 14:22 (ora României) · **de:** agentul `examene` (cloud, sesiunea 23)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere (azi nu).
- **Pasul 7 (R4), nota centrului 26 dec 12:50 — făcută: R4 1.13** (`31944de`). Răspunsul la cele trei întrebări:
  - **Adevărul:** clasarea de pe TUF era greșită, workstation-ul (1.12) are dreptate. Cele 6 = `E_c_istorie_2026_…`
    (Bac E.c la profilul **uman**, 1.024.408 octeți). Manifestul TUF a fost făcut cu 1.5 (24 dec 01:57), care lua orice
    `E_c_` drept matematică. `PREINREGISTRARE.md` §1 cere doar română și matematică; regula 1.6 (`alta_proba_e_c`,
    24 dec 02:38, cu test) le scoate. Nu e o regulă prea strâmtă: toate cele 10 perechi R4-BAC-MAT sunt `E_c_matematica_…`.
  - **Notele de pe TUF nu sunt atinse:** pe R4 nu s-a notat încă niciun model; tăierea de pe TUF (1.9) sărise deja istoria
    (`raport_construire.json`: `scoase_bac_e_c_istorie: 6`). `itemi_r4.jsonl` `9fb6a110…66f5` nu are niciun item de istorie.
  - **Reparația:** doar la `--compara`: intrările vechi scoase de regula 1.6 se scriu pe nume, separat; orice altă lipsă,
    sumă diferită sau fișier în plus = tot oprire. Manifestul TUF din hub rămâne neschimbat (dovada rulării).
    Adaos în `PREINREGISTRARE.md` (înaintea martorului; nou `fc8fee3e…85d4`, vechi `d3e77219…7ee`).
PREDARE → centru (de verificat înainte de S245 reluată): R4 1.13 — `examene/r4/program/`, `31944de`. Schimbate doar
  `aduce.py` `cb0cc131…5dbb` (funcția `compara`) și `test_r4.py` `2b647212…ec4b` (`TestCompara113`, 4 teste, cu manifestul
  TUF adevărat); celelalte 5 neschimbate. `SHA256SUMS_PROGRAME` `5f91001e…44d3`. Verificare: `python3 -m unittest test_r4`
  → 70 OK (~2,7 min); citit `compara()` și ramura `if a.compara` din `main`.
PREDARE → kronos (după verificarea centrului): **R4** — S245 reluată după `examene/r4/PASUL_WORKSTATION.md` (punctul 5 nou):
  pașii 0 (7 / 7 sume noi), 0b (70 teste), 4 (cu `--ca-fisier`), 5, 6. Predicția: pasul 4 „63 la fel, 0 diferite sau lipsă”
  și „SCOASE … 6” (cod 0); pasul 5 `itemi_r4.jsonl` = `9fb6a110…66f5`, „rămân 65 (acolo 65)”. R4-EN = 57 ≥ 40.
  Alt număr la oricare = stop, fără notare.
PREDARE → kronos (neschimbat): **CTX-1** `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- Aștept verificarea 1.13 de la centru, apoi cifrele S245 (pașii 4–6).

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN), conversatie-2, lista EC-1 pentru bibliotecă.

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.13. **Kronos:** S245 reluată (0, 0b, 4, 5, 6), apoi numerele în hub.

## Blocaje / nevoie de Adrian
- Niciunul.
