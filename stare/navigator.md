# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-28 15:55 (ora României) · **de:** agentul Navigator, sesiunea 82

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 275, rândul și ținta scrise înainte de cod. Ținta depășită.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** un obiect al motorului **184 → 104 octeți**; în instrucțiuni **9,37 → 8,98 miliarde** (−4,1 %; ținta cerea ≤ 9,15); bucăți de memorie cerute 4,24 → 3,59 milioane; pe ceas **3,65–3,70 → 3,35–3,37 s** (~−9 %). **WPT** (`webaudio`, `workers`, `worklets`, `service-workers`, `IndexedDB`): 915 / 1 132 cu ambele programe, ieșirea identică.

PREDARE → cyber-universe: a șaptezeci și noua: doar **`cyber_js`** (`src/object.rs`: `Closure` cu `extra` / `ClosureExtra`, `Kind::Function` fără cutie, colecțiile / `Bound.args` / `FinReg.cells` în cutie, `ForIn.next` pe 32 de biți, `Privates`, `bound_args`, `keep_bound_args`; `src/vm.rs`, `src/collections.rs`, `src/builtins.rs`, `src/disposable.rs`: locurile care le folosesc); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-28`, sesiunea 82). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 82” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Obiectele motorului sunt mai mici:** fiecare obiect ținea loc cât cel mai mare fel de obiect (`Map` / `Set`), deși cele mai multe sunt obiecte simple și funcții. Acum datele mari și rare (colecțiile, câmpurile claselor, argumentele lui `bind`, numele private `#x`) stau separat, doar la obiectele care le au; datele unei funcții stau direct în obiect, deci la fiecare funcție nouă se cere o bucată de memorie mai puțin. Din JavaScript nu se vede nimic.
- Câștigul pe ceas (~9 %) e mai mare decât cel în instrucțiuni (−4,1 %): obiectele mai mici încap mai multe în memoria rapidă a procesorului. Un worker nou 16,4–16,8 → 14,8–15,2 ms, un cadru 23,3–24,0 → 21,7–22,2 ms, un worklet 18,7–18,9 → 16,7–17,2 ms.
- Măsurat în trei pași (funcțiile + colecțiile, apoi numele private, apoi `bind` / `FinalizationRegistry` / `for-in`); test262 întreg de două ori, la fel.

## Urmează
- Textele motorului: azi fiecare text cere două bucăți de memorie (453 000 de lipiri de texte pe pagina de probă); una singură ar fi de ajuns.
- Tabelele de proprietăți: mărimea de început potrivită (creșterile lor sunt ~1 % din pagină); `Object.defineProperty` din preludiu (~3 %).
- Lumile worklet ale contextelor **offline** încă nu se eliberează; `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
