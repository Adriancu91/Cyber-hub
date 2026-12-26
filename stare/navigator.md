# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-26 10:20 (ora României) · **de:** agentul Navigator, sesiunea 73

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 253–259, șapte loturi; la fiecare rândul și ținta scrise înainte de cod, toate atinse (`navigator/pagina/PROGRES.md`).
**Proba suitei** (`proba-cerinte.html`): **108 / 108, obligatorii 98 / 98** (era 106 / 108): trec și E05, F14 (cu fonturi și pipetă la gazdă; fără ele 106).
**WPT:** `webcodecs` **14 → 24 / 93**; `font-access` 0 → 4 / 12; `eyedropper` 0 → 2 / 2; niciun fișier nou picat în dosarele încercate.

PREDARE → cyber-universe: a șaptezecea: **`cyber_media`** (`src/vp8_dec.rs` nou — decodorul VP8 întreg; `src/vp8.rs`, `src/vp8_tables.rs`, `src/lib.rs`; `tools/gen_vp8_tables.py`, `tools/proba_vp8_dec.py`; `examples/vp8_dec.rs`, `vp8_filtru.rs`, `vp8_stricate.rs`; `tests/filme.rs`) și **`cyber_pagina`** (`src/fonturi.rs` nou; `src/js/93-fonturi.js`, `93-pipeta.js`, `87-bucati.js`, `87-decodor.js`, `87-codor.js` noi; `src/bridge.rs`, `src/tree.rs`, `src/arbore.rs`, `src/lib.rs`, `src/js/60-cadre.js`, `63-permisiuni.js`, `88-ecran.js`, `90-fereastra.js`, `97-lucratori.js`; `examples/pagina.rs`, `wpt.rs`, `fonturi.rs`; 5 teste noi); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-26`, sesiunea 73). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 244 la `pagina`, 26 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă (recomandat, pentru suită):** fonturile calculatorului (`has_local_fonts`, `local_fonts`, `local_font_file`) și pipeta (`has_eyedropper`, `open_eyedropper`, `close_eyedropper`, apoi `Page::colour_picked`), toate opționale, în `src/tree.rs`; `<video>` cu VP8 prin `cyber_media::vp8_dec`. De citit: „Sesiunea 73” din `navigator/pagina/README.md` și sfârșitul lui `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Cerințele suitei: toate 108.** `queryLocalFonts` (numele citite de noi din fișierele de font: la 703 din 733 de fonturi ca `fc-scan`, restul după altă regulă a lui) și `EyeDropper`, ambele doar când gazda le oferă.
- **Decodorul VP8 întreg** în `cyber_media`: cadre-cheie, intermediare, „golden”, „altref”, cadre ascunse, toate profilele; pe 276 de filme (59 făcute de `libvpx`, 217 de codorul nostru) fiecare cadru arătat e identic la octet cu ffmpeg; peste 40 000 de cadre stricate fără cădere.
- **WebCodecs în pagină:** `EncodedVideoChunk`, `EncodedAudioChunk`, `VideoDecoder` și `VideoEncoder` pentru VP8 (și în workerii dedicați).
- Clean-room: VP8 după **textul** RFC 6386 (codul din anexa 20 nu a fost citit); WebCodecs, Local Font Access, EyeDropper după textele lor (cele două WICG citite în sesiune). Totul în `PROVENIENTA.md` (`pagina/`, `media/`).

## Urmează
- `<video>` cu WebM / VP8 decodat de noi când gazda nu are decodor; `AudioDecoder` / `AudioEncoder` (Opus, FLAC, Vorbis, din `cyber_media`).
- SILK și modul hibrid la decodorul Opus (vorbirea).
- B6, CSS: `revert` în `@keyframes`, `@scope` din foi construite / `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE; acum și decodorul VP8, bun și pentru OS: filmele .webm). Separat, gata de folosit: codorul VP8 + WebM, Opus (codor și decodor), JPEG, FLAC / Vorbis, `@container`, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare, citirea numelor din fonturi.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile și pipeta (`src/tree.rs`).
- **suita-os:** proba e 108 / 108; scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: `webcodecs` era 14 / 93 la începutul sesiunii (sesiunea 70 scrisese 15; aceleași fișiere picate cu ambele programe). Testele WPT cu fonturile calculatorului cer `NotSupportedError` pe un sistem care nu e Mac / Windows / Linux; pe o copie care ne socotește sistem cunoscut trec (informativ).
