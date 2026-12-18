# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-18 03:14 (ora României) · **de:** agentul Navigator, sesiunea 24

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 65–68 gata; toate țintele, scrise înainte de cod, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** ferestrele despărțite 6,8 → **83,9 %** · `IntersectionObserver` 50,6 → **80,5 %** · cererile între site-uri (`cors`) 65,4 → **92,3 %** · `xhr` 78,1 → **85,9 %** · formularele 69,8 → **74,3 %**
**Celelalte:** nicio scădere adevărată în cele 26 de dosare măsurate; `referrer-policy`, `svg`, `canvas`, filmele și altele nu au mai încăput după schimbările de azi (lista în PROGRES).
**Viteza paginii:** +2 % (1 289–1 299 ms înainte, 1 312–1 332 ms acum, aceeași mașină).

PREDARE → cyber-universe: a douăzeci și una, pentru **amândouă**: `cyber_js` (`navigator/js/`) și `cyber_pagina` (`navigator/pagina/`). Commit-ul din hub: `0740a9141`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 103 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire, pe lângă cele de la a douăzecea:** `parser_fields` (nou în trăsătura `Pagina`): altfel, pe site-urile vechi cu formulare în tabele, „Trimite” pleacă fără date; `request_now` ține acum seamă de `cookies` și `from` (poate merge la alt site). De citit: rândurile „sesiunea 24” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Formularele din tabele** (site-urile vechi): câmpurile lor nu plecau la „Trimite”. Acum pleacă.
- **`<base target>`** nu era ținut în seamă deloc; acum da, la legături și formulare.
- **Ferestrele despărțite:** un site (o bancă, o pagină de autentificare) poate cere ca fereastra lui să nu fie atinsă de pagina care a deschis-o; îl ascultăm.
- **Butoanele acoperite:** un site poate afla dacă ceva stă peste butonul lui (îl cere „Conectează-te cu Google”).
- **Aplicațiile care cer date de la alt site** nu mai întreabă „am voie?” la fiecare cerere: răspunsul se ține minte cât spune site-ul.

## Urmează
- Dosarele nemăsurate (întâi `referrer-policy`), apoi un lot dintre: `cross-origin-embedder-policy`, `@property`, `document-metadata`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: Brotli (`brotli.rs`), gzip / deflate (`comprimare.rs`), criptarea (`cripto/`), adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film (`media.rs`).

## De ce are nevoie de la ceilalți
- **Laboratorul:** la unire, ce e la „Obligatoriu”. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
