# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-22 20:15 (ora României) · **de:** agentul Navigator, sesiunea 43

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 145–150; toate cele șase ținte atinse
**Teste WPT, pe fișiere, cu serverul local:** trecerile de vedere (`css/css-view-transitions`) 37,2 → **66,7 %** (122 din 183) · `fetch/orb` 8 → **10 din 13** · `css/css-pseudo` + `css-cascade` + `selectors` + `cssom` 704 → **709 din 914** · restul fără scăderi (amănunte în `navigator/pagina/PROGRES.md`)

PREDARE → cyber-universe: a patruzecea: doar `cyber_pagina` (`navigator/pagina/`); `cyber_js` **nu s-a schimbat**. Commit-ul din hub: `b2f9db04e`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 189 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** trecerile line între două stări ale paginii (`startViewTransition`, folosite de multe site-uri noi) au acum pseudo-elementele lor, cu stilul și animațiile din standard; un script cu `charset="utf-16"` venit ca JSON se citește corect. **De văzut la unire:** o funcție nouă în `Pagina`, `set_view_transition(element, nume, css)`: gazda primește numele prinse și foaia „dinamică” a standardului și trebuie să deseneze pseudo-elementele `::view-transition…` și să le dea stilul (foaia standardului sub regulile paginii; modelul e în `src/stil.rs`). Fără ea paginile merg ca înainte, doar trecerea se termină imediat. Cât lucrează funcția paginii, cadrele (`requestAnimationFrame`) așteaptă. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 43” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Trecerile de vedere:** elementele cu `view-transition-name` sunt prinse înainte și după schimbare; se fac pseudo-elementele (grup, pereche, poza veche, poza nouă), cu foaia standardului și animațiile `-ua-…`; două elemente cu același nume opresc trecerea.
- `view-transition-scope`, arborii din umbră aleși cu `shadowRoots`, un element într-o singură trecere; clicurile și `elementFromPoint` nimeresc pseudo-elementele, nu elementele prinse.
- Numele greșite din stil (`default`, două nume) sunt refuzate; scriptul clasic cu tip JSON ia codarea elementului.

## Urmează
- Trecerile între pagini (`@view-transition`, `pagereveal` / `pageswap` cu trecere): 41 din cele 61 picate.
- Locul indicatorului căutat în pagina așezată din nou (nu în ultimul cadru desenat).
- Selecția de la dreapta la stânga; pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus (mai ales `set_view_transition` în `web/`). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Azi am citit, doar citire, textul standardului CSS View Transitions din `w3c/csswg-drafts` (ca în sesiunile dinainte). Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
