# PREDICTIE-I16-2e57096 — ce cred că iese la proba I16 (scrisă înainte de orice raport I16)

**Data:** 2026-12-26 20:35 (ora României) · sesiunea 42 · doar citire de cod și de rapoarte vechi, în cloud. Nu s-a rulat nimic.
**Proba:** cererea `2e57096` (P6-632) din `stare/cyber-universe.md`: încăperea 16 × 768 cu toate economiile, 200 de pași, fără puncte.
Pragurile probei sunt ale Cyber-GPU (I16-5, I16-6, I16-7) și nu le schimb. Ale mele sunt doar predicții, notate PI.

| # | Ce prezic | Cât de sigur |
|---|---|---|
| PI-1 | **Rândul cererii, cuvânt cu cuvânt (cu `--ferestre-pachet`), NU RULEAZĂ** pe pachetul de pe disc (S230, faza pe bucăți K = 4). Raportul scrie `--ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4) …; nimic trimis`, ca la DP pe 24 dec. Nicio poartă `marit`. | sigur din cod, dacă pe disc e tot S230 (probabil: nicio listă de după 24 dec n-a avut `copiaza-pachet`) |
| PI-2 | Același rând **fără `--ferestre-pachet`** e primit și rulează 200 / 200 de pași. | probabil (75 %) |
| PI-3 | La PI-2: în raport `marit (--mareste-16 …): 12 -> 16 straturi`, `poarta cu economiile (P6-632): … R-8 504,0 MiB …` (16 × 33.030.144 B = 528.482.304 B), apoi `poarta … INCAPE`. | R-8 504,0: sigur (socoteală); ÎNCAPE: probabil (85 %) |
| PI-4 | `liber dupa arena` = **1.250 ± 150 MiB** (socoteala mea: noaptea 2 avea 2.631 MiB la 12 straturi; un strat în plus costă ~345 MiB). | probabil (70 %) |
| PI-5 | `R-3 … check DA` și `p-impaturit: DA, -528482304 octeti, rescrise 16/16/16 (… 800 liste finale …)`; pierderi și norme numere, fără nicio refacere a pazei. | probabil (80 %) |
| PI-6 | **Pierderea pasului 1 = 11,437006 (biți `0x4136fdfa`)**, adică aceiași biți ca toate rândurile de 12 straturi cu `--start-pachet` fără ferestre (R8P, P624, 25 dec). Straturile noi au ieșirile la zero, deci modelul mărit face aceeași socoteală. | probabil (65 %); dacă diferă, cu cel mult 1e-3 (85 %) |
| PI-7 | Pasul întreg median: **~350 ms (315 … 390)**, adică 271,9 ms × ~1,29. | probabil (70 %); informativ |
| PI-8 | `antrenare punct-513` dă aceeași sumă (`20a67755…1c8c`, pasul 117.064) la început și la sfârșit; în rândul I16 nu apar `punctele de control (--punct-513`, `REIAU` sau `modelul de la capatul rularii`. | sigur |
