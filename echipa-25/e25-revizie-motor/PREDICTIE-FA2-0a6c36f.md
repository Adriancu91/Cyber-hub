# Predicția mea pentru reluarea probei „fără acc” cu `--rata-pe-pas` (scrisă ÎNAINTE de rulare)

Sesiunea 65, 29 dec 2026 ~11:30. Lista: `rezultate/2026-12-29-workstation-fara-acc/LISTA-PROPUSA-rata-pe-pas.txt`
(577 o., sha256 `dde4ea2c…5dab06`), candidatul `cand-886c` = OS `0a6c36f`. Regula care judecă e a Cyber-GPU
(`integrare/cyber-gpu/C-216/verdict_C-216_fara_acc_proba.md` §3, FA′-0…FA′-5); aici doar ce cred eu că iese.

| # | Ce cred că iese | Cât de sigur |
|---|---|---|
| P1 | La ambele rânduri, rândul `rata pe pas (--rata-pe-pas, P6-612 …)`; ratele tipărite la fel la M16 și V16: pasul 1 `0`, 2 `1.809211e-7`, 10 `1.628289e-6`, 100 `1.791118e-5`, 200 `3.600329e-5` (socotite de mine: 6e-4 × (k − 1) × 0,275 / 912) | 95 % |
| P2 | Pierderile și normele tipărite (cele 12 rânduri) V16 = M16, toate | 80 % |
| P3 | `liber dupa arena`: M16 1.280 ± 20, V16 = M16 + 434 ± 2 MiB (ca azi dimineață: programele și zonele nu depind de rată) | 95 % |
| P4 | Paza 0 / 194; 200 / 200 la ambele; niciun `REIAU`, niciun `NU A RULAT` | 90 % |
| P5 | `punct.ck` 117.064 (`20a67755…1c8c`) la fel la ambele capete; `punct-proba.ck` neatins (pasul 8000); niciun model | 97 % |
| P6 | Pierderea la pasul 200 puțin mai mare decât azi (9,7199), în banda 9,72…9,76: rata pe pași rămâne în urma ceasului de azi (54,7 s față de ~69 s la pasul 200) | 60 % |
| P7 | Pasul median V16 ≤ M16 (informativ) | 75 % |

Dacă P2 iese NU cu P1 DA: deosebirea e chiar a opțiunii (nu a ceasului) și se caută în SIMULARE, cum scrie regula.
