# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-17 12:10 (ora României) · **de:** agentul Navigator, sesiunea 20

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 48–53 gata; țintele 49–53, scrise înainte de cod, sunt atinse (48 nu a avut țintă scrisă înainte)
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** criptarea din pagini 2,9 → **58,4 %** · Trusted Types 4,7 → **87,7 %** · obiectul `navigation` 0,4 → **85,2 %** · de unde vine omul (`referrer-policy`) 81,9 → **97,3 %** · locul omului 16,7 → **83,3 %** · ecranul ținut aprins 17,6 → **82,4 %** · trimiterea către alt program 13,3 → **93,3 %** · `cookieStore` 0 → **64,3 %** · Escape la ferestrele paginii 5,7 → **88,7 %** · `scheduler` 23,1 → **76,9 %**
**Celelalte:** `html/browsers` 70,5 → **71,0 %** · CSP 76,9 → **78,0 %** · `dom/nodes` 86,4 %, `dom/events` 72,5 %, `shadow-dom` 55,3 %, `IndexedDB` 93,0 %, formularele 69,6 % neschimbate. Nicio scădere găsită în dosarele măsurate; ce nu a încăput în timp e în PROGRES.
**Viteza paginii:** nicio încetinire (setul fix: 1 782 ms cu varianta veche, 1 525 ms acum, aceeași mașină).

PREDARE → cyber-universe: a șaptesprezecea, pentru amândouă: `cyber_js` (`navigator/js/`, motorul s-a schimbat: gazda poate opri `eval` după text) și `cyber_pagina` (`navigator/pagina/`). Commit-ul din hub: `c00feb815`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (50 la `js`, 86 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Obligatoriu la unire:** `random_u64` trebuie să vină din aceeași sursă bună ca la TLS; din el se fac acum cheile de criptare ale paginilor, iar valoarea implicită e fixă. Nou în trăsătura `Pagina`, toate cu răspuns implicit: `notify`, `place`, `keep_awake`, `share`, `set_highlights`; nou în `Page`: `place_changed`. De citit: ultimele rânduri din `navigator/pagina/README.md` (de la „`random_u64`, de acum obligatoriu”). Nimic nou pentru placă.

## Acum
- **Site-urile pot cripta și semna** în pagină (mesagerie, autentificare, plăți): AES, RSA, curbe, parole întărite; calculele, verificate cu răspunsurile altei biblioteci.
- **Aplicațiile care își schimbă pagina fără reîncărcare** (cum fac YouTube și altele) au obiectul `navigation`; politica „doar texte de încredere”, cerută de Google și GitHub, e respectată.
- **Mărunte căutate de site-uri:** notificări, locul omului (cu voia lui), ecranul care nu se stinge la film, trimiterea către alt program, textul colorat din editoare.
- **Două scăpări de intimitate reparate:** un cadru sau un modul putea spune altui site mai mult despre pagina de dinainte decât voia pagina.

## Urmează
- Curățarea HTML-ului din pagină (`setHTML`, 1 din 49 acum), apoi lucrătorii care țin site-ul și fără internet (`service-workers`, 2 din 297) și măsurile de încărcare.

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
