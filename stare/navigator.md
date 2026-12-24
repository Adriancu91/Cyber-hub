# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 06:15 (ora României) · **de:** agentul Navigator, sesiunea 54

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg după schimbare) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): partea 183 (pornirea paginii: citirea și traducerea preludiului); ținta atinsă
**Pornirea paginii:** prima pagină (cea care citește preludiul de 2,7 MB, adică începutul fiecărui fișier de test) **−10,6 % instrucțiuni** (1,728 → 1,545 miliarde; ținta era −5 %); pe ceas, cel mai bun din șase, 325 → 303 ms. Paginile următoare, neschimbate (~20 ms). Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și una: **`cyber_js` s-a schimbat** (doar viteză, la citirea și traducerea textului: `src/parser.rs`, `src/parser_expr.rs`, `src/compiler.rs`); `cyber_pagina` neschimbat în cod. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24`, după `8d130a7c9`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 194 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nimic nou de legat. Rămân obligatorii cele de la predările dinainte: scurtăturile CSS Gaps desfăcute de gazdă și listele calculate (a 48-a), originile în pixeli la `getComputedStyle`, `mask-border-*`, `*-rule-inset-*` (a 47-a), forma scurtă a lui `translate` / `scale` / `rotate` și unghiurile întregi în `transform` (a 46-a), lățimea calculată a liniilor fără 0 (a 45-a), `Pagina::important` (a 44-a), `cookies::From::Nobody`, numele `site^pagina` la stocare (a 27-a), `appearance: base-select` (a 30-a), `set_view_transition` (a 40-a), poza veche la trecerea între pagini, `visible(u32::MAX)` (a 41-a), `oklab()` în stilul animat (a 42-a), `animation-duration: auto` și elementul ținut de trecerea lui `display` (a 43-a). De citit: „Sesiunea 54” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Citirea textului unui script fără copii:** numele și textele citite sunt mutate, nu copiate și apoi aruncate (înainte ~520 000 de copii la citirea preludiului, acum ~180 000).
- **Cuvintele rezervate** se recunosc după lungime, nu căutând prin lista de 46 de cuvinte la fiecare nume; la fel cuvintele după care se alege instrucțiunea (`if`, `for`, `function` …).
- **La traducere**, numele variabilelor fiecărui bloc se fac o singură dată pe tot programul, nu o dată pe bloc.

## Urmează
- Pornirea, pasul mare: traducerea unei funcții abia când e chemată prima oară (o pagină folosește puțin din preludiu); schimbă felul în care traducătorul găsește variabilele, deci lot separat, cu țintă scrisă înainte.
- `background-position` cu cuvinte în scurtătură, `contain-intrinsic-size`, `columns`, `corner-shape`, `offset-path`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (scurtăturile CSS Gaps desfăcute de gazdă, listele calculate, valorile de început, plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
