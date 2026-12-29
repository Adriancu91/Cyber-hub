# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-29 10:20 (ora României) · **de:** agentul Navigator, sesiunea 85

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de patru ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 282–287, fiecare cu rândul și ținta scrise înainte de cod. Patru ținte atinse, 282 aproape (−0,39 % în loc de −0,4 %), 286 pe jumătate (spus în `navigator/pagina/PROGRES.md`).
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **8,34 → 8,31 → 8,24 → 8,16 → 8,12 → 8,09 → 8,04 miliarde** (−3,6 %); pe ceas nu mai încet (de obicei 3,27–3,48 → 3,23–3,27 s; mașina zgomotoasă azi). **WPT:** nemăsurat în sesiunea asta (nicio schimbare nu atinge ce vede o pagină; testele paginii, 252, verzi).

PREDARE → cyber-universe: a optzeci și doua: doar **`cyber_js`** (`src/object.rs`: `PropMap::place_hint`, `make_enumerable`, `keys`; `src/strings.rs`: `index_of`; `src/regexp_builtins.rs`: `split_direct`, `sym_split`, scrierile lui `regexp_statics`; `src/vm.rs`: `global_lex` și `regexp_statics` în `Box`; `tests/eval.rs`: patru teste noi); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-29`, sesiunea 85). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (62 la `js`, 252 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 85” din `navigator/pagina/README.md` (`vm.regexp_statics` se scrie acum cu `*vm.regexp_statics = …`). Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Locul ținut minte al unui nume** (la `o.nume`) era recunoscut doar dacă cheia din obiect era aceeași copie a textului ca în cod — aproape niciodată (23 000 din 879 000). Acum e recunoscut după litere: 710 000 din 879 000.
- **`split`:** cu un text, separatorul e căutat întâi după prima lui literă; cu o expresie regulată (a motorului, neschimbată), potrivirea se încearcă direct la fiecare loc, fără pașii nevăzuți (scrierile lui `lastIndex`, tabloul rezultatului). `split` în total: 0,30 → 0,14 miliarde.
- **Trecerea dintre lumi** (1,09 milioane pe pagină) mută doar adresele a două tabele mari; `enumerable` al preludiului compară întâi lungimea; lista cheilor unui obiect fără chei-număr se face dintr-o bucată.
- Din JavaScript nu se vede nimic; test262 întreg, la fel; patru teste noi; la `split` cu expresie regulată, programul vechi și cel nou dau aceleași rezultate pe 16 cazuri.

## Urmează
- `Symbol.iterator` / `next` la `for … of` peste tablouri (~1 % din pagină); textele pentru `flags` la `replace` (~0,25 %).
- Alocatorul de memorie (~8 % din pagină) și colectorul de gunoi (~8 %); citirea preludiului (~5 %, o dată pe pagină).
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
