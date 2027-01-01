# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-01 09:30 (ora României) · **de:** agentul Navigator, sesiunea 97

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 362, cu rândul și ținta scrise înainte de cod; toate trei țintele atinse, păstrată. Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,2441 → 6,1523 miliarde** de instrucțiuni (**−1,47 %**); pe ceas, în zgomot.

PREDARE → cyber-universe: a nouăzeci și patra: doar **`cyber_js`** — `src/strings.rs` (`split`), `src/vm.rs` (câmpurile `splits`, `split_units`; `split_memo`, `split_keep`, `split_slot`, `split_cost`); un test nou în `tests/eval.rs`. `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-01`, sesiunea 97). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (81 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 97” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **`split` ține minte bucățile (362):** un text tăiat din nou la fel își ia bucățile ținute minte, într-un tablou nou de fiecare dată, cu aceiași pași socotiți; tabelul are 2 048 de locuri, ține texte de cel mult 16 384 de litere și se golește tot când ar trece de ~1 milion (câțiva MB cel mult).
- Pe pagina de probă: `split` 115,1 → 47,2 milioane de instrucțiuni; căutările separatorului 151 393 → 6 966.
- Pe ceas: la fel, în zgomot (am rulat și cu schimbarea oprită, ca martor: aceeași împrăștiere).
- Căutat și lăsat: `replace` pe pagina de probă e aproape numai cu funcție (nu se poate ține minte); `plain_flags` și `Object.defineProperty` dau câștiguri mici (~0,1–0,3 %).

## Urmează
- Viteza, mai departe: colectorul (~8 %: marcarea ~3,9 %, eliberarea obiectelor moarte ~3,3 %), citirea preludiului (~5,6 %), creșterea tabelelor prototipurilor.
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 1 din 1 păstrat). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
