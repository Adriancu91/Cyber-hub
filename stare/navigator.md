# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-27 21:45 (ora României) · **de:** agentul Navigator, sesiunea 79

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 271 și 272, rândul și ținta scrise înainte de cod la fiecare. 271: ținta neatinsă, schimbarea nu s-a păstrat. 272: ținta atinsă.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **10,73 → 10,09 miliarde** (−5,9 %); pe ceas **4,34–4,43 → 4,04–4,09 s** (−7 %); un worklet / worker / cadru nou ~5–8 % mai repede. Eliberări de memorie 6,73 → 5,04 milioane. **WPT:** `webaudio` 273 → 274 / 306 (un fișier de timp), `workers` 235 / 279, `worklets` 5 / 21, `service-workers` 189 / 297, `IndexedDB` 213 / 229 — la fel cu ambele programe.

PREDARE → cyber-universe: a șaptezeci și șasea: doar **`cyber_js`** (`src/value.rs`: `Atoms`; `src/vm.rs`: câmpul `atoms`, `atom`, `atom_key`; puțin în `src/builtins.rs`, `src/promise.rs`, `src/proxy.rs`, `src/temporal/objects.rs`); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-27`, sesiunea 79). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 79” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Textele fixe ale motorului se fac o singură dată:** numele fiecărei funcții native, rezultatul fiecărui `typeof`, cheile descriptorilor și altele nu se mai copiază la fiecare folosire (pe pagina de probă 0,91 milioane de texte noi → 0,059 milioane). Rezultatul e același; pagina cu multe lumi e ~7 % mai repede.
- Încercat și lăsat deoparte (partea 271): obiectele moarte eliberate câte puțin, la fiecare obiect nou — aceeași muncă, dar mai încet pe ceas.

## Urmează
- Funcțiile obișnuite își fac obiectul `prototype` chiar la naștere (multe din cele ~700 000 de funcții făcute pe pagina de probă); făcut doar la nevoie ar scuti mult — de cântărit cu grijă, cere ordinea proprietăților neschimbată.
- Colectorul: obiecte mai mici, mai puține bucăți de memorie pe obiect (colectorul e încă ~12 % din instrucțiunile paginii cu multe lumi).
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
