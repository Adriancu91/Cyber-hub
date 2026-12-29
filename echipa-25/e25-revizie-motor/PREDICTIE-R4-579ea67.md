# Predicția mea pentru proba R-4 la 16 × 768 (cererea `579ea67`), scrisă ÎNAINTE de orice rulare

Sesiunea 66, 29 dec 2026, 14:40 (ora României). Când am scris, proba nu rulase (niciun raport R-4 în `rezultate/`, nicio pornire în `DECIZII.md`). Regula care judecă e a Cyber-GPU (R4P-1…3, LP-1…3 din `stare/cyber-universe.md`); aici doar ce cred eu că iese. Pragurile nu se schimbă după cifre.

## Pe lista mea cu `--rata-pe-pas` (`LISTA-R4-579ea67-rata-pe-pas.txt`, `b91eac4f…1f2ee2`)
| # | Ce cred că iese | Cât de sigur |
|---|---|---|
| Q1 | V-R4: suma `rata pe pas (RP-1)` (pierderi + norme, și cu greutățile) = a martorului | 80 % |
| Q2 | V-LN: aceeași sumă = a martorului (LN-ul refăcut = LN-ul nopții, `LN3B-842fcc5.md`) | 75 % |
| Q3 | `liber dupa arena`: martorul 1.280 ± 20; V-R4 + 540 ± 2 MiB; V-LN + 270 ± 2 MiB | 80 % |
| Q4 | rândurile `act comun: DA, -540 MiB, refaceri 15` și `ln comun: DA, -270 MiB, refaceri 30` | 80 % |
| Q5 | 200 / 200 la toate trei, paza fără pași săriți; niciun `NU A RULAT` (zona de 128 KiB ajunge pentru fiecare rând luat singur) | 85 % |
| Q6 | `punct.ck` 117.064 (`20a67755…`) la fel la capete; `punct-proba.ck` neatins (pasul 8000); niciun model | 97 % |
| Q7 | pasul median V-R4 și V-LN cu cel mult +2 % față de martor | 60 % |

## Pe lista de 789 o. fără `--rata-pe-pas` (`55cf6253…`), dacă rulează aceea
| # | Ce cred că iese | Cât de sigur |
|---|---|---|
| Q8 | sumele RP-1 nu se tipăresc (lipsește `--rata-pe-pas`), iar ratele diferă de la pasul 2 între rânduri → „la bit” nu se poate judeca, ca la FA-1 de dimineață | 90 % |
| Q9 | Q3–Q6 ca mai sus | ca mai sus |
