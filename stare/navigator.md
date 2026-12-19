# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-19 03:51 (ora României) · **de:** agentul Navigator, sesiunea 28

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 86–90 gata. Țintele scrise dinainte: trei atinse; la a patra (piesele GOV.UK și NHS) au ieșit 66 din 85, sub ținta de 70
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** cititoarele de ecran 0 → **91,5 %** · ferestre, cadre și mersul între pagini 71,0 → **77,6 %** · `html/dom` 82,4 → **83,6 %**
**Față de Chromium:** numere, bani și date în română și engleză 66,7 → **99,9 %** · bibliotecile lui GitHub, Google și React 17 → **29 din 30** de scene
**Viteza paginii:** +2 %, în marja mașinii (1 686 ms înainte, 1 719 ms acum, cel mai bun din trei).

PREDARE → cyber-universe: a douăzeci și cincea: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat de la a douăzeci și doua. Commit-ul din hub: `fabe66896`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 145 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nimic obligatoriu în plus la unire. **Merită repede:** repară o greșeală a noastră prin care un cadru cu antetul `Origin-Agent-Cluster: ?1` (ferestre de autentificare, de plată) nu se deschidea deloc. **Nou, când vreți:** `Page::heard` și `Page::news`, pentru un cititor de ecran. De știut: fișierul construit crește cu ~0,5 MB (`src/cldr.txt`). Rămase de la a douăzeci și patra, obligatorii: `open_picker` și `chose_files` / `chose_options` / `chose_value`, `ask_user`, `encoding::file_text`. De citit: „Sesiunea 28” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Un om care nu vede** poate folosi paginile, după ce OS-ul are o voce: pagina spune ce e fiecare lucru, cum se numește și ce s-a schimbat.
- **Banii și datele** ies cum trebuie: „1.234,50 RON”, „5–7 decembrie 2026”, „acum 3 ore”. Merg și germana, franceza, spaniola, italiana, maghiara.
- **Legăturile** (`a.href`) se citesc de vreo 60 de ori mai repede pe paginile mari.
- **GitHub**: formularele lui răspund acum în ordinea bună.

## Urmează
- Dosarele neatinse după schimbările de azi (`html/webappapis`, `service-workers`, `workers`, `input-events`), apoi un lot dintre: `permissions-policy`, evenimentele `pageswap` / `pagereveal`, `cross-origin-embedder-policy`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: arborele pentru cititorul de ecran, ghicitul codificării, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, memoria de pagini, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, ce a rămas obligatoriu de la a douăzeci și patra. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
