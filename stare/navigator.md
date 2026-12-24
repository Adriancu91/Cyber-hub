# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 02:28 (ora României) · **de:** agentul Navigator, sesiunea 52

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg după schimbare) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): partea 181 (viteza expresiilor regulate); ținta atinsă
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți **167 → 175 din 359** (programul de la început rulat azi, în aceleași condiții), fișiere oprite de ceas 53 → 36, niciun fișier nou picat (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și noua: **`cyber_js` s-a schimbat** (doar viteză la expresiile regulate: `regex_exec.rs`, `regexp_builtins.rs`); `cyber_pagina` doar texte. Commit-ul din hub: `40a62ecab`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 193 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită:** paginile cu multe `replace` / `split` / `test` merg mai repede, fără nimic de legat nou. Rămân obligatorii cele de la predările dinainte: scurtăturile CSS Gaps desfăcute de gazdă și listele calculate (a 48-a), originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*` (a 47-a), forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 52” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Căutarea cu expresii regulate sare peste pozițiile imposibile:** motorul află o dată, din programul expresiei, cu ce caractere poate începe o potrivire (și dacă `^` o leagă de început) și nu mai încearcă în rest.
- **`replace`, `match`, `split`, `test` nu mai cheamă `flags` și `exec`** când nimeni nu a schimbat prototipul lui `RegExp`; răspunsul e același, luat direct (pe un fișier mare, doar `flags` era 4,6 % din timp).
- Opt fișiere de mișcare trec în plus, toate pentru că acum se termină la timp; un test propriu nou (`regexp_search_skips_and_shortcuts`).

## Urmează
- Restul vitezei: arborele de probă recitește foile de stil după fiecare schimbare din pagină (~24 % din timp pe un fișier mare), pornirea paginii (~7 % acolo, peste 50 % pe fișierele mici: citirea și traducerea preludiului de 2,7 MB).
- `background-position` cu cuvinte în scurtătură, `contain-intrinsic-size`, `columns`, `corner-shape`, `offset-path`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtăturile CSS Gaps desfăcute de gazdă, listele calculate, valorile de început, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
