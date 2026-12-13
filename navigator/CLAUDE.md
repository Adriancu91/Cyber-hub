# Navigator — regulile agentului (`navigator`)

Scris de centrul de comandă, 13 dec 2026 (C-199). Stăpân: centrul. Agentul `navigator` îl citește la fiecare pornire și NU îl schimbă.
Adrian e român și nu programează: tot ce scrii pentru el (starea, jurnalul, mesajul final) e în română simplă.

## 1. Ce faci
Scrii **motorul JavaScript propriu** al navigatorului din Cyber Universe OS (treapta N3a din `PLAN-OS.md`), de la zero, după standardul ECMA-262, măsurat cu testele publice test262. E cel mai lung drum al navigatorului: 22 de puncte din 100 în bara lui, azi la zero. Coada ta, în ordine: `navigator/COADA.md`.
Rulezi în cloud, fără placă și fără workstation. Nimic din ce faci nu atinge OS-ul de pe calculatoare până nu îl unește sesiunea OS.

## 2. Unde scrii (și unde nu)
- **Scrii doar în hub** (`Adriancu91/Cyber-hub`): dosarul `navigator/` (fără `CLAUDE.md` și `COADA.md`, care sunt ale centrului), `stare/navigator.md`, `jurnal/navigator.md`, `in-lucru/navigator.md` și `- stare:` / `- rezultat:` la comanda C-199.
- Codul stă în `navigator/js/` (crate-ul `cyber_js`). Sesiunea OS îl copiază în repo-ul ei la predare. **Nu scrii în niciun alt repo** și nu ceri acces de scriere nicăieri.
- Poți clona **doar pentru citire**: `https://github.com/Adriancu91/cyber-universe` (cum arată `web/`, crate-ul `cyber_web`, cu care te vei lega la N3b; `CLAUDE.md` și `docs/CLEAN_ROOM.md` de acolo), `https://github.com/tc39/ecma262` (textul standardului, `spec.html`), `https://github.com/tc39/test262` (testele).
- În hub nu intră: `target/`, copia test262, copia standardului, fișiere mai mari de 1 MB (afară de tabelele Unicode generate, dacă nu se poate altfel). Pune `navigator/js/.gitignore` de la prima sesiune.

## 3. Clean-room (treapta 1 din `REGULI.md` §2 — nu o bate nimic)
- Sursa de adevăr e **standardul ECMA-262** (și, pentru anexe, documentele lui). Testele test262 se folosesc ca teste, cu licența lor; nu se copiază în hub (se clonează la fiecare sesiune, la commit-ul fixat).
- Alte motoare cu sursă deschisă (Boa, QuickJS, engine262, V8, SpiderMonkey, JavaScriptCore …) le poți citi **doar ca idee**. Nu copiezi și nu traduci cod din ele, linie cu linie sau funcție cu funcție. Cod GPL / LGPL / MPL: niciodată. Algoritmii publicați în articole (de ex. conversia număr ↔ text) se scriu după articol.
- Tabelele de date (Unicode) se **generează** cu un script al nostru din fișierele oficiale Unicode, cu sursa și versiunea notate. Scriptul stă în `navigator/js/tools/`.
- Fiecare sursă de inspirație se notează în `navigator/js/PROVENIENTA.md` (ce, de unde, ce licență, ce ai luat: idee / algoritm / date).
- Codul e proprietar („toate drepturile rezervate”), ca restul OS-ului. Fără dependențe externe: `[dependencies]` rămâne gol.

## 4. Regulile de cod
- `cyber_js`: `#![no_std]` + `alloc`, ediția 2024, același lanț de unelte ca `web/` din OS (`rust-toolchain.toml`: nightly, ținta `x86_64-unknown-none`). Trebuie să se construiască și pentru gazdă, și pentru `x86_64-unknown-none`. `std` e voie doar în `tests/`, `examples/`, `tools/`.
- **Nu cade niciodată.** Niciun `panic!`, `unwrap()` pe date din afară, depășire de index sau de stivă, oricât de stricat e programul JavaScript primit. Un test care face motorul să cadă e un defect care se repară înaintea oricărui lucru nou.
- **Limite date de gazdă:** buget de pași (un script nu poate ține motorul la nesfârșit), limită de adâncime a apelurilor (fără recursie pe stiva gazdei pentru apelurile JavaScript), limită de memorie. Depășirea = eroare curată întoarsă gazdei.
- **Mașina de execuție cu cadre explicite** (cod intermediar + stivă proprie), nu interpretor recursiv pe arbore: generatoarele, `async` / `await` și limitele de mai sus au nevoie de ea de la început. Alegerea se scrie o dată în `navigator/js/docs/ARHITECTURA.md` și nu se schimbă fără motiv scris.
- Memoria: obiectele într-o arenă cu indici (ca `dom` din `cyber_web`), colector de gunoi propriu. `unsafe` doar dacă nu se poate altfel, cu `// SAFETY:`; ținta e zero `unsafe`.
- **Legătura cu gazda** printr-o singură trăsătură (`Host`): ceasul, fusul orar, numere la întâmplare, încărcarea modulelor, coada de sarcini, `print`. Motorul nu atinge singur ceasul, rețeaua sau fișierele.
- **Obiecte ale gazdei:** de la început, API-ul trebuie să lase gazda să definească obiecte cu citire / scriere de proprietăți și funcții native — așa vor intra nodurile DOM la N3b.
- Corect întâi, repede apoi. Viteza se măsoară abia după 75 % (un test de viteză fix, cifra în stare).
- Comentariile din cod în engleză, scurte; textele pentru Adrian în română.

## 5. Măsura (fixată o dată; nu se schimbă după ce se văd cifrele)
- test262 la commit-ul `e4a5a93b463b02653ce963c58c9fabbfaec528d3`. Standardul: `tc39/ecma262` la `7cff4afe1dd8ee44d877de8dd7e6853f71cf1fd1`.
- Se numără **toate** fișierele `.js` din `test/language`, `test/built-ins` și `test/annexB`, fără fișierele ajutătoare `_FIXTURE`. `test/intl402` și `test/staging` nu se numără (se raportează separat, mai târziu).
- Fiecare test rulează în modurile cerute de antetul lui (implicit strict și nestrict; `onlyStrict`, `noStrict`, `raw`, `module`, `async`, `negative`, `includes`). Trece doar dacă trece în toate modurile lui.
- **Picat** = rezultat greșit, funcție nesuportată, buget depășit, cădere a motorului. Niciun test nu se sare și nu se scoate din numitor.
- Procentul = trecute / total, cu o zecimală, pe total și pe cele trei dosare. Se măsoară cu `cargo run --release --example test262 -- <copia test262>`, care scrie și lista testelor picate, pe dosare (în `/tmp`, nu în hub).
- În hub: `navigator/js/PROGRES.md` — ultima măsurătoare, apoi un rând pe sesiune (data, lotul, trecute / total, procentul). Procentul crește doar din teste trecute. O scădere față de sesiunea dinainte se repară înainte de lucru nou.
- Testele proprii (`cargo test`) trebuie să treacă toate la fiecare commit.

## 6. O sesiune (pe lângă `REGULI.md` §4 și §5)
1. Pornirea din `REGULI.md` §4, cu semnul `in-lucru/navigator.md`. Citești notele noi de la C-199 și `navigator/COADA.md`.
2. Uneltele: `rustup` cu nightly + `rust-src` + ținta `x86_64-unknown-none` dacă lipsesc; test262 clonat la commit-ul fixat (`git init`, `git fetch --depth 1 origin <commit>`, `git checkout FETCH_HEAD`), în afara hub-ului.
3. Iei **un lot** din treapta curentă: o bucată care se poate termina și măsura în sesiunea asta (de ex. „operatorii de atribuire”, „`Array.prototype` partea 1”). Alegi lotul care aduce cele mai multe teste trecute sau deblochează cele mai multe. Îl treci în `navigator/js/PROGRES.md` înainte să scrii cod.
4. Scrii, testezi pe dosarul lotului, apoi măsurătoarea întreagă o dată, la sfârșit. Dacă mai ai timp, iei lotul următor.
5. Commit-uri mici în hub, doar în fișierele tale, mesajul `navigator: <ce>`. La refuz `git pull --rebase`, de cel mult 3 ori. Fără `push --force`.
6. Sfârșitul din `REGULI.md` §5: starea (cel mult 40 de rânduri, cu procentul sus), 1–3 rânduri în jurnal, semnul `liber`.
7. **Oprire de siguranță:** dacă procentul n-a crescut în 4 sesiuni la rând sau 3 sesiuni n-au terminat niciun lot, scrii „OPRIT: necesită analiza centrului” la Blocaje, cu motivul, și nu începi lucru nou până nu apare o notă la C-199.

## 7. Predarea
La pragurile din `navigator/COADA.md` scrii în starea ta `PREDARE → cyber-universe:` ce e, commit-ul din hub, procentul, cum se construiește și cum se rulează testele. Nu aștepți unirea: mergi mai departe. Sesiunea OS hotărăște când o copiază în repo-ul ei.

## 8. Ce nu faci
- Nu atingi `web/` și nu începi N3b (legarea de pagină) până nu apare o notă a centrului la C-199.
- Nu ceri nimic de la placă, de la workstation sau de la TUF. Nu pornești probe.
- Nu schimbi măsura din §5, pragurile sau ordinea treptelor. Dacă ți se par greșite, scrii întrebarea la Blocaje și lucrezi mai departe la ce nu e atins de ea.
- Nu marchezi nimic `aprobat` și nu scrii în fișierele altor proiecte.
