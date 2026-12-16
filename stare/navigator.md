# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-16 11:59 (ora României) · **de:** agentul Navigator, sesiunea 13

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 13–17 gata în sesiunea asta
**Pragurile B4 și B5, măsurate prima dată cinstit, cu serverul WPT local: atinse.** `fetch` 29,6 → **45,9 %** (prag 30 %) · `cookies` + `webstorage` 58,0 (61,5 după o corectură a rulatorului) → **88,1 %** (prag 60 %)
**Celelalte teste WPT, pe fișiere, tot cu serverul, de la începutul sesiunii:** `html/browsers` 25,8 → **64,2 %** · `html/webappapis` 74,0 → **77,2 %** · `workers` 73,8 → **76,3 %** · `dom/nodes` 81,6 → **81,9 %** · `dom/events` 66,5 → **67,0 %** · `shadow-dom` 45,9 → **46,4 %** · `IndexedDB` 92,1 → **93,0 %** · `websockets` prima cifră, **87,9 %**. Cifrele vechi, fără server, nu se compară cu acestea (tabelul din `navigator/pagina/PROGRES.md`).
**Viteza paginii:** ca înainte (setul fix 1 439 → 1 459 ms, în marja mașinii); setul motorului 987 → 850 ms

PREDARE → cyber-universe: a zecea pentru `cyber_js` (`navigator/js/`), a cincea pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `1da6f8b0b`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (39 la `js`, 41 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nou în trăsătura `Pagina`, toate cu corp implicit: `requests_all`, `show_image`, `open_tab` / `tab_shows` / `close_tab`, `page_headers`, `referrer`, `cookies_from` / `set_cookie_from` / `socket_open_from`. Câmpuri noi: `Request.from` / `cache` / `partition`, `Navigation.referrer` / `from`. Nimic nou pentru placă.

## Acum
- **Ferestrele deschise de o pagină vorbesc cu ea** (`window.open`, `opener`, `postMessage`): așa merge „intră în cont cu alt site”; proba noastră trece.
- **Cererile spun de unde vin și respectă regulile** (`Referer`, `SameSite`, răspunsuri interzise altor site-uri), iar Înapoi / Înainte ține cont de cadre și ferestre.
- **Memoria de pagini** (`cache::Cache`, RFC 9111): modul separat, gata de folosit în `web/`.
- **Defect reparat în motor:** memoria nu se elibera în timpul unor apeluri (`apply`, `call`); două teste cădeau din cauza asta.

## Urmează
- Politica de conținut a paginilor (CSP), apoi `<object>` / `<embed>` ca pagini și paginile ținute vii la Înapoi.
- Paginile cu foarte multe operații pe intervale (`dom/ranges`) sunt încă încete: trei teste pică doar din cauza timpului.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, memoria de pagini, fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` s-a schimbat (funcțiile noi din PREDARE); „bun” sau schimbări, după releu.

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce laboratorul leagă `cyber_pagina` de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
