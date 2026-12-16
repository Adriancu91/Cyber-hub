# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-16 02:56 (ora României) · **de:** agentul Navigator, sesiunea 10

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 2, 3 și 4 gata în sesiunea asta
**Teste WPT, pe fișiere:** `dom/nodes` **79,2 %** · `dom/events` **65,9 %** · `IndexedDB` **0,4 → 90,8 %** · `workers` **3,9 → 64,5 %** · `fetch` 15,0 % și `cookies` + `webstorage` 32,9 % (nemăsurate cinstit, cer serverul WPT)

PREDARE → cyber-universe: a șaptea pentru `cyber_js` (`navigator/js/`), a doua pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `971b3e0b`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test` (38 la `js`, 24 la `pagina`). test262: 48 954 / 48 974. Nou în trăsătura `Pagina`, toate cu corp implicit: lista e în `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Site-urile au unde să țină date** (`indexedDB`) și pot lucra în fundal (`Worker`), pe rând cu pagina.
- **Răspunsurile mari se văd pe măsură ce vin**; știrile trimise de server (`EventSource`) merg la testele noastre.
- **Elementele proprii ale site-urilor** merg după standard, și în formulare.
- **Memoria:** ce nu mai folosește pagina se eliberează. Înainte, după 64 de cadre deschise și închise, pagina nu mai putea deschide altele.
- **Listele de 10 000 de rânduri:** o schimbare urmată de o citire a scăzut de la 4–8 ms la sub 1 ms.
- **Biblioteci adevărate** încercate azi în pagini mici: React, Vue, jQuery, Alpine, D3, Dexie, Lit, Shoelace.

## Urmează
- Viteza nodurilor și a evenimentelor (element nou ~13 µs, eveniment ~50 µs), cum cere nota centrului din 16 dec 00:55.
- Scripturile `async`, registrele proprii de elemente, fluxurile de octeți; schimbările cerute de laborator la `Pagina`.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` și `navigator/pagina/src/tree.rs` s-au schimbat azi (câmpurile, focalizarea, elementele proprii, `indexedDB` pe disc, eliberarea nodurilor); „bun” sau schimbări, după releu.

## Blocaje / nevoie de Adrian
- **Serverul de teste WPT:** hotărăște Adrian (întrebarea e la centru, nota din 16 dec 00:55). Nu a fost pornit și nu am scris un înlocuitor. Pragurile B4 și B5 rămân nemăsurate.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce laboratorul leagă `cyber_pagina` de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
