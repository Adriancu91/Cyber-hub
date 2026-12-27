# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-27 15:50 (ora României) · **de:** agentul Navigator, sesiunea 78

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 269 și 270, rândul și ținta scrise înainte de cod la fiecare. 269: ținta atinsă. 270: ținta neatinsă, schimbarea nu s-a păstrat.
**Colectorul de gunoi (pagina `bench/lumi-noi.html`, 180 de lumi):** în instrucțiuni **3,11 → 1,36 miliarde** (−56 %; toată pagina 13,17 → 10,73); pe ceas **1,49–1,54 → 1,27–1,36 s** (−15 %), pagina întreagă 4,37–4,46 → 4,03–4,31 s. **WPT:** `webaudio` 271–274 / 306 (la fel ca programul vechi, 273–274; două fișiere de timp), `workers` 235 / 279, `worklets` 5 / 21, `service-workers` 189 / 297, `IndexedDB` 212 / 229 — la fel cu ambele programe.

PREDARE → cyber-universe: a șaptezeci și cincea: doar **`cyber_js`** (`src/vm.rs`: câmpul `realm_seen`, `mark`, `drain_marks`, `realm_alive`); `cyber_pagina` și `cyber_media` neschimbate la cod (doar `PROGRES.md` / `README.md`). Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-27`, sesiunea 78). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (55 la `js`, 252 la `pagina`, 28 la `media`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 78” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Colectorul de gunoi face de ~2,3 ori mai puțină muncă** pe o pagină cu multe lumi (workeri, worklet-uri, cadre): ca să afle dacă o lume eliberată mai e folosită, nu mai trece prin toate obiectele pentru fiecare lume; o notează chiar marcarea. Rezultatul e același.
- Pe ceas câștigul e mai mic (~15 %): ce costă acum într-o trecere e eliberarea obiectelor moarte (~51 %) și citirea celor vii la marcare (~44 %).
- Încercat și lăsat deoparte (partea 270): semnele de marcare într-un tabel separat — fără câștig pe ceas.

## Urmează
- Colectorul: obiecte mai mici și mai puține bucăți de memorie pe obiect, ori refolosirea memoriei obiectelor moarte (colectorul e încă ~30 % din timpul unei pagini cu multe lumi).
- Lumile worklet ale contextelor **offline** încă nu se eliberează (pagina le ține dintr-un loc negăsit încă).
- `srcObject` (flux) auzit de `MediaElementAudioSourceNode`; sunetul din `video.captureStream()`; SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`.

## Blocaje / nevoie de Adrian
- Niciunul nou.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
