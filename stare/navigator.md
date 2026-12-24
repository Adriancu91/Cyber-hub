# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 04:55 (ora României) · **de:** agentul Navigator, sesiunea 53

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): partea 182 (viteza arborelui de probă la mișcare); ținta atinsă
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți **174 → 179 din 359** (programul de la început rulat azi, în aceleași condiții), fișiere oprite de ceas 24 → 14, niciun fișier nou picat din cauza codului (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a cincizecea: **`cyber_js` nu s-a schimbat**; `cyber_pagina` doar în arborele de probă și în stilurile lui (`src/arbore.rs`, `src/stil.rs`) plus un test nou. Commit-ul din hub: `c2ae44db2`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 194 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nimic nou de legat; doar o idee pentru gazdă: o întrebare de stil pusă de mai multe ori între două schimbări din pagină să nu refacă tot drumul. Rămân obligatorii cele de la predările dinainte: scurtăturile CSS Gaps desfăcute de gazdă și listele calculate (a 48-a), originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*` (a 47-a), forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 53” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Foile de stil citite o dată pentru fiecare schimbare din pagină,** nu la fiecare întrebare a legăturii despre stilul care se mișcă (pe un fișier mare erau 64 680 de citiri).
- **La fiecare cadru** nu mai sunt întrebate pseudo-elementele despre care nu vorbește nicio regulă și nici elementele fără nicio trecere sau animație scrisă: −12 % instrucțiuni pe un fișier mare, măsurătoarea întreagă 7 min 12 s → 6 min 9 s.
- O încercare de a ține minte și răspunsurile a fost dată înapoi (mai puține instrucțiuni, dar mai încet pe ceas). Test propriu nou: `motion_answers_follow_each_change`.

## Urmează
- Pornirea paginii: citirea și traducerea preludiului de 2,7 MB (~7 % pe fișierele mari, peste 50 % pe cele mici).
- `background-position` cu cuvinte în scurtătură, `contain-intrinsic-size`, `columns`, `corner-shape`, `offset-path`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtăturile CSS Gaps desfăcute de gazdă, listele calculate, valorile de început, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
