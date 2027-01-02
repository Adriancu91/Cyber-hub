# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-02 15:40 (ora României) · **de:** agentul Navigator, sesiunea 102

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg după ultima schimbare a motorului) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 373 și 374, fiecare cu rândul și ținta scrise înainte de cod; **păstrate amândouă**. Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **5,7599 → 5,5720 miliarde** de instrucțiuni (**−3,26 %**); pe ceas mediana **0,995 → 0,778 s**.

PREDARE → cyber-universe: a nouăzeci și noua: **`cyber_js`** — `src/vm.rs` (colectorul încearcă în trecere grupurile documentelor închise; unealta preludiului `groups`; `realms_in_use`), `src/lib.rs` (`Host::dead_groups`, cu formă implicită; `Engine::realms_in_use`; 38 de unelte ale preludiului) — și **`cyber_pagina`**: puntea (`src/bridge.rs`, `src/unused.rs`: `dead_groups` / `closed_groups`), preludiul (`src/js/20-noduri.js`, `src/js/60-cadre.js` și alte 40 de fișiere `src/js/*.js`, `oPut`), un test nou (`tests/pagina.rs`, `closed_frames_go_at_once_unless_held`); se copiază împreună. `cyber_media` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-02`, sesiunea 102). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (86 la `js`, 261 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut** (`Host::dead_groups` are formă implicită). De citit: „Sesiunea 102” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Aflat de ce rămâneau vii lumile lăsate:** fiecare lume închisă (worklet, worker, iframe) era ținută de documentul ei, păstrat în tabelul de învelișuri al paginii până la curățenia de după 16 ferestre închise (care vine doar între sarcini); iframe-urile scoase erau ținute și de elementul lor.
- **373:** colectorul întreabă gazda ce noduri au documentele închise și, dacă nu le mai ține nimeni, le lasă să plece cu lumea lor chiar în trecerea aceea. Acum o trecere marchează ~32 000 – 50 000 de obiecte (erau până la ~421 000). −2,48 %; pe ceas −18 %.
- **374 (= 372 luată din nou):** `oPut` în încă 113 locuri ale preludiului; acum câștigul se vede: −0,81 %. Descrierile proprietăților (fereastră și worker) ies la fel.
- Verificat: un document închis ținut de un script, sau doar un nod al lui, rămâne același obiect, cu ce i s-a pus.

## Urmează
- Pagina de probă are acum profilul plat (nimic peste 11 %); de căutat următoarea bucată mare (citirea preludiului ~4 %, cererile de memorie ~8 %).
- Un ceas rămas al unui worker închis mai ține o lume până sună (mic); SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 2 din 2 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
