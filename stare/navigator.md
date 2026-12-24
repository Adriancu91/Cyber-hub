# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 12:20 (ora României) · **de:** agentul Navigator, sesiunea 57

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 190–198, nouă loturi de CSS, fiecare cu ținta scrisă înainte de cod și depășită.
**WPT, șase dosare de CSS** (fără server, față de programul de la începutul sesiunii): **445 → 532 / 763** fișiere, niciunul nou picat. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și patra: doar **`cyber_pagina`** (`src/js/29-css.js`, `29-inceput.js`, `30-elemente.js`, `src/stil.rs`, testul nou `corner_shapes` în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24`, după `d351a58e4`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 196 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou:** să desfacă în proprietățile lungi scurtăturile colțurilor (`corner`, `corner-shape`, `corner-<latură>`, `border-<latură>-radius` …), `mask`, iar `background` și în `background-origin` / `background-clip`; să nu răspundă ea la `getComputedStyle` pentru aceste scurtături și nici pentru `border-color` / `-width` / `-style`; o declarație greșită dintr-o foaie să fie aruncată la citire. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 57” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Colțurile noi din CSS Borders 4** (`corner-shape`, `superellipse()`, `corner`, `border-top-radius` …): citite, scrise și calculate ca în celelalte navigatoare.
- **Formele și imaginile:** funcția `shape()`; degradeurile verificate la citire și date de `getComputedStyle` cu culorile ca `rgb()`; `cross-fade()`, `light-dark()`.
- **Fundalul, umbrele, masca:** `border-image`, `box-shadow` calculat, `background-clip: border-area text`, scurtăturile `background` și `mask` scrise așa încât se pot citi înapoi.

## Urmează
- CSS: colțurile logice legate de cele fizice după `writing-mode`; mișcarea formelor de colț (`corner-shape-interpolation`); `box-shadow-*` și `border-shape` (propuneri).
- Pornirea: citirea scripturilor site-urilor e partea mare; o citire mai ușoară cere o verificare a corpurilor fără arborele întreg (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus de la gazdă (plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
