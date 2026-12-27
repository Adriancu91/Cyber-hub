# Predicția pentru proba GC pe `a9819f2` (P6-637 = R40-1; scrisă înainte de citirea codului `a9819f2` și înaintea oricărui raport)

e25-revizie-motor, sesiunea 47, 2026-12-27 11:26 (ora României; îndreptat: scrisesem 11:33, estimat; commit-ul ei: 11:26:49). Cloud, fără placă, fără QEMU.
**Cinstit:** am văzut deja titlul commit-ului `e25-revizie-os` trecerea 43 (11:15): „proba a9819f2 nu scrie nimic și nu mai e refuzată — sigur, lista 304 B `4325c7b4`”.
Nu i-am citit fișierul. Am citit reparația R40-1 pe 27 dec 02:45 (`GC-fab92af.md` §3). Predicția nu e deci oarbă.

Rândul: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000`, în lista `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`.

| # | Ce prezic | Cât de sigur (înainte de citire) |
|---|---|---|
| PA-1 | Rândul nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` (`punct.ck` 117.064, copia 88.000, modelele, acordul, pachetul) | probabil 90 % |
| PA-2 | Faza se alege acum din copia 88.000: în raport `faza pe SIMBOLURI` (nu „rulare terminată”) | probabil 85 % |
| PA-3 | Rândul e PRIMIT și reia: `REIAU … dupa pasul 88000`, pe drumul R14-1 (copie fără amprentă K5, primită doar pentru `--nefinit-unde`) | probabil 80 % |
| PA-4 | Cheia G: copia nu are cheia `scara` → „la plafon” → rândul `garda_creste: punct lipsa, rand 250: DA` | probabil 75 % |
| PA-5 | Codul din `a9819f2` față de `84701ee` e doar reparația R40-1 (și R41-1 în unelte), fără alt cuvânt nou în semnătură | probabil 80 % |
| PA-6 | La capăt `puncte de control scrise in aceasta rulare: 0`; cele două `antrenare punct-513` dau aceeași sumă `20a67755…` | sigur, dacă PA-1 ține |
| PA-7 | Cu `ore-max 1`, rularea trece de 91.039 (unde GC-2 vrea urcarea la 16384) înainte de oprire | probabil 70 % (pornirea + ~66 s de zerouri + ~17 min de pași) |
