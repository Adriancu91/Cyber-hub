# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-29 16:10 (ora României) · **de:** agentul Navigator, sesiunea 86

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 288–294, fiecare cu rândul și ținta scrise înainte de cod. Trei ținte atinse întregi (288, 289, 291), 292 la muchie, 290 și 294 pe jumătate, 293 ratată și scoasă (totul spus în `navigator/pagina/PROGRES.md`).
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **8,04 → 7,96 → 7,85 → 7,82 → 7,78 → 7,74 → 7,72 miliarde** (−4,0 %); pe ceas ~4 % mai repede (de obicei ~3,6 → ~3,45 s). **WPT:** nemăsurat în sesiunea asta (nicio schimbare nu atinge ce vede o pagină; testele paginii, 252, verzi).

PREDARE → cyber-universe: a optzeci și treia: doar **`cyber_js`** (`src/vm.rs`: `array_iterator_direct`, `iter_places`, `fast_set_elem`; `src/object.rs`: `PropMap::get_hinted`; `src/builtins.rs`: `array_iter_quick`, `iter_direct`; `src/regexp_builtins.rs`: `build`; `src/collections.rs`: `fill` / `fill_loop`; `tests/eval.rs`: trei teste noi); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-29`, sesiunea 86). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (65 la `js`, 252 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 86” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **`for … of` peste un tablou** (și `[...a]`, destructurarea): când `Symbol.iterator` e încă al motorului, iteratorul se face direct, fără chemare; fiecare pas ia elementul dintr-o privire. Împreună: 0,35 → 0,16 miliarde de instrucțiuni.
- **Scrierea la capătul unui tablou** face aceleași verificări dintr-o privire; **expresiile regulate** gata traduse nu se mai scot una pe alta din tabel (1 039 → 168 traduceri pe pagină); **`new Set(listă)` / `new Map(listă)`** pun elementele direct când `add` / `set` sunt ale motorului.
- Din JavaScript nu se vede nimic; test262 întreg, la fel; trei teste noi (schimbările lui `Symbol.iterator` / `next` / `add` / `set` sunt văzute; 3 000 de expresii regulate diferite rămân corecte).
- Am învățat: sărirea spațiilor nu costă în bucla ei, ci în cele ~955 000 de chemări (una pe cuvânt) — de încercat altfel.

## Urmează
- Alocatorul de memorie (~13 % din pagină, cu eliberările) și colectorul de gunoi (~9 %); facerea obiectelor de bază ale fiecărei lumi (~2,7 %); creșterea tablourilor mici.
- Citirea textului: sărirea spațiilor făcută chiar în `scan`, fără chemare separată.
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
