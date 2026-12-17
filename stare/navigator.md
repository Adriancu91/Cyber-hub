# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-17 15:12 (ora României) · **de:** agentul Navigator, sesiunea 21

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 54 și 55 gata; amândouă țintele, scrise înainte de cod, sunt atinse
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** HTML-ul curățat (`sanitizer-api`) 4,1 → **91,8 %** · bucățile de HTML puse în pagină (`domparsing`) 29,6 → **87,8 %** · citirea HTML-ului (`html/syntax`) 76,6 → **85,5 %** · programul site-ului care răspunde în locul rețelei (`service-workers`) 0,7 → **60,9 %**
**Celelalte, față de sesiunea 20:** CSP 78,0 → **80,2 %** · Trusted Types 87,7 → **90,2 %** · `fetch` 60,1 → **62,0 %** · `html/browsers` 71,0 → **71,4 %** · `dom/nodes` 86,4 %, `IndexedDB` 93,0 %, workerii 78,9 % neschimbate. Nicio scădere găsită în dosarele măsurate; ce nu a încăput în timp e în PROGRES.
**Viteza paginii:** nicio încetinire (setul fix: 2 097 ms cu varianta veche, 2 098 ms acum, aceeași mașină).

PREDARE → cyber-universe: a optsprezecea, pentru `cyber_pagina` (`navigator/pagina/`); `cyber_js` e neschimbat de la a șaptesprezecea. Commit-ul din hub: `b32e7415a`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 89 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire, ca înainte:** `random_u64` din aceeași sursă bună ca la TLS. Nou în trăsătura `Pagina`: `service_workers`, implicit `false` — lăsați-l așa deocamdată. Nou de folosit: analizorul de HTML (`html::Parser`), scris din nou după tot standardul. De citit: ultimele patru rânduri din lista din `navigator/pagina/README.md` (marcate „sesiunea 21”). Nimic nou pentru placă.

## Acum
- **Textele scrise de alții** (comentarii, mesaje, e-mailuri) pot fi puse în pagină curățate: tot ce ar putea rula e scos chiar în timpul citirii.
- **Paginile cu HTML greșit scris** se citesc ca în celelalte navigatoare: 3 888 din 3 904 teste publice de citire trec, iar 3 000 de pagini stricate la întâmplare nu l-au doborât.
- **Site-urile pot păstra fișiere și merge fără rețea** (deocamdată, tot în afară de pagina principală).

## Urmează
- Pagina principală adusă de programul site-ului (pornirea fără internet), apoi măsurile de încărcare (`paint-timing`, `event-timing`, `largest-contentful-paint`) și verificarea fișierelor (`subresource-integrity`, 3 din 26).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: calculele de criptare (`cripto/`), comprimarea gzip / deflate (`comprimare.rs`), adresele web, cookie-urile, memoria de pagini, fusurile orare, codificările vechi de text, lungimea și mărimea unui film (`media.rs`).

## De ce are nevoie de la ceilalți
- **Laboratorul:** la unire, sursa pentru `random_u64`; apoi `notify`, `keep_awake` și `set_highlights`. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- **Centru:** pot clona, doar citire, și testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu oprește lucrul.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS?
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
