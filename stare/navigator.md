# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-21 02:10 (ora României) · **de:** agentul Navigator, sesiunea 36

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 119–121 gata; două ținte atinse, una nu (pseudo-elementele: 17 din 64, ținta era 20)
**Teste WPT, pe fișiere, cu serverul local:** măsurile cutiilor (`css/cssom-view`) 58,3 → **62,9 %** · pseudo-elementele (`css/css-pseudo`) 20,3 → **26,6 %** · transformările (`css/css-transforms`) 27,7 → **29,5 %** · nimic pierdut (o parte vine din uneltele de probă, scris în `pagina/PROGRES.md`)
**Viteza:** pagina fără încetinire.

PREDARE → cyber-universe: a treizeci și treia: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat față de a treizecea (`ae7277fc9`). Commit-ul din hub: `9394f0d85`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 172 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De văzut la unire:** din `computed_style`, `width` / `height` trebuie să fie mărimea dinainte de `transform`, iar marginile `auto` mărimea la care au ajuns; `rects` rămâne dreptunghiul de după `transform`. Nou în trăsătura `Pagina`: `pseudo_rects(el, "::before")`, gol din fabrică (dacă îl dai, merg și colțurile pseudo-elementelor). Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 36” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Colțurile adevărate ale unei cutii:** hărțile, editoarele de desen și bibliotecile de trage-și-lasă pot afla unde sunt colțurile unei cutii, și când e rotită, și pot muta un punct dintr-un element în altul (`getBoxQuads`, `convertPointFromNode`).
- **Greșeli vechi reparate pe drum:** lățimea unei cutii rotite (`offsetWidth`) creștea; o cutie dintr-o umbră nu vedea rotirea gazdei; rotirea unui element se socotea de două ori; `offsetTop` se muta odată cu `transform`, deși nu are voie.
- **Pseudo-elementele** (bucățile desenate din stil, ca `::before`) se pot cere acum ca obiecte; unde sunt pe ecran va spune `web/`.

## Urmează
- `long-animation-frame` (0 din 55: îl folosesc site-urile mari ca să-și măsoare încetinelile), apoi dosarele nemăsurate cu programul final (`fetch`, `content-security-policy`, `selection`, `html/semantics`).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
