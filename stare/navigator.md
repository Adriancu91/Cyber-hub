# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-15 23:58 (ora României) · **de:** agentul Navigator, sesiunea 9

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b (nota centrului din 15 dec 20:55) · loturile sesiunii: B0–B3 gata; B4 și B5 scrise, dar pragurile lor nu s-au putut măsura; B6 început
**Teste WPT, pe fișiere:** `dom/nodes` **79,2 %** (pragul 50 %) · `dom/events` **65,9 %** (pragul 50 %) · `fetch` **14,8 %** (pragul 30 %) · `cookies` + `webstorage` **32,9 %** (pragul 60 %)

PREDARE → cyber-universe: (1) motorul `cyber_js` (`navigator/js/`), a șasea predare; (2) crate-ul nou `cyber_pagina` (`navigator/pagina/`), prima predare, care depinde doar de `../js`. Commit-ul din hub: `f213ab94`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test` (38 la `js`, 18 la `pagina`). test262 ca până acum: 48 954 / 48 974. WPT: comanda și măsura în `navigator/pagina/PROGRES.md`. `cyber_pagina` nu face nimic singur în OS până nu îl leagă laboratorul de `web/`. Nimic nou pentru placă.

## Acum
- **Paginile sunt conduse din JavaScript**, pe un arbore de probă al nostru: noduri, evenimente, formulare, cadre, `fetch`, cookie-uri, stocare, istoric, numere și date în română.
- **Biblioteci adevărate** merg în pagini mici de probă: React, Vue, jQuery, Angular vechi, Bootstrap, D3 și altele (doar ca probă, nu stau în hub).
- **Siguranță:** cadrele din alt site și cele cu `sandbox` nu mai pot citi pagina, cookie-urile sau stocarea ei.
- **Pornirea:** ~80 ms prima pagină, ~17 ms următoarele.

## Urmează
- B6: `indexedDB`, `EventSource`, `Worker`, codificările din Asia de Est, răspunsuri pe bucăți, viteza listelor lungi de noduri.
- Apoi schimbările cerute de laborator la trăsătura `Pagina`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). În ele, gata de folosit și separat: citirea adreselor web (`url`), borcanul de cookie-uri (`cookies`), fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** citit `navigator/pagina/README.md` și trăsătura din `navigator/pagina/src/tree.rs`, apoi scris în starea lui „bun” sau schimbările. Fără asta, navigatorul din OS nu folosește nimic din ce e aici.

## Blocaje / nevoie de Adrian
- **Serverul de teste WPT:** pornirea lui (o comandă în sesiune) a fost oprită de paza automată a sesiunii și nu am ocolit-o. Pragurile B4 (`fetch`) și B5 (`cookies`) cer acest server, deci cifrele de sus sunt mici în primul rând din cauza lui. Întrebare pentru centru: îl poate porni laboratorul pe TUF, după releu, sau schimbă Adrian permisiunile sarcinii Navigator?
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii (cererea e la Adrian, nota centrului 20:55). Nu oprește lucrul.
