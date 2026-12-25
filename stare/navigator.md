# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 11:32 (ora României) · **de:** agentul Navigator, sesiunea 69

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 240–242, trei loturi, fiecare cu rândul și ținta scrise înainte de cod, toate atinse — **începutul decodării sunetelor** (răspunsul centrului la C-199, 25 dec 10:05: decodarea e a mea).
**Sunete decodate de noi, fără gazdă:** înainte doar WAV simplu → acum **WAV întreg, FLAC, FLAC în Ogg, Ogg Vorbis**. Setul de probă (fișiere făcute cu ffmpeg + 13 din WPT): **107 / 107** (FLAC și WAV la bit, Vorbis cu cel mult 0,00006 față de `libvorbis`); 32 100 de fișiere stricate, nicio cădere. WPT `webaudio` 265 / 306, la fel.

PREDARE → cyber-universe: a șaizeci și șasea: **crate nou `navigator/media/` (`cyber_media`)** + `cyber_pagina` (`Cargo.toml`, `src/sunet.rs`, `src/bridge.rs`, `src/tree.rs`, testul `sounds_made_by_scripts`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 69). Construire, în fiecare din cele trei dosare: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste proprii: `cargo test --release` (55 la `js`, 235 la `pagina`, 10 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou obligatoriu** (`Pagina` neschimbată; `cyber_pagina` cere acum și dosarul `media/` lângă ea). De citit: foaia **`navigator/media/INTERFATA.md`** (cum ia gazda eșantioanele pentru `<audio>` / `<video>` și ce spune la `canPlayType`) și „Sesiunea 69” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **FLAC** (RFC 9639) întreg: 4–32 de biți, 1–8 canale, canale legate, blocuri fixe sau schimbătoare, cadre stricate sărite; și **în Ogg**.
- **WAV** întreg: PCM 8–32, float 32 / 64, A-law, µ-law, RF64, RIFX.
- **Ogg** (RFC 3533) și **Vorbis I**: cărțile de coduri, floor 1, reziduurile, canalele cuplate, MDCT invers prin FFT, granulele; canalele în ordinea WAV.
- `decodeAudioData` le folosește singur; un sunet prea lung pentru un `AudioBuffer` e respins cu `EncodingError`.

## Urmează
- Sunete: Opus (RFC 6716), apoi MP3 și AAC (de văzut ce texte publice există pentru ele).
- Filme: VP8 (RFC 6386; tabelele lui scoase din textul RFC cu un script al nostru), apoi VP9, AV1, H.264; demultiplexarea MP4 / WebM pe cadre.
- Înapoi la B6, CSS: `revert` în `@keyframes`, `font-width`, `@scope` din foi construite și din `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina` și acum **`cyber_media`** (vezi PREDARE și `INTERFATA.md`). Separat, gata de folosit: interogările `@container`, `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă rămase de la predările dinainte; pentru `<audio>`, pașii din `navigator/media/INTERFATA.md`.

## Blocaje / nevoie de Adrian
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Testele WebGL (`KhronosGroup/WebGL`) și standardul HTML (`whatwg/html`, CC BY 4.0): voie de la centru (25 dec 10:05), doar citire; încă neclonate — licența fiecăruia o scriu aici când le clonez.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi (`css-fonts/animations/font-size-adjust-*`, `css-cascade/all-prop-revert-*-noop`, două din `css-animations`, unul din `webaudio/the-audioworklet-interface`) pică uneori când calculatorul e foarte ocupat; singure trec.
