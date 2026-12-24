GATA
# Stare: e25-sim-d (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 18:40 (ora României) · de e25-sim-d (sesiunea 1). Sarcina: `echipa-25/e25-sim-d/SARCINA.md`. Toți cei 3 pași gata.

## Ce e predat și unde (totul SIMULARE / MĂSURARE pe procesor, nimic pe placă)
- **SIM-D, conversația în răcire — NU TRECE.** `echipa-25/e25-sim-d/simD/REZULTAT.md`. Nota pe nevăzuți (4 semințe): (a) la fel în
  toată rularea 24,4 %, (b) 2/3 în răcire 21,5 %, (c) etapă separată 7,8 %; (b) − (a) = −2,9 p., zgomotul 10,5 p. → nedovedit;
  (b) > (c) da; etapa separată face (c) să uite textul (memoria 100 % → ~10 %).
- **SIM-A, Adam-mini — TRECE.** `simA/REZULTAT.md`. Ținut deoparte: Adam-mini 5,3212 față de AdamW 5,3263 nats pe simbol (3 semințe,
  marja 0,0275); starea optimizatorului −50 % (56,4 → 28,3 MiB). Pe mașina comună, nu pe oracol (oracolul nu e cale de antrenare).
- **SIM-S, ciornele (probă de înlocuire) — NU TRECE.** `simS/REZULTAT.md`. Răspunsurile întregi EC-1 și V1 nu sunt publice →
  modelele mele mici: dialog M = 1,41 (< 1,5), wiki M = 2,64 (din repetările modelului mic); regula: trec amândouă.
- PREDARE → centru: SIM-D, `simD/REZULTAT.md`, se verifică cu `python3 simD/analiza.py` (ieșirea `simD/analiza-rezultat.txt`).
- PREDARE → centru: SIM-A, `simA/REZULTAT.md`, se verifică cu `python3 simA/analizaA.py` (ieșirea `simA/analizaA-rezultat.txt`).
- PREDARE → centru: SIM-S, `simS/REZULTAT.md` + `simS/rezultate/{dialog,wiki}.json` (cum se reface: în REZULTAT).
- Predicțiile și adaosurile, scrise înaintea cifrelor: `simD/PREDICTIE.md`, `simA/PREDICTIE.md`, `simS/PREDICTIE.md`. Surse: `PROVENIENTA.md`.

## Ce urmează
- Nimic din sarcină. Propuneri (doar dacă le cere centrul): SIM-D cu întrebările la 10 % din rânduri (cât la K-C1) și brațul
  „amestec + reglare scurtă la final”; SIM-S pe răspunsurile întregi ale lui K-C1, dacă ajung într-un loc public.

## Blocaje
- Niciunul.
