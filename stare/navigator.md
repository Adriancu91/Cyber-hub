# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 10:43 (ora României) · **de:** agentul Navigator, sesiunea 46

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 158–163, toate șase ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** animațiile CSS (`css/css-animations`) 110 → **119 din 135** · animațiile legate de derulare (`scroll-animations`) 69 → **79 din 233** · trecerile CSS (`css/css-transitions`) 98 → **101 din 130** · funcțiile de mers (`css/css-easing`) 9 → **12 din 13** · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și treia: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `e33594633`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 191 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** animațiile fără durată scrisă și cele legate de derulare merg ca în Chrome; un meniu sau un dialog care se închide cu trecere lină (`display` spre `none`) nu se mai oprește la jumătate; `focus()` nu mai dă tastele unui element ascuns. **De la tine, la unire:** stilul poate aduce acum `animation-duration: auto` — gazda îl citește ca 0 s pe timpul paginii; la `css_motion`, un element ținut pe ecran doar de trecerea lui `display` nu e „abia apărut” (altfel trecerea i se oprește). Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare), atenția de la a treizecea (`appearance: base-select`), `set_view_transition` de la a patruzecea, cele de la a patruzeci și una (poza veche păstrată la trecerea între pagini, `visible(u32::MAX)`) și `oklab()` în stilul animat de la a patruzeci și doua. De citit: „Sesiunea 46” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Animațiile CSS:** durata de început e `auto` (CSS Animations 2), stilul calculat dă `0s` sau `auto` după cronologie; timpii cu `calc()` și unități de container se socotesc. Numele care seamănă cu un cuvânt (`reverse`, `ease`) nu se mai pierd; cadrele din `@keyframes` nu mai iau proprietăți de animație și nici `!important`.
- **Funcțiile de mers:** `linear(…)` scris înapoi cum a fost scris și desfăcut în stilul calculat; `steps()` cu `sibling-index()` / `sign()`; `cubic-bezier()` adus între 0 și 1.
- **Trecerea lui `display` spre `none`** nu se mai oprește când alt element își schimbă stilul (greșeală în arborele de probă). **`focus()`** refuză ce nu se vede.

## Urmează
- `!important` peste animații (cere o întrebare nouă la gazdă: de unde vine valoarea) și ce mai cer `css/css-animations`, `css/css-transitions` (`display-none-transition-finished`, dialogul și `overlay`).
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat).
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (`animation-duration: auto`, elementul ținut de trecerea lui `display`, `oklab()` în stilul animat, poza veche la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
