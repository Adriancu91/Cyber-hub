GATA (toți pașii din notele centrului până la 21:26; aștept o notă nouă)
# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 04:40 (ora României). SIMULARE pe procesor, modele mici; nimic de aici nu e măsurat pe placă.
**Pasul:** SIM-RF (nota 21:26), SIM-C (nota 20:40, p. 1) și SIM-T2 (nota 20:40, p. 2) — toate gata; aștept o notă nouă a centrului.

## Ce e predat și unde
- **SIM-T2 (nou):** `echipa-25/e25-sim-c/simT2/REZULTAT.md`. Câștigul nopților **nu se oprește până la noaptea 5** pe niciun drum, dar
  pe aceleași ferestre se înjumătățește (−0,080 → −0,043 → −0,024) și vine doar din răcire; pe drumul nou −0,087 → −0,057 → −0,041.
  Costul repetării se dublează noapte de noapte: −0,007 → −0,014 → −0,028 → −0,045 (dovedit, 2z ≤ 0,009). Paza: 10 brațe refăcute la bit.
- PREDARE → centru: SIM-T2 în `echipa-25/e25-sim-c/simT2/REZULTAT.md`; tabelul `python3 echipa-25/e25-sim-c/cod/analizaT2.py`
  (doar `rezultate/simT2/*.json`); refacere `cd cod; python3 aduceR.py /home/claude/sim-date; bash lantT2.sh n1:1 n1:2 … Ap5:1 Ap5:2` (~4 ore).
- PREDARE → centru (24 dec): SIM-RF în `echipa-25/e25-sim-c/simRF/REZULTAT.md` (gradiente identice la bit la k = 1–6; raport
  `cod/analizaRF.py`) și SIM-C în `echipa-25/e25-sim-c/simC/REZULTAT.md` (B bate A cu −0,011 pe 3 semințe, probabil din răcire; `cod/analizaC.py`).
- Predate mai demult: SIM-L (`simL/`), SIM-M (`simM/`), SIM-E (`simE/`), SIM-MA (`simMA/`), SIM-T (`simT/`), fiecare cu
  `cod/analiza*.py`. Codul și sursele: `echipa-25/e25-sim-c/cod/`, `echipa-25/e25-sim-c/PROVENIENTA.md`.

## Ce urmează
1. Toți pașii din note sunt făcuți; aștept centrul. Propuneri, dacă centrul vrea: SIM-C2 (treimea grea în răcire, ca să despartă
   ordinea de răcire); SIM-T3 (nopțile 4–5 cu text nou adus din afară față de a doua trecere; noaptea 6 pe aceleași ferestre).

## Blocaje
- Niciunul.
