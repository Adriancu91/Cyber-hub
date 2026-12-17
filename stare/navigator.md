# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-17 09:03 (ora României) · **de:** agentul Navigator, sesiunea 19

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 42–47 gata, toate țintele scrise înainte de cod sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** câmpurile formularelor 39,6 → **69,6 %** · copiat și lipit 15,3 → **81,4 %** · scrisul în pagină și trasul cu mouse-ul 30,3 → **71,8 %** · ecranul întreg 5,5 → **86,8 %** · mouse-ul prins 5,3 → **89,5 %** · mouse, degete, stilou 18,6 → **47,3 %** · măsurile și derularea 27,1 → **52,1 %** · focusul 30,1 → **40,3 %** · selecția 40,2 → **59,1 %**
**Celelalte:** `dom/nodes` 84,5 → **86,4 %** · `dom/events` 67,0 → **72,5 %** · `shadow-dom` 52,1 → **55,3 %** · `html/browsers` 69,3 → **70,7 %** · `html/syntax` 73,2 → **77,0 %** · `fetch`, `IndexedDB`, `cookies` neschimbate. Niciun dosar măsurat nu a scăzut; 20 de dosare nu au mai încăput în timp (lista în PROGRES).
**Viteza paginii:** 1 420 → 1 484 ms (setul fix, +4 %, cu mașina ocupată): de urmărit la unire.

PREDARE → cyber-universe: a unsprezecea pentru `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) e neschimbat față de predarea a paisprezecea. Commit-ul din hub: `44d1f82a3`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 78 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Se schimbă ceva vechi:** `mouse`, `touch` și `wheel` primesc locul în fereastra paginii întregi, nu a cadrului. Nou în trăsătura `Pagina`, toate cu răspuns implicit: `can_fullscreen`, `set_fullscreen`, `catch_mouse`, `permission`, `clipboard`, `set_clipboard`, `hit_test_in`, `text_rects`, `scroll_size`, `frame_shows`. De citit: ultimele rânduri („Coordonatele…” și mai jos) din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Se poate scrie direct în pagină** (mesagerie, e-mail, comentarii), cu Enter, ștergere, îngroșat, liste, copiat și lipit. Editoarele folosite de multe site-uri (Lexical, ProseMirror, Slate, Quill, CodeMirror) merg pe pagini de probă.
- **Formularele** verifică și curăță ce scrie omul: numere, date, ore, culori, e-mail; butoanele și listele se poartă după standard.
- **Jocurile** pot cere ecranul întreg și mouse-ul, doar după ce omul apasă ceva; Escape le oprește. Trasul cu mouse-ul, hărțile și glisoarele au evenimentele lor.
- **De știut:** o parte din câștigul la măsuri și derulare vine dintr-o așezare simplă, doar pentru teste. În navigator, locul elementelor îl dă `web/`.

## Urmează
- Întâi dosarele nemăsurate azi (filme, sunet, `canvas`, `xhr`, `wasm`), apoi resturile din `shadow-dom`, `pointerevents` și `WebAssembly`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film din fișierul lui (`media.rs`).

## De ce are nevoie de la ceilalți
- **Laboratorul:** `text_rects` (locul literelor) pentru selecția cu mouse-ul, `clipboard` / `set_clipboard` pentru copiat între programe, ecranul întreg. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
