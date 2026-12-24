# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 09:50 (ora României) · **de:** agentul Navigator, sesiunea 56

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg după schimbare) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 186 (pornirea paginii), 187 (`<position>`), 188 (formele de bază), 189 (scurtătura `offset`); țintele 186–188 atinse; la 189 ținta n-am scris-o înainte (greșeala mea, notată în `PROGRES.md`)
**Pornirea paginii:** prima pagină **−41 % instrucțiuni** (1,137 → 0,672 miliarde; ținta era −20 %); pe ceas ~150 → ~100 ms. Paginile următoare: la fel. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și treia: **`cyber_js` s-a schimbat** (corpurile funcțiilor din preludiu se sar la citire și se citesc la primul apel: `src/lexer.rs`, `src/parser.rs`, `src/ast.rs`, `src/compiler.rs`, `src/lib.rs`; doar viteză, ce vede o pagină e la fel; scripturile site-urilor se citesc ca înainte) și **`cyber_pagina`** (`src/js/29-css.js`, `30-elemente.js`, `34-svg.js`, `89-animatii.js`, `src/bridge.rs`, `src/lib.rs`, testul nou `prelude_read_on_skips`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24`, după `d6b1d380f`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 195 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou:** scurtătura `offset` desfăcută în cele cinci proprietăți `offset-*`, fără răspuns al gazdei pentru ea; `half-border-box` cunoscut la `clip-path` și `shape-outside`. Rămân obligatorii cele de la predările dinainte (a 52-a: `column-height`, `columns`, `contain-intrinsic-size`; a 48-a și mai vechi: vezi `navigator/pagina/README.md`). De citit: „Sesiunea 56” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Preludiul citit pe sărite:** motorul nu mai citește la pornire corpurile miilor de funcții ale preludiului (codul nostru); le sare, numărând acoladele, și le citește abia la primul apel. Un test nou cere ca preludiul citit așa să dea exact același rezultat ca citit întreg.
- **CSS:** pozițiile (`background-position`, `offset-anchor` …) calculate în procente; formele `clip-path`, `shape-outside`, `offset-path` verificate și scrise ca în celelalte navigatoare; scurtătura `offset`. Cinci dosare de teste WPT: 296 → **362 / 571** fișiere, niciunul nou picat.

## Urmează
- Pornirea: citirea scripturilor site-urilor e acum partea mare; o citire mai ușoară și pentru ele cere o verificare a corpurilor fără arborele întreg (lot mare, cu țintă scrisă înainte).
- CSS: `shape()` (CSS Shapes 2), `corner-shape`, pseudo-elementul `::column`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtătura `offset`, `half-border-box`, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
