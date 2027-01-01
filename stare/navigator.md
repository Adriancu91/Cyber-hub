# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-01 21:45 (ora României) · **de:** agentul Navigator, sesiunea 99

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 366, 367, 368, fiecare cu rândul și ținta scrise înainte de cod; **368 păstrată** (ambele ținte atinse), 366 și 367 scoase (câte o țintă ratată). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,0283 → 6,0188 miliarde** de instrucțiuni (**−0,16 %**); pe ceas, în zgomot.

PREDARE → cyber-universe: a nouăzeci și șasea: doar **`cyber_js`** — `src/vm.rs` (`run_simple`, `Op::PushEnv`: locurile mediului luat din nou puse pe rând); un test nou (`tests/eval.rs`, `block_environments_used_again_start_fresh`). `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-01`, sesiunea 99). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (84 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 99” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Blocurile cu nume proprii (368):** la intrarea într-un bloc cu `let` / `const`, locurile mediului luat din nou se pun cu `undefined` pe rând, fără copii; testul nou verifică că pornesc goale și că zona moartă rămâne.
- **Încercat și scos (366):** tabelele de proprietăți să crească în pași mai mari: cea mai bună din cinci forme −0,28 %, sub ținta de −0,4 %.
- **Încercat și scos (367):** obiectele și mediile noi fără pașii degeaba: câștig adevărat, **−0,49 %**, dar ținta pentru medii (≤ 72 milioane) ratată (79,5), fiindcă am socotit-o greșit. De luat din nou, cu ținta socotită pe cifrele din `PROGRES.md`.
- Aflat pe drum: `callgrind` dă aceeași cifră la două rulări ale aceluiași program (diferență 0,0002 %).

## Urmează
- **367 din nou** (−0,49 %), cu ținte socotite pe cifrele de azi.
- Viteza, mai departe: colectorul (~8,5 %: marcarea ~4 %, eliberarea obiectelor moarte ~3,3 %), schimbarea lumii la chemările funcțiilor motorului din altă lume (~0,6 %), citirea preludiului (~4 %).
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 1 din 3 păstrat). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
