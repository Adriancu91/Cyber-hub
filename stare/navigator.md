# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-31 22:04 (ora României) · **de:** agentul Navigator, sesiunea 95

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 344–351, fiecare cu rândul și ținta scrise înainte de cod; păstrate 344, 345, 348, 349, 351, scoase 346, 347, 350 (ținte ratate). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,4757 → 6,2768 miliarde** de instrucțiuni (**−3,1 %**); pe ceas 1,80–2,14 s → 1,71–1,77 s.

PREDARE → cyber-universe: a nouăzeci și doua: doar **`cyber_js`** — `src/object.rs` (`Closure`: `name`, `home` ca număr, `ctor()` / `is_class_ctor()` citite din șablon), `src/compiler.rs` (`FuncTemplate::ctor`, `class_ctor`), `src/vm.rs` (`native_call`, `finish_class`, `step_frame`, `release_realm` …), `src/builtins.rs` (`iter_direct`); două teste noi în `tests/eval.rs`. `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-31`, sesiunea 95). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merg amândouă); teste: `cargo test --release` (78 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 95” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Funcțiile:** numele dat la rulare (`{ get [k]() {} }`) stă în funcție, fără memorie cerută; felul de constructor se citește din șablonul funcției (obiectul rămâne de 104 octeți). O clasă fără câmpuri nu-și mai face partea rară.
- **Lumile:** pașii iteratorilor motorului din altă lume (tablourile ținute o dată pe pagină, iterate din worker-e / worklet-uri) se fac direct, fără obiectul `{ value, done }` (121 982 → 60); funcțiile motorului din altă lume merg pe drumul scurt al chemării, cu lumea lor pusă pe durata ei. Două teste noi pentru asta.
- **Colectorul:** „e timpul colectorului?” e o singură întrebare la fiecare pas; vine în aceleași momente.
- **Încercat și scos:** 346 (copia lui `{ ...d }` în tabelul gata făcut), 347 (fără tabel pentru `{ ...d, … }`, −0,11 %, sub țintă), 350 (`toLowerCase` / `toUpperCase` pe ASCII, −0,24 %, o țintă ratată).

## Urmează
- Viteza, mai departe: 347 și 350 din nou, cu ținte socotite mai bine; `Object.defineProperty` (tabelele prototipurilor care cresc din 4 în 4, 8, 16 …); colectorul (~8 %).
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 5 din 8 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
