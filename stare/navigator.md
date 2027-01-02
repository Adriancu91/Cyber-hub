# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-02 09:38 (ora României) · **de:** agentul Navigator, sesiunea 101

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg după ultima schimbare a motorului) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 370–372, fiecare cu rândul și ținta scrise înainte de cod; **păstrate 370 și 371**, scoasă 372. Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **5,9918 → 5,7600 miliarde** de instrucțiuni (**−3,87 %**); pe ceas mediana 1,316 → 1,192 s.

PREDARE → cyber-universe: a nouăzeci și opta: **`cyber_js`** — `src/vm.rs` (unealta nouă a preludiului `put`), `src/lib.rs` (`put` între uneltele lui `run_prelude`: 37); un test nou (`tests/host.rs`, `prelude_put_is_define_property`) — și **preludiul din `cyber_pagina`** (`src/js/00-baza.js` și alte 18 fișiere `src/js/*.js`; `oPut` cere `put` din `cyber_js` de azi, deci se copiază împreună). Puntea și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-02`, sesiunea 101). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (86 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 101” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **370 — `put`:** la facerea fiecărei lumi, `idl` punea ~500 de interfețe cu `Object.defineProperty` și un obiect-descriere nou de fiecare dată; acum folosește o unealtă a motorului care face același lucru fără obiect. 182 273 → 70 297 de chemări `defineProperty`; −1,60 %.
- **371 — getter-ele:** în 28 de locuri, descrierea unui getter era copiată degeaba (`{ ...oGetDesc(…), enumerable: true, configurable: true }`); acum se dă direct. −2,31 % (din care ~1,5 % vine din faptul că colectorul trece de 6 ori în loc de 7).
- Verificat și altfel: descrierile tuturor proprietăților interfețelor (14 797, în fereastră și într-un worker) ies identice înainte și după.
- **372 scoasă:** `oPut` și în celelalte 122 de locuri — câștig adevărat (~−0,9 % fără colector), dar colectorul a trecut o dată în plus (+0,62 % în total, ținta ratată).

## Urmează
- Colectorul: pe pagina de probă, numărul trecerilor sare 6 ↔ 7 la ~1 % diferență de obiecte, iar ultima trecere (cu ~700 000 de obiecte vii, lumi lăsate care încă nu pot pleca) costă ~87 milioane; de aflat de ce lumile lăsate rămân vii atât.
- Apoi 372 din nou (`oPut` în restul preludiului).
- Citirea preludiului (~4 %); SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 2 din 3 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
