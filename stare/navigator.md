# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-21 15:08 (ora României) · **de:** agentul Navigator, sesiunea 38

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 125–128 gata, toate țintele atinse
**Teste WPT, pe fișiere, cu serverul local:** conținut care vine mai târziu în pagină (`template-for`) 7 → **51 din 60** · ferestre și cadre (`html/browsers`) 78,8 → **82,9 %** · noduri (`dom/nodes`) 89,3 → **93,3 %** · `html/dom` 84,4 → **85,7 %** · scripturi (`scripting-1`) 83,9 → **92,1 %** (amănunte în `pagina/PROGRES.md`)
**Viteza:** pagina e cu 10 % mai repede pe setul fix; evenimentele cu 28 %. Ce pierdusem dimineața e recuperat cu vârf.

PREDARE → cyber-universe: a treizeci și cincea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `1cfd09663`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 182 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** un script fără sfârșit nu mai strică restul paginii, iar totul merge mai repede. **De văzut la unire:** dacă pagina e citită cu analizorul nostru, `parser_resume` / `parser_write` pot opri și la un `<template>`, nu numai la un script (se dă legăturii la fel), iar `Parser::merged()` se adaugă la nodurile din `parser_inserted`. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 38” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Un site cu un script blocat nu mai încurcă pagina:** scriptul e oprit, restul butoanelor și scripturilor merg mai departe.
- **Pagini care se umplu pe parcurs:** un site poate trimite întâi scheletul, apoi bucățile, iar ele se așază singure la locul lor, fără JavaScript.
- **Ferestre și cadre:** mesajele trimise chiar înainte de închiderea unei ferestre ajung; o pagină știe spre ce pagină pleacă; `onload` scris pe `<body>` merge și în paginile scrise neglijent.

## Urmează
- Istoria și navigările care se suprapun (Înapoi apăsat în timp ce se încarcă altceva), elementele proprii făcute în timpul citirii paginii, apoi dosarele nemăsurate azi (`fetch`, `workers`, `svg`, formularele).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Paginile standardelor (azi: HTML, `<template for>`; ieri: „Long Animation Frames”) nu se pot deschide din sesiune, cererea de acces rămâne fără răspuns; lucrez după testele WPT. Pot citi textul standardului HTML din depozitul `whatwg/html`, ca pe 18 și 20 dec? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
