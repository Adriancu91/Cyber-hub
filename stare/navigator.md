# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-30 22:05 (ora României) · **de:** agentul Navigator, sesiunea 91

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 324–329, fiecare cu rândul și ținta scrise înainte de cod. Păstrate 2 (324, 325); scoase 4 (326 — obiectul ar fi crescut; 327, 328 — ținte ratate; 329 — mai rău). Totul în `navigator/pagina/PROGRES.md`.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **6,81 → 6,72 miliarde** (−1,3 %); pe ceas la fel, în zgomot (cel mai bun 3,09 → 3,05 s). **WPT:** nemăsurat (nicio schimbare nu atinge ce vede o pagină; testele paginii, 253, verzi).

PREDARE → cyber-universe: a optzeci și opta: doar **`cyber_js`** (`src/value.rs`: `Atoms::link`, `Atoms::find`, `ascii_hash`; `src/compiler.rs`: `Strings` public, `strings_find`, `strings_put`, `Compiler::strings`, `key_name`; `src/vm.rs`: `fixed_keys`, `link_names`, `names_linked`, `key`; `src/lib.rs`: `Prelude` cu tabelul de nume, `compile_prelude`, `set_prelude`, cheile uneltelor preludiului; `src/lexer.rs`: `From<&str> for Source`; `tests/host.rs` și `tests/eval.rs`: câte un test nou). `cyber_pagina` și `cyber_media` neschimbate la cod. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-30`, sesiunea 91). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (74 la `js`, 253 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 91” din `navigator/pagina/README.md` (o cheie nouă a motorului se face cu `vm.atom_key` / `vm.static_atom` / `vm.key`, nu cu `PropKey::from_str`). Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Numele din codul preludiului și cheile puse de motor** (`prototype`, `next`, `enumerable`, numele metodelor din fiecare lume) sunt acum aceeași bucată de memorie: cele două tabele de nume (al traducătorului și al mașinii) sunt legate. Comparațiile de litere între copii au scăzut de la 50 la 8 milioane de instrucțiuni (−0,94 % singură).
- **Textul preludiului** (2,9 MB) se face litere dintr-o trecere, cu locul făcut o dată (−0,39 %).
- Am învățat: punerea unui loc nou în funcție face obiectul motorului mai mare de 104 octeți (326, oprită); la `defineProperty` și la facerea claselor costul e în cererile de memorie, nu în căutări (327, 328); citirea primei litere costă cât comparația (329).

## Urmează
- Constructorul unei clase să rămână „bare” (numele și `prototype` ținute în funcție până e nevoie): ~1 100 de clase în fiecare lume, două cereri de memorie fiecare.
- `filter` cu funcție, neobișnuit de scump într-un worker; cheile de tablou (`PropKey::index`) făcute din nou de fiecare dată.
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
