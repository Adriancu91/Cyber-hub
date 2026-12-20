# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-20 15:09 (ora României) · **de:** agentul Navigator, sesiunea 34

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 112–114 gata, toate țintele scrise dinainte atinse
**Teste WPT, pe fișiere, cu serverul local:** `css/selectors` 72,0 → **97,7 %** · `pointerevents` (mouse, deget, creion) 53,2 → **64,9 %** · textul ales și cuvintele, față de Chromium, 848 → **1 252 din 1 383** · o parte din câștiguri vin din uneltele de probă (scris în `pagina/PROGRES.md`)
**Viteza:** pagina fără încetinire.

PREDARE → cyber-universe: a treizeci și una: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat față de a treizecea (`ae7277fc9`). Commit-ul din hub: `498ad1a52`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 167 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De văzut la unire:** starea din `Pagina::pointed` are două câmpuri noi (`top`, `targets`) și semnele de pe elemente sunt mai multe (`playing`, `muted`, `indeterminate`, `open`…). **Merită scris:** `Page::picker_closed` (lista gazdei s-a închis fără alegere). Opțional: `Page::pen`, `Pagina::host_of`. Rămân obligatorii cele de la a douăzeci și șaptea: `cookies::From::Nobody` și numele `site^pagina` la stocare; și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 34” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Felul în care paginile își găsesc elementele** (selectorii) e scris din nou și dă aceleași răspunsuri ca Chromium la 700 de întrebări făcute la întâmplare.
- **Greșeli vechi reparate:** câmpurile greșite din formularele făcute de scripturi nu se înroșeau; după ce dispărea butonul apăsat, Tab o lua de la capătul paginii; glisorul nu se putea trage cu degetul; zonele apăsabile de pe o poză nu mergeau.
- **Ce se copiază dintr-o pagină** are rândurile și taburile la locul lor, iar Ctrl+săgeți merge cuvânt cu cuvânt ca în celelalte navigatoare.

## Urmează
- Dosarele nemăsurate cu programul final (`web-animations`, `svg`), apoi focusul și Tab (`html/interaction`), bucățile desenate de stil (`css/css-pseudo`).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
