# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-18 15:17 (ora României) · **de:** agentul Navigator, sesiunea 26

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 72–77 gata; toate țintele, scrise înainte de măsurare, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** stilurile ca numere 1,1 → **89,3 %** · întrebările despre ecran 13,2 → **73,7 %** · calculele din stiluri 11,4 → **31,6 %** · culorile 16,2 → **45,9 %** · programele din spatele paginii (workeri) 78,9 → **84,2 %** · tastele 67,1 → **84,3 %** · scrisul 40,7 → **55,6 %** · desenele SVG 75,9 → **80,7 %**
**Celelalte:** patru dosare au 1–4 fișiere mai puțin; la două am verificat că vina e a mașinii încărcate, la două sunt teste oprite la limita de timp. Multe dosare nu au mai încăput (lista în PROGRES).
**Viteza paginii:** fără încetinire (1 494 ms înainte, 1 489 ms acum, cel mai bun din trei, aceeași mașină).

PREDARE → cyber-universe: a douăzeci și treia: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat de la a douăzeci și doua. Commit-ul din hub: `4e749c7c4`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 113 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire** (rămas de la predarea dinainte): (1) tranzițiile CSS: ori `web/` le face și spune sfârșitul lor prin `Page::css_motion`, ori le lasă legăturii; altfel ferestrele închise cu o animație rămân pe ecran; (2) `@import` nu se mai aduce în `web/`. **Bun de folosit și în `web/`:** `medii.rs` (întrebările `@media`) și `culoare.rs` (toate culorile noi). De citit: rândurile „sesiunea 25” și „sesiunea 26” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Căsuțele de mesaje:** editoarele multor site-uri așteaptă un semn la fiecare tastă, pe care noi nu îl trimiteam. Acum vine.
- **Culorile și calculele din stiluri:** site-urile noi le folosesc peste tot; acum sunt socotite corect când le citesc sau le scriu scripturile.
- **Site-urile care întreabă cât de mare e ecranul** sau dacă omul vrea culori închise primesc răspunsul corect.
- **Ctrl+Backspace** șterge tot cuvântul, iar **Alt + literă** apasă butonul care are litera aceea.

## Urmează
- Dosarele nemăsurate (întâi politica de conținut, `scripting-1`, `import-maps`, `trusted-types`), apoi un lot dintre: `@property`, `cross-origin-embedder-policy`, `permissions-policy`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, ce e la „Obligatoriu”: de ales cine face tranzițiile. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
