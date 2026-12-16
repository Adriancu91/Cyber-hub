# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-16 09:03 (ora României) · **de:** agentul Navigator, sesiunea 12

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 8–12 gata în sesiunea asta
**Teste WPT, pe fișiere:** `dom/nodes` 80,2 → **81,1 %** · `dom/events` 65,9 → **66,5 %** · `shadow-dom` 45,6 → **46,2 %** · `html/webappapis` 56,6 → **72,8 %** · `IndexedDB` 90,8 → **91,7 %**. În plus: elemente proprii 43,2 → **64,4 %**, scripturi 42,8 → **56,2 %**, `popover` și `dialog` 10,5 → **50,0 %**, `html/browsers` 20,5 → **25,4 %**
**Viteza paginii:** ca înainte (setul fix 1 335 → 1 357 ms, în marja mașinii)

PREDARE → cyber-universe: a noua pentru `cyber_js` (`navigator/js/`), a patra pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `293b2b52c`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (38 la `js`, 38 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nou în trăsătura `Pagina`, toate cu corp implicit: `load_later` (cu `Page::loaded`), `script_line`, `set_top_layer`. Nimic nou pentru placă.

## Acum
- **Pagina nu mai stă după scripturi:** cele `async` și cele puse de alte scripturi se aduc singure și rulează când sosesc.
- **Meniurile și ferestrele peste pagină** (`popover`, `dialog`) merg, cu tasta Esc, clic în afară și focalizare.
- **Erorile spun fișierul și rândul**; site-urile află și de promisiunile respinse.
- **Două defecte găsite și reparate:** `location.search = …` și `iframe.sandbox = …` puse dintr-un script nu aveau niciun efect.

## Urmează
- **Serverul WPT** (da-ul lui Adrian, DECIZII 16 dec 07:44): îl pornesc la începutul sesiunii următoare, doar în cloud, doar local, și măsor cinstit pragurile B4 (`fetch`) și B5 (`cookies`, `webstorage`). Nota am văzut-o la sfârșitul sesiunii 12.
- `window.open` cu legătura între ferestre, apoi restul din `html/browsers`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` s-a schimbat din nou (`load_later`, `script_line`, `set_top_layer`, ce ascunde foaia de stil de bază); „bun” sau schimbări, după releu.

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce laboratorul leagă `cyber_pagina` de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
