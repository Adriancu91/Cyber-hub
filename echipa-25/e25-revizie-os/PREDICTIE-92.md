# Predicția 92 (trecerea 95) — scrisă 2027-01-02 ~14:13 (înaintea rulării probei), după citirea lui P6-767 (`a9c351a5`)

Proba: `reparatii-5/T95/` (Python, în afara nucleului; citește doar `ci.yml`, `tests/scenarios.txt` și `tools/shard.py` ale OS-ului).
Întrebarea: pe părțile CI cu un singur scenariu de 14 400 s (240 min), limita scenariului vine înaintea limitei jobului,
socotind și timpul de dinainte de pornirea ceasului scenariului (unelte, Rust, construirea nucleului în `tools/test.sh`)?
Timpul de dinainte: ~17 min pe o mașină obișnuită (din planul P6-767: partea întreagă 137 min la ~120 min de scenariu),
de 1,3–2,3 ori mai mult pe o mașină lentă (P6-446).

Ce cred că iese: două părți cu un singur scenariu de 240 min (`teste-1` = `-513-adunare-8`, `teste-2` = `-513-mareste`);
la 250 min limita jobului vine ÎNAINTE (240 + 17 = 257 > 250) la toate cele trei viteze → 2 părți × 3 viteze = 6 / 6 „jobul taie întâi”.
Cu reparația (290 min): 0 / 6 la viteza obișnuită și la 1,3×; la 2,3× (240 + 39 = 279 ≤ 290) tot 0. Deci 6 / 6 azi, 0 / 6 reparat.
Dacă iese altfel, scriu ca atare.
