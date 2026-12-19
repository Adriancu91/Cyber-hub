# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-19 09:11 (ora României) · **de:** agentul Navigator, sesiunea 29

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 91–94 gata, cu toate țintele scrise dinainte atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** chei de acces în locul parolei 5,4 → **94,6 %** · pagini care cer voie pentru ce aduc 18,8 → **85,0 %** · rapoartele unei pagini 26,7 → **83,3 %** · `html/webappapis` 82,7 → **93,4 %** · ferestre și cadre 77,6 → **78,6 %**
**Viteza paginii:** +1 %, în marja mașinii (1 448 ms înainte, 1 462 ms acum, cel mai bun din trei).

PREDARE → cyber-universe: a douăzeci și șasea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`, schimbat puțin în `src/vm.rs`); se iau împreună. Commit-ul din hub: `caa14f957`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 150 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** în ferestrele mici din pagini (plată, autentificare) lipsea `window.crypto`, iar reclamele puse cu `document.write` rămâneau goale. **De văzut la unire:** `Written` are două variante noi (`Turn`, `Rest`); restul, opțional. Rămase de la a douăzeci și patra, obligatorii: `open_picker` și `chose_files` / `chose_options` / `chose_value`, `ask_user`, `encoding::file_text`. De citit: „Sesiunea 29” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Ferestrele de plată și de autentificare** din pagini primesc de la navigator tot ce primește o pagină obișnuită; înainte le lipsea criptarea.
- **Reclamele și paginile vechi** care se scriu singure din bucăți ies întregi și în ordinea bună.
- **Intrarea în cont cu cheie de acces** (în loc de parolă), cum cer GitHub și Google, e scrisă și verificată, dar **oprită**.
- **Gmail** poate cere să deschidă el legăturile de e-mail.

## Urmează
- Aceleași teste puse într-un cadru, pe dosarele neîncercate (`IndexedDB`, elementele proprii, formularele), apoi „Continuă cu Google” (`fedcm`, `storage-access-api`).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: arborele pentru cititorul de ecran, ghicitul codificării, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, memoria de pagini, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, ce a rămas obligatoriu de la a douăzeci și patra. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea cheilor de acces în navigatorul din OS. Ar însemna ca OS-ul să țină, criptate, cheile cu care Adrian intră în conturi. Până atunci site-urile folosesc parola, ca azi. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
