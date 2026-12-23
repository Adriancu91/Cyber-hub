# SIM-3 — predicția (scrisă 2026-12-23 17:59 (commitul c19eafdd6), înainte de orice rulare a SIM-3)

**Pragurile (din SARCINA.md, neschimbate):** (a) „citește”: la L1, cu pasajul bun, biții răspunsului cu cel puțin 20 % mai puțini decât fără pasaj **și** decât cu pasaj la întâmplare; (b) „merge și fără”: L1 fără pasaj nu e mai slab decât B0 cu mai mult de două ori zgomotul, nici la răspunsuri, nici la textul obișnuit.

**Așezarea (fixată acum):** modelul 4 × 256, fereastra 128, vocabular 4.096 (ca la SIM-4); 1.500 de pași, lot 16, AdamW lr 1e-3 (încălzire 100, cosinus până la 10 %); 10 % din ferestre sunt întrebare/răspuns (restul ferestrei: text obișnuit). La L1, 30 % din ferestrele acelea sunt fără pasaj. B0 cu semințele 1 și 2 (zgomotul), L1 cu sămânța 1.
Perechile (făcute de program, `cod/sim3.py`): pasaj = primele ≤ 70 de simboluri ale articolului; întrebare „Ce este <titlu>?”; răspuns = prima propoziție (≤ 44 de simboluri; articolele-listă și cele cu tabele se sar). Antrenare: 7.666 de perechi din articole care nu sunt în probă (din textul de antrenare și din 30.000 de articole în plus, doar începutul lor). Probă: 600 de perechi din articole nevăzute (cele 133 ale probei + articolele „rest”). Pasajul la întâmplare = pasajul altui articol nevăzut, tăiat la lungimea celui bun.
**Notă cinstită:** pasajul începe chiar cu răspunsul (așa cere sarcina: „începutul articolului”), deci „cititul” aici e mai ales **copiere** din față. Proba arată dacă modelul mic învață să copieze la cerere, nu dacă înțelege.

**Ce cred că iese:**
- (a) L1 cu pasajul bun: **−50 %** biți la răspuns față de fără pasaj (între −25 % și −80 %); pasajul la întâmplare ≈ fără pasaj (± 5 %). **Cred că (a) trece** (~75 %).
- (b) L1 fără pasaj față de B0, la răspunsuri: **+3 %** (L1 a văzut de trei ori mai puține exemple fără pasaj). Zgomotul B0 ~1–2 %. **(b) la răspunsuri e la limită** (~50 %). La textul obișnuit: diferență sub zgomot, trece (~85 %).
- Rezultatul poate ieși negativ; se scrie așa cum iese.
