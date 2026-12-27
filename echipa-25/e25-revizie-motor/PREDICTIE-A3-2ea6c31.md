# Predicția pentru proba A3 pe `2ea6c31` (P6-641, în `main`; scrisă înainte de citirea drumului nou și înaintea oricărui raport)

e25-revizie-motor, sesiunea 49, 2026-12-27 17:26 (ora României; îndreptat: scrisesem 17:30, estimat; commit-ul ei: 17:26:43). Cloud, fără placă, fără QEMU.
**Cinstit:** am văzut deja rândul P6-641 și cererea `2ea6c31` din `stare/cyber-universe.md` (r. 4–6) și lista de fișiere a commit-ului
(`gpu_i14.rs` +10 / −5, un scenariu QEMU nou). N-am deschis încă diferența de cod și nici drumul `punct-proba.ck` pe `2ea6c31`.

| # | Ce prezic | Cât de sigur (înainte de citire) |
|---|---|---|
| AP-1 | Rândul A3 (de la zero, 4.000 de pași, `--punct-513 2000`) scrie în `/disk/antrenare/` DOAR `punct-proba.ck` (la 2.000 și 4.000); `punct.ck` 117.064, copia 88.000, modelul și pachetul neatinse; niciun model scris | probabil 85 % |
| AP-2 | Un `punct-proba.ck` vechi (P626, 12 straturi, altă semnătură) nu e reluat: rândul pornește de la pasul 1 și îl scrie peste la 2.000 | probabil 75 % |
| AP-3 | Nimeni nu mai are nevoie de `punct-proba.ck` al lui P626 (nicio reluare sau comparație care îl cere) | probabil 70 % |
| AP-4 | Poarta `model_mare` pe bucăți e mai strictă decât arena reală, deci dacă I16 a încăput pe simboluri, A3 încape și pe bucăți; dacă nu, `REFUZAT` înainte de primul pas, fără scrieri | probabil 75 % |
| AP-5 | 4.000 de pași NU ajung la trecerea bucăți → simboluri (faza ține ~77.000 de pași): L-2 nu se prinde în proba aceasta | probabil 90 % |
| AP-6 | Lista din cerere e bună cum e; cu `ore-max 1` și ~0,4 s / pas la 16 straturi (4.000 pași ≈ 30 min), al doilea `antrenare punct-513` rulează | probabil 60 % |
| AP-7 | E în regulă ca A3 (`2ea6c31`, fără P6-639) să ruleze înaintea ZQ: drumurile nu se ating; A3 doar plătește iar ~85 s la pasul 1 cu a doua scriere în `acc` | probabil 80 % |
