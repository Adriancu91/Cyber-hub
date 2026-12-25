# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 03:45 (ora României) · **de:** agentul Navigator, sesiunea 65

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 222–224, trei loturi, fiecare cu ținta scrisă înainte de cod și atinsă.
**WPT** (fără server, față de programul de la începutul sesiunii, aceeași copie): `css/css-cascade` **36 → 65 / 95**, `css/css-fonts` **70 → 99 / 179**, `css/css-nesting` 12 → 16 / 24, `css/css-properties-values-api` 84 → 85, `css/css-transitions` 107 → 108; niciun fișier nou picat în cele 12 dosare rulate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizeci și doua: doar **`cyber_pagina`** (`src/stil.rs`, `src/selectors.rs`, `src/js/29-css.js`, `75-stiluri.js`, `89-miscari.js`, `89-animatii.js`; 4 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, după `db746aea1`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 224 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou obligatoriu** (`Pagina` neschimbată); în cascada ei, de făcut la fel ca arborele de probă: `@scope` cu apropierea, straturile pentru regulile cu nume (și `@font-face`), valorile calculate ale literelor. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 65” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`@scope`** (CSS Cascade 6) în cascadă: rădăcini, limite, `:scope` pus de la sine, `@scope` în `@scope` (și 90 de niveluri, repede), declarațiile direct în el, apropierea (rădăcina mai apropiată câștigă după specificitate); în CSSOM capul verificat și `CSSNestedDeclarations`.
- **Straturile `@layer`** și pentru `@property` și `@keyframes` cu același nume; `@supports` aplicat în arborele de probă.
- **Literele (CSS Fonts 4):** `font-variant-*`, `font-feature-settings`, `font-variation-settings`, `font-language-override`, `font-weight`, `font-style`, `font-size-adjust`, `font-palette`, `font-family` — ce e voie, scrierea cea mai scurtă, valorile calculate.

## Urmează
- `@import` cu `layer()` / `supports()` / `scope()` în arborele de probă (~12 fișiere în `css/css-cascade`, cer foile aduse și fără server).
- Rămase: `@font-face` (descriptorii `src`, `size-adjust`, `*-override`), `font` scurtătura calculată, `palette-mix()`; `scroll-state(stuck)` / `snapped`, `ident()` și `random()` din CSS Values 5.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-cascade/declaration-context`, `css-animations/display-none-*-dont-cancel`) pică uneori când calculatorul e foarte ocupat; singure trec.
