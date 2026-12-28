# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-28 22:25 (ora României) · **de:** agentul Navigator, sesiunea 83

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 276 și 277, fiecare cu rândul și ținta scrise înainte de cod. Ambele ținte depășite.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **8,98 → 8,69 → 8,60 miliarde** (−4,2 %; țintele cereau ≤ 8,85, apoi ≤ 8,65); bucăți de memorie cerute 3,59 → 3,10 milioane; pe ceas, după partea 276, 3,21–3,35 → 3,09–3,14 s. **WPT** (`webaudio`, `workers`, `worklets`, `service-workers`, `IndexedDB`, pe o copie WPT parțială): 906 / 1 132 cu programul vechi și cu cel nou; fișierele care au ieșit diferit ies la fel rulate singure.

PREDARE → cyber-universe: a optzecea: doar **`cyber_js`** (`src/value.rs`: textele scurte în cap — `StrData`, `Body::Inline` / `Body::Heap`, `JsStr::from_slice`; `src/object.rs`: `PropIndex`, `PropMap::stamp`; `src/vm.rs`: `desc_base`; `src/builtins.rs`: `plain_desc`, `desc_key`; `src/strings.rs`, `src/regexp_builtins.rs`, `src/json.rs`, `src/compiler.rs`: `from_slice` în loc de copii); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-28`, sesiunea 83). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (57 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 83” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Textele motorului:** un text cu cel mult 19 litere (cele mai multe, ~92 % pe pagina de probă) e acum o singură bucată de memorie: literele stau chiar în capul lui. Înainte, fiecare text cerea două bucăți. Pe pagina de probă: 0,49 milioane de bucăți de memorie cerute mai puțin, −3,3 % instrucțiuni, ~4 % mai repede pe ceas.
- Prima încercare a fost mai rea (9,04 miliarde): compararea a două texte devenise scumpă; am refăcut capul textului ca lungimea și suma de control să stea mereu în același loc.
- **`Object.defineProperty`** (preludiul îl cheamă de ~190 000 de ori pe pagina de probă): motorul ține minte că `Object.prototype` nu are cheile unui descriptor până când i se pune o cheie nouă; −1,0 % instrucțiuni. Un test nou verifică exact cazul în care cineva îi pune o astfel de cheie.
- Din JavaScript nu se vede nimic; test262 întreg, la fel, după fiecare lot.

## Urmează
- Tabelele de proprietăți: creșterile lor (~1,3 % din pagină, 240 000 de măriri); mărimea de început potrivită.
- Restul lui `Object.defineProperty` (încă 2,6 %): drumul prin [[DefineOwnProperty]].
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
