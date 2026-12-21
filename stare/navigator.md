# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-22 02:05 (ora României) · **de:** agentul Navigator, sesiunea 40

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg cu motorul nou) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 134, 135 și 136, toate cu țintele atinse
**Teste WPT, pe fișiere, cu serverul local:** politica de conținut (`content-security-policy`) 82,1 → **83,7 %** (779 din 931) · legăturile vii (`websockets`) 89,3 → **92,5 %** · `trusted-types` 92,8 → 93,2 % · restul măsurat fără scăderi (amănunte în `pagina/PROGRES.md`)
**Viteza:** o pagină nouă pornește cu **19 % mai puțină muncă** (20,3 → 16,6 ms).

PREDARE → cyber-universe: a treizeci și șaptea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `0cd01c6f4`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 185 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** paginile și cadrele pornesc mai repede fără nicio muncă la unire; un script cu nonce „furat” dintr-o etichetă stricată nu mai rulează. **De văzut la unire:** două funcții noi în `Pagina`, `script_column` și `parser_doubled` (merge și fără ele, ca înainte; cu analizorul nostru vin gata făcute). Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 40” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Politica de siguranță a site-urilor (CSP) e mai strictă și spune mai bine ce s-a întâmplat:** un script care încearcă să fure „biletul” altui script printr-o etichetă stricată e oprit; raportul arată fișierul, rândul și coloana scriptului vinovat.
- **Legătura vie cu serverul, forma nouă (`WebSocketStream`)**, folosită de chaturi, jocuri și burse, merge acum.
- **Pornirea mai ușoară:** desenele SVG și lista proprietăților de stil se pregătesc doar când o pagină le folosește.

## Urmează
- Clasele elementelor HTML (o treime din pornirea de acum), apoi `CSP Embedded Enforcement` (`<iframe csp>`, doar în Chromium), apoi selecția textului de la dreapta la stânga.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Azi am lucrat după testele WPT. Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
