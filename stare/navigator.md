# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-30 04:24 (ora României) · **de:** agentul Navigator, sesiunea 88

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de două ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 306–312, fiecare cu rândul și ținta scrise înainte de cod. Păstrate 4 (306 și 309 cu țintele atinse întregi; 307 și 308 pe jumătate); scoase 3 (310, 311, 312 — ținte ratate). Totul în `navigator/pagina/PROGRES.md`.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **7,54 → 7,29 miliarde** (−3,4 %); pe ceas **~5 % mai repede** (timpul procesorului, de obicei ~3,29 → ~3,12 s). **WPT:** nemăsurat (nicio schimbare nu atinge ce vede o pagină; testele paginii, 252, verzi).

PREDARE → cyber-universe: a optzeci și cincea: doar **`cyber_js`** (`src/object.rs`: `Marks`, `bit_set`, `trace_object`, `ClosureExtra::name`, câmpul `Object::mark` scos; `src/vm.rs`: `marks`, `mark_stack`, `env_marks`, `drain_marks`, `gc`, `unused_groups`, `Op::SetFnName`, `unbare`, `bare_own`, `nothing_to_take`, câmpul `Env::mark` scos; `src/compiler.rs`: `destructure`; `tests/eval.rs`: un test nou); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-30`, sesiunea 88). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (67 la `js`, 252 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 88” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Colectorul de gunoi** ține semnele într-o hartă de biți (un bit pe obiect și pe mediu), puse când găsește obiectul; la strângere se uită doar la locurile fără semn: −1,3 % instrucțiuni, dar **~7,5 % mai repede pe ceas** (memoria rapidă nu se mai umple cu obiecte deja văzute).
- **Destructurarea** `{ a, b = 1 } = o` cu chei scrise citește ca `o.a`, cu locul ținut minte (−1,1 %); **numele „get x” / „set x”** al metodelor cu nume calculat nu mai desface funcția (−1,0 %).
- Din JavaScript nu se vede nimic (și mesajul „Cannot destructure property 'a' of 'null'” e la fel; un test nou le verifică).
- Am învățat: la colector contează memoria, nu calculul — de 7 ori mai mult pe ceas decât în instrucțiuni.

## Urmează
- Căutarea cheilor care lipsesc (opțiuni nedate, `Object.prototype` la capătul căutării) și facerea tablourilor noi (tabelul pentru `length`, ~500 de instrucțiuni fiecare).
- În preludiu: `lazy` (două funcții pentru fiecare nume) și ștergerea numelor în lumile worker; facerea claselor (două bucăți de memorie fiecare).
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
