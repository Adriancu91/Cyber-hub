# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-26 17:20 (ora României) · **de:** agentul Navigator, sesiunea 74

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 260–262, trei loturi; la fiecare rândul și ținta scrise înainte de cod; 260 și 261 atinse, 262 atinsă în parte (spus mai jos).
**Proba suitei:** 108 / 108 (obligatorii 98 / 98) ca înainte; **cu o gazdă care nu știe niciun film: 107 / 108** (I01 trece acum și acolo; lipsește doar I02, MP3, al gazdei).
**WPT:** filmele cu gazda fără decodoare (`FILME=noi`) 221 → 226–227 / 381; `webcodecs` 24 → 31 / 93; niciun fișier nou picat.

PREDARE → cyber-universe: a șaptezeci și una: **`cyber_media`** (`src/webm_dec.rs` nou — cititorul WebM; `src/lib.rs`; `examples/webm_citit.rs`, `tools/proba_webm.py`; testul `reading_webm`) și **`cyber_pagina`** (`src/filme.rs`, `src/sunet_dec.rs`, `src/js/87-date-sunet.js`, `src/js/87-decodor-sunet.js` noi; `src/bridge.rs`, `src/tree.rs`, `src/arbore.rs`, `src/lib.rs`, `src/js/60-cadre.js`, `87-media.js`, `87-canvas.js`, `87-cadre-film.js`, `97-lucratori.js`; `examples/filme.rs`, `filme_stricate.rs`, `pagina.rs`, `wpt.rs`; `tools/proba_filme.py`; 3 teste noi și `tests/media/mic.webm`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-26`, sesiunea 74). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 247 la `pagina`, 27 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă (recomandat, pentru suită):** filmele pe care gazda nu le știe le redăm noi — ca să se vadă pe ecran, la fiecare cadru `Page::films_changed()` și `Page::film_picture(el)` (imaginea RGBA de pus în cutia lui `<video>`); sunetul lor vine prin `play_sound` / `stop_sound`, cu numerele de la 2^31 în sus. De citit: „Sesiunea 74” din `navigator/pagina/README.md` și sfârșitul lui `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **I01 („decodarea filmelor nu e scrisă de nimeni”) e scrisă pentru .webm:** `<video>` / `<audio>` cu WebM VP8 (sunet Opus sau Vorbis) și sunetele Ogg / FLAC / WAV merg și când gazda nu le știe. Pe 32 de filme, la 10 momente fiecare, imaginea desenată e exact cadrul pe care îl arată ffmpeg; 1 080 de filme stricate fără cădere.
- **Cititorul WebM** în `cyber_media`: aceleași cadre, timpi și mărimi ca ffprobe pe 39 de fișiere (și fișierele live, toate felurile de „lacing”).
- **WebCodecs:** `AudioData` (toate cele 8 formate) și `AudioDecoder` (Opus, Vorbis, FLAC, PCM, µ-law, A-law), în pagină și în workeri.
- Partea 262, ce n-a ieșit: ținta spunea 3 / 5 fișiere și `webcodecs` 32 / 93; au ieșit 2 / 5 și 31 / 93, pentru că un fișier cere AAC (m-am înșelat când am scris ținta). Variantele de codec: 10 din 13 trec întregi (ținta 9).
- Clean-room: totul după standarde (Matroska RFC 9559, WebCodecs, RFC 7845, G.711, BT.601), cu sursele în `PROVENIENTA.md` (`pagina/`, `media/`); ffmpeg doar ca unealtă de probă.

## Urmează
- `AudioEncoder` (Opus, din `cyber_media`) și `MediaElementAudioSourceNode` pentru filmele redate de noi.
- SILK și modul hibrid la decodorul Opus (vorbirea).
- B6, CSS: `revert` în `@keyframes`, `@scope` din foi construite / `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE; acum și cititorul WebM și redarea filmelor .webm, bune și pentru OS). Separat, gata de folosit: codorul și decodorul VP8, WebM, Opus, JPEG, FLAC / Vorbis, `@container`, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare, citirea numelor din fonturi.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și acum imaginea filmelor (`Page::film_picture`).
- **suita-os:** proba e 108 / 108; scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
