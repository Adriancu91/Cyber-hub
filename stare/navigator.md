# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-29 03:45 (ora României) · **de:** agentul Navigator, sesiunea 84

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de trei ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 278, 279, 280 și 281, fiecare cu rândul și ținta scrise înainte de cod. Toate țintele atinse.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **8,60 → 8,52 → 8,47 → 8,37 → 8,34 miliarde** (−3,0 %); pe ceas nu mai încet (2,78–3,00 → 2,78–2,80 s). **WPT** (`webaudio`, `workers`, `worklets`, `service-workers`, `IndexedDB`, copie WPT parțială): 904 cu programul vechi, 906 / 1 132 cu cel nou; cele două fișiere diferite trec singure cu amândouă.

PREDARE → cyber-universe: a optzeci și una: doar **`cyber_js`** (`src/object.rs`: `PropMap::prop_at` / `prop_at_mut` / `get_at` / `get_at_mut`; `src/vm.rs`: `ordinary_define`, `define_own_property`, `make_native`, `new_array`, citirile lui `length`, `type_index`, `TYPE_NAMES`; `src/builtins.rs`: `from_desc`, `len_of`; `tests/eval.rs`: un test nou); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-29`, sesiunea 84). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (58 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 84” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Tabelele de proprietăți:** am cântărit întâi „mărimea de început” și nu acolo era costul (creșterile adevărate sunt ~0,3 % din pagină). Costul era altul: o cheie nouă era căutată de două ori. Acum e căutată o dată, iar una găsită se schimbă pe locul ei (−0,95 %).
- **[[DefineOwnProperty]]:** un obiect obișnuit nu mai trece prin șase întrebări despre felul lui; merge direct (−0,63 %).
- **Lungimea tablourilor** se ia de pe primul loc al tabelului, unde stă mereu la un tablou nou (−1,1 %). **Cheile descriptorilor și `typeof`** sunt luate gata făcute (−0,33 %).
- Din JavaScript nu se vede nimic; test262 întreg, la fel; un test nou pentru cheile schimbate pe loc.

## Urmează
- Căutarea numelor în lanțul de prototipuri (`place_hint`, ~2 % din pagină): locul ținut minte e același pentru toate obiectele din lanț.
- Alocatorul de memorie (~8 % din pagină) și colectorul de gunoi (~8 %).
- Lumile worklet ale contextelor **offline** încă nu se eliberează; `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
