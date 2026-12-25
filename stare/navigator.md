# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 05:55 (ora României) · **de:** agentul Navigator, sesiunea 66

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 225–228, patru loturi, fiecare cu ținta scrisă (la 226 după primul pas, spus în `PROGRES.md`) și atinsă.
**WPT** (fără server, față de programul de la începutul sesiunii, aceeași copie): `css/css-cascade` **65 → 78 / 95**, `css/css-fonts` **99 → 116 / 179**, `css/cssom` 194 → 197, `css/css-values` 147 → 148, `css/css-animations` 127 → 128; niciun fișier nou picat în cele 13 dosare rulate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizeci și treia: doar **`cyber_pagina`** (`src/bridge.rs`, `src/stil.rs`, `src/inlocuire.rs`, `src/js/29-css.js`, `30-elemente.js`, `75-stiluri.js`; 3 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 66). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 227 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou obligatoriu** (`Pagina` neschimbată); în cascada ei, de făcut la fel ca arborele de probă: scurtătura `font` întreagă, `@import … scope()`, stratul unui `@import … layer(A)` sub condițiile lui. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 66” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`@import` și fără server:** foile importate se citesc pe loc și intră în cascadă, cu `media`, `supports()`, `layer()` și `scope()` (nou); `load` / `error` pe `<style>`.
- **`@font-face`:** toți descriptorii citiți după gramatica lor (`src` cu `format()` / `tech()` / `local()`, intervalele de grosime, stil și lățime, `size-adjust`, `*-override`, `font-display`).
- **Scurtătura `font`** întreagă în cascadă (și fonturile sistemului); `getComputedStyle().font` din valorile calculate.
- Numele greșite ale straturilor `@layer` fac regula greșită.

## Urmează
- `palette-mix()` și `@font-palette-values` (5 fișiere în `css/css-fonts`), `font-synthesis` ca scurtătură, `@font-feature-values`.
- În `css/css-cascade`: `revert` în `@keyframes` și cu `all`, `revert-rule` cu `revert-layer`, `@scope` din foi `<link>`.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-cascade/declaration-context`, `css-fonts/animations/font-size-adjust-*`) pică uneori când calculatorul e foarte ocupat; singure trec.
