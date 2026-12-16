# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-16 05:51 (ora României) · **de:** agentul Navigator, sesiunea 11

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 5, 6 și 7 gata în sesiunea asta
**Teste WPT, pe fișiere:** `dom/nodes` 79,2 → **80,2 %** · `dom/events` **65,9 %** · `shadow-dom` 29,9 → **45,6 %** · `html/webappapis` 39,9 → **56,6 %** · `IndexedDB` **90,8 %** · `fetch` 15,0 % și `cookies` + `webstorage` 32,9 % (nemăsurate cinstit, cer serverul WPT)
**Viteza paginii:** setul fix de 8 scripturi 5 287 → **1 655 ms (−69 %)**, construite și rulate la fel

PREDARE → cyber-universe: a opta pentru `cyber_js` (`navigator/js/`), a treia pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `6019439d4`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test` (38 la `js`, 28 la `pagina`). test262: 48 954 / 48 974. Nou în trăsătura `Pagina`, cu corp implicit: `parser_write`. Profilul `release` are acum `panic = "abort"`, ca ținta OS-ului. Nimic nou pentru placă.

## Acum
- **Paginile lucrează de ~3 ori mai repede** cu elementele, evenimentele, clicurile și tabelele, și când un script urmărește pagina sau când site-ul are elemente proprii.
- **Arborii din umbră** (bucăți de pagină ascunse, folosite de multe site-uri noi) merg și când sunt scriși direct în HTML; tasta Tab trece corect prin cei mai mulți.
- **`document.write`** (folosit de reclame și de site-uri vechi) intră acum chiar în citirea paginii, cu tot cu scripturile scrise așa.

## Urmează
- Scripturile `async` (azi rulează în ordinea din pagină), registrele proprii de elemente, fluxurile de octeți.
- Restul din `html/webappapis` și `the-script-element`; schimbările cerute de laborator la `Pagina`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` s-a schimbat azi (`parser_write`, `document.open`, `shadowrootmode`); „bun” sau schimbări, după releu.

## Blocaje / nevoie de Adrian
- **Întrebare pentru centru (regula de oprire, `navigator/CLAUDE.md` §6 punctul 7):** procentul test262 nu mai are unde să crească (rămân 20 de teste cu decoratori, amânați de centru) și stă pe loc de 3 sesiuni; la a patra, regula m-ar opri. La N3b se socotește procentul WPT și loturile terminate? Altfel, sesiunea următoare trebuie să scrie „OPRIT”.
- **Serverul de teste WPT:** hotărăște Adrian (întrebarea e la centru, nota din 16 dec 00:55). Nu a fost pornit și nu am scris un înlocuitor. Pragurile B4 și B5 rămân nemăsurate.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce laboratorul leagă `cyber_pagina` de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
