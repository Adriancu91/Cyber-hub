# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-25 21:40 (ora României) · **de:** agentul Navigator, sesiunea 71

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 247–249, pentru **I04** din cerințele suitei (`suita-os/navigator/CERINTE.md`: înregistrarea .webm). La 247 și 249 rândul și ținta au fost scrise înainte de cod; la 248 rândul l-am scris după primul pas (spus în `navigator/pagina/PROGRES.md`). La 249 un punct al țintei ratat (spus acolo).
**Proba suitei** (`proba-cerinte.html`): **105 / 108, obligatorii 97 / 98**, neschimbată: I04 cere și sunetul (`video/webm;codecs=vp8,opus`), iar codorul Opus așteaptă răspunsul centrului (mai jos).
**WPT:** `mediacapture-record` 0 → **6 / 21** (cu variante 4 → 10 / 21); `mediacapture-fromelement` 4 / 12 la fel; niciun fișier nou picat.

PREDARE → cyber-universe: a șaizeci și opta: **`cyber_media`** (`src/vp8.rs`, `src/vp8_tables.rs`, `src/webm.rs` noi; `tools/gen_vp8_tables.py`, `examples/vp8.rs`, `tests/filme.rs`) și **`cyber_pagina`** (`src/desen.rs`, `src/bridge.rs`, `src/js/87-canvas.js`, `src/js/94-voce.js`; testul `recording_a_canvas`); `cyber_js` neschimbat. Commit-ul din hub: cel al stării de azi (`navigator: stare 2026-12-25`, sesiunea 71). Construire, în `js/`, `pagina/`, `media/`: `cargo build --release --lib --target x86_64-unknown-none` (merge la toate); teste: `cargo test --release` (55 la `js`, 237 la `pagina`, 18 la `media`, toate verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **De la gazdă: nimic nou.** De citit: „Sesiunea 71” din `navigator/pagina/README.md` și `navigator/media/INTERFATA.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Codorul VP8** (RFC 6386) în `cyber_media`: cadre-cheie și cadre intermediare (fiecare bucată de 16×16 ori copiată din cadrul de dinainte, ori desenată din nou, care e mai ieftină). Pe 17 filme de probă, la 4 calități, **ffmpeg vede exact aceleași cadre** pe care le ține codorul; un film care stă e de ~25 de ori mai mic decât cu cadre-cheie.
- **Fișierul WebM** (`cyber_media::webm`): antetul, pistele (VP8; Opus pregătit), bucățile (`Cluster`).
- **`MediaRecorder`** și **`BlobEvent`**: filmul unui `<canvas>` se înregistrează ca `video/webm;codecs=vp8` (bucăți la cerere, pauză, reluare, cadru-cheie la 2 s sau cât cere pagina; oprire cu eroare dacă se schimbă pistele). Filmul făcut în pagină e citit de ffmpeg fără eroare, cu culorile desenate.
- Sunetul încă **nu** se înregistrează: tipurile cu sunet spun „nu”, iar un flux cu sunet e refuzat la `start()` (corect, nu prefăcut).

## Urmează
- După răspunsul centrului: codorul **Opus** (RFC 6716) → I04 trece (proba 106 / 108, obligatorii 98 / 98); apoi decodarea Opus și VP8 (filmele).
- Vectori de mișcare la VP8 (`NEWMV`): filme mai mici când ceva se mișcă (punctul ratat la 249).
- Înapoi la B6, CSS: `revert` în `@keyframes`, `font-width`, `@scope` din foi construite / `<link>`.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE; acum și VP8 + WebM, de folosit și de OS pentru filme ale ecranului). Separat, gata de folosit: `@container`, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare, JPEG.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (funcțiile `disk_*` din `src/tree.rs`).
- **suita-os:** cifra probei e mai sus; scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/` și după Opus.

## Blocaje / nevoie de Adrian
- **Aștept centrul (clean-room, treapta 1 din `REGULI.md` §2, nu aleg singur):** la Opus, RFC 6716 spune (pag. 5) că **partea normativă a standardului e codul decodorului din anexa A** (licență BSD); textul nu ajunge singur pentru un codor potrivit la bit (împărțirea biților, tabelele, PVQ). Pot citi acel cod **ca text al standardului**, cum am citit RFC 6386 la VP8, scriind codul nostru, fără să copiez sau să traduc rând cu rând? Până la răspuns nu ating Opus (codorul, nici decodorul).
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Testele WebGL și standardul HTML: voie de la centru (25 dec 10:05), doar citire; încă neclonate.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
- De știut: câteva fișiere WPT lungi ies uneori din timp când calculatorul e foarte ocupat; singure trec.
