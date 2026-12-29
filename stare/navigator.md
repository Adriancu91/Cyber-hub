# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-29 22:35 (ora României) · **de:** agentul Navigator, sesiunea 87

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg de trei ori) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 295–305, fiecare cu rândul și ținta scrise înainte de cod. Păstrate 4 (301, 302, 303 cu țintele atinse întregi; 305 pe jumătate); scoase 7 (296 și 304 ratate; 295, 297–300 — vezi mai jos). Totul în `navigator/pagina/PROGRES.md`.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **7,72 → 7,54 miliarde** (−2,3 %); pe ceas ~2 % mai repede (timpul procesorului, de obicei ~2,49 → ~2,43 s). **WPT:** nemăsurat (nicio schimbare nu atinge ce vede o pagină; testele paginii, 252, verzi).

PREDARE → cyber-universe: a optzeci și patra: doar **`cyber_js`** (`src/vm.rs`: `piece`, `eval_own`, `static_atom`, `make_native_named`, `Op::SetFnName`; `src/value.rs`: `JsStr::hash_of`, `from_slice_hashed`; `src/strings.rs`: `split`; `src/selfhost.rs`; `src/builtins.rs`: `method` cu nume `&'static str`, `method_dyn`; `src/temporal/objects.rs`; `tests/eval.rs`: un test nou); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-29`, sesiunea 87). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (66 la `js`, 252 la `pagina`, verzi; `media` neatins). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 87” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **`split`**: bucățile scurte (≤ 19 litere) se iau dintr-un tabel de 4 096 de texte făcute de curând — preludiul împarte aceleași liste de cuvinte în fiecare lume (−0,66 %).
- **Numele „get x” / „set x”** al metodelor cu nume calculat, fără căutare și din același tabel (−0,57 %); **scriptul pentru `Array.fromAsync`** citit și tradus o dată pe mașină, nu în fiecare lume (−0,87 %); **numele metodelor motorului** găsite după adresă și căutate o dată (−0,31 %).
- Din JavaScript nu se vede nimic; test262 întreg, la fel; un test nou (bucățile lui `split` rămân corecte și cu 20 000 de cuvinte diferite).
- Am învățat: folosirea din nou a memoriei lăsate de colector (medii, tabele de proprietăți, liste de elemente) a scăzut instrucțiunile cu 4 %, dar pagina a mers cu ~6 % **mai încet pe ceas**; scoasă. De acum, o idee despre memorie se judecă și pe ceas.

## Urmează
- Colectorul de gunoi (~9 %): mai puțină muncă la marcare; facerea obiectelor de bază ale fiecărei lumi (`Temporal` ~0,5 %, restul `setup` ~2 %).
- Creșterea tabelelor de proprietăți la `mix` / `defineProperty` în preludiu (~110 000 de măriri); citirea textului (`skip_body`, `skip_trivia`).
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
