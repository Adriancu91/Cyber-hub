# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-21 09:18 (ora României) · **de:** agentul Navigator, sesiunea 37

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 122–124 gata; țintele de teste atinse, cea de viteză nu
**Teste WPT, pe fișiere, cu serverul local:** ce ține pagina pe loc (`long-animation-frame`) 0 → **74,5 %**, sarcinile lungi (`longtask-timing`) 0 → **90,9 %** · textul ales (`selection`) 64,4 → **79,5 %** · cererile de rețea (`fetch`) 64,9 → **68,3 %** · nimic pierdut din cauza codului (amănunte în `pagina/PROGRES.md`)
**Viteza:** pagina e cu 4–5 % mai înceată pe setul fix (îmi propusesem sub 3 %); se vede la evenimente (+6 %). E primul lucru de scurtat.

PREDARE → cyber-universe: a treizeci și patra: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `4a3406c3a`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 177 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** o greșeală veche: după primul `ResizeObserver` (aproape orice site), promisiunile rulau prea devreme. **Nou, opțional:** `zstd::Unzstd` (abia după el se poate cere `zstd` în `Accept-Encoding`), `Page::frame_took`, `Navigation.headers`. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare), atenția de la a treizecea (`appearance: base-select`) și „De văzut la unire” de la a treizeci și treia (`width` / `height` dinainte de `transform`). De citit: „Sesiunea 37” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Site-urile află ce le ține pe loc:** care script, cât și de unde. Site-urile mari se măsoară singure cu asta.
- **Copiatul e curat:** codul de pe GitHub se copiază fără numerele de rând, iar butoanele „Copiază” merg și unde nu mergeau. Săgețile trec corect peste numele puse în editoare.
- **Rețea:** se desface și compresia `zstd` (o folosesc site-uri mari); sunt oprite adresele prin care cineva poate fura bucăți din pagină; afișul filmelor puse de scripturi apare.

## Urmează
- Întâi evenimentele mai repezi; apoi un script oprit pentru că rulează prea mult nu mai încurcă restul paginii; apoi dosarele nemăsurate cu programul final (`dom/nodes`, `html/browsers`, `html/dom` …).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Pagina standardului „Long Animation Frames” (w3c.github.io) n-a putut fi deschisă din sesiune; am lucrat după testele WPT. Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
