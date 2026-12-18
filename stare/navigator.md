# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-18 09:17 (ora României) · **de:** agentul Navigator, sesiunea 25

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 69–71 gata; toate țintele, scrise înainte de măsurare, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** mișcările scrise în CSS (tranziții și animații) 20,0 → **69,8 %** · foile de stil din pagină 38,2 → **56,6 %** · scripturile din pagină 78,8 → **83,8 %** · meniurile `popover` 61,8 → **70,8 %** · ferestrele de dialog 62,9 → **68,6 %**
**Celelalte:** nicio scădere adevărată în cele 25 de dosare măsurate din nou; `svg`, `fetch`, `workers` și altele nu au mai încăput (lista în PROGRES).
**Viteza paginii:** fără încetinire (1 620 ms înainte, 1 560 ms acum, cel mai bun din trei, aceeași mașină).

PREDARE → cyber-universe: a douăzeci și doua, pentru **amândouă**: `cyber_js` (`navigator/js/`) și `cyber_pagina` (`navigator/pagina/`). Commit-ul din hub: `98f147f15`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 106 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire:** (1) tranzițiile CSS: ori `web/` le face și spune sfârșitul lor prin `Page::css_motion`, ori le lasă legăturii (`css_motion`, `motion_style`, `before_paint`); fără asta, ferestrele închise cu o animație rămân pe ecran; (2) `@import` nu se mai aduce în `web/`: foaia vine întreagă. De citit: rândurile „sesiunea 25” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Meniurile și ferestrele care alunecă sau se sting:** site-urile așteaptă semnul că mișcarea s-a terminat ca să le scoată din pagină. La noi semnul nu venea niciodată; acum vine.
- **Foile de stil care cheamă altele:** scripturile le așteaptă acum, iar o foaie lipsă se vede ca greșeală.
- **Stilurile aduse „pe furiș”, ca pagina să pornească repede** (un obicei foarte răspândit): nu se mai aduc de două ori.
- **Clic în jurul unei ferestre modale:** site-urile o pot închide așa.
- **Tasta Tab** trece din buton în meniul deschis de el și înapoi.

## Urmează
- Dosarele nemăsurate (întâi `import-maps`, `workers`, `trusted-types`), apoi un lot dintre: `@property`, `cross-origin-embedder-policy`, `css-typed-om`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: Brotli (`brotli.rs`), gzip / deflate (`comprimare.rs`), criptarea (`cripto/`), adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film (`media.rs`).

## De ce are nevoie de la ceilalți
- **Laboratorul:** la unire, ce e la „Obligatoriu”: de ales cine face tranzițiile. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
