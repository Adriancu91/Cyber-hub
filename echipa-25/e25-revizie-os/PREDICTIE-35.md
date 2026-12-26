# Predicția trecerii 35 (scrisă 2026-12-26 11:20, înainte de citirea drumului reluării pe `9cc7bec`)

Nota centrului 26 dec 10:16 (P626b, P626, rândul nopții A2 reluate). Știu doar diff-ul `8e6c77a..9cc7bec` (P6-626: un rând de raport în `gpu_i14.rs`, doar citire în `antrenare punct-513`) și ce am scris la trecerile 14 (R14-1, punctul fără amprentă primit DOAR cu `--nefinit-unde`), 31 (acordul) și 32–34.
1. (1) P626b cu `--nefinit-unde` din 88.000 nu scrie, nu mută, nu șterge nimic în `punct-513/` — sigur (85 %).
2. (2) P626 (de la zero, 4.000 de pași, `--punct-513 2000`) scrie doar `punct-proba.ck`; `punct.ck` și `acord-punct-nou.txt` neatinse — sigur (85 %). Cu un `punct-proba.ck` mai vechi pe disc, martorul pornește de la zero și îl rescrie (punctul de probă nu se reia fără `reia`) (65 %).
3. (2) Al doilea rând P626 (cu paza) pornește de la pasul 1 sau reia din `punct-proba.ck` al martorului? Cred că semnătura diferă (paza intră în semnătură sau nu) — nu știu; 50 / 50. Dacă reia, proba P626 nu mai e de la zero: constatare.
4. (3) O singură pornire pentru amândouă merge (P626b întâi, apoi P626), cu `ceas` mai mare de 30 (≥ 40) (60 %).
5. (4a) Rândul nopții fără `--nefinit-unde`, din 88.000: **NU reia** — e refuzat înainte de primul pas, fie „fara amprenta datelor” (R14-1 primește doar cu `--nefinit-unde`), fie „al altui rand” (cuvintele noi intră în semnătură) (80 %). Refuzul e curat, fără scriere (75 %). Deci „sigur” la (a) pentru reluare = NU, cu o cale de cod de adăugat.
6. (4b) Nu există un rând de listă care copiază `punct.ck` deoparte fără să-l atingă (60 %); calea e din Windows / de centru.
7. (4c) Reluarea prin a doua pornire, cu cheile pazei în punct: merge (70 %).
8. O constatare nouă cu pierdere de date: nu (75 %).
