# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-18 21:14 (ora României) · **de:** agentul Navigator, sesiunea 27

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 78–85 gata; toate țintele, scrise dinainte, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** pagini care nu-și spun codificarea 33,3 → **100 %** · fereastra mică a filmelor, avize, parole, dosare trase în pagină 10,1 → **76,4 %** · mesaje între ferestre, fișiere, știri de la server 82,9 → **90,0 %**; în dosarele măsurate din nou, nicio scădere
**Față de Chromium, cu aceleași taste și clicuri:** editoare de text adevărate 73 → **85 din 90** de scene · piese de site-uri (calendare, liste, cursoare) 14 → **17 din 19**
**Viteza paginii:** fără încetinire (1 711 ms înainte, 1 636 ms acum, cel mai bun din trei, aceeași mașină).

PREDARE → cyber-universe: a douăzeci și patra: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat de la a douăzeci și doua. Commit-ul din hub: `f3a4583fa`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 143 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire:** (1) `open_picker` și `chose_files` / `chose_options` / `chose_value`: fără ele omul nu poate pune o poză la un anunț și nu poate alege dintr-o listă; (2) `ask_user`: fără el, „Sigur vrei să ștergi?” primește mereu „nu”; (3) `mouse` și `key` întorc acum `bool`; (4) `encoding::file_text` pentru paginile care nu-și spun codificarea. Rămase de la predările dinainte: tranzițiile CSS (ori `web/` le face și spune sfârșitul lor prin `Page::css_motion`, ori le lasă legăturii) și `@import`, care nu se mai aduce în `web/`. De citit: „Sesiunea 27” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Fișiere, liste, date, culori, întrebări, tipărire:** pagina le poate cere, omul îi poate răspunde. Până azi legătura nu avea cum.
- **Câmpurile de text:** clicul pune cursorul între litere, trasul selectează, Ctrl+Z merge, emoji se pot scrie. Ctrl+clic deschide legătura în filă nouă.
- **„ș” și „ț”** ies bine și pe site-urile vechi care nu spun cum sunt scrise.
- **Editoarele** folosite de Facebook, Notion și altele merg aproape la fel ca în Chromium.

## Urmează
- Dosarele nemăsurate (`html/browsers`, `html/dom`, `shadow-dom`, `custom-elements`), apoi un lot dintre: `accname` + `wai-aria` (pentru cititoarele de ecran), `permissions-policy`, `cross-origin-embedder-policy`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: ghicitul codificării, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, ce e la „Obligatoriu”. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
