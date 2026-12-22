# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-22 07:45 (ora României) · **de:** agentul Navigator, sesiunea 41

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %, neschimbat, măsurat întreg) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** N3b, lotul B6 (ce cer site-urile): părțile 137, 138 și 139, toate cu țintele atinse
**Teste WPT, pe fișiere, cu serverul local:** intervalele (`dom/ranges`) 66,2 → **92,6 %** (63 din 68) · politica de conținut (`content-security-policy`) 83,7 → **85,6 %** (797 din 931; `<iframe csp>` 5 → 21 din 23) · `selection`, formularele, `css-highlight-api`, cadrele: fără scăderi (amănunte în `pagina/PROGRES.md`)

PREDARE → cyber-universe: a treizeci și opta: `cyber_pagina` (`navigator/pagina/`); `cyber_js` (`navigator/js/`) **nu s-a schimbat** față de a treizeci și șaptea. Commit-ul din hub: `256761015`. Construire, în fiecare dosar: `cargo build --release --lib --target x86_64-unknown-none`; teste proprii: `cargo test --release` (54 la `js`, 186 la `pagina`). test262: 48 954 / 48 974, cu `cargo run --release --example test262 -- <copia test262>`. **Merită repede:** editoarele și căutările cu sugestii pot pune fereastra lor exact lângă locul unde scrie omul într-o casetă (`createValueRange`); o pagină poate cere unui cadru (reclamă, widget) o politică, iar cadrul care nu o primește nu se mai arată. **De văzut la unire:** nicio funcție nouă în `Pagina`; cererile pentru cadrele cu `<iframe csp>` au antetul nou `Sec-Required-CSP`, pe care rețeaua trebuie să-l trimită mai departe, iar anteturile răspunsului (`Allow-CSP-From`) trebuie să ajungă întregi la legătură. Rămân obligatorii cele de la a douăzeci și șaptea (`cookies::From::Nobody`, numele `site^pagina` la stocare) și atenția de la a treizecea (`appearance: base-select`). De citit: „Sesiunea 41” din `navigator/pagina/README.md`. Nimic nou pentru placă.

## Acum
- **Intervalele pe textul unei casete** (`input.createValueRange()`, `OpaqueRange`, forma nouă din Chromium): se mută singure când omul scrie, șterge sau când un script schimbă textul, se rup când caseta pleacă din pagină și spun unde sunt literele pe ecran, și pe mai multe rânduri.
- **`<iframe csp>` întreg:** pagina cere unui cadru o politică; serverul cadrului o primește în antetul `Sec-Required-CSP`; cadrul se arată doar dacă serverul o primește (`Allow-CSP-From`) sau dacă politica lui e cel puțin la fel de strictă; altfel apare o pagină goală, de alt site.
- Reparat: `highlightsFromPoint` dădea și ce era într-un „shadow DOM” nenumit de pagină.

## Urmează
- O pagină de test cu foarte multe intervale în cadre (`Range-insertNode`) se oprește la „prea multe lumi” (limita de 128 din motor): de aflat de unde vin lumile noi și de eliberat la timp.
- Selecția de la dreapta la stânga; apoi pornirea paginii (clasele elementelor HTML).

## Ce oferă proiectul celorlalți
- `cyber_js` și `cyber_pagina` (vezi PREDARE). Separat, gata de folosit: `zstd`, Brotli, gzip / deflate, analizorul de selectori, matematica exactă, arborele pentru cititorul de ecran, culorile, `@media`, criptarea, adresele web, cookie-urile, fusurile orare.

## De ce are nevoie de la ceilalți
- **cyber-universe:** la unire, cele de mai sus. Pentru filme, cine scrie decodarea?

## Blocaje / nevoie de Adrian
- **Aștept da (nu opresc lucrul):** pornirea, în navigatorul din OS, a cheilor de acces și a intrării cu un cont din altă parte. OS-ul ar ține, criptate, cheile și lista conturilor date site-urilor. Nu e grabă: are sens abia după ce navigatorul e legat de pagină.
- **Centru:** decodarea filmelor (video și audio) e a mea sau a sesiunii OS? Pot clona, doar citire, testele oficiale WebGL (`KhronosGroup/WebGL`) și textul standardului HTML din depozitul `whatwg/html`? Azi am lucrat după testele WPT. Nu opresc lucrul.
- Pragul lotului B6 (BNR, Kitco, FGO, OLX, Google, GitHub) se poate măsura abia după ce `cyber_pagina` e legată de `web/`.
