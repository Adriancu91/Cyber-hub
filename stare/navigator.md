# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 22:26 (ora României) · **de:** agentul Navigator, sesiunea 50

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 173–177; patru ținte atinse, una pe jumătate (175)
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți 105 → **128 din 359** (teste mici 28 491 → 37 788) · patru dosare verificate (`css/css-transforms`, `web-animations`, `css/css-transitions`, `css/css-animations`) 409 → **415 din 521** · cinci dosare de verificare (`css/css-masking`, `css/css-gaps`, `css/css-borders` …) 322 → **337 din 617**; fără fișiere noi picate, afară de unul pe care îl oprește doar ceasul (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și șaptea: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `a1b28ed8a`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 192 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** `transform-origin` / `perspective-origin` se mișcă și din `initial` / cuvinte; `border-image-*` nu mai scade sub 0; gradientele nu se mai „topesc” pe numere. **De la tine, la unire:** `getComputedStyle` pentru `transform-origin` / `perspective-origin` în pixeli ai cutiei (valoarea rezolvată), iar la `motion_style` valoarea calculată, cu cuvintele aduse la procente; `mask-border-*` și `column-rule-inset-*` / `row-rule-inset-*` cunoscute, cu valorile de început. Rămân obligatorii cele de la predările dinainte: forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 50” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`border-image-*` și `mask-border-*`** se mișcă după standard: nu scad sub 0, cele patru laturi scrise scurt, liste de lungimi diferite întinse la patru; `mask-border` e cunoscut întreg.
- **`transform-origin` / `perspective-origin`:** cuvintele aduse la procente, `initial` = mijlocul; citite din scripturi în pixeli ai cutiei.
- **CSS Gaps:** `column-rule-inset-*` / `row-rule-inset-*` cunoscute; **`background-position-x` / `-y`** cu cuvinte și cu straturi de număr diferit.
- **Arborele de probă e mai repede** (~25 %): 20 de fișiere mari care se opreau din timp se termină acum. Greșeli vechi reparate: gradientele se amestecau pe numere, adresele din cadrele scripturilor rămâneau relative.

## Urmează
- Mai multă viteză la fișierele mari de mișcare (încă ~40 le oprește ceasul de 10 s al testului, deși trec testele mici).
- Listele de valori din CSS Gaps (`row-rule-width: 15px, 25px`, `repeat()`), `background-position` cu cuvinte în scurtătură, `contain-intrinsic-size`, `columns`.
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*`, forma scurtă a lui `translate` / `scale` / `rotate`, unghiurile întregi în `transform`, lățimea calculată a liniilor, `Pagina::important`, `animation-duration: auto`, elementul ținut de trecerea lui `display`, `oklab()` în stilul animat, poza veche la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Rulatorul WPT pe mașina de 2 nuclee ține 4 fișiere deodată; ~40 de fișiere mari de mișcare trec toate testele mici, dar le oprește ceasul de 10 s al lui `testharness.js` (rulate singure, multe trec). Le număr ca picate, cum cere măsura; le scot doar făcând codul mai repede.
