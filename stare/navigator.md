# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-22 15:06 (ora României) · **de:** agentul Navigator, sesiunea 42

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 140–144; patru ținte din cinci atinse (a cincea, `fetch`: 360 în loc de 362)
**Teste WPT, pe fișiere, cu serverul local:** arborii din umbră (`shadow-dom`) 60,4 → **70,4 %** (247 din 351) · evenimentele (`dom/events`) 76,9 → **85,2 %** (155 din 182) · `fetch` 67,4 → **69,1 %** (360 din 521) · trecerile de vedere 30,6 → **37,2 %** (68 din 183) · `pointerevents` 60,6 → **64,9 %** · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a treizeci și noua: `cyber_pagina` (`navigator/pagina/`) și `cyber_js` (`navigator/js/`, **s-a schimbat**: o unealtă nouă a preludiului, `parses`). Commit-ul din hub: `f3eeb608f`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 188 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** site-urile făcute din componente își iau foile de stil direct din HTML (`shadowrootadoptedstylesheets`); rotița derulează cutia potrivită și ține ținta cât se rotește; un site rău nu mai poate trage în pagina lui datele altui site (JSON, HTML, PDF) ca „poză” sau „script” (ORB). **De văzut la unire:** o funcție nouă în `Page`, `wheel_scroll` (doar pentru o gazdă care nu alege singură ce derulează); rețeaua primește acum și cereri de module CSS din pagini fără scripturi de modul; `performance.now()` e rotunjit la 5 µs. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 42” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Foile de stil din HTML pentru componente** (`<template shadowrootadoptedstylesheets>`): după numele din harta de importuri; cele care n-au venit se cer singure și se pun la locul lor când vin.
- **Evenimentele:** `window.event` și erorile merg în fereastra potrivită; ascultătorii unei pagini închise sau plecate nu mai rulează.
- **Rotița:** rotirile una după alta merg la aceeași țintă; derulează cea mai apropiată cutie care mai are loc, apoi pagina, apoi pagina din jurul cadrului.
- **Trecerile de vedere pe o parte a paginii** (`element.startViewTransition`) și **ORB** (cererile fără CORS spre alt site), plus cota de 64 KiB pentru `keepalive`.

## Urmează
- Pseudo-elementele trecerilor de vedere (`::view-transition-*`) și animațiile lor: acolo sunt cele mai multe din cele 115 picate.
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat); scriptul UTF-16 fără BOM cu `charset` pe element.
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Azi am lucrat după testele WPT. Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
