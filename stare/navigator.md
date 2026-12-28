# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-28 03:50 (ora României) · **de:** agentul Navigator, sesiunea 80

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 273, rândul și ținta scrise înainte de cod. Ținta atinsă.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **10,09 → 9,82 miliarde** (−2,7 %); colectorul 1,19 → 0,95 miliarde (−20 %); pe ceas (mașină zgomotoasă azi) **4,51–5,91 → 4,29–4,83 s**; un worker nou 24,7–35,3 → 19,1–20,0 ms. **WPT:** `webaudio` 274 / 306, `workers` 233 / 279, `worklets` 5 / 21, `service-workers` 186 / 297, `IndexedDB` 212 / 229 — la fel cu ambele programe, aceleași fișiere picate.

PREDARE → cyber-universe: a șaptezeci și șaptea: doar **`cyber_js`** (`src/vm.rs`: `make_closure`, `fill_proto`, `lazy_proto` și locurile care îl cheamă); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-28`, sesiunea 80). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 80” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Obiectul `prototype` al funcțiilor se face abia când e citit:** fiecare funcție obișnuită își făcea la naștere un obiect `prototype`, deși cele mai multe nu sunt folosite niciodată cu `new` (pe pagina de probă, 358 000 de obiecte nefolosite). Acum locul lui se pune la naștere, iar obiectul se face la prima citire; din JavaScript totul se vede la fel.
- Probă de siguranță: o capcană pusă pentru o vreme în cod a arătat 10 locuri scăpate (la `Object.defineProperty`, `Object.seal`, `Proxy`), reparate; apoi test262 întreg, testele paginii și cinci dosare WPT au trecut fără niciun loc scăpat.

## Urmează
- La fel pentru `length` și `name` ale funcțiilor (cântărit azi: încă ~5 % din instrucțiunile paginii cu multe lumi), dar cere mai multă grijă: aceste chei sunt citite des.
- Colectorul: obiecte mai mici, mai puține bucăți de memorie pe obiect.
- Lumile worklet ale contextelor **offline** încă nu se eliberează; `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
