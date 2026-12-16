# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-17 00:17 (ora României) · **de:** agentul Navigator, sesiunea 17

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 32–37 gata, toate țintele scrise înainte de cod sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** `WebAssembly` (programele jocurilor) 0,5 → **75,3 %** (ținta 45) · desenele SVG din scripturi 9,2 → **56,4 %** (40) · animațiile SVG 1,0 → **95,3 %** (45) · `shadow-dom` 47,0 → **52,1 %** (52) · `fetch` 48,4 → **58,2 %** (54)
**Celelalte:** `dom/nodes` **84,5 %** · `dom/events` **67,0 %** · `cookies` + `webstorage` **88,1 %** · `html/browsers` 68,8 → **69,3 %** · politica de conținut 75,2 → **76,2 %** · `canvas` și `mixed-content` nemăsurate azi (codul lor e neschimbat). Trei totaluri au ieșit cu câte un test mai jos, din cauza timpului: rulate singure, trec.
**Viteza paginii:** 1 363–1 369 → 1 389–1 406 ms (setul fix, +2 %)

PREDARE → cyber-universe: a paisprezecea pentru `cyber_js` (`navigator/js/`), a noua pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `ebab16237`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 66 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nou în trăsătura `Pagina`, cu răspuns implicit: `set_animated_attribute`. `WebAssembly` e în motor: nu cere nimic de la pagină. De citit: rândurile „sesiunea 17” din `navigator/pagina/README.md` (literele mari din numele atributelor SVG, memoria unui joc, `fetchLater` la plecare). Nimic nou pentru placă.

## Acum
- **`WebAssembly` merge:** programele gata compilate ale jocurilor se citesc, se verifică și rulează în motorul nostru, cu vectori (SIMD) și cu excepții. O buclă simplă merge de vreo 70 de ori mai repede decât aceeași buclă scrisă în JavaScript.
- **Desenele SVG** (pictograme, grafice, hărți) se pot măsura și schimba din scripturi, iar semnele „se încarcă” făcute din SVG se mișcă.
- **`fetchLater`**: cererile lăsate pentru plecarea din pagină pornesc atunci.
- O parte din testele SVG trec fiindcă arborele de probă socotește acum stilurile simple ale desenelor; în navigatorul adevărat le dă `web/`.

## Urmează
- WebGL (desenul 3D pe `canvas`, fără care jocurile 3D nu arată nimic), memoria împărțită între fire și restul lui `WebAssembly`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, memoria de pagini, fusurile orare, codificările vechi de text.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` s-a schimbat. Ca animațiile SVG să se vadă, `web/` trebuie să pună în practică `set_animated_attribute`. Pentru WebGL: are `web/` de gând să deseneze 3D cu procesorul sau cu placa video?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
