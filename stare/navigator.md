# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 13:49 (ora României) · **de:** agentul Navigator, sesiunea 47

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 164–167, toate patru ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** animațiile CSS (`css/css-animations`) 120 → **125 din 135** · trecerile CSS (`css/css-transitions`) 101 → **102 din 130** · `web-animations` 113 → 114 din 144 · `css/css-variables` 32 → 33 din 65 · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și patra: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `a040d9c76`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 192 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** o regulă `!important` a site-ului nu mai e acoperită de animații (dar trecerile merg mai departe); un element mutat în alt loc își pierde animația și primește una nouă, cu evenimentele în ordinea bună. **De la tine, la unire:** întrebarea nouă `Pagina::important(el, pseudo, proprietate)` — vine valoarea dintr-o declarație `!important`? (implicit `false` = ca înainte; e întrebată la fiecare cadru, trebuie să răspundă repede); dacă tai singur scurtătura `animation`, o ieșire ca `x\79 z` e un singur nume. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare), atenția de la a treizecea (`appearance: base-select`), `set_view_transition` de la a patruzecea, cele de la a patruzeci și una (poza veche păstrată la trecerea între pagini, `visible(u32::MAX)`), `oklab()` în stilul animat de la a patruzeci și doua și cele de la a patruzeci și treia (`animation-duration: auto`, elementul ținut de trecerea lui `display`). De citit: „Sesiunea 47” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`!important` peste animații** (CSS Cascade 5): ce spune site-ul cu `!important` rămâne așa cât rulează o animație CSS sau din scripturi; trecerile îl schimbă în continuare. Gazda are o întrebare nouă pentru asta.
- **Animațiile CSS:** numele scrise cu ieșiri hexazecimale (`x\79 z`), ordinea animațiilor „libere” după `cancel()` și `play()`, `getKeyframes()` după mutarea efectului, `var()` în funcția de mers a unui cadru.
- **Evenimentele:** la aceeași clipă, anularea vine întâi. O trecere lăsată de element și pornită din nou de un script nu mai spune `transitionstart`. `--x: unset` pus dintr-un script dă `""`.

## Urmează
- Ce mai cer `css/css-transitions` (`display-none-transition-finished`: dialogul și `overlay`; `z-index` la 1,5) și `getKeyframes()` cu scurtături și `var()`.
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat).
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (`Pagina::important`, `animation-duration: auto`, elementul ținut de trecerea lui `display`, `oklab()` în stilul animat, poza veche la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
