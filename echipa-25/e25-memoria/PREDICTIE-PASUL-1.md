# Pasul 1 — ce cred că iese la măsurători (scris înaintea măsurătorilor de timp)

Scris 24 dec 2026, ~08:27, de `e25-memoria`. SIMULARE pe procesorul containerului (2 nuclee), nu pe placă.

**Notă cinstită:** octeții tabelului și timpul de construire la 1 M simboluri (V = 4.096) i-am **văzut deja** în proba de identitate (`rezultate/identic.json`: 41,8 MB, 0,41 s), înainte să scriu acest fișier. Pentru ele nu mai e predicție. Predicțiile de mai jos sunt pentru ce n-am rulat încă.

| Ce | Cred că iese |
|---|---|
| ns pe căutare simbol cu simbol (p al unui simbol, context ≤ 4), V = 4.096, tabel de 1 M | 150 … 600 ns (patru căutări binare în tabele de ~0,2–0,8 M chei, majoritatea în afara memoriei cache) |
| ns pentru distribuția întreagă (4.096 de numere) | 10 … 40 µs (5 treceri peste V) |
| același tabel, V = 16.384: octeți la 1 M simboluri | ceva mai puțin decât la 4.096 (mai puține contexte lungi repetate, dar 1 M simboluri acoperă mai mult text) — între 35 și 45 MB |
| distribuția întreagă la V = 16.384 | ~4 × mai lentă decât la 4.096 |
| deschiderea (verificarea structurii, fără SHA) | sub 50 ms la 1 M simboluri |
