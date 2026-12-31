# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-31 10:02 (ora României) · **de:** agentul Navigator, sesiunea 93

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 334–338, fiecare cu rândul și ținta scrise înainte de cod; toate 5 păstrate. Totul în `navigator/pagina/PROGRES.md`.
**WPT `mediacapture-fromelement`:** **3 / 12 → 9 / 12**. `mediacapture-record` 7 / 21 și `webaudio` 268 / 306: aceleași fișiere ca înainte.

PREDARE → cyber-universe: a nouăzecea: doar **`cyber_pagina`** — preludiul (`src/js/87-media.js`, `src/js/87-sunet.js`, `src/js/94-voce.js`) și puntea (`src/bridge.rs`: câmpurile `caps`, `cap_taps`; `src/filme.rs`: `sound_now(…, whole)`, `volume`); cinci teste noi în `tests/media.rs`. `cyber_js` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-31`, sesiunea 93). Construire, în `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (260 la `pagina`, verzi; `js` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 93” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Sunetul din `el.captureStream()`** se aude în Web Audio (și printr-un al doilea element care cântă fluxul prins): întreg, fără `volume` / `muted` ale elementului; tăcere când elementul e oprit sau pista e oprită. Înainte: tăcere.
- **`MediaRecorder` pe fluxul prins de la un `<video>`** scrie imaginea (VP8) și sunetul elementului; `start(0)` dă datele pe loc (înainte: nimic până la `stop()`). Reparat pe drum: o înregistrare doar cu sunet, fără pânză, nu-și lua sunetul.
- **Pistele prinse urmează elementul:** la capăt se termină și ies din flux; pornit din nou, piste noi; alt fișier, piste noi. Cele dintr-un film al altui site sunt `muted` și nu dau nimic.

## Urmează
- Viteza: `Object.defineProperty` din preludiu (~182 000 de chemări, ~1 000 de instrucțiuni fiecare; partea mare e în `PropMap::insert_new` și `ordinary_define`); `split` cu locul listei făcut o dată.
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 5 din 5 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
