# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-31 16:16 (ora României) · **de:** agentul Navigator, sesiunea 94

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 339–343, fiecare cu rândul și ținta scrise înainte de cod; 339–342 păstrate, 343 scoasă (țintă ratată). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,6775 → 6,4761 miliarde** de instrucțiuni (**−3,0 %**); pe ceas, în zgomot.

PREDARE → cyber-universe: a nouăzeci și una: doar **`cyber_js`** — `src/compiler.rs` (`class_table_sizes`, două câmpuri noi în `Op::MakeClass`), `src/object.rs` (`PropMap::reserve_total`), `src/vm.rs` (`put_method`, `put_field`, `push_literal`); două teste noi în `tests/eval.rs`. `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-31`, sesiunea 94). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merg amândouă); teste: `cargo test --release` (76 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 94” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Clasele:** tabelele prototipului și ale constructorului se fac o dată, de mărimea lor (traducătorul numără metodele), cu un loc în plus pentru `Symbol.toStringTag`.
- **Obiectele scrise:** metodele claselor, getter-ele / setter-ele și câmpurile (`{ a: x }`, `{ [k]: x }`) se pun direct pe obiectul abia făcut, după aceleași reguli ale standardului.
- **Tablourile scrise:** `[a, b]` și `[...xs]` își pun elementele la capăt dintr-o privire (CreateDataPropertyOrThrow: un setter pe `Array.prototype` nu contează; test nou pentru asta).
- **Încercat și scos (343):** rezultatele lui `map` / `filter` / `slice` pe același drum — câștig prea mic.

## Urmează
- Viteza, mai departe: `Object.defineProperty` (descriptorul scris pe loc, ~1 000 de instrucțiuni pe chemare), cererile de memorie ale obiectelor scrise (`NewObject`), colectorul (~8 %).
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 4 din 5 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
