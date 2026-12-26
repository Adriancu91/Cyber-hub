# P626b, P626 și rândul nopții A2 reluate, pe `9cc7bec` — răspuns la nota centrului de la 10:16

Sesiunea 39 · 2026-12-26 11:27–11:40 (ora României) · doar citire de cod: OS `9cc7becb` (= `6ce8172d` + documente), față de `8e6c77a2`; Cyber-GPU `b6f38fa` (`ckpt_guard.rs`, `nefinit.rs`); rapoartele din hub. Nimic rulat; nu e SIMULARE.
Predicțiile, scrise înaintea acestui fișier: `PREDICTIE-P626-9cc7bec.md` (commit `3688a269d`).

**Cine a scris punctul și ce cere cel care îl citește:**
- `punct.ck` (88.000) l-a scris `cand-801k` (`36dee32`): fără amprenta datelor (K5), fără cheile pazei.
- `punct-proba.ck` l-a scris L3-A (`cand-834i`): rândul R-3 pe bucăți, pasul 2.000 din 2.000. De atunci R8P și P624 n-au scris puncte.
- `9cc7bec` cere amprenta K5 la orice rulare care scrie. Fără amprentă primește un punct doar cu `--nefinit-unde` (R14-1). Cheile pazei care lipsesc se citesc 16384 / 0 / 0.

## §0 Pe scurt
1. **P626b nu scrie, nu mută și nu șterge nimic în `punct-513/` — sigur.** Codul punctelor e același ca la L3-B. Diff-ul `8e6c77a → 9cc7bec` are în nucleu doar un text pe rândul punctului și citiri noi la `antrenare punct-513`.
2. **P626 scrie doar `punct-proba.ck` — sigur.** Nu ajunge la `punct.ck` și nici la `acord-punct-nou.txt`. Nu scrie niciun model.
3. **Listele:** P626b, martorul și paza pot sta toate trei într-o singură pornire (§3).
4. **Rândul nopții reluate, așa cum e cerut, NU pornește pe `9cc7bec` — sigur.** Pe scurt:
   - e refuzat curat înainte de primul pas, fiindcă punctul 88.000 n-are amprenta K5 și rândul nu are `--nefinit-unde`;
   - nu se ajunge nici la „al altui rând”, nici la pornirea de la pasul 1, nici la rescriere (dacă pe disc nu e un acord pentru 88.000);
   - la (a) nu pot da „sigur că reia”: pot da „sigur că NU reia”;
   - ca noaptea să meargă trebuie cod nou în OS (§4 a);
   - pentru (b) nu există niciun rând de listă care copiază punctul (§4 b).

## §1 P626b — (1) nimic în `punct-513/` (sigur, drumul urmărit de două ori)
| Pas | Ce face codul | Rândul (`gpu_i14.rs` dacă nu scrie altfel) |
|---|---|---|
| a | 170.000 > 26.000 → nu e probă → calea e `punct.ck` | r. 18357-18358; `ckpt_513_place` r. 23272-23279 |
| b | `--nefinit-unde` e citit înaintea căutării punctului | r. 18406 |
| c | Punctul fără amprentă e primit doar pentru că rândul are `--nefinit-unde` (R14-1). Altfel → refuz R10-1, înainte de `ckpt_513_guard`, deci acordul nu e atins | `ckpt_513_find` r. 23503-23507; r. 18432-18464 |
| d | Niciun punct și niciun model scris: `ckpt_at` cere `!nf_where`, iar modelul de capăt e scris doar în ramura `ckpt_at` | r. 18798, 21166, 21196 |
| e | Diff-ul `8e6c77a → 9cc7bec` în nucleu: cheile pazei pe rândul punctului (tot în `ckpt_at`) și citiri (`pc::head`, `pc::file_sha`, ambele „Reads only”) | `gpu_i14.rs` r. 21210-21232; `antrenare_model513.rs` r. 848-881; `punct_control.rs` r. 602, 639 |
| f | `--p-impaturit` după `--fara-zone-moarte` și înainte de `--nefinit-unde` e forma primită | `ciclu.rs` r. 321-346 |
| g | Codul lui R-8 n-are nicio operație pe disc (citit la R8P, `PROBA-R8P-bc5d60d.md` §1) | — |

**De știut la citirea raportului (sigur):** oprirea la NaN iese din funcție (r. 21665-21672) înaintea rândurilor de capăt `p-impaturit: DA …` și `R-3 … check … DA` (r. 21906-21921).
- De aceea lipseau la L3-B `check … DA` și `liber dupa arena`. Lipsa e firească.
- Verificarea însăși a rulat pe lista pasului 1 (r. 20057-20070). Dacă ar fi refuzat, raportul ar fi spus `NU A RULAT: R-3: dead_zones::check a refuzat lista`.
- La P626b: rândul de plan `R-8 (--p-impaturit …): 12 zone P impaturite … = -378 MiB` apare (r. 16317, înaintea pașilor), dar `p-impaturit: DA, rescrise 12/12/12` nu apare. Dovada pentru R-8 rămâne cea de la R8P.

## §2 P626 — (2) doar `punct-proba.ck` (sigur)
- **Calea:** 4.000 ≤ 26.000 → probă → `punct-proba.ck` (r. 18357-18358). La probă, `ckpt_513_guard` (singurul care mută acordul) nu se cheamă (r. 18484-18487). `ckpt_513_row_done` cere `!probe` (r. 18475).
- **Faza:** `row_phase_513` citește doar `punct-proba.ck` și acordul (r. 23355-23367; `agreed` doar citește, `antrenare_model513.rs` r. 596-599). Punctul lui L3-A e pe bucăți și terminat → faza pe BUCĂȚI. Faza ține ~7.296 s, iar 4.000 × ~89 ms ≈ 6 min, deci rularea nu ajunge la trecerea spre simboluri.
- **Ce reia fiecare rând:**
  - Martorul: punctul L3-A are `pasi 2000` în semnătură → „al altui rand” → pornește de la pasul 1. Scrie la 2.000 și la 4.000.
  - Paza: aceeași semnătură ca martorul (paza nu intră în semnătură, r. 18359-18405), iar punctul martorului e 4.000 din 4.000 → „rulare terminata, il rescriu” (r. 23522-23525) → pornește de la pasul 1.
  - **Atenție:** dacă martorul e tăiat la mijloc (după 2.000), paza îl **reia** din 2.000, cu cheile 16384 / 0 / 0, și comparația nu mai e curată. Se vede la rândul `REIAU`. Disc stricat nu iese.
- **Scrierea:** doar `save_with(write_target(punct-proba.ck))` (r. 21220-21221). Un punct cu NaN merge în `punct-proba.ck.nefinit`. Modelul se scrie doar cu `!probe` (r. 21196).
- **Cheile pe rândul punctului:** la plafon, contorul pașilor buni nu se pune la zero (`nefinit.rs` r. 374-377). Deci la 2.000: `scara 16384, garda_buni 2000, garda_refaceri 0`, iar la 4.000: `… garda_buni 4000 …`. Probabil: n-am văzut un raport.

## §3 Listele (stăpâna rândurilor e sesiunea OS)
**Într-o singură pornire** (ordinea contează: P626b întâi, pentru că doar citește):
`ceas 30` · `ore-max 2` · `antrenare punct-513` · rândul P626b (`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --nefinit-unde`) · martorul P626 · rândul P626 cu `--garda-scara` · `antrenare punct-513`. Fără `antrenare punct-nou`, fără `reia`.
- `ore-max` e cerut doar de P626b (170.000 > 4.000, `urgenta.rs` r. 727-733). Rândurile P626 au 4.000 de pași, deci nu sunt „lungi”.
- `ceas 30` nu taie: pașii fiecărui rând împing ceasul de siguranță mai departe (`auto.rs` r. 1138-1150; la L3 lista a mers 2.363 s cu `ceas 30`).
- Durata estimată: P626b ~15 min (ca L3-B), fiecare rând P626 ~8-10 min (6 min de pași + 2 puncte de ~50 s + pornirea), plus ~2 × 28 s pentru sha256 la `antrenare punct-513`. Ultimul `antrenare punct-513` citește acum și `punct-proba.ck`, deci ~14 s în plus. În total ~40 min.
- **Ce se citește:**
  - în listă, primul și ultimul `antrenare punct-513`: `punct.ck` pasul 88000, sha256 `e01eb2b4…94fde9a` **la fel**, `cheile pazei: niciuna`, `acordul: …` la fel;
  - la capăt: `proba: …punct-proba.ck: pasul 4000; oprita: nu; …; cheile pazei: scara 16384, garda_buni 4000, garda_refaceri 0`;
  - la P626b: `PRIMIT DOAR pentru --nefinit-unde (R14-1 …)`, `REIAU … dupa pasul 88000`, rândul R-8 −378 MiB, R-3 −228,0 MiB, `puncte de control scrise in aceasta rulare: 0`;
  - la P626: `pornesc de la pasul 1 (…)`, `proba: punctele ei stau separat, punct.ck neatins`, cele două rânduri de punct cu cheile.
- Dacă `ore-max 2` taie în P626: rândul tăiat scrie un punct în `punct-proba.ck` (oprirea de urgență scrie punctul, r. 18966-18974). Ultimul `antrenare punct-513` lipsește atunci; sha256 se citește la începutul listei următoare.

## §4 Rândul nopții reluate (A2 + `--zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara`, `--pasi-513 170000 --punct-513 4000`, fără `--nefinit-unde`)
### (a) NU reia din 88.000: e refuzat curat înainte de primul pas — sigur
Drumul (urmărit o dată acum și o dată în `PUNCT-FARA-AMPRENTA.md`; plus dovada de pe placă de la 24 dec 21:02, același verdict):
1. Ferestrele din pachet → amprenta K5 intră în semnătura rândului (r. 18396-18405).
2. `row_phase_513` → punctul are semnătura „dupa bucati 4”, nu e oprit, 88.000 < 170.000, iar acordul nu e pentru el → faza pe SIMBOLURI (`reluare.rs` r. 90-107) → `after_k = 4` (r. 15386-15390).
3. `ckpt_513_find(…, before_k5_ok = false)`:
   - semnătura de pe disc nu e a rândului, nici „capăt de bucăți”;
   - `before_k5` cere `--nefinit-unde` (r. 23503-23507);
   - deci `resume_data_verdict` → `Err("punctul de pe disc e fara amprenta datelor (scris inainte de K5): nu se reia, rularea porneste de la pasul 1")` (Cyber-GPU `ckpt_guard.rs` r. 174-176).
4. Ramura `Err(why) if after_k > 0` (r. 18466-18472) → `trecerea la simboluri (P6-519 pasul 4) REFUZATA inainte de primul pas: in /disk/antrenare/punct-513/punct.ck nu e punctul fazei pe bucati incheiate a aceleiasi retete: <motivul de mai sus>; nimic trimis, punctul neatins`.
   - **Atenție la citire:** în rândul de refuz apare textul Cyber-GPU „rularea porneste de la pasul 1”. Nu e adevărat aici: rândul s-a oprit.
5. Până acolo, singurele scrieri sunt `create_dirs` (dosarul există) și rândul semnat în raport (r. 18429-18431). Nimic în `punct-513/`.

Cuvintele noi (zonele, R-3, R-8, paza) nu intră în semnătură, deci nu ele opresc reluarea. O oprește doar K5. Cheile pazei care lipsesc nu opresc: paza le ia 16384 / 0 / 0 (r. 18529).

**Singurul drum spre stricăciune:** un acord pentru 88.000 pe disc (`antrenare punct-nou 88000` într-o listă).
- `row_phase` spune atunci „rulare nouă” (`reluare.rs` r. 92-93) → faza pe bucăți de la pasul 1.
- `ckpt_513_guard` folosește acordul (r. 23300-23308) → la pasul 4.000 scrie peste 88.000. Sigur.
- Deci: fără `punct-nou` în nicio listă. Rândul `acordul:` de la `antrenare punct-513` arată ce e pe disc.

**Ce trebuie ca noaptea să pornească** (propunere în cuvinte, pentru sesiunea OS; e cod nou):
- un „R14-1 pentru scriere”: punctul fără amprentă primit și de un rând care scrie, **doar** dacă lista numește în scris amprenta pe care o acceptă;
- de exemplu un rând de acord nou, cu pasul 88000 și primii 16 hex ai `ferestre.bin` de acum, ca `antrenare punct-nou 88000`. Condițiile rămân: semnătura fără amprentă egală, același start, punctul neoprit;
- primul punct scris (92.000) poartă amprenta, deci de acolo încolo K5 rămâne strict;
- raportul scrie pe un rând că a primit un punct fără amprentă, cu cele două SHA-256.

Dovada că datele sunt aceleași cu cele pe care a fost antrenat punctul o dau pierderile 88.001–90.289 la bit cu `-1624` (L3-B; P626b o mai dă o dată). Proba în QEMU: scenariul R14-1 din `ckpt_513_guard_self_test` (r. 23670-23681), cu un rând care scrie.

### (b) Păstrarea punctului 88.000 înainte de primul punct al nopții
- **Primul punct al nopții șterge 88.000 — sigur.** Scrierea ține vechiul punct doar până e recitit cel nou: `write_new` → recitire → `commit_new` = vechiul redenumit în `.vechi`, noul pus în loc, apoi `.vechi` **șters** (`punct_control.rs` r. 360-385; `bucati.rs` r. 177-198).
- **Nu există un rând de listă care să copieze `punct.ck` — sigur.** Pe lista albă (`auto.rs` r. 683-705) sunt doar:
  - `punct-513`: citește;
  - `punct-nou`: scrie acordul;
  - `model-513`: doar greutățile, ca model;
  - `model-pe-stick`: modele pe stick;
  - `roteste`: șterge, cu cheia lui Adrian.
- **`antrenare model-513` NU e o cale:**
  - păstrează doar greutățile, fără m, v și ceas, deci reluarea nu mai e cea a nopții;
  - în plus, după el, `ckpt_513_guard` vede punctul „scos ca model” și lasă **orice** rând lung al altui rând să scrie peste `punct.ck` fără acord (r. 23294-23296). Sigur.
- **Calea de azi, din Windows** (probabil: `CYBERDATE` e FAT32, P6-365 / P6-552, iar punctul e un singur fișier de ~1,1 GiB):
  - **copiere** (nu mutare, nu redenumire) a fișierului `antrenare/punct-513/punct.ck` într-un dosar din afara lui `punct-513/`, de exemplu `antrenare/pastrat-88000/punct.ck`;
  - verificarea copiei cu SHA-256 = `e01eb2b4…94fde9a`;
  - la prima pornire OS după copiere, `antrenare punct-513` arată că originalul e neatins.
  
  N-am văzut niciodată discul în Windows, deci „probabil”. Centrul sau Adrian știu dacă partiția are literă.
- **Calea din OS** (cod nou, pentru sesiunea OS):
  - un rând de listă care copiază `punct.ck` lângă el (de ex. `punct-88000-pastrat.ck`), nu scrie niciodată peste alt fișier, recitește copia și dă sha256-ul;
  - sau regula (a) face singură copia înaintea primei scrieri, cu locul pe disc socotit în Z4-2.

### (c) Oprirea la `ore-max` și a doua pornire a aceleiași liste, cu cheile pazei
Doar după ce (a) e reparat. Probabil, din cod; pe placă nevăzut.
- **Oprirea de urgență:** pasul în lucru se termină, apoi se scrie punctul, fără `oprit` (deci se poate relua), și modelul de lângă el (r. 18968-18974, 21191-21196). Punctul are amprenta și cheile `scara / garda_buni / garda_refaceri` (r. 21210-21217).
- **A doua pornire:**
  - semnătura e egală → `REIAU` (r. 23498-23540);
  - `ScaleGuard::resumed` ia S și contoarele din punct (r. 18509-18523, `resumed` la r. 18517). Le refuză doar dacă nu se potrivesc între ele (`nefinit.rs`, `resumed`), iar o scriere corectă nu ajunge acolo;
  - rândul de citit: `din punct: scara S, G pasi buni, R refaceri`.
- **Riscul:** modelul scris la oprire „deblochează” punctul pentru alt rând lung, ca la (b). Între cele două porniri lista nu trebuie să aibă alt rând lung.
- Dacă S era coborât la oprire (după un NaN), un rând **fără** `--garda-scara` e refuzat (GG-4, r. 18534-18540). Rândul nopții trebuie să rămână același, cuvânt cu cuvânt.

### (d) Ce n-a fost văzut niciodată pe placă în acest rând
1. Punctul fără amprentă primit de un rând care scrie: nu există încă în cod (a).
2. Paza pe **două locuri** pe faza pe simboluri, cu toate economiile și R-8. P624 a fost fără economii și fără puncte; P626 e pe bucăți.
3. **Refacerea unui pas pe două locuri** (S → 8.192 la NaN-ul de la 90.290). Pe placă refacerea s-a văzut doar pe un loc, cu `--nefinit-unde` (`2026-12-26-workstation-garda`).
4. Un punct scris de pază pe faza a doua (cheile la S < 16.384, după refacere) și **reluarea** lui (GR-3): doar QEMU.
5. Dublarea înapoi a lui S după 2.000 de pași buni pe faza a doua (dacă NaN-ul revine la 16.384, paza reface iar). Asta ține de regula lui Kronos.
6. Oprirea de `ore-max` pe forma cu două locuri și paza, cu punctul și modelul scrise la oprire.
7. Primul punct (92.000) scris pe forma cu economii + R-8: copia VRAM → RAM a lui w, m, v la adresele noi ale arenei. La L3-A a mers pe bucăți, în `punct-proba.ck`; pe simboluri, niciodată.
8. Rândurile de capăt R-3 / R-8 (`check … DA`, `rescrise 12/12/12`) pe faza a doua: apar doar la un capăt fără NaN (§1).

**Ce aș face, în ordine:** P626b + P626 (lista din §3) → reparația (a) în OS + QEMU → copia lui 88.000 (b) → rândul nopții. Fără „sigur” la (a) noaptea nu pornește, iar pe `9cc7bec` (a) e „sigur NU”.

## §5 P624 față de predicția mea (`PREDICTIE-P624-8e6c77a.md`), din `REZULTAT.md` și rapoartele `-0853` / `-0902`
| # | Ieșit | DA / NU |
|---|---|---|
| PP-1 | sha256 `e01eb2b4…` la ambele citiri | DA |
| PP-2 | niciun rând de punct, `REIAU` sau model; textul exact `(fara --punct-513: niciun punct de control)` nu l-am găsit în rapoartele din hub | DA în fond, textul NU |
| PP-3 | 1.000 / 1.000 la amândouă | DA |
| PP-4 | rândul cu paza **are** „(bucata pasului urmator asteapta locul)” | NU (am greșit acel amănunt) |
| PP-5 | 0x37800000 la ambele locuri, 1 / 1 ori, 0 pregătiri aruncate, 0 refaceri | DA |
| PP-6 | aceleași sume RP-1 | DA |
| PP-7 | +1,835 ms (+0,67 %); am zis +2–6 ms | NU (mai ieftin decât am crezut: citirea pierderilor la verdict costă mai puțin) |
| PP-8 | liber după arenă 904 MiB la amândouă | DA |
| PP-9 | `NU TRECE (vezi randurile de mai sus)` la amândouă | DA |
