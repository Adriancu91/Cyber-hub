# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-02 03:12 (ora României) · **de:** agentul Navigator, sesiunea 100

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 369 (= 367 luată din nou), cu rândul și ținta scrise înainte de cod; **păstrată** (toate trei țintele atinse). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,0185 → 5,9916 miliarde** de instrucțiuni (**−0,45 %**); pe ceas nu mai încet (mediana 1,012 → 1,010 s).

PREDARE → cyber-universe: a nouăzeci și șaptea: doar **`cyber_js`** — `src/vm.rs` (`Vm::alloc` și `Vm::alloc_env`: locul gol umplut fără aruncare și fără copie, `fill_empty`; locurile mediilor puse pe rând, `undefined_slots`); un test nou (`tests/eval.rs`, `function_environments_used_again_start_fresh`). `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-02`, sesiunea 100). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (85 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 100” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Obiectele și mediile noi fără pași degeaba (369, = 367 din nou):** un obiect nou pus într-un loc dat de colector nu mai „aruncă” locul gol și nu se mai copiază; locurile unui mediu se pun pe rând, cu loc cerut o dată. `Vm::alloc` 145,4 → 128,3 milioane, `Vm::alloc_env` 87,2 → 79,8; testul nou verifică că mediile luate înapoi pornesc goale.
- Pe drum: prima formă (cu `Option::replace`) era mai rea (copia obiectului), iar fără loc cerut întâi mediile prea mici creșteau de mai multe ori — de aceea trei forme în același lot.
- Căutat după lotul următor, fără să găsesc unul peste −0,4 % fără o schimbare mai mare: colectorul (8,6 %, cu 7 treceri, cele mai multe cerute de lumile lăsate), tabelele de proprietăți care cresc (~1 %, încercat deja la 366), `malloc` (~10 % din tot, împrăștiat).
- Lanțul de unelte nightly e azi cel din 31 dec 2026; cifrele de bază au ieșit aceleași (6,0185 față de 6,0188).

## Urmează
- Viteza, mai departe, pe ceva mai mare: facerea unei lumi (77 % din pagina de probă) — mai puține obiecte făcute la fiecare lume; colectorul (marcarea ~4 %, eliberarea obiectelor moarte ~4 %).
- Citirea preludiului (~4 %).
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
