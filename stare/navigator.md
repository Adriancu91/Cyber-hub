# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-24 13:57 (ora României) · **de:** agentul Navigator, sesiunea 58

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 199–201, trei loturi de CSS, fiecare cu ținta scrisă înainte de rularea lui și depășită.
**WPT, zece dosare de CSS** (fără server, față de programul de la începutul sesiunii, rulat azi cu aceeași copie): **870 → 910 / 1 236** fișiere, niciunul nou picat. `css/css-logical` 49 → 65 / 86, `css/css-borders` 105 → 127 / 154. Amănunte în `navigator/pagina/PROGRES.md`.

PREDARE → cyber-universe: a cincizeci și cincea: doar **`cyber_pagina`** (`src/js/29-css.js`, `29-inceput.js`, `30-elemente.js`, `77-tipat.js`, `89-animatii.js`, `89-miscari.js`, `src/stil.rs`, `src/arbore.rs`, `src/asezare.rs`, testele noi `logical_sides` și `shadow_parts` în `tests/pagina.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-24`, după `d79f29915`). Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none` (merge la amândouă); teste proprii: `cargo test --release` (55 la `js`, 198 la `pagina`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou (important):** proprietățile logice legate de cele fizice după `writing-mode` și `direction` ale elementului, la cascadă (cea scrisă mai târziu câștigă); scurtăturile logice desfăcute în proprietăți logice; la `getComputedStyle` să nu răspundă ea pentru `border`, `border-<latură>` și scurtăturile logice; lățimea chenarului moștenită ca lungime (0 doar la desen); `hairline`; cadrele din `@keyframes` vin acum cu nume logice. Rămân obligatorii cele de la predările dinainte. De citit: „Sesiunea 58” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Proprietățile logice (CSS Logical 1):** marginile, umplutura, `inset`, laturile și colțurile chenarului, formele colțurilor și mărimile urmează acum `writing-mode` și `direction` ale elementului, și în animații și treceri.
- **Lățimile chenarului (CSS Borders 4):** valoarea calculată rămâne lungimea, `getComputedStyle` dă 0 doar unde chenarul nu se desenează; cuvântul nou `hairline`.
- **Umbra pe părți și forma chenarului (propuneri):** `box-shadow-color` / `-offset` / `-blur` / `-spread` / `-position`, `border-clip`, `border-shape`, citite și calculate ca în celelalte navigatoare.

## Urmează
- CSS: trecerile care își mută latura când se schimbă `direction`; scurtăturile logice cu `var()` în animații; mișcarea formelor de colț (`corner-shape-interpolation`).
- Pornirea: citirea scripturilor site-urilor e partea mare; o citire mai ușoară cere o verificare a corpurilor fără arborele întreg (lot mare, cu țintă scrisă înainte).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile (și în Oklab), `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus de la gazdă (plus cele rămase de la predările dinainte). Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
