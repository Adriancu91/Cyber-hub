# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-20 03:13 (ora României) · **de:** agentul Navigator, sesiunea 32

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 104–107 gata, toate cele patru ținte scrise dinainte atinse
**Față de Chromium:** gesturile omului (clicuri, taste, formulare, meniuri) 2 → **64 din 80** la fel · textele erorilor 18 → **90 %** la fel · numele pe care le au toate navigatoarele mari 86,7 → **89,6 %**
**Teste WPT, pe fișiere, cu serverul local:** formulare 74,3 → **74,9 %** · `html/browsers` 78,1 → **79,0 %** · `fetch` 63,7 → **64,5 %** · `css-view-transitions` 3,3 → **29,0 %** · `speech-api` 1 → **9 din 18**
**Viteza:** pagina și motorul fără încetinire.

PREDARE → cyber-universe: a douăzeci și noua: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `a83acd50c`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (53 la `js`, 161 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** Ctrl+C într-un câmp de parolă copia parola; un clic pe numele unui câmp nu-i dădea tastele. **Merită scris la unire** (nimic obligatoriu în plus): `Page::window_has_keys` (omul a trecut în alt program) și `Page::date_shown` (textul unei date pe jumătate scrise). Rămân obligatorii cele de la a douăzeci și șaptea: `cookies::From::Nobody` și numele `site^pagina` la stocare. De citit: „Sesiunea 32” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Formularele și tastele** merg ca în celelalte navigatoare: F1–F12 au codurile lor (jocuri, scurtături), Tab selectează ce e scris, listele merg cu Home, End și Shift.
- **Datele și orele se scriu cu tastele** (data nașterii, cursul BNR dintr-o zi), nu doar din calendar.
- **Erorile spun același lucru** ca în celelalte navigatoare: multe site-uri hotărăsc după ele dacă mai încearcă o dată sau încarcă pagina din nou.
- Paginile pot cere trecerea lină între două stări (deocamdată fără desenul ei) și citirea unui text cu voce (cu vocile OS-ului, când vor fi).

## Urmează
- Întâi o scădere de azi, `fetch/http-cache/split-cache.html` (un test; nereparată, scrisă în `pagina/PROGRES.md`), apoi dosarele nemăsurate cu programul final (`shadow-dom`, `IndexedDB`, `streams`, `workers`), apoi listele `<select>` cu înfățișare proprie și `pointerevents`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Nou: `navigator/pagina/tools/gesturi/`, 92 de gesturi care compară navigatorul cu Chromium. Separat, gata de folosit: matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
