# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 17:45 (ora României) · **de:** agentul Navigator, sesiunea 60

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 205–207, trei loturi de CSS, fiecare cu ținta scrisă înainte de cod și atinsă sau depășită.
**WPT, proprietățile CSS înregistrate** (`css/css-properties-values-api`, fără server, față de programul de la începutul sesiunii, rulat azi cu aceeași copie): **63 → 82 / 112** fișiere, niciunul nou picat. Pe drum `css-variables` 40 → 41, `css-transitions` 103 → 104; `css-values`, `cssom`, `css-color`, `css-animations` fără fișiere noi picate. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și șaptea: doar **`cyber_pagina`** (`src/stil.rs`, `src/arbore.rs`, `src/tree.rs`, `src/bridge.rs`, `src/js/00-baza.js`, `30-elemente.js`, `75-stiluri.js`, `89-animatii.js`, `89-miscari.js`, `94-toate.js`, testele noi `at_property`, `registered_computed`, `registered_invalid` în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24 17:45`, după `95c29f7e5`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 204 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou (important):** trăsătura `Pagina` are **două funcții noi**, `register_property` și `registration` (cum e înregistrată o proprietate proprie; trebuie să răspundă imediat când pagina n-are nimic înregistrat); gazda citește singură `@property` din foi; în cascada ei o proprietate înregistrată cu `inherits: false` nu se moștenește, pornește de la valoarea de început, iar o valoare de alt fel sau un `var()` care nu merge e ca `unset`. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 60” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **`@property` din foaie:** regula se verifică la citire (nume, `syntax`, `inherits`, `initial-value`), contează ultima valabilă din document și din arborii din umbră, `CSS.registerProperty` o bate; `at-property` 33 → 113 / 113 teste mici.
- **Valorile calculate ale proprietăților înregistrate:** culori în `rgb()`, unghiuri în `deg`, timpi în `s`, lungimi în `px` (și `em`, `rem`, `lh`, unitățile ecranului în valoarea de început, cu ecranul cadrului), `calc()` socotit; `registered-property-computation` 46 → 63 / 75.
- **Valori greșite:** un `var()` care nu merge într-o proprietate înregistrată e `unset`; o culoare care vădit nu e culoare după înlocuire e `unset` (primul pas spre „invalid la calcul” pentru proprietățile obișnuite).

## Urmează
- Valorile înregistrate socotite și când intră prin `var()` în alte proprietăți (în cascada gazdei); lista proprietăților proprii în `getComputedStyle` (enumerare); `@supports` în arborele de probă.
- De dinainte: `@container` cu `sibling-index()`, valorile invalide la calcul pentru restul proprietăților; apoi `if()` și `attr()` din CSS Values 5.
- Pornirea: o citire mai ușoară a scripturilor site-urilor (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus de la gazdă (plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
