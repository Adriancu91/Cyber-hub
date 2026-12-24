# e25-sim-a — starea (2026-12-24 08:37, ora României)

**Pasul:** SIM-1, SIM-2, SIM-2b, SIM-R gata (23–24 dec); **SIM-N (lanțul de nopți A / B / C) gata** acum, cu PREDICTIE și REZULTAT
(+ brațul D, diagnostic). Urmează, dacă rămâne timp: SIM-1b. SIMULARE pe procesor, model 4 × 256, Wikipedia în română 24 MB.

## Ce e predat și unde
- SIM-1: `echipa-25/e25-sim-a/sim1/REZULTAT.md` — nu trece (costul hărții).
- SIM-2: `sim2/REZULTAT.md` — (a) trece; (b) nu ajută la timp egal.
- SIM-2b: `sim2b/REZULTAT.md` — mărirea: nedovedit; felul pornirii: nu contează.
- SIM-R: `simR/REZULTAT.md` — până la 2 treceri nu costă; 4 treceri +0,038; 8 +0,16; 16 +0,82.
- **SIM-N:** `simN/PREDICTIE.md` (în hub la 04:54, înaintea cifrelor; §7 brațul D la 07:44, înaintea cifrelor lui D), `simN/REZULTAT.md`;
  cifrele în `rezultate/simN/` (s1/s2 × lant, A, B3420, C3420, B6840, C6840, lant2, D5700-950). Cod nou: `cod/simN.py`, `cod/lantN.sh`,
  `cod/lantD.sh`, `cod/analizaN.py`.
  La calcul egal (2 nopți × 3.800 de pași): A (ca azi) 1,6997; **B (lanț, ramura 10 %) +0,016 → „lanțul e mai rău”**; C (1-√) e cu
  −0,0044 mai bun decât B → „1-√ contează peste lanț”, dar C − A = +0,012. Zgomotul 0,0014. Diagnostic D (lanț cu ramura de 25 %):
  +0,010 față de A — răcirea scurtă explică doar ~0,006; restul e calculul dus pe ramura moartă (probabil). Saltul reîncălzirii la A: +0,10.
  Paza: A la 3.800 e mai bun cu 0,05 decât SIM-R a (prag scris ±0,03, nu trece); căutat: aceleași note la pornire, diferența vine
  probabil din rata care coboară la ~0 (față de 10 % la SIM-R); nicio greșeală găsită, abaterea scrisă în REZULTAT.
- PREDARE → centru: SIM-N în `echipa-25/e25-sim-a/simN/REZULTAT.md`; se verifică cu `python3 cod/analizaN.py` (citește doar
  json-urile); refacerea: `cod/aduceR.py`, `cod/lantN.sh 1|2` (~3 h), `cod/lantD.sh 1|2` (~45 min); determinist.

## Ce urmează
SIM-1b (harta greutății pe modelul aplatizat, regula SIM-1), ultima, doar dacă încape. Termenul: 25 dec 09:00.

## Blocaje
Niciunul.
