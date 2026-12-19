# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-19 21:19 (ora României) · **de:** agentul Navigator, sesiunea 31

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 100–103 gata, toate cele patru ținte scrise dinainte atinse
**Față de Chromium:** aplicații întregi făcute cu biblioteci adevărate **30 din 32** de scene la fel · stilurile din foile adevărate 88,8 → **97,4 %** la fel
**Teste WPT, pe fișiere, cu serverul local:** `svg` 80,8 → **84,9 %** · `content-security-policy` 80,1 → **82,2 %** · `web-animations` 56,9 → **63,9 %** · proprietăți CSS proprii 1,8 → **55,4 %**
**Viteza:** pagina 1 546 → 1 502 ms, în marja mașinii; pornirea unei pagini 21 → 22 ms.

PREDARE → cyber-universe: a douăzeci și opta: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `9fb04a391`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (53 la `js`, 155 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** datele scrise „2026-12-14 10:00:00” sau „12/14/2026, 11:05 PM” dădeau „dată greșită” pe orice site. **Nimic obligatoriu în plus** la unire; opțional, `Pagina::pointed`. Rămân obligatorii cele de la a douăzeci și șaptea: `cookies::From::Nobody` și numele `site^pagina` la stocare. De citit: „Sesiunea 31” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Datele** scrise în felurile obișnuite sunt înțelese ca în celelalte navigatoare; înainte ieșeau „dată greșită”.
- **Site-urile vechi** nu ne mai iau drept Internet Explorer, iar programele lor merg pe calea bună.
- **Parantezele și acoladele** se pot scrie în editorul de cod folosit de multe site-uri (înainte se pierdeau).
- **Sunetul făcut de pagini** pornește și pe site-urile cu reguli stricte de siguranță.
- Aplicații întregi făcute cu React, Vue, Angular, jQuery și multe altele dau același rezultat ca în Chromium.

## Urmează
- Întâi dosarele nemăsurate cu programul final (`html/semantics/forms`, `html/browsers`, `fetch`, `uievents`), apoi alte comparații făcute de mașină cu Chromium: evenimentele la aceleași gesturi, numele care încă lipsesc.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Nou: `navigator/pagina/tools/scene/`, 32 de scene care compară navigatorul cu Chromium. Separat, gata de folosit: matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele obligatorii de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
