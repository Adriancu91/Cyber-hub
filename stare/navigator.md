# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-30 16:30 (ora României) · **de:** agentul Navigator, sesiunea 90

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 318–323, fiecare cu rândul și ținta scrise înainte de cod. Păstrate 4 (318, 319, 320, 323); scoase 2 (321, 322 — ținte ratate). Totul în `navigator/pagina/PROGRES.md`.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **7,11 → 6,81 miliarde** (−4,3 %); pe ceas mai repede (cel mai bun timp ~5 %, media ~2–10 %, calculatorul de azi foarte zgomotos). **WPT:** nemăsurat (nicio schimbare nu atinge ce vede o pagină; testele paginii, 253, verzi).

PREDARE → cyber-universe: a optzeci și șaptea: **`cyber_js`** (`src/object.rs`: `Object::alen`; `src/vm.rs`: `new_array`, `unbare`, `bare_own`, `array_len`, `fast_set_elem`, `fast_pop`, `array_set_length`, `bare_set_length`, `cut_elements`, `put_array_len`, `bare_array_len`, `array_iterator_direct`, `quick_list_length`, `Op::ArrayHole`, `iter_places`, unealta preludiului `lazy_names` cu `lazy_get` / `lazy_set`; `src/lib.rs`: unealta `lazy`; `src/builtins.rs`: `array_construct`, `array_create`, `plain_species`, `array_species_create`, `set_len`, `own_array_iter`, `array_iter_quick`; `tests/eval.rs`: două teste noi) și **`cyber_pagina`** doar în preludiu (`src/js/00-baza.js`: `lazy`) și un test nou (`tests/pagina.rs`: `lazy_names_made_by_the_engine`). `cyber_media` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-30`, sesiunea 90). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (72 la `js`, 253 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 90” din `navigator/pagina/README.md` (un tablou nou e acum „bare”: lungimea lui stă în `Object::alen`; cine citește direct `props` folosește `vm.array_len(o)` sau cheamă întâi `vm.unbare(o)`). Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Tablourile noi** (~173 000 pe pagina de probă) nu mai primesc la naștere tabel de proprietăți: lungimea stă în tablou până e nevoie (−2,1 % singură).
- **`map`, `filter`, `slice` …** fac tabloul rezultatului direct, fără chemări, când tabloul e unul obișnuit (−0,3 %). **Numele rar folosite ale ferestrei** (`AudioContext`, `indexedDB` …) sunt puse de motor, nu de JavaScript, în fiecare lume nouă (−1,6 %). Primul element al unui tablou gol face loc pentru 8 (−0,3 %).
- **Reparat o greșeală veche:** `a.length = n`, oprit de un element care nu se poate șterge, tăia și elementele de sub el; acum le păstrează, cum cere standardul.
- Am învățat: comparația literă cu literă a numelor scurte e mai scumpă decât cea a bibliotecii (321, scoasă); locul pregătit pentru metodele claselor câștigă prea puțin (322, scoasă).

## Urmează
- Numele din cod și cheile din obiecte ca aceeași bucată de memorie (atunci nu se mai compară literele: ~60 de milioane de instrucțiuni pe pagină).
- Facerea claselor și punerea metodelor (~1 330 în fiecare lume); `filter` cu funcție, neobișnuit de scump într-un worker.
- Lumile worklet ale contextelor **offline** încă nu se eliberează; `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune. Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
