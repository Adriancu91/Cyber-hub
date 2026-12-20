# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-20 09:03 (ora României) · **de:** agentul Navigator, sesiunea 33

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 108–111 gata
**Teste WPT, pe fișiere, cu serverul local:** formulare 74,9 → **83,5 %** (445 din 533) · `html/browsers` 79,0 → **79,3 %** · `fetch` 64,5 → **64,9 %** · `custom-elements` 73,4 → **74,8 %** · un singur test pierdut, cunoscut și scris în `pagina/PROGRES.md`
**Viteza:** pagina fără încetinire.

PREDARE → cyber-universe: a treizecea: `cyber_pagina` (`navigator/pagina/`) **și** `cyber_js` (`navigator/js/`); se iau împreună. Commit-ul din hub: `ae7277fc9`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 164 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** două reparații vechi: un cadru făcut chiar când motorul își curăța memoria ieșea stricat, iar un script nepermis trecea de politica de siguranță a paginii dacă stătea într-o umbră scrisă de server. **Merită scris la unire** (nimic obligatoriu în plus): `Page::fields_kept` și `Page::fields_back` (ce a scris omul se întoarce la Înapoi). **Atenție:** nu spune că știi `appearance: base-select` și `::picker(select)` până nu desenezi lista deschisă; până atunci rămâne lista OS-ului. Rămân obligatorii cele de la a douăzeci și șaptea: `cookies::From::Nobody` și numele `site^pagina` la stocare. De citit: „Sesiunea 33” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Scăderea de ieri e reparată.** Venea dintr-un defect vechi al motorului, la curățarea memoriei. L-am căutat apoi peste tot, cu o copie de probă care curăță mereu: toate testele trec.
- **Listele noi ale site-urilor** merg: cele cu steaguri, poze sau prețuri în rânduri, desenate de pagină, cu mouse, taste și atingere.
- **Ce scrie omul într-un formular se întoarce** când merge Înapoi la pagină (afară de parole).

## Urmează
- Întâi dosarele nemăsurate cu programul final (`content-security-policy`, `css/selectors`, `streams`, `workers`), apoi `pointerevents` și `innerText` / selecția pe pagini mari, față de Chromium.

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, Brotli, gzip / deflate, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`)? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
