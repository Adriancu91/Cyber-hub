# C-215 (A) — fereastra de chat cu Kronos: ce poate cădea sau arăta greșit (e25-revizie-os, 2026-12-28)

**Citit:** OS `main` `c8d2cb75`: `user/src/bin/kronos.rs` (fereastra `chat_win`, r. 1365–1636; `answer_one`, `ask_prompt`, `history_turns`,
`read_text`, `save`; pornirea `run`, r. 2335–2600; `--intreaba`, r. 2747–2756), `user/src/bin/kronos-chat.rs`, `user/src/gfx.rs`,
`kernel/src/gfx/font.rs`, `user/src/kgr.rs` (`Model::new`, memoria), testul QEMU `test-kronos-fereastra` (`kernel/src/main.rs` r. 9660–9740).
Doar citire + o probă pe procesor (logica ferestrei copiată, cu un disc în memorie care poate cădea): `reparatii-5/C215/`. Nimic în QEMU, nimic pe placă.
Partea de siguranță: nu e atinsă de cod (fereastra nu are rețea, chei sau punte).
Predicția, scrisă înainte: `PREDICTIE-51.md` (7 / 7 DA; la 4, primul caz de 10 rânduri n-a atins pragul de 15 — am adăugat cazul de 24 de rânduri cerut de predicție).

## Ce e azi (pentru inventarul sesiunii OS)
- `kronos-chat` pornește `kronos --fereastra` fără alte cuvinte (`kronos-chat.rs` r. 13): modelul implicit din `/disk/kronos` (dacă există `/disk/cyber.rw` și un model acolo) sau `/usb/kronos`, în ordinea `kronos_513_q8_0.kgr` → `_477` → `_459` → primul `.kgr` (`default_model`, r. 297). **Modelul nopții 2 nu e ales niciodată singur** (stă în `/disk/antrenare/punct-513/`); din fereastră nu se poate alege alt model.
- Răspunsul: lacom (argmax), cel mult `--n` = **32 de simboluri** (implicit) și până la primul sfârșit de rând (r. 1310–1327); promptul = ultimele schimburi care încap în 3/4 din context + `Intrebare: …\nRaspuns:` (fără diacritice).
- Fonturile: literele ASCII + ă â î ș ț (și formele cu sedilă) + „ ” « » € – ±; orice altceva (’ — é, tab) iese ca un pătrățel. Tastatura dă diacriticele (`keyboard.rs`), fereastra le primește (filtrul r. 1612 lasă tot sub `0xF700`).
- Un model de 16 straturi: motorul ia forma din fișier, cache-ul și ferestrele de lucru stau în afara heap-ului (`kgr.rs` r. 1385–1470), deci **probabil** merge; în fereastră n-a fost încercat (P6-642 a probat în QEMU doar notele). Modelul se citește întreg în memorie (`read_all`): un model F32 de 16 × 768 are ~0,5 GiB.

## Constatările (fișier, rând la `c8d2cb75`)

**C215-1 · pierdere de date · sigur (probat pe procesor).** `save` (r. 108–120) **șterge** istoricul, îl creează gol și scrie tot la loc; `answer_one` (r. 1329–1330) și `--intreaba` (r. 2750–2752) îl folosesc la fiecare răspuns.
Plecare: `conversatie.txt` cu 3 schimburi; discul plin (sau o eroare de scriere, sau curentul tăiat între ștergere și sfârșitul scrierii) la al 4-lea → **tot istoricul pierdut** (proba: rămân 0 din 82 de octeți); fereastra spune doar „istoricul NU s-a salvat”, ca și cum s-ar fi pierdut doar schimbul nou. Nicio `sync` după scriere.
Reparația: schimbul nou se **adaugă la capăt** (`append`: `seek` la sfârșit, `write`, `sync`); octeții vechi nu se mai ating. Proba: 82 / 82 rămân.
QEMU: `kronos-fereastra` și `kronos-kgr` (partea `--intreaba`) rămân verzi cu același istoric; caz nou: două răspunsuri, apoi discul umplut cu un fișier de umplutură, al treilea răspuns → istoricul începe tot cu cele două.

**C215-1b · pierdere de date · probabil (probat pe procesor; „probabil” pentru că depinde de când poate cădea `open` cu `stat` bun).** `read_text` (r. 1272–1293) întoarce text gol dacă `open` cade sau o citire se oprește; apoi `save` scrie doar schimbul nou peste tot istoricul (proba: rămâne 1 schimb din 4). Aceeași reparație (C215-1) îl închide: istoricul vechi nu mai e rescris.

**C215-1c · mărunt · sigur (probat).** Istoricul e citit cu `from_utf8_lossy` și rescris întreg: un octet care nu e UTF-8 (fișier scris din Windows în codarea veche, de ex. `ş` = 0xBA) devine pe disc `U+FFFD` după primul răspuns. Închis de C215-1.

**C215-2 · arată greșit · sigur (probat).** `draw` (r. 1493–1496): dacă **cea mai nouă bulă** are mai multe rânduri decât încap (15), bucla se oprește înainte să deseneze ceva → fereastra arată **goală**, fără nici măcar „Scrie o intrebare…” (istoricul nu e gol). Azi: un răspuns de peste ~690 de caractere (proba: 979 de caractere, 24 de rânduri → nicio bulă); cu `--n 32` nu apare din fereastră, dar apare cu un istoric scris de `--conversatie` / `--intreaba` cu `--n` mare sau editat de mână.
Reparația: cea mai nouă bulă, prea înaltă singură, se desenează cu ultimele ei 14 rânduri (proba: `[(false, 14)]`). QEMU: un istoric pus dinainte cu un răspuns de 1.000 de caractere → captura arată bula.

**C215-3 · lent · sigur pentru numărătoare, probabil pentru durată.** `ask_prompt` (r. 1220–1234) pornește de la cel mai vechi schimb și scoate câte unul, **codând de fiecare dată tot promptul**: pătratic în lungimea istoricului, la fiecare întrebare (proba, 300 de schimburi: 288 de codări, 5,0 MB codați; cu reparația 14 codări, 12 KB, **același prompt**). Cât durează pe OS: necunoscut (viteza codării BPE nu e măsurată aici). Istoricul nu se golește singur niciodată.
Reparația: de la cel mai nou schimb înapoi, câte unul cât încape. QEMU: `kronos-kgr` (`--intreaba`: „1 schimburi … 1 folosite”) și `kronos-fereastra` neschimbate.

**C215-4 · mărunt · sigur (probat).** Un răspuns tăiat la buget în mijlocul unei litere de doi octeți (`ș` împărțit în două simboluri de octet) se termină în `U+FFFD` (r. 1327): un pătrățel pe ecran, salvat în istoric. Reparația: fără `U+FFFD` la capăt.

**C215-5 · lent (și memorie) · sigur la citire.** `draw` citește și desface **tot istoricul de pe disc la fiecare tastă și la fiecare clic** (r. 1469, chemat din r. 1631). Cu un istoric lung pe stick, scrisul se îngreunează; cu un istoric de câțiva MB, cele ~4 copii pe care le face la o desenare se apropie de heap-ul de 32 MiB al programului (`heap!`, r. 101) → probabil o alocare refuzată și programul oprit. Reparația, în cuvinte (nu e în diff): `Chat` ține schimburile în memorie și le recitește doar după un răspuns sau după „Sterge conversatia”.

**C215-6 · blocaj (al ferestrei) · sigur la citire.** Răspunsul se calculează în bucla de evenimente (r. 1596): cât „se gândește”, fereastra nu răspunde la nimic (nici Esc, nici închiderea), mesajul rămâne „Kronos se gandeste…” fără nicio mișcare, fără limită de timp. Tastele apăsate între timp se aplică după: un text + Enter scris de un om nerăbdător pornește imediat o a doua întrebare. Reparația, în cuvinte: între simboluri, `wait_event_for(1)` (există, `gfx.rs` r. 175): Esc = oprește răspunsul (ce s-a scris rămâne), și `Kronos scrie… N simboluri` pe rândul de stare.

**C215-7 · mărunt · sigur la citire.** O eroare a motorului în mijlocul răspunsului (r. 1319–1324) merge doar în jurnal; răspunsul parțial se salvează ca unul întreg, iar fereastra arată „N simboluri in … ms”. Reparația: `Answer` ține eroarea și rândul de stare spune „răspuns oprit: …”.

**C215-8 · blocaj · probabil.** `aside_name` (r. 1440–1450) caută `conversatie-vechi-N.txt` cât timp `stat` nu dă exact `E_NOT_FOUND`: dacă `stat` dă altă eroare (stickul scos, o eroare de citire), bucla nu se mai oprește → fereastra înghețată la „Sterge conversatia”. Reparația: oprire la orice `stat` negativ care nu e `E_NOT_FOUND` (cu motivul pe rândul de stare) și o limită (de ex. 10.000).

**C215-9 · arată greșit · sigur la citire.** Antetul arată numele doar pentru modelele cu sumă publicată (`known`, r. 2595); un model antrenat de OS (noaptea 2, A6) apare „model necunoscut”, deși fișierul are `sursa` „antrenat in OS…”. Și: istoricul implicit e același pentru orice model (`<dosar>/conversatie.txt`, r. 2594), deci schimburile modelului vechi intră în promptul celui nou și se văd ca ale lui. Reparația, în cuvinte: antetul cu numele fișierului + `sursa`; istoric pe model (de ex. `conversatie-<nume model>.txt`) când modelul nu e cel implicit.

**C215-10 · mărunt · sigur la citire.** `history_turns` (r. 1206–1217) cere `Raspuns: ` cu spațiul de după: un istoric deschis și salvat într-un editor care taie spațiile de la capăt pierde din vedere schimburile cu răspuns gol (nici bulă, nici prompt). Și rândul de stare (mărime 1, 6 px pe literă, de la x = 16) intră sub buton peste ~75 de litere (de ex. un mesaj de eroare cu calea istoricului).

## Primele 10 (în ordinea gravității)
1. **C215-1** (pierdere, sigur, probat) · 2. **C215-1b** (pierdere, probabil, probat) · 3. **C215-6** (blocaj al ferestrei, sigur) · 4. **C215-8** (blocaj, probabil) · 5. **C215-2** (fereastră goală, sigur, probat) · 6. **C215-5** (lent / memorie, sigur) · 7. **C215-3** (lent, sigur, probat) · 8. **C215-9** · 9. **C215-7** · 10. **C215-4** (C215-1c și C215-10 mărunte, în afara listei).

## Ce e gata de aplicat
`reparatii-5/C215/reparatie.diff` (față de `c8d2cb75`, un fișier: `user/src/bin/kronos.rs`; `git apply --check` trece; `cargo build --release --bin kronos` în `user/` trece fără avertismente): C215-1 (+1b, 1c), C215-2, C215-3, C215-4.
C215-5 … C215-10: reparații în cuvinte (mai mari sau ale înfățișării, partea B a lui C-215 — sesiunea OS hotărăște).
