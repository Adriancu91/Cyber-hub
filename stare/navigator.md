# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-26 22:15 (ora României) · **de:** agentul Navigator, sesiunea 75

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 263–266, patru loturi, toate cu ținta atinsă (la 264 rândul l-am scris după prima rulare, din greșeală; spus în `PROGRES.md`).
**WPT (măsurat azi cu programul vechi și cu cel nou, pe rând):** `webcodecs` 33 → **36 / 93**; `webaudio` 269 → **272 / 306**; niciun fișier nou picat (nici cu gazda fără filme).

PREDARE → cyber-universe: a șaptezeci și doua: **`cyber_pagina`** (`src/js/87-codor-sunet.js` nou; `src/sunet_dec.rs`, `src/sunet.rs`, `src/filme.rs`, `src/bridge.rs`, `src/js/87-sunet.js`, `87-media.js`, `87-decodor-sunet.js`, `87-date-sunet.js`, `97-lucratori.js`; 3 teste noi) și **`cyber_media`** (`src/opus.rs`; `examples/opus.rs`, `tools/proba_opus.py`; 1 test nou); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-26`, sesiunea 75). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 250 la `pagina`, 28 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De știut: cât un `<audio>` / `<video>` e auzit de un `MediaElementAudioSourceNode`, `media_state` îi vine cu `volume = 0` (sunetul lui trece prin graful Web Audio și iese prin `play_sound` al contextului). De citit: „Sesiunea 75” din `navigator/pagina/README.md` și sfârșitul lui `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **`AudioEncoder`** (WebCodecs): Opus din codorul nostru (orice rată 3–384 kHz, mono / stereo, cadre de 2,5 până la 120 ms, debit fix sau variabil, DTX) și PCM / G.711; trece WPT `audio-encoder`, `-config`, `-aac-description` (84 / 85 teste mici; rămâne AAC). `AudioDecoder` dă acum sunetul ca Chromium (`f32` întrețesut, fără întârzierea de la început).
- **`MediaElementAudioSourceNode` aude cu adevărat** `<audio>` / `<video>`: sunetul intră în Web Audio, întreg și în ordine, cu tăria elementului (înainte: tăcere). Trec WPT `cors-check` și `…ToScriptProcessorTest`.
- **Codorul Opus** din `cyber_media` face și cadre de 2,5 / 5 / 10 ms; pe 4 × 90 de sunete, decodorul de referință `libopus` ajunge la fiecare pachet în aceeași stare ca noi (am găsit și reparat două greșeli la 2,5 ms). Transformata lui e acum rapidă.
- **Sunetul dintre două `AudioContext`** (și la rate diferite) se aude; înainte, tăcere. WPT: 0 → 41–42 / 74 teste mici în fișierul lui.
- Clean-room: totul după standarde (WebCodecs și registrul lui, Web Audio 1.1, RFC 6716 / 7845, G.711), sursele în `PROVENIENTA.md`; `libopus` și ffmpeg doar ca unelte de probă.

## Urmează
- Lumile `AudioWorklet` ale contextelor închise să se elibereze (acum, după ~20 de contexte cu worklet nu se mai pot face altele).
- `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()` pentru `MediaRecorder`.
- SILK la Opus (vorbirea); B6, CSS: `revert` în `@keyframes`, `@scope` din foi construite.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul Opus (acum cu toate mărimile de cadru CELT) și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
