# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-30 10:20 (ora României) · **de:** agentul Navigator, sesiunea 89

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 313–317, fiecare cu rândul și ținta scrise înainte de cod. Păstrate 4 (313, 315, 316, 317); scoasă 1 (314 — țintă ratată). Totul în `navigator/pagina/PROGRES.md`.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **7,29 → 7,11 miliarde** (−2,4 %); pe ceas ~2 % mai repede (media 3,89 → 3,80 s, de 12 ori pe rând; calculatorul de azi e mai zgomotos). **WPT:** nemăsurat (nicio schimbare nu atinge ce vede o pagină; testele paginii, 252, verzi).

PREDARE → cyber-universe: a optzeci și șasea: doar **`cyber_js`** (`src/regexp_builtins.rs`: `replace_direct`, `plain_flags`, `sym_replace`, `sym_match`; `src/vm.rs`: `flag_places`, `make_native_named`, `unbare`, `bare_own`, `maker_name`; `src/object.rs`: `Kind::Native` cu `name` / `length`, `Coll::reserve`; `src/builtins.rs`: `%ThrowTypeError%`, `own_array_iter`; `src/lexer.rs`: `skip_body`, `word_wants_operand`; `src/collections.rs`: `fill_loop`; `src/hashindex.rs`: `HashIndex::reserve`; `src/value.rs`: comentariul lui `from_slice` mutat la locul lui — **RO67-1 făcut**; `tests/eval.rs`: trei teste noi). `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-30`, sesiunea 89). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (70 la `js`, 252 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 89” din `navigator/pagina/README.md` (o funcție a motorului e acum „bare”: cine îi schimbă direct tabelul cheamă întâi `vm.unbare(f)`). Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **`s.replace(/…/, …)`** cu o expresie a motorului, neschimbată: potrivirile găsite direct, fără tablourile de rezultat (−37 % la `replace`).
- **Funcțiile motorului** (~890 în fiecare lume) nu mai primesc la naștere tabel pentru `length` și `name`; îl primesc doar dacă cineva le schimbă (−0,6 % pe pagină).
- **Citirea preludiului** sare corpurile funcțiilor mai repede; **`new Set(tablou)`** ia elementele dintr-o privire, cu locul pregătit.
- **Reparat o cădere:** `replace` / `match` cu un `flags` schimbat (buclă fără sfârșit cerută de standard) umpleau memoria calculatorului; acum motorul se oprește curat, cu „memorie depășită”.
- Am învățat: un tablou nou sau o funcție nouă costă cererea de memorie pentru tabel, nu drumul până la ea (partea 314, scoasă).

## Urmează
- Tablourile noi fără tabel pentru `length` (ca funcțiile de azi): ~173 000 pe pagină, o bucată de memorie fiecare.
- În preludiu: `lazy` (două funcții pentru fiecare nume) și ștergerea numelor în lumile worker; facerea claselor.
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
