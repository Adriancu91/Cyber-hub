# PREDICTIE-43 — trecerea 45 (2026-12-27 17:14), scrisă după ce am citit diff-ul P6-641 și cererea `2ea6c31`, înainte să urmăresc drumurile și să rulez unealta `proba`

Întrebarea: nota centrului 17:10 (A3, cererea `2ea6c31`, P6-641, în `main`).
1. Rândul A3 (4.000 de pași ≤ 26.000, `--punct-513 2000`) scrie doar în `punct-proba.ck`; `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul nu sunt atinse pe niciun drum (pornire, refuz, ceas, capăt). Cred: DA (90 %).
2. `punct-proba.ck` de acum (al probei P626, 12 straturi, fără `marit`) e luat drept „al altui rând” sau „rulare terminată”: proba pornește de la pasul 1 și îl rescrie, fără refuz. Cred: DA (80 %).
3. Nimeni nu mai are nevoie de `punct-proba.ck` al probei P626 (comparația P626 e făcută, nicio cerere deschisă nu-l reia). Cred: DA (75 %).
4. Poarta modelului mărit pe bucăți spune INCAPE (numără arena pe simboluri, ca la I16: 1.280 MiB liberi). Dacă n-ar încăpea: REFUZAT înainte de primul pas, nimic scris. Cred: DA (75 %).
5. 4.000 de pași NU prind trecerea bucăți → simboluri (faza ține ~77.000 de pași), iar o probă care s-o prindă ar trece de 26.000 de pași, deci ar scrie în `punct.ck`: trecerea la 16 straturi se vede doar în QEMU până la noapte. Cred: DA (80 %).
6. Unealta `proba` pe `2ea6c31` dă rândul PRIMIT și o listă GATA; între `ceas 30` (cererea din stare) și `ceas 60` (planul P6-641) nu contează, cu `ore-max 1`. Cred: DA (70 %).
7. A3 poate rula înaintea lui ZQ: niciuna nu atinge ce folosește cealaltă (ZQ nu scrie nimic, A3 scrie doar `punct-proba.ck`). Cred: DA (85 %).

## După (17:40)
1. DA: doar `punct-proba.ck` (probă, r. 18412–18414; refuzurile înaintea oricărei scrieri; niciun model la probe).
2. DA: `al altui rand` (semnătura are `marit`) → de la pasul 1, rescris; faza = BUCĂȚI.
3. DA: rularea e terminată, deci nu se poate relua; nicio cerere nu-l citește.
4. **NU:** poarta spune LA LIMITĂ (marja ~360 MiB), nu ÎNCAPE. Pe bucăți scade doar R-3 al bucăților, nu și R-3 + R-8 al simbolurilor ca la I16. Proba pornește totuși. Nou: R45-1, aceeași poartă oprește orice noapte la 16 straturi pe bucăți.
5. DA: faza se termină la 7.296 s pe ceas; și `--rata-pe-pas` e oprit cu puncte. Fără cod nou nu se poate.
6. DA (cu `--permite --punct-513`, ca la P626): 344 B, `c575006d…`, GATA.
7. DA.
