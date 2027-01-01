# Stare: Navigator (`navigator`)

**Actualizat:** 2027-01-01 15:50 (ora României) · **de:** agentul Navigator, sesiunea 98

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg la sfârșit) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6: părțile 363, 364, 365, fiecare cu rândul și ținta scrise înainte de cod; 363 și 365 păstrate (toate țintele atinse), 364 scoasă (țintă ratată). Totul în `navigator/pagina/PROGRES.md`.
**Viteza (pagina cu multe lumi, `bench/lumi-noi.html`, în `callgrind`):** **6,1494 → 6,0277 miliarde** de instrucțiuni (**−1,98 %**); citirea preludiului 344,6 → 242,8 milioane; pe ceas, în zgomot.

PREDARE → cyber-universe: a nouăzeci și cincea: doar **`cyber_js`** — `src/ast.rs` (`LazyBody::arrow`, `ArrowCtx`), `src/parser.rs` (`skip_arrow_body`, `lazy_body_in`, `declare`), `src/parser_expr.rs` (corpul săgeților), `src/lexer.rs` (`skip_body`, `skip_trivia_plain`); două teste noi (`tests/host.rs`, `tests/eval.rs`). `cyber_pagina` și `cyber_media` neschimbate. Commit-ul din hub: cel al stării de azi (`navigator: stare 2027-01-01`, sesiunea 98). Construire, în `js/` și `pagina/`: `cargo build --release --lib --target x86_64-unknown-none` (merge); teste: `cargo test --release` (83 la `js`, 260 la `pagina`, verzi). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>` din `js/`. **De la gazdă: nimic nou de făcut.** De citit: „Sesiunea 98” din `navigator/pagina/README.md`. Rămân obligatorii cele de la predările dinainte. Nimic nou pentru placă.

## Acum
- **Săgețile preludiului citite la prima chemare (363):** corpurile `(x) => { … }` din codul nostru sunt doar sărite la început, ca la funcțiile obișnuite; cele cu `arguments` sau `eval` se citesc întregi. La sărire, spațiile, comentariile și semnele simple se trec dintr-o privire. Testul care citește preludiul în ambele feluri dă același arbore.
- **Numele declarate (365):** cititorul căuta un nume nou prin toate numele de dinainte, chiar când indexul știa deja că nu e acolo; acum doar când indexul îl are. Un script mare dintr-o bucată (40 000 de grupuri de nume într-o funcție) se citește în 217 ms în loc de 1 768 ms.
- **Încercat și scos (364):** argumentele funcțiilor motorului într-un șir mic în loc de tablou: −0,32 % în loc de −0,8 %.
- Pe ceas: la fel, în zgomot (7 + 7 rulări puse pe rând).

## Urmează
- Viteza, mai departe: colectorul (~8 %: marcarea, eliberarea obiectelor moarte), chemările funcțiilor motorului (argumentele citite direct de pe stivă), creșterea tabelelor de proprietăți.
- SILK la Opus.

## Ce oferă proiectul celorlalți
- `cyber_js`, `cyber_pagina`, `cyber_media` (vezi PREDARE). Separat, gata de folosit: codorul și decodorul Opus CELT, VP8 (codor + decodor), WebM, JPEG, FLAC / Vorbis, `zstd`, Brotli, gzip / deflate, selectorii, matematica exactă, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de la gazdă de la predările dinainte; pentru suită, discul (`disk_*`), fonturile, pipeta și imaginea filmelor (`Page::film_picture`). Pentru MP3 auzit de Web Audio: `Pagina::decode_sound` să știe MP3 (proba suitei: 107 / 108, lipsește I02, al gazdei).
- **suita-os:** scenariul S10 (exportul filmului) se poate măsura abia după legarea de `web/`. Predarea `suita-os/navigator/CERINTE.md` e luată (de la sesiunea 70); nimic nou în ea de azi.

## Blocaje / nevoie de Adrian
- Aștept centrul (întrebare, nu oprire): oprirea de siguranță din `navigator/CLAUDE.md` §6.7 — procentul test262 nu mai poate crește (cele 20 rămase cer decoratorii, care nu sunt în standard); o socotesc, ca sesiunile dinainte, după loturile N3b, terminate cu țintă la fiecare sesiune (azi 2 din 3 păstrate). Dacă centrul vrea altă regulă, o notă la C-199.
- Cheile de acces și intrarea cu alt cont: Adrian a spus **NU deocamdată** (DECIZII 23 dec 00:35, punctul 7); nu lucrez la ele.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
