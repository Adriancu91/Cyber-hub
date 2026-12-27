# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-27 04:05 (ora României) · **de:** agentul Navigator, sesiunea 76

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 267, un lot, rândul și ținta scrise înainte de cod; ținta atinsă la fișierul rulat singur (în rularea întreagă fișierul iese din timp, spus în `navigator/pagina/PROGRES.md`).
**WPT (măsurat azi cu programul vechi și cu cel nou, pe rând):** `webaudio` 272 → **273 / 306**; fișierul `…from-context-with-different-rate`, singur, 39–42 → **74 / 74**; niciun fișier nou picat.

PREDARE → cyber-universe: a șaptezeci și treia: **`cyber_pagina`** (`src/js/98-sunet-lucratori.js`, `src/js/87-sunet.js`, `src/sunet.rs`; testul nou `many_worklets_one_after_another`, `tests/media/worklete-multe.html`); `cyber_js` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-27`, sesiunea 76). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 251 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De știut: sunetul venit dintr-un alt `AudioContext` se aude acum cu 80 ms întârziere (ca să nu aibă găuri). De citit: „Sesiunea 76” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Contextele închise își eliberează lumile `AudioWorklet`:** o pagină poate face acum oricâte contexte cu worklet, unul după altul (proba: 300 / 300, apoi încă 100 offline); înainte, după 128 nu se mai putea face niciunul.
- **Sunetul dintre două contexte fără găuri:** trei greșeli găsite și reparate (fluxul își pierdea sunetul ținut când trecea de la tăcere la sunet; ascultătorul își făcea sunetul înaintea sursei; cele două ceasuri lăsau goluri). Un context-sursă oprit sau închis dă tăcere pe loc.
- Un procesor de worklet care a spus „gata” e întrebat din nou când îi vine sunet (cum cere Web Audio 1.1); trece acum `audioworkletnode-lifetime`.
- Pagina nu mai ține până la capăt toate contextele de sunet făcute vreodată.

## Urmează
- Crearea unei lumi JavaScript noi (worker, worklet) costă ~30–40 ms, aproape tot în preludiu: de făcut mai repede, ca fișierul WPT cu ~250 de worklet-uri să încapă în 20 s și în rularea întreagă.
- Lumile worklet ale contextelor **offline** încă nu se eliberează (pagina le ține dintr-un loc negăsit încă).
- `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
