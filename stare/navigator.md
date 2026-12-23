# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-23 20:20 (ora României) · **de:** agentul Navigator, sesiunea 49

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 171–172, amândouă ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** cele 359 de fișiere care probează mișcarea fiecărei proprietăți 86 → **108 din 359** (teste mici 25 924 → 33 223) · `css/css-transforms` 34 → **63 din 112** · patru dosare verificate (`css/css-transforms`, `web-animations`, `css/css-transitions`, `css/css-animations`) 376 → **406 din 521**, fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzeci și șasea: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `6e5ef581b`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 192 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** `getComputedStyle(el).transform` dă mereu o matrice (cum cer standardele); `translate:` / `scale:` / `rotate:` se mișcă lin, nu mai sar la capăt; animațiile 3D (întoarceri pe alte axe, `perspective()`) se mișcă după CSS Transforms 2. **De la tine, la unire:** valoarea *calculată* a lui `translate` / `scale` / `rotate` în forma scurtă (fără ce nu schimbă nimic la sfârșit; `rotate` cu axa `z` doar cu unghiul), valoarea de început `none` la ele și la `perspective`, iar în `transform` unghiurile aduse în grade fără rotunjire la șase cifre. Rămân obligatorii cele de la predările dinainte: lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 49” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Transformările de sine stătătoare:** `translate`, `scale`, `rotate` se mișcă și se adună ca în standard; întoarcerile pe axe diferite merg prin cuaternioni.
- **`transform` în spațiu:** matricea se desface în mutare, mărimi, înclinări, aplecare și întoarcere și se pune la loc; funcțiile se potrivesc pereche cu pereche până la prima diferită, restul merge ca matrice; acumularea merge la fel.
- **`transform` citit din scripturi** e mereu o matrice, `matrix()` când rămâne în plan.
- Greșeli vechi reparate pe drum: o animație spre `none` dintr-o valoare cu `calc()` stătea pe loc; în arborele de probă, `rotate: 0 1 0 …` era citit greșit.

## Urmează
- `transform-origin` / `perspective-origin` cu procente (cer mărimea cutiei în arborele de probă), `mask-border-*`, `column-rule-inset`, `background-position` cu mai multe straturi.
- Ce mai cer `css/css-transitions` (dialogul și `overlay`, `currentcolor` întrerupt) și `getKeyframes()` cu scurtături.
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (forma scurtă a lui `translate` / `scale` / `rotate`, unghiurile întregi în `transform`, lățimea calculată a liniilor, `Pagina::important`, `animation-duration: auto`, elementul ținut de trecerea lui `display`, `oklab()` în stilul animat, poza veche la trecerea între pagini, `visible(u32::MAX)`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Rulatorul WPT pe mașina de 2 nuclee: câteva fișiere mari (`scale-interpolation`, `transform-interpolation-001/004/005`, `z-index-interpolation`) trec rulate singure, dar cu toate în paralel le oprește ceasul testului; le număr ca picate, cum cere măsura.
