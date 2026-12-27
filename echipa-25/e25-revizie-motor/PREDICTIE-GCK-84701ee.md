# Predicția pentru citirea `84701ee` (P6-636, cheia G în punct): proba GC și „noaptea cu G = 250 din 117.064” (scrisă înainte de citirea codului)

e25-revizie-motor, sesiunea 46, 2026-12-27 08:27 (ora României; îndreptat: scrisesem 08:35, estimat). Cloud, fără placă, fără QEMU.
**Cinstit:** am văzut deja concluzia `e25-revizie-os` (trecerea 42, 08:15): pe `84701ee` proba GC e tot refuzată (R40-1), nimic scris, și R42-1.
Pentru PG-1 și PG-2 predicția nu e oarbă. Pentru PG-3 … PG-6 (noaptea din 117.064) n-am văzut nicio citire de cod a nimănui.

| # | Ce prezic | Cât de sigur (înainte de citire) |
|---|---|---|
| PG-1 | Proba GC (`… --faza-bucati --garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000`) pe `84701ee` nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` | probabil 90 % |
| PG-2 | Pe `84701ee` proba GC e tot `REFUZAT inainte de primul pas` (faza aleasă din `punct.ck` 117.064) | probabil 85 % |
| PG-3 | Un rând de noapte (rândul nopții 2 + `--garda-creste 250`, `--pasi-513 170000`, `--faza-bucati`) pornit pe discul de azi **NU reia** din `punct.ck` 117.064: punctul e al unei rulări terminate (`oprit` = buget), deci faza iese „pe bucăți” și semnătura nu se potrivește | probabil 70 % |
| PG-4 | Fără `antrenare punct-nou`, acel rând e refuzat înainte de primul pas, nimic scris; cu `punct-nou` ar porni de la pasul 1 și ar scrie peste `punct.ck` | probabil 60 % |
| PG-5 | Chiar dacă s-ar relua, ceasul rețetei e la capăt (răcirea terminată): primul pas ar opri rularea (0 pași noi) sau ar rula la rata minimă | probabil 55 % |
| PG-6 | Rândul `garda_creste: punct lipsa, rand 250: DA` (CGQ-2) apare doar dacă se ajunge la reluare; dacă PG-3 ține, CGQ-2 nu se poate vedea pe drumul „noaptea din 117.064” așa cum e scris | probabil 65 % |
