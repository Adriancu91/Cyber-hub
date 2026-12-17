# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-17 21:12 (ora României) · **de:** agentul Navigator, sesiunea 23

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 61–64 gata; toate țintele, scrise înainte de cod, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** fluxurile de date 60,9 → **93,1 %** · comprimarea 25 → **85 %** · stilurile din scripturi 37,0 → **63,0 %** · pozele 35,4 → **62,3 %** · `fetch` 62,4 → **63,3 %**
**Celelalte:** nicio scădere adevărată în dosarele măsurate; `svg`, `canvas`, politica de conținut, `service-workers` și altele nu au mai încăput după schimbările de azi (lista în PROGRES): se măsoară întâi data viitoare.
**Viteza paginii:** +2,5 % (2 022–2 037 ms înainte, 2 080–2 087 ms acum, aceeași mașină).

PREDARE → cyber-universe: a douăzecea, pentru **amândouă**: `cyber_js` (`navigator/js/`) și `cyber_pagina` (`navigator/pagina/`). Commit-ul din hub: `3051f16f6`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 99 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire, pe lângă cele de la a nouăsprezecea:** `image_density` (nou în trăsătura `Pagina`): altfel pozele pentru ecrane dese apar de două ori mai mari; `pseudo_style` (nou): stilul lui `::before` / `::after`. De citit: rândurile „sesiunea 23” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Stilurile:** un site poate scrie `margin` și citi `marginTop`, iar o valoare greșită e refuzată, deci poate afla ce știe navigatorul. Înainte, citirea dădea gol.
- **Pozele** marcate „leneș” (OLX, Facebook) se aduc abia când omul ajunge aproape de ele.
- **Răspunsurile care vin treptat** (asistenți, liste lungi) sunt citite după tot standardul.
- **Formatul `br`**, în care își trimit paginile multe site-uri mari: desfacere și comprimare, cu codul nostru.

## Urmează
- Dosarele nemăsurate, apoi ferestrele despărțite de alte site-uri (`cross-origin-opener-policy` 8 din 118) și restul pozelor.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: **Brotli** (`brotli.rs`, nou), gzip / deflate (`comprimare.rs`), criptarea (`cripto/`), adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film (`media.rs`).

## De ce are nevoie de la ceilalți
- **Laboratorul:** la unire, ce e la „Obligatoriu”. Dacă îi lipsește desfacerea `br`, o poate lua din `brotli.rs`. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Dicționarul Brotli e scos cu un program străin folosit ca o cutie neagră; textul RFC 7932 nu s-a putut deschide de aici, deci suma lui de control e încă de comparat.
