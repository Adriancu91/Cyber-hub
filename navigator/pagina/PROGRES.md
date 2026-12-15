# Progresul legăturii cu pagina (`cyber_pagina`, treapta N3b)

Planul și pragurile: `navigator/js/docs/PLAN-N3b.md` (aprobat de centru, C-199, nota din 15 dec 20:55). Aici stau loturile și cifrele.

## Măsura (scrisă pe 15 dec 2026, înaintea oricărei cifre)
- WPT la commit-ul `77889c948cfaee768a59a901275acebc3f0ff3fe` (același ca bara navigatorului), clonat la fiecare sesiune, în afara hub-ului.
- Se numără **fișiere** (ca în bara navigatorului), doar cele scrise cu `testharness.js`: `.html`, `.htm`, `.xhtml`, `.xht`, `.xml`, `.svg` care îl încarcă, plus `.any.js` și `.window.js` (rulate în pagină). Nu se numără: fișierele ajutătoare (`support/`, `resources/`, cele care nu încarcă `testharness.js`), testele de desen („reftest”) și testele care cer doar „să nu cadă” (`crash`) — desenul e al laboratorului, iar „nu cade” ar umfla cifra.
- Un fișier **trece** doar dacă se termină, fără eroare de rulare, și toate testele din el trec, în cel mult 20 s. Orice altceva = picat: funcție lipsă, `iframe`, ajutoare WPT care cer un server, timp depășit, cădere.
- Separat, informativ: câte teste mici din interiorul fișierelor trec, din câte au apucat să ruleze.
- Comanda, din `navigator/pagina/`: `cargo run --release --example wpt -- <copia WPT> dom/nodes`.
- Pragurile: B1 = `dom/nodes` ≥ 50 %; B2 = `dom/events` ≥ 50 %.

## Loturile
| Data | Lot | Ce | Stare |
|---|---|---|---|
| 2026-12-15 | B0 | crate-ul `cyber_pagina`, trăsătura `Pagina`, arborele de probă (cu citire HTML / XML și căutare după selector), rulatorul WPT | în lucru |
| 2026-12-15 | B1 | nodurile: `document`, crearea, mutarea, atributele, `classList`, `querySelector`, `innerHTML`, colecțiile vii; din B2 doar cât cere rularea testelor (evenimente de bază, `setTimeout`) | în lucru |
