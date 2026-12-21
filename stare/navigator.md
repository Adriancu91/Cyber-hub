# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-21 21:07 (ora României) · **de:** agentul Navigator, sesiunea 39

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg cu motorul nou) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 129, 130, 132 și 133 cu țintele atinse; partea 131 (dosarele nemăsurate) fără scăderi, dar cu +7 fișiere în loc de +15
**Teste WPT, pe fișiere, cu serverul local:** ferestre și cadre (`html/browsers`) 83,3 → **87,8 %** · elemente proprii (`custom-elements`) 77,0 → **86,5 %** · cadre puse în pagini (`the-iframe-element`) 76,5 → **94,8 %** · `fetch` 67,8 → **68,5 %** · formulare 83,1 → **83,5 %** (amănunte în `pagina/PROGRES.md`)
**Viteza:** prima pagină pornește cu 29 % mai repede, un cadru nou cu 28 %; în rest, la fel.

PREDARE → cyber-universe: a treizeci și șasea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `c30aeec12`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 185 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** paginile și cadrele pornesc mai repede fără nicio muncă la unire. **De văzut la unire:** două funcții noi în `Pagina`, `parser_watch` și `parser_made` (merge și fără ele, ca înainte); `history_changed(2, …)` poate veni și cu pasul întors, când drumul spre o pagină e oprit. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 39” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Înapoi și Înainte se poartă ca în celelalte navigatoare:** apăsate de două ori, sau în timp ce se încarcă altceva, duc unde trebuie; pagina se întoarce la locul unde rămăseseși.
- **Filmele și hărțile puse în pagini** se aduc abia când ajungi aproape de ele, dacă site-ul cere asta, deci pagina e gata mai repede.
- **Bucățile proprii ale site-urilor** (butoane, meniuri, liste făcute de ele) se construiesc în ordinea din standard.
- **Greșeli vechi reparate:** legăturile din interiorul paginilor vechi nu duceau nicăieri; o poză deschisă singură într-un cadru se vedea ca text.

## Urmează
- Pornirea paginilor mai departe (azi se fac toate funcțiile, deși o pagină folosește puține), apoi formularele mari, apoi dosarele nemăsurate azi (`selection`, `streams`, politica de conținut, `css/*`).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html` (ca pe 18 și 20 dec)? Azi am lucrat după testele WPT. Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
