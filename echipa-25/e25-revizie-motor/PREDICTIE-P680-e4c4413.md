# PREDICTIE-P680-e4c4413 — cererea OS `e4c4413` (proba-24 a patra, după reparația tranzitului), scrisă înaintea citirii codului

`e25-revizie-motor`, sesiunea 69, 29 dec 2026, ~23:35 (ora României). Când am scris, nu citisem diff-ul `10e43967..e4c4413` și proba nu rulase (nicio pornire în `DECIZII.md` după 21:33; niciun raport după `ciclu-auto-20261229-2154.txt`). Citisem doar: cererea din `stare/cyber-universe.md` (r. 9–10), studiul Cyber-GPU 549 (`integrare/cyber-gpu/C-216/studiu_C-216_proba24_lansarea2868_cyber-gpu.md`) și lista `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 o., sha256 `5d1531d6…7f96`, verificat azi). Pragurile nu se schimbă după ce citesc.

## A. Disc (întrebarea pentru „sigur”)
| # | Ce | Predicția |
|---|---|---|
| D-1 | diff-ul nu adaugă niciun drum nou de scriere, mutare sau ștergere pe disc | DA, 90 % |
| D-2 | `punct.ck` 117.064 și copia `deoparte/` neatinse; singurul fișier pe care lista îl poate scrie e `punct-proba.ck` (la 2.000 / 4.000 de pași, ca la probele-24 de dinainte) | DA, 92 % |
| D-3 | dacă rândul 1 trece de pasul 2.000, `punct-proba.ck` (acum pasul 8.000, al lui A3) e rescris — deci RP-4 al Cyber-GPU („`punct-proba.ck` neatins”) e NU la literă exact când RP-1 e DA | DA, 75 % |

## B. Ce e nou pentru placă
| # | Ce | Predicția |
|---|---|---|
| P-1 | aceleași programe, registre, comenzi; doar alt loc al micro-loturilor 1…n−2 în jumătatea RAM a locului (pasul 28.672 B în loc de 20.480) | DA, 85 % |
| P-2 | partea A (numărarea distinctelor pe pașii 1–12) se face doar pe procesor, nimic trimis, înaintea pasului 1 | DA, 85 % |
| P-3 | jumătatea RAM a locului are destul spațiu pentru 8 × 28.672 B la forma probei (verificarea `(acc_n − 1) · a_stage + max ≤ stage_cap` trece, nu NU A RULAT) | DA, 80 % |
| P-4 | aceeași schimbare se aplică și la 16 × 768 6 × 4 (noaptea): acolo se schimbă doar locul, biții nu | DA, 75 % |

## C. Ce cred că iese pe placă (informativ; regula e a Cyber-GPU 549)
| # | Ce | Predicția |
|---|---|---|
| Q-1 | PRE-1: rândul A arată primul micro-lot peste 20.480 B la pasul 11, micro-lotul 2 | DA, 70 % |
| Q-2 | RP-1: pasul 11 trece, ≥ 100 de pași fără `MMU_FAULT_QUEUED` / `RC_TRIGGERED` | DA, 70 % |
| Q-3 | RP-3: pasul (3–10) în ±1 % de 236,2 ms | DA, 85 % |
| Q-4 | rândul 1 ajunge la pasul 2.000 înainte de `ceas 30` | 50 % |
</content>
</invoke>
