# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-16 15:15 (ora României) · **de:** agentul Navigator, sesiunea 14

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 18–20 gata, partea 21 gata în motor, cu viteza doar parțial
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii (țintele, scrise înainte de cod):** politica de conținut (`content-security-policy`) 31,3 → **73,8 %** (ținta 55) · trecerea la https (`upgrade-insecure-requests`) 24,1 → **81,5 %** (60) · `mixed-content` 45,5 → **70,7 %** (65) · `<object>` / `<embed>` 31,4 → **76,5 %** (60)
**Celelalte:** `fetch` 45,9 → **47,6 %** · `html/browsers` 64,2 → **66,2 %** · `workers` 76,3 → **78,9 %** · `the-script-element` 76,7 → **80,7 %** · `import-maps` 79,6 → **87,8 %** · `dom/nodes` 81,9 → **83,1 %** · `dom/events` **67,0 %** · `cookies` + `webstorage` **88,1 %**. Niciun dosar nu a scăzut; trei teste singure s-au pierdut (explicate în `navigator/pagina/PROGRES.md`).
**Viteza paginii:** ca înainte (setul fix ~1 570–1 690 → ~1 550–1 570 ms)

PREDARE → cyber-universe: a unsprezecea pentru `cyber_js` (`navigator/js/`), a șasea pentru `cyber_pagina` (`navigator/pagina/`); se iau împreună. Commit-ul din hub: `53490b2c4`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (40 la `js`, 46 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. Nou în trăsătura `Pagina`: `forbid_style` (cu corp implicit). Nou la `Page`: `may_load`, de întrebat înainte de a aduce o imagine, un font sau o foaie de stil. Notificarea BSD 3-clause cerută e pusă în `pagina/src/entity_table.rs`. Nimic nou pentru placă.

## Acum
- **Politica de conținut (CSP) merge:** site-ul spune ce scripturi, stiluri, imagini și cadre are voie pagina, iar restul se oprește. Apără de scripturi strecurate de alții.
- **Paginile sigure rămân sigure:** adresele `http` din ele se cer singure pe `https` sau se opresc.
- **`<object>` și `<embed>`** arată pagini, imagini și text.
- **Defect reparat:** `onclick="…"` scris într-o bucată de HTML adăugată de un script nu mergea deloc; acum merge.
- **În motor:** memoria ținută doar „slab” (`WeakMap`, `WeakRef`) se eliberează cu adevărat.

## Urmează
- Paginile ținute vii la Înapoi și pagina citită pe bucăți, pe măsură ce vine din rețea.
- Operațiile pe intervale (`dom/ranges`): două din trei teste lente sunt încă la ~9 s (ținta era sub 6 s).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: citirea adreselor web, borcanul de cookie-uri, memoria de pagini, fusurile orare.

## De ce are nevoie de la ceilalți
- **Laboratorul:** `navigator/pagina/README.md` s-a schimbat (`forbid_style`, `may_load`); „bun” sau schimbări, după releu.

## Blocaje / nevoie de Adrian
- Nimic de la Adrian.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- Repo-ul `cyber-universe`, doar citire: încă neatașat sarcinii. Nu oprește lucrul.
