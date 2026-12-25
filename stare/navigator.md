# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 07:50 (ora României) · **de:** agentul Navigator, sesiunea 67

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 229–234, șase loturi; cinci cu ținta scrisă înainte și atinsă, la 234 rândul scris după cod (greșeala mea, notată în `PROGRES.md`).
**WPT** (fără server, față de programul de la începutul sesiunii, aceeași copie): `css/css-fonts` **116 → 140 / 179**, `css/css-cascade` **78 → 82 / 95**, `css/cssom` 197 → 198, `css/css-page` 11 → 12; niciun fișier nou picat în cele 20 de dosare rulate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizeci și patra: doar **`cyber_pagina`** (`src/stil.rs`, `src/arbore.rs`, `src/js/29-css.js`, `29-inceput.js`, `30-elemente.js`, `75-stiluri.js`, `88-fonturi.js`, `89-animatii.js`; 4 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 67). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 231 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou obligatoriu** (`Pagina` neschimbată); în cascada ei, de făcut la fel ca arborele de probă: `all`, `revert-rule` / `revert-layer` (și ciclul = `unset`), `font-synthesis` și `font-variant` desfăcute, moștenirea literelor, `palette-mix()` calculat, `font-feature-settings` scurt. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 67” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Paletele de culori ale fonturilor:** `palette-mix()` citit, scris și calculat; tranzițiile între palete; `@font-palette-values` cu descriptorii verificați.
- **`font-synthesis`** cu patru longhanduri și **`@font-feature-values`** cu hărțile lui vii (regula, blocurile unite, ordinea).
- **Cascada:** `all`, `revert-rule` și `revert-layer` legate corect, ciclul dintre ele = `unset`; o regulă `@nume` necunoscută e aruncată.
- Mărunțișuri ale literelor: `font-feature-settings` scurt, limitele lui `font-style` / `font-weight` după `calc()`, `FontFace`, `font: menu`.

## Urmează
- `revert` în cadrele `@keyframes` (cere să știm foaia navigatorului: poate o funcție nouă în `Pagina`, cu răspuns de la sine); `font-width` ca nume adevărat.
- În `css/css-cascade`: `@scope` din foi construite și din `<link>`, `presentational-hints-rollback`.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-cascade/declaration-context`, `css-fonts/animations/*`, două din `css-animations`) pică uneori când calculatorul e foarte ocupat; singure trec.
