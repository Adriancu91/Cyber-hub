# Predicția trecerii 15 — scrisă 2026-12-24 23:31, ÎNAINTEA oricărei comenzi pe codul nou

Ce s-a mișcat (doar din titluri): OS `main` **neschimbat** (`49ad1288`). La `e25-integrator`: runda 16:22 (4) — legările pe
`49ad1288` cu reparațiile mele în ele (22:55) și **reparația R15-1** a lui (23:08), un diff de 165 de rânduri pe trei legări
(construieste-r4, note-examene, note-r4), probată pe Linux.
Ce cred că iese:
1. `legari/reparatii/R15-1/reparatie.diff` se aplică peste legările de la 22:55 și compilează (probabil). Închide R15-1 pentru
   cele trei legări: `.part` nu mai e șters cât e singura copie (probabil). Mă aștept la **0 sau 1** constatări mărunte, cel mai
   probabil la cazul în care și fișierul final, și `.part` există deodată (care se păstrează).
2. Proba lui de pe Linux trece și la mine; dacă o rulez pe codul fără reparație, pică (probabil).
3. Cele 7 reparații ale mele rămân de aplicat, neschimbate, pe `49ad1288` (sigur: main nu s-a mișcat).
Pragurile: „sigur” doar pentru un drum urmărit de două ori.

## Ce a ieșit (2026-12-24 23:39)
1. Prezis „se aplică, compilează, 0–1 mărunte, la cazul X + `.part` deodată”: se aplică și compilează (**da**); dar a ieșit o constatare de
   **pierdere de date** (R16-1, în nucleu, nu în R15-1) plus una măruntă (R16-2) — mai rău decât am prezis, și în alt loc.
2. Proba lui de pe Linux (`ruleaza.sh … repede`): **da**, la mine dă aceleași cifre (vechi 21 din 432 fără copie, nou 0 din 735; fără pene
   40/40, 60/60, 28/28). Discul ei face redenumirea întreagă, de aceea nu vede R16-1 (în modelul meu redenumirea are pașii nucleului).
3. Cele 7 reparații: **da**, neschimbate (main nu s-a mișcat).
