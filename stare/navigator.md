# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-26 04:03 (ora României) · **de:** agentul Navigator, sesiunea 72

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 250–252, pentru **I04** din cerințele suitei (`suita-os/navigator/CERINTE.md`). La toate trei rândul și ținta au fost scrise înainte de cod, toate atinse (`navigator/pagina/PROGRES.md`).
**Proba suitei** (`proba-cerinte.html`): **106 / 108, obligatorii 98 / 98** (era 105 / 108 · 97 / 98): I04 trece. Rămân E05 și F14 (opționale).
**WPT:** `mediacapture-record` **6 → 8 / 21** (cu variante 10 / 21); `mediacapture-fromelement` 4 / 12 și `webaudio` 265 / 306 la fel; niciun fișier nou picat.

PREDARE → cyber-universe: a șaizeci și noua: **`cyber_media`** (`src/opus.rs`, `src/opus_dec.rs`, `src/opus_tables.rs` noi; `src/num.rs`, `src/webm.rs`, `src/lib.rs`; `tools/gen_opus_tables.py`, `proba_opus.py`, `proba_opus_dec.py`, `set_opus.sh`; `examples/opus.rs`, `opus_dec.rs`; `tests/opus.rs`) și **`cyber_pagina`** (`src/sunet.rs`, `src/bridge.rs`, `src/js/94-voce.js`, `src/js/93-marunte.js`; testele `recording_with_sound`, `decoding_opus`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-26`, sesiunea 72). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 239 la `pagina`, 25 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou cerut** (recomandat: `<audio>` / `<video>` cu Opus prin `cyber_media::decode`, ca la FLAC). De citit: „Sesiunea 72” din `navigator/pagina/README.md` și `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Codorul Opus** (RFC 6716, stratul CELT, 20 ms, mono / stereo, 12–510 kbit/s): pe 90 de sunete de probă, la toate cele 9 090 de pachete, decodorul de referință `libopus` ajunge în aceeași stare finală ca noi (citește exact ce am scris); ffmpeg citește .opus și .webm fără eroare.
- **`MediaRecorder` cu sunet:** sunetul Web Audio se înregistrează ca Opus, singur sau lângă filmul unui canvas (`video/webm;codecs=vp8,opus`); un film de probă cu un oscilator de 440 Hz iese cu vârful la 440,1 Hz și tăria exactă.
- **Decodorul Opus** (CELT, toate mărimile de cadru și felurile de stereo): pe 288 de fișiere (198 făcute de `libopus`, 90 de noi), la toate cele 61 527 de pachete aceeași stare ca `libopus`, eșantioanele la cel mult 0,0000114; `decodeAudioData` citește .opus și WebM cu Opus fără gazdă; 20 000 de fișiere stricate fără cădere. Vorbirea SILK (debite mici, „voip”) încă nu: rămâne gazdei.
- **Clean-room (cum a cerut Adrian, DECIZII 25 dec 23:21):** după **textul** RFC: codorul de interval, TOC și pachetele, indexul PVQ, căutarea PVQ. După **codul decodorului din anexa A** (citit ca text al standardului, scris de noi): ordinea câmpurilor CELT, energiile, împărțirea biților, împărțirea benzilor (theta), stereo, Haar / Hadamard, răsucirea, anti-colapsul, post-filtrul, convenția MDCT. Partea codorului din anexă n-a fost urmată (au trecut prin fața ochilor 12 rânduri din `ec_laplace_encode`; nimic luat). Tabelele: generate din anexă de scriptul nostru. Totul în `navigator/media/PROVENIENTA.md`.

## Urmează
- SILK și modul hibrid la decodorul Opus (vorbirea), apoi decodarea VP8 (filmele înregistrate).
- Vectori de mișcare la VP8 (`NEWMV`): filme mai mici când ceva se mișcă (punctul ratat la 249).
- B6, CSS: `revert` în `@keyframes`, `font-width`, `@scope` din foi construite / `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE; acum și Opus: codor și decodor, de folosit și de OS pentru sunetul înregistrării ecranului). Separat, gata de folosit: VP8 + WebM, JPEG, `@container`, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (funcțiile `disk_*` din `src/tree.rs`).
- **suita-os:** cifra probei e mai sus (obligatoriile toate trec); scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou. Întrebarea despre Opus (anexa A) are răspuns: DA (DECIZII 25 dec 23:21), folosit cum scrie acolo.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Testele WebGL și standardul HTML: voie de la centru (25 dec 10:05), doar citire; încă neclonate.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi ies uneori din timp când calculatorul e foarte ocupat; singure trec. Pistele de sunet pe care pagina nu le aude (sunetul unui `<audio>` / `<video>`, al gazdei) ies tăcere în înregistrare.
