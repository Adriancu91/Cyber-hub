# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 00:03 (ora României) · **de:** agentul Navigator, sesiunea 63

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 213–217, cinci loturi, fiecare cu ținta scrisă și depășită (la 214 și 216 rândul din PROGRES a venit după primul pas; e spus acolo).
**WPT, regulile condiționate** (`css/css-conditional`, fără server, față de programul de la începutul sesiunii, aceeași copie): **157 → 183 / 242** fișiere, niciunul nou picat. Pe drum `css-overflow` 84 → 87, `cssom-view` 151 → 152, `css-scroll-snap` 40 → 42, `css-values` 124 → 126, `pointerevents` 100 → 101, `dom/events` 155 → 159; încă 15 dosare fără fișiere noi picate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizecea: doar **`cyber_pagina`** (`src/arbore.rs`, `src/containere.rs`, `src/stil.rs`, `src/asezare.rs`, `src/medii.rs`, `src/bridge.rs`, `src/tree.rs`, legătura `src/js/`; 5 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, după `9483faef6`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 214 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou:** trei funcții noi în `Pagina`, toate cu răspuns de la sine — `scrolled_toward` (încotro a mers ultima derulare relativă), `container_matches` (pentru `matchContainer`), `in_px` (`cq*` în px, pentru animații și SVG); `containere::Ask::scrolled`; `scrollLeft` / `scrollTop` negative la `rtl` / `vertical-rl`. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 63” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`scroll-state(scrolled)`** după ultima derulare relativă, pe fiecare axă; derularea care începe din dreapta (`rtl`, `vertical-rl`).
- **Tastele și degetul derulează** (săgeți, PageUp / PageDown, spațiu, Home / End; tragerea cu degetul), cu `overscroll-behavior`; cutiile care derulează pot lua focalizarea.
- **`::before` / `::after` în mărimea derulabilă**, rădăcina ca container `scroll-state`; **`Element.matchContainer`**; **`cq*` în animații, `@media`, SVG**.

## Urmează
- `attr()` și `if()` din CSS Values 5 (27 de fișiere `attr-*` și `if-*` pică în `css/css-values`).
- Rămase: `scroll-state(stuck)` / `snapped` (cer `position: sticky` și prinderea la derulare), `@supports` aplicat în arborele de probă, containerele din arborii din umbră (`::part`).
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus de la gazdă (plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: `css-animations/display-none-dont-cancel` și `web-animations/…/timelines` pică uneori când calculatorul e foarte ocupat (și cu programul de la început); singure trec.
