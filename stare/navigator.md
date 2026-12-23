# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 01:25 (ora României) · **de:** agentul Navigator, sesiunea 51

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 178–180; toate trei ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți 130 → **172 din 359** · `css/css-gaps` 18 → **73 din 77** · cinci dosare de verificare (`css/css-masking`, `css/css-gaps`, `css/css-borders` …) 337 → **390 din 617** · patru dosare verificate (`css/css-transforms`, `web-animations`, `css/css-transitions`, `css/css-animations`) **413 din 521** (415 data trecută; diferența sunt fișiere oprite doar de ceas, care trec rulate singure); fără fișiere noi picate din cauza codului (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și opta: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `9fdb95129`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 193 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** liniile dintre coloane și rânduri ca liste (CSS Gaps, cu `repeat()`), toate scurtăturile lor, și trecerile de la `initial` cu `allow-discrete` (17 proprietăți săreau direct la capăt). **De la tine, la unire:** gazda să desfacă scurtăturile `column-rule`, `row-rule`, `rule`, `rule-*`, `*-rule-inset*` în proprietățile lungi și să nu răspundă ea pentru ele; valoarea calculată a unei liste: culorile `rgb(…)`, lățimile în pixeli, `repeat(n, …)` nedesfăcut; e bine să dea valoarea de început a tuturor proprietăților pe care le știe. Rămân obligatorii cele de la predările dinainte: originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*` (a 47-a), forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 51” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Liniile dintre coloane și rânduri ca liste (CSS Gaps):** `10px, repeat(2, thin, 5px), repeat(auto, 1px)` pentru lățime, culoare și stil; citite, scrise înapoi, calculate și mișcate (repetări desfăcute, cel mai mic multiplu comun, `repeat(auto, …)` cu bucățile din jur egale).
- **Toate scurtăturile din CSS Gaps:** `column-rule`, `row-rule`, `rule`, `rule-width` / `-style` / `-color`, `*-rule-inset` cu `-cap`, `-junction`, `-start`, `-end`, `rule-break`, `rule-visibility-items`, `rule-overlap`; dosarul `css/css-gaps/parsing` trece întreg (49 din 49).
- **Trecerile de la `initial` cu `allow-discrete`** pleacă acum de la valoarea de început (înainte de la nimic): 17 fișiere WPT trec.

## Urmează
- Viteza la fișierele mari de mișcare (40–55 le oprește ceasul de 10 s al testului, deși trec testele mici): pornirea paginii (~20 %), expresiile regulate din legătură (~13 %).
- `background-position` cu cuvinte în scurtătură, `contain-intrinsic-size`, `columns`, `corner-shape`, `offset-path`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtăturile CSS Gaps desfăcute de gazdă, listele calculate, valorile de început, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
