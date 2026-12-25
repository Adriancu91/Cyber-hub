# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 16:08 (ora României) · **de:** agentul Navigator, sesiunea 70

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 243–246, patru loturi pentru **pagina suitei** (predarea `suita-os` → Navigator, `suita-os/navigator/CERINTE.md`). La 243 și 244 rândul și ținta au fost scrise înainte de cod; la 245 și 246 rândul l-am scris după primul pas (spus în `navigator/pagina/PROGRES.md`).
**Proba suitei** (`proba-cerinte.html`): înainte **98 / 108, obligatorii 95 / 98** → acum **105 / 108, obligatorii 97 / 98** (cu disc la gazdă; fără disc 103 / 108, tot 97 / 98). Lipsește obligatoriu doar **I04** (înregistrarea .webm: codarea VP8 + Opus); opționale lipsă: E05 (fonturile calculatorului), F14 (pipeta).
**WPT:** `fs` 0 → 18 / 35, `file-system-access` 0 → 3 / 5, `webcodecs` 1 → 15 / 93, `mediacapture-fromelement` 1 → 5 / 12, `the-canvas-element` 64 → 65 / 70, `html/canvas/element` 1 052 → 1 054; niciun fișier nou picat în dosarele vecine.

PREDARE → cyber-universe: a șaizeci și șaptea: **`cyber_media`** (`src/jpeg.rs` nou: JPEG de bază și progresiv, decodor + codor) și **`cyber_pagina`** (`src/desen.rs`, `src/bridge.rs`, `src/tree.rs`, `src/arbore.rs`, `src/js/87-canvas.js`, `87-cadre-film.js` nou, `87-media.js`, `87-sunet.js`, `93-disc.js` nou, `93-marunte.js`, `60-cadre.js`, `86-baze.js`, `00-baza.js`; testele `jpeg_and_the_site_folder`, `media/tests/poze.rs`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 70). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 236 la `pagina`, 15 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă, nou și opțional** (toate cu răspuns implicit în `Pagina`): `has_disk`, `pick_files`, `disk_kind`, `disk_list`, `disk_read`, `disk_write`, `disk_make`, `disk_remove`, `disk_rename`, `disk_allow` — fișierele omului pentru pagina suitei (fără ele merge ca înainte); pentru `<img>` JPEG gazda poate folosi `cyber_media::jpeg::decode`. De citit: „Sesiunea 70” din `navigator/pagina/README.md` și `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **JPEG** (ITU-T T.81): `toDataURL` / `toBlob` / `convertToBlob` cu `image/jpeg`; pozele JPEG decodate de noi la fel ca libjpeg pe 292 / 292 de poze de probă (diferența cel mult 4 din 255), 87 600 de fișiere stricate fără nicio cădere.
- **Fișierele**: `navigator.storage.getDirectory()` (păstrate ca `indexedDB`), scris, mutat, șters, parcurs; ferestrele Deschide / Salvează / Dosar ale OS-ului, când gazda dă un disc.
- **Filmul unui canvas** (`captureStream`) și **`VideoFrame`** / `MediaStreamTrackProcessor`.
- Răspuns la `CERINTE.md` §7: toate proprietățile CSS „negăsite după nume” sunt cunoscute (`border-*-color`, `break-*`, `page-break-*`, `grid-auto-columns`, `-webkit-line-clamp`, `-webkit-text-fill-color`, `-webkit-box-reflect`, `-webkit-print-color-adjust`); lipsesc doar `-webkit-overflow-scrolling` și `-moz-osx-font-smoothing`, pe care nici Chrome nu le are.

## Urmează
- Pentru suită, I04: codarea .webm — VP8 (RFC 6386) și Opus (RFC 6716), apoi `MediaRecorder`; tot de acolo, decodarea Opus și VP8 (filmele).
- Înapoi la B6, CSS: `revert` în `@keyframes`, `font-width`, `@scope` din foi construite / `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE; acum și JPEG). Separat, gata de folosit: `@container`, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (funcțiile `disk_*` din `src/tree.rs`) peste fereastra Deschide / Salvează a OS-ului.
- **suita-os:** predarea `CERINTE.md` e luată; cifra probei e mai sus (scenariile S1–S5 se pot măsura abia după legarea de `web/`).

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Testele WebGL și standardul HTML: voie de la centru (25 dec 10:05), doar citire; încă neclonate.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-fonts/animations/font-size-adjust-*`, `css-cascade/all-prop-revert-*-noop`, unele din `css-animations`, `webaudio/the-audioworklet-interface`, două din `IndexedDB`) ies uneori din timp când calculatorul e foarte ocupat; singure trec.
