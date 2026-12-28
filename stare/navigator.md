# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-28 10:15 (ora României) · **de:** agentul Navigator, sesiunea 81

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: partea 274, rândul și ținta scrise înainte de cod. Ținta depășită.
**Pagina cu multe lumi (`bench/lumi-noi.html`):** în instrucțiuni **9,82 → 9,37 miliarde** (−4,6 %; ținta cerea ≤ 9,55); colectorul 0,98 → 0,85 miliarde (−13 %); pe ceas **4,30–4,40 → 4,16–4,23 s**. **WPT:** `webaudio` 273 / 306, `workers` 235 / 279, `worklets` 5 / 21, `service-workers` 189 / 297, `IndexedDB` 212 / 229 — la fel cu ambele programe (două fișiere de timp din `webaudio` schimbă locul; singure trec cu amândouă).

PREDARE → cyber-universe: a șaptezeci și opta: doar **`cyber_js`** (`src/object.rs`: `Object::bare`, `born_key`; `src/vm.rs`: `make_closure`, `unbare`, `bare_own`, `unbare_for` și locurile care le cheamă); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-28`, sesiunea 81). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 81” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Proprietățile pe care orice funcție le are la naștere** (`length`, `name`, la cele nestricte `arguments` / `caller`, locul lui `prototype`) nu se mai pun în tabelul funcției decât când e nevoie: citirea lor răspunde din șablonul funcției; schimbarea uneia, lista cheilor sau citirea lui `prototype` le pun întâi la locul lor, în față. Din JavaScript totul se vede la fel.
- Probă de siguranță: o capcană pusă pentru o vreme în cod a arătat 3 locuri scăpate (unul era o greșeală adevărată: citirea rapidă a unui getter ar fi aruncat la `arguments` al unei funcții nestricte), reparate; apoi test262 întreg, testele paginii și cinci dosare WPT au trecut fără nicio oprire.

## Urmează
- Colectorul: obiecte mai mici, mai puține bucăți de memorie pe obiect (memoria cerută și dată înapoi e acum ~14 % din instrucțiunile paginii cu multe lumi).
- `Object.defineProperty` din preludiu (citirea descriptorului: ~3 % din pagină), căutarea în tabelele mici de proprietăți (~4 %).
- Lumile worklet ale contextelor **offline** încă nu se eliberează; `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
