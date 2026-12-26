# PREDICTIE-P626-9cc7bec — ce cred că iese la P626b, la P626 și la rândul nopții reluate (scrisă înaintea rapoartelor)

**Data:** 2026-12-26 11:32 (ora României) · sesiunea 39 · doar citire de cod (OS `9cc7becb`, Cyber-GPU `b6f38fa`), în cloud, fără placă.
Predicțiile sunt ale mele, separate de regulile sesiunii OS (P626b-1…3, P626-1…4), pe care nu le schimb și nu le judec.

## P626b (rândul L3-B + `--p-impaturit`, din 88.000, cu `--nefinit-unde`)
| # | Ce cred | Cât de sigur |
|---|---|---|
| PB6-1 | `antrenare punct-513` la ambele capete: pasul 88000, sha256 `e01eb2b4…` **la fel**; `cheile pazei: niciuna (punct scris fara --garda-scara)`; `acordul: …` la fel la ambele capete | 97 % |
| PB6-2 | `punctul de pe disc e fara amprenta datelor … PRIMIT DOAR pentru --nefinit-unde (R14-1 …)` și `REIAU … dupa pasul 88000 din 170000, pierderea 2.319762` | 92 % |
| PB6-3 | `R-8 (--p-impaturit, P6-622 …): 12 zone P impaturite … = -378 MiB din arena` și `R-3 … (faza pe simboluri, dupa bucati) … -228,0 MiB` apar înaintea pașilor; rândul „pe faza pe bucati P ramane intreg” NU apare | 88 % |
| PB6-4 | Pierderile și normele 88.001–90.289 identice la bit cu L3-B (`-0447`) | 85 % |
| PB6-5 | NaN la pasul 90.290, pierderea 2,7153902; `puncte de control scrise in aceasta rulare: 0` | 80 % |
| PB6-6 | Ca la L3-B, rândurile de capăt `p-impaturit: DA …` și `R-3 … check … DA` **NU** apar: oprirea la NaN iese din funcție înaintea lor (`gpu_i14.rs` r. 21665-21672 față de 21906-21921). Nu e o greșeală a probei | 90 % |
| PB6-7 | Mediana pasului la ±1 % de L3-B (324,7 ms) | 70 % |

## P626 (de la zero, 4.000 de pași, `--punct-513 2000`, martorul apoi paza)
| # | Ce cred | Cât de sigur |
|---|---|---|
| P6-1 | Martorul: `pornesc de la pasul 1 (punctul de pe disc e al altui rand (… pasi 2000 …))`; `proba: punctele ei stau separat, punct.ck neatins` | 92 % |
| P6-2 | Paza: `pornesc de la pasul 1 (punctul de pe disc e al unei rulari terminate (pasul 4000 din 4000); il rescriu)` — dacă martorul a terminat | 90 % |
| P6-3 | Ambele: 4.000 / 4.000, faza pe bucăți toată (fără trecere la simboluri), câte 2 puncte în `punct-proba.ck`, niciun model | 92 % |
| P6-4 | Rândurile punctelor la paza: `cheile pazei (GR-3, P6-626): scara 16384, garda_buni 2000, garda_refaceri 0` și la 4.000 `… garda_buni 4000 …` (la plafon contorul nu se pune la zero, `nefinit.rs` r. 374-377) | 75 % |
| P6-5 | `R-3 (faza pe bucati): -57,0 MiB … Cyber-GPU dead_zones::check: DA` la ambele rânduri (ele ajung la capăt) | 90 % |
| P6-6 | Paza: `doua locuri de lot pastrate`, 0 refaceri, S = 16.384 tot timpul | 90 % |
| P6-7 | Mediana pasului cu paza ≤ martorul + 2 % (martorul ~88–89 ms, ca la L3-A) | 70 % |
| P6-8 | Ultimul `antrenare punct-513`: `punct.ck` 88000, `e01eb2b4…`, `cheile pazei: niciuna`; plus `proba: /disk/antrenare/punct-513/punct-proba.ck: pasul 4000; oprita: nu; … cheile pazei: scara 16384, garda_buni 4000, garda_refaceri 0` | 85 % |

## Rândul nopții reluate (A2 + economiile + `--garda-scara`, fără `--nefinit-unde`), pe `9cc7bec`
| # | Ce cred | Cât de sigur |
|---|---|---|
| PN-1 | Rândul e **refuzat înainte de primul pas**: `trecerea la simboluri (P6-519 pasul 4) REFUZATA inainte de primul pas: in /disk/antrenare/punct-513/punct.ck nu e punctul fazei pe bucati incheiate a aceleiasi retete: punctul de pe disc e fara amprenta datelor (scris inainte de K5): nu se reia …; nimic trimis, punctul neatins` | 95 % |
| PN-2 | Nimic scris, mutat sau șters în `punct-513/` (dacă pe disc nu e un acord pentru pasul 88.000) | 97 % |
