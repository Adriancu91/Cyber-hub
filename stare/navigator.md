# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 07:52 (ora României) · **de:** agentul Navigator, sesiunea 55

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori după schimbare) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): partea 184 (pornirea paginii, pasul mare) și partea 185 (CSS: `columns`, `contain-intrinsic-size`); ambele ținte atinse
**Pornirea paginii:** prima pagină **−26,5 % instrucțiuni** (1,545 → 1,136 miliarde; ținta era −15 %); pe ceas, cel mai bun din șase, **262 → 153 ms**. Paginile următoare: aceleași instrucțiuni (~20 ms). Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și doua: **`cyber_js` s-a schimbat** (funcțiile se traduc la primul apel: `src/compiler.rs`, `src/vm.rs`; doar viteză, ce vede o pagină e la fel) și **`cyber_pagina`** (`src/js/29-css.js`, `src/stil.rs`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24`, după `407f53ca7`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 194 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou:** `column-height` cunoscut (început `auto`), `columns` desfăcut în trei, `contain-intrinsic-size` desfăcut în două (`auto` lipit de valoarea care urmează), fără răspuns al gazdei pentru aceste scurtături. Rămân obligatorii cele de la predările dinainte: scurtăturile CSS Gaps desfăcute de gazdă și listele calculate (a 48-a), originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*` (a 47-a), forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 55” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Funcțiile se traduc la primul apel:** până acum motorul traducea în codul lui toate funcțiile unui script, chiar și pe cele nechemate niciodată; acum doar pe cele chemate (pe prima pagină, câteva sute din miile preludiului). Rezultatul e același: traducătorul ține minte numele din jurul fiecărei funcții. Setul de viteză al motorului: la fel.
- **CSS:** `columns` cu înălțimea coloanelor după `/`, `column-span: auto`, `contain-intrinsic-*` după standardul nou. `css/css-multicol` 48 → 51 / 98, `css/css-sizing` 63 → 65 / 225, niciun fișier nou picat.

## Urmează
- Pornirea: citirea textului preludiului e acum două treimi din prima pagină; o citire mai ușoară a corpurilor de funcții (doar verificate până la primul apel) e un lot mare, cu țintă scrisă înainte.
- `background-position` cu cuvinte în scurtătură, `corner-shape`, `offset-path`; pseudo-elementul `::column`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtăturile `columns`, `contain-intrinsic-size`, CSS Gaps desfăcute de gazdă, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
