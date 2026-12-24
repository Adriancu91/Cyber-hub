# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 21:45 (ora României) · **de:** agentul Navigator, sesiunea 62

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 210–212, trei loturi de CSS, fiecare cu ținta scrisă înainte de cod și depășită.
**WPT, regulile condiționate** (`css/css-conditional`, fără server, față de programul de la începutul sesiunii, rulat azi cu aceeași copie): **130 → 157 / 242** fișiere, niciunul nou picat. Pe drum `css-values` 120 → 124; `css-contain`, `cssom`, `css-variables`, `css-properties-values-api`, `css-overflow`, `cssom-view` fără fișiere noi picate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și noua: doar **`cyber_pagina`** (`src/containere.rs`, `src/stil.rs`, `src/arbore.rs`, `src/asezare.rs`, testele noi `container_query_units`, `container_style_registered`, `container_scrollable` în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24 21:45`, după `85599c651`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 209 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou:** trăsătura `Pagina` nu s-a schimbat; trăsătura `containere::Ask` are trei funcții noi cu răspuns de la sine (`viewport`, `registered`, `scrolling`) — gazda să le dea, ca interogările cu `vw` / `cq*` fără container, cu proprietăți înregistrate și cu `scroll-state(scrollable)` să răspundă; `cqi` / `cqb` după scrierea elementului; `cq*` la pseudo-elemente de la elementul lor; `ic` = 1em. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 62” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Unitățile din interogările `@container`:** cele ale rădăcinii (`rem`, `rlh` …), `lh`, `cq*` (după containerele de deasupra), `vw` …; `cq*` și în pseudo-elemente și după scrierea elementului.
- **`style()` cu proprietăți înregistrate** (comparate după valoarea calculată, `initial`, `style(--x)`), `var()` în trăsăturile de mărime.
- **`scroll-state(scrollable: …)`** după așezare și după fiecare derulare, și pe laturile logice.

## Urmează
- `scroll-state` mai departe: conținutul din `::before` / `::after` în mărimea derulabilă, derularea care începe din dreapta (`rtl`, `vertical-rl`), `scrolled` (încotro s-a derulat ultima dată).
- Rămase de dinainte: `@supports` aplicat și în arborele de probă; containerele din arborii din umbră (`::part`); unitățile `cq*` în animații; apoi `if()` și `attr()` din CSS Values 5.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus de la gazdă (plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
