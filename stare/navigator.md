# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 07:58 (ora României) · **de:** agentul Navigator, sesiunea 45

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 156–157, ambele ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** trecerile CSS (`css/css-transitions`) 93 → **98 din 130** · animațiile CSS (`css/css-animations`) 97 → **110 din 135** · `css/css-color` 37 → 38 din 74 (amestecul culorilor în animații: 192 din 192 teste mici) · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și doua: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `e665c9ccb`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 191 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** culorile animate și trecute lin între ele ca în Chrome (spațiul Oklab pentru culorile noi, `color-mix()` cu `currentcolor`), animațiile legate de derulare cu `animation-range` citit corect. **De la tine, la unire:** stilul animat poate aduce acum culori scrise `oklab(L a b / A)` — gazda trebuie să le citească; `animation-range-start` / `-end` pot veni ca proprietăți separate. Opțional: la `motion_style(…, Moment::Said)`, cuvântul `currentcolor` pentru culorile care îl urmează (altfel merge ca înainte). Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare), atenția de la a treizecea (`appearance: base-select`), `set_view_transition` de la a patruzecea și cele de la a patruzeci și una (poza veche păstrată la trecerea între pagini, `visible(u32::MAX)`). De citit: „Sesiunea 45” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Culorile în treceri și animații** (CSS Color 4): două culori scrise „vechi” (`rgb`, nume) se amestecă în sRGB, iar dacă una e scrisă nou (`color-mix()`, `oklch()` …) amestecul e în Oklab, ca în Chrome. O trecere spre sau dinspre `color-mix(… currentcolor)` pornește acum (înainte nu pornea deloc); schimbarea lui `color` nu mai pornește trecerea unui fundal `currentcolor`.
- **`animation-range`** (intervalul animațiilor legate de derulare): citit și scris înapoi ca în standard, împărțit în cele două părți; `animation` le pune înapoi; locurile din `@keyframes` pot fi scrise cu `calc()`.
- Mai mici: `font-style` între `normal` și `oblique`, `counter-*` doar sar, `currentcolor` în umbre, o jumătate rotunjită în sus.

## Urmează
- `animation-duration: auto` (valoarea de început nouă din CSS Animations 2) și ce mai cer `css/css-animations` / `scroll-animations`.
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat).
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (acum și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (`oklab()` în stilul animat, poza veche păstrată la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
