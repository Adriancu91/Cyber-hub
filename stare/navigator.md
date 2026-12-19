# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-19 15:21 (ora României) · **de:** agentul Navigator, sesiunea 30

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 95–99 lucrate; patru din cele cinci ținte scrise dinainte atinse. Neatinsă: partea 95 (4 din 11 teste reparate, ținta era trei sferturi)
**Teste WPT, pe fișiere, cu serverul local, de la începutul sesiunii:** cookie-urile cadrelor altor site-uri 7,1 → **90,5 %** · intrarea cu un cont din altă parte 1,2 → **87,8 %** · stocarea simplă 94,4 → **100 %**
**Viteza:** pagina 1 698 → 1 576 ms, în marja mașinii; motorul +2,7 % (950 → 976 ms).

PREDARE → cyber-universe: a douăzeci și șaptea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`, funcțiile `Math` scrise din nou); se iau împreună. Commit-ul din hub: `9ea9541ca`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (51 la `js`, 153 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** Enter într-un formular dintr-un cadru (multe ferestre de intrare în cont) nu trimitea nimic. **Obligatorii la unire:** `cookies::From` are varianta nouă `Nobody`; la stocare și la baze, numele unui cadru al altui site e acum `site^pagina`, nu o adresă. Rămase de la a douăzeci și patra: `open_picker` și `chose_files` / `chose_options` / `chose_value`, `ask_user`, `encoding::file_text`. De citit: „Sesiunea 30” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Intrarea în cont** din ferestrele mici ale paginilor merge și cu tasta Enter.
- **Un cadru de reclame** nu te mai poate recunoaște de pe un site pe altul prin ce ține pe calculator: are câte un sertar pentru fiecare pagină.
- **„Continuă cu Google”** făcut chiar de navigator e scris și verificat, dar **oprit**; butonul merge ca până acum.
- **Calculele** din pagini ies la fel ca în celelalte navigatoare, până la ultima cifră.
- Hărți, facturi PDF, fișiere Excel, coduri de bare, galerii de poze și jocuri: 28 din 30 de scene dau același rezultat ca în Chromium.

## Urmează
- Întâi dosarele nemăsurate după schimbările de azi (`content-security-policy`, `html/canvas`, `svg`, `web-animations`), apoi alte scene cu biblioteci adevărate și rapoartele de permisiuni.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: matematica exactă (`js/src/exact.rs`), arborele pentru cititorul de ecran, ghicitul codificării, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, memoria de pagini, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele obligatorii de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
