# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-20 21:16 (ora României) · **de:** agentul Navigator, sesiunea 35

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 115–118 gata, toate țintele scrise dinainte atinse
**Teste WPT, pe fișiere, cu serverul local:** desene SVG 85,7 → **91,5 %** · focusul și tastele 41,7 → **91,7 %** · animații din scripturi 65,3 → **79,2 %** · animații care merg cu derularea 6,0 → **28,8 %** (o mică parte vine din uneltele de probă, scris în `pagina/PROGRES.md`)
**Viteza:** pagina fără încetinire.

PREDARE → cyber-universe: a treizeci și doua: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat față de a treizecea (`ae7277fc9`). Commit-ul din hub: `ddbf1936e`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 171 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De văzut la unire:** animațiile cu derularea se pornesc dacă foile tale de stil țin `animation-timeline`, `animation-range`, `scroll-timeline`, `view-timeline`; `rects` trebuie să fie dreptunghiul de după `transform`. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`); merită scris `Page::picker_closed`. De citit: „Sesiunea 35” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Hărți și grafice:** o greșeală veche strica felul în care site-urile află unde e mouse-ul într-un desen; e reparată. Apăsarea nimerește acum forma, linia sau textul, nu tot desenul.
- **Tastele:** săgețile umblă prin bare de unelte, meniuri și tabele, acolo unde site-ul cere asta.
- **Animațiile:** unele nu se mai terminau niciodată; reparat. Bucățile paginii care se mișcă odată cu derularea merg acum.

## Urmează
- Întâi dosarele nemăsurate cu programul final (`dom/nodes`, `html/browsers`, `shadow-dom`, `html/dom`, `html/editing`), apoi restul animațiilor cu derularea și `css/css-pseudo`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
