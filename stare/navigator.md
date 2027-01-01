# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-01 04:02 (ora României) · **de:** agentul Navigator, sesiunea 96

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 352–361, fiecare cu rândul și ținta scrise înainte de cod; păstrate 352, 354, 355, 356, scoase 353, 357, 358, 359, 360, 361 (ținte ratate). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,2757 → 6,2393 miliarde** de instrucțiuni (**−0,58 %**); pe ceas 1,43–1,49 s → 1,46–1,47 s (în zgomot).

PREDARE → cyber-universe: a nouăzeci și treia: doar **`cyber_js`** — `src/compiler.rs` (`object`), `src/vm.rs` (`Op::NewObject`, câmpul `re_stack`), `src/regexp_builtins.rs` (`regexp_create`), `src/builtins.rs` (`plain_desc`), `src/regex_exec.rs` (`M::run`, `run_with`); două teste noi în `tests/eval.rs`. `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-01`, sesiunea 96). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merg amândouă); teste: `cargo test --release` (80 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 96” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Obiectele scrise:** `{ ...d, … }` și `{}` nu mai cer un tabel pe care îl aruncă (352).
- **Expresiile regulate:** un `/…/` își primește `lastIndex = 0` dintr-o dată, fără drumul unei atribuiri (354); lista de întoarceri a motorului de potrivire se păstrează de la un loc încercat la altul (356). Două teste noi.
- **`Object.defineProperty`:** cheile descriptorului (`enumerable`, `get` …) recunoscute după adresă, nu literă cu literă (355).
- **Încercat și scos:** 353 (`toLowerCase` pe ASCII, a doua oară), 357 (listele încercărilor de potrivire), 358 (numele lui `flags`), 359–361 (`split` care ține minte bucățile: până la −1,17 % pe total, dar de fiecare dată o țintă secundară ratată).

## Urmează
- Viteza, mai departe: `split` care ține minte bucățile, din nou, cu ținta socotită pe cifrele de la 361 (`PROGRES.md`); colectorul (~8 %); creșterea tabelelor prototipurilor (~0,3 %).
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 4 din 10 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
