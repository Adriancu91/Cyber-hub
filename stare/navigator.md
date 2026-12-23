# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 02:05 (ora României) · **de:** agentul Navigator, sesiunea 44

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 151–155; patru ținte din cinci atinse
**Teste WPT, pe fișiere, cu serverul local:** trecerile de vedere (`css/css-view-transitions`) 66,7 → **86,9 %** (159 din 183) · `css/css-transitions` 91 → **93 din 130** · `html/browsers/browsing-the-web` 301 → **305 din 349** · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și una: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `84f070ac1`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 190 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** trecerile line între două pagini ale aceluiași site (`@view-transition { navigation: auto }` în CSS, folosit de tot mai multe site-uri), și la Înapoi / Înainte; o schimbare de stil făcută la `load` pornește acum trecerea CSS (înainte nu pornea). **De văzut la unire:** la o trecere între pagini, poza „veche” e ultimul cadru desenat al paginii plecate: gazda îl păstrează până la primul cadru al paginii noi; `set_view_transition` vine în pagina nouă cu numele celei vechi. `visible(u32::MAX, …)` = tabul din față. Chiar înainte de `load`, legătura cere o dată `css_motion`. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare), atenția de la a treizecea (`appearance: base-select`) și `set_view_transition` de la a patruzecea. De citit: „Sesiunea 44” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Trecerile între pagini:** regula `@view-transition` (cu straturi, `@media`, `@import … layer()`), obiectul ei `CSSViewTransitionRule`; `pageswap` dă trecerea paginii care pleacă, numele ei sunt prinse după eveniment (și după cadrele cerute în el), iar pagina nouă o primește la `pagereveal`, cu tipurile ei.
- Fără trecere: la reîncărcare, spre alt site, spre o pagină în cutie (`sandbox`), când pagina a fost ascunsă sau a ținut drumul peste 4 secunde.
- `pagereveal` așteaptă ce oprește prima poză (`blocking="render"`); `@starting-style` cu text după nume e refuzat.

## Urmează
- Trecerile CSS: `color-mix` cu `currentcolor` și culorile amestecate în `oklab` (cum cere CSS Color 4), apoi restul din `css/css-transitions`.
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat).
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (poza veche păstrată la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Azi am citit, doar citire, textul CSS View Transitions 2 din `w3c/csswg-drafts` (ca în sesiunile dinainte). Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
