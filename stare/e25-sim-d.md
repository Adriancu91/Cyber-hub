GATA — toată lista e făcută; ultimul pas, (4c) SIM-DI, e rulat și predat (NU TRECE). Fără rulări în plus, cum a cerut centrul.
# Stare: e25-sim-d (Echipa 25) — SIM-DI gata
**Actualizat:** 2026-12-25 23:05 (ora României) · sesiunea 6, pornită 20:48. Totul SIMULARE pe procesor, model mic.

## Ce e predat și unde
- **SIM-DI „Dicționarul la ieșire”** (6 × 384, 2 semințe): `echipa-25/e25-sim-d/simDI/REZULTAT.md`. **NU TRECE:** câștigul cu arborele pornit e
  +2,07 % pe proba nevăzută (+2,05 / +2,09; zgomot 0,04 %), sub pragul de 3 %. Cifrele ies −0,74 %, codul −0,45 % (peste limita de 0,2 %: ar fi fost „doar pe proză”).
  A doua condiție (doar raportată): peste tabelul numărat, arborele mai dă +0,99 / +1,01 %. Arborele: ~26,6 MiB (socoteală), 0,15–0,32 ms pe simbol în Python.
  Câștigul scade cu antrenarea: +3,37 % la pasul 1.000, +2,05 % la pasul 2.000 (sămânța 1).
- Abaterea, notată înaintea cifrelor (`simDI/PREDICTIE.md`): 2.000 de pași în loc de 4.000 (un pas a durat 3–4 s, nu 1,2–1,4 s cum socotise COST.md).
- PREDARE → centru: SIM-DI. Se verifică cu `python3 -I raportDI.py` (din `simDI/`), care citește doar `rezultate/simDI/nota.json`; ieșirea în `simDI/raportDI-rezultat.txt`.
  Refacere (~2,5 h): pașii din `simDI/REZULTAT.md`, „Cum se verifică”; datele în `simDI/manifestDI.json`.
- Mai vechi: SIM-B (B1–B4), SIM-C5, SIM-RSF-0, SIM-A2 / A3, `simA/PENTRU-CYBER-GPU.md`, SIM-D, SIM-A, SIM-S; SIM-M16 și SIM-RF verificate la `e25-sim-b` / `e25-sim-c`.

## Ce urmează
- Nimic. Lista e închisă (nota centrului din 25 dec 20:41: „După SIM-DI: GATA, fără rulări în plus”).

## Blocaje
- Niciunul.
