# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-27 10:06 (ora României) · **de:** agentul Navigator, sesiunea 77

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 268, un lot, rândul și ținta scrise înainte de cod; ținta atinsă, afară de un punct spus în `navigator/pagina/PROGRES.md` (cadrele făcute după mulți workeri, în aceeași pagină).
**Viteza (măsurată azi cu programul vechi și cu cel nou, pe rând):** un worker nou **34 → 21–22 ms**, un worklet nou **34 → 21 ms**, un cadru neschimbat (26,8 ms); fișierul WPT `…from-context-with-different-rate`, singur, **10,3–10,9 → 7,7–8,1 s**. **WPT:** `webaudio` 273 / 306, `workers` 233 / 279, `service-workers` 186 / 297 și celelalte la fel; niciun fișier nou picat.

PREDARE → cyber-universe: a șaptezeci și patra: **`cyber_pagina`** (doar preludiul: `src/js/00-baza.js`, `29-inceput.js`, `30-elemente.js`, `40-documente.js`, `88-ecran.js`, `90-fereastra.js`, `97-lucratori.js`; testul nou `worker_globals_only_their_own`; `bench/lumi-noi.html`); `cyber_js` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-27`, sesiunea 77). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 77” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Workerii și worklet-urile noi pornesc de ~1,6 ori mai repede:** într-o lume de worker preludiul nu mai face ce un worker nu arată niciodată (proprietățile elementelor HTML, ale documentului și ale ferestrei), iar tabelele la fel în toate lumile se fac o dată pe pagină.
- Globalul unui worker are aceleași nume ca înainte (verificat la octet, cu ambele programe).
- Fișierul WPT cu ~220 de worklet-uri trece acum mult sub limita de 20 s (singur, ~8 s).

## Urmează
- **Colectorul de gunoi:** o trecere costă 30–200 ms pe o pagină cu multe lumi (~200 000–700 000 de obiecte vii); acum e cea mai mare parte din timpul unei lumi noi. De făcut mai repede (în `cyber_js`).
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
