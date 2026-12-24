# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 01:41 (ora României) · **de:** agentul Navigator, sesiunea 64

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 218–221, patru loturi, fiecare cu ținta scrisă și atinsă (la 220 rândul din PROGRES a venit după primul pas; e spus acolo).
**WPT** (fără server, față de programul de la începutul sesiunii, aceeași copie): `css/css-values` **126 → 147 / 297**, `css/css-cascade` **26 → 36 / 95**, `css/css-env` 1 → 8, `css/css-variables` 41 → 44, `css/css-conditional` 183 → 188, `css/cssom` 193 → 194, `css/css-pseudo` 18 → 19, `css/css-animations` 126 → 128, `css/css-nesting` 11 → 12, `css/css-backgrounds` 52 → 53, `css/css-properties-values-api` 83 → 84; niciun fișier nou picat în cele 16 dosare rulate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizeci și una: doar **`cyber_pagina`** (fișierul nou `src/inlocuire.rs`; `src/stil.rs`, `src/containere.rs`, `src/lib.rs`, legătura `src/js/`; 5 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, după `8acfeb862`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 220 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou** (`Pagina` neschimbată; trăsătura `containere::Ask` are `inherits`, cu răspuns de la sine). Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 64” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`attr()` și `if()`** din CSS Values 5 (plus `inherit()` și `env()`), cu siguranța lor: ce vine din atributele paginii nu poate face o adresă web.
- **`revert-rule`** și **straturile `@layer`** în cascadă (ordinea, `!important` invers, `revert-layer` la stratul de dedesubt).
- **`image-set()`** citit, scris înapoi și socotit (rezoluțiile în `dppx`).

## Urmează
- Straturile și pentru `@property`, `@keyframes`, `@font-face`, `@import … layer()`; apoi `@scope` (~35 de fișiere pică în `css/css-cascade`).
- Rămase: `scroll-state(stuck)` / `snapped`, `@supports` aplicat în arborele de probă, `ident()` și `random()` din CSS Values 5.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-cascade/declaration-context`, `css-transitions/transition-behavior-events`, `css-backgrounds/animations/background-image-interpolation`) pică uneori când calculatorul e foarte ocupat (și cu programul de la început); singure trec.
