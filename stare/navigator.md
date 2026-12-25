# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 09:55 (ora României) · **de:** agentul Navigator, sesiunea 68

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 235–239, cinci loturi, fiecare cu rândul și ținta scrise înainte de cod; patru cu ținta atinsă, la 236 doar pe jumătate (un test WPT care nu poate trece în niciun navigator, spus în `PROGRES.md`).
**WPT** (fără server, față de programul de la începutul sesiunii, aceeași copie): `css/css-fonts` **140 → 152 / 179**, `css/css-cascade` 82 → 83 / 95, `css/cssom` 198 → 199, `css/css-values` 148 → 149, `css/css-display` 26 → 27; niciun fișier nou picat în cele 9 dosare rulate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a șaizeci și cincea: doar **`cyber_pagina`** (`src/stil.rs`, `src/js/29-css.js`, `src/js/89-animatii.js`; 4 teste noi în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 68). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 235 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou obligatoriu** (`Pagina` neschimbată); în cascada și valorile ei calculate, de făcut la fel ca arborele de probă: `font-size` cu `calc()` socotit în px (`font_px`), `<font size>`, `math-depth` / `math-style` moștenite și `math-depth` întreg, rădăcina mereu de bloc (`blockified`), `font-stretch` inițial `100%`. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 68” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`font-size` calculat:** `calc()`, `em` / `%` ale părintelui, `rem` al rădăcinii, `lh`, unitățile ferestrei, `sign()`; o mărime negativă e `0px`; `<font size="1…7 / +n / -n">`.
- **`font-family`:** cuvintele rezervate în numele din mai multe cuvinte (`initial bongo`), o funcție necunoscută nu e nume.
- **Literele în animații:** ținute în limite (`font-weight` 1–1000, `font-stretch` și `font-size-adjust` nu sub zero), `oblique 0deg` = `normal`, capetele cu `sign()` socotite, `font-stretch` cu cuvinte și `initial`.
- **MathML:** `math-depth` (`auto-add`, `add()`, întregi) și `math-style` moștenite; **rădăcina** documentului e mereu o cutie de bloc.

## Urmează
- `revert` în cadrele `@keyframes` (cere foaia navigatorului: poate o funcție nouă în `Pagina`, cu răspuns de la sine); `font-width` ca nume adevărat al lui `font-stretch`.
- În `css/css-cascade`: `@scope` din foi construite și din `<link>`, `presentational-hints-rollback` (atributele `width` / `height` ale lui `<img>` în cascadă).
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: interogările `@container` (`containere`), `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Aștept centrul:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-fonts/animations/font-size-adjust-*`, `css-cascade/all-prop-revert-*-noop`, `declaration-context`, două din `css-animations`) pică uneori când calculatorul e foarte ocupat; singure trec.
