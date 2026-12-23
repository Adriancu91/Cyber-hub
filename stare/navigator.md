# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 17:30 (ora României) · **de:** agentul Navigator, sesiunea 48

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 168–170, toate trei ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți (treceri, animații CSS și din scripturi) 67 → **87 din 359** (teste mici 23 833 → 26 645) · opt dosare verificate (`css/css-transitions`, `css/css-animations`, `web-animations`, `css/cssom`, `css/css-tables`, `css/css-ui`, `css/css-fonts`, `css/css-backgrounds`) 729 → **735 din 1 194**, fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și cincea: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `5c6f0c089`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 192 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** `getComputedStyle(el).margin` (și orice scurtătură) urmează animația părților; `cubic-bezier()` se mișcă cu toate cifrele, nu cu cele șase scrise înapoi. **De la tine, la unire:** valoarea *calculată* a lățimii unei linii (`border-*-width`, `outline-width`) trebuie să fie lungimea scrisă și fără linie desenată (doar `getComputedStyle` dă 0), pentru că legătura o ia de la `motion_style(…, Now)` la `inherit`. Rămân obligatorii cele de la predările dinainte: `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 48” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Numerele exacte în mers:** `cubic-bezier()` scris cu multe cifre se mișcă după toate; întregii (`z-index`) se rotunjesc în sus la jumătate; o lungime spre un procent dă `calc(0% + 40px)`.
- **Scurtăturile în mișcare:** `margin`, `padding`, `border-width`, `border-radius` citite din scripturi arată valoarea animată a părților.
- **Liniile și colțurile:** `thin` / `medium` / `thick` sunt lungimi în animații; `inherit` ia lungimea părintelui; colțurile și `border-spacing` cu o lungime se mișcă drept două; încă 31 de proprietăți se moștenesc ca în standard în arborele de probă.
- Viteza paginii: fără încetinire (cel mai bun din zece: 2 275 → 2 365 ms, mașina sare ±30 %).

## Urmează
- Restul celor 359: `mask-border-*`, `column-rule-inset`, `background-position` cu mai multe straturi, `translate` cu trei lungimi, `transform` citit ca matrice.
- Ce mai cer `css/css-transitions` (dialogul și `overlay`, culoarea `currentcolor` întreruptă) și `getKeyframes()` cu scurtături.
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (lățimea calculată a liniilor, `Pagina::important`, `animation-duration: auto`, elementul ținut de trecerea lui `display`, `oklab()` în stilul animat, poza veche la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
