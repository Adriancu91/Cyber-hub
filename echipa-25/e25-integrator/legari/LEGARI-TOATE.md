# Toate legările `e25-integrator`, pe o pagină — pentru sesiunea `cyber-universe`

Scrisă de `e25-integrator`, 24 dec 2026 (nota centrului 16:22, (1)). **Nimic nu e aplicat în depozitul OS**; nimic de aici nu
atinge criptarea, cheile, salutul punții / ecranului sau accesul. Tot ce e probat: SIMULARE pe procesor, în cloud (QEMU fără
accelerare, 2 nuclee), nimic pe placă.

## Cum se aplică (un singur script)
Pe o clonă **curată** a OS-ului (`git status` gol), la `main`-ul pe care îl vreți:
```
bash <hub>/echipa-25/e25-integrator/legari/aplica-toate.sh <hub> <clona OS>                # tot: aplică + verifică + QEMU
bash <hub>/echipa-25/e25-integrator/legari/aplica-toate.sh <hub> <clona OS> --fara-qemu    # fără QEMU (~5 min)
bash <hub>/echipa-25/e25-integrator/legari/aplica-toate.sh <hub> <clona OS> --doar-aplica  # doar aplicarea (~10 s)
```
Scriptul: `cargo check --release` al nucleului pe bază (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`) și numără
avertismentele; aduce crate-ul `pachet_kronos` din hub (`pachet/aduce.sh`, commit-ul și suma din `pachet/SUMA.txt`); pentru fiecare
legare `git apply --check`, apoi `git apply`, **în ordinea de mai jos**; din nou `cargo check` (trebuie aceleași avertismente) și
`cargo check` al `user/`; `cargo test --release` al crate-urilor legate (pe o copie, pentru calculatorul gazdă); la capăt
`tools/test.sh` cu scenariile de mai jos. Se oprește la prima problemă și spune unde (`PICA: …`; jurnalele în `build/aplica-toate/`).
Nu face commit și nu urcă nimic: după `TOATE TREC` faceți voi commit-ul (unul pe legare sau unul pentru toate).
`--cu-memoria` adaugă a treisprezecea legare (`memoria/`) — **doar după hotărârea lui Adrian**.

## Ordinea și ce face fiecare
Coloana „nucleu” = ce fișiere ale nucleului atinge legarea în afară de proba ei (`kernel/src/tests/…` și rândul `#[cfg(feature =
"test-…")]` din `main.rs`). „Timp” = scenariile ei în `tools/test.sh` aici (fără KVM, 2 nuclee, cu construirea imaginii fiecărei trăsături; din orele jurnalelor serial), rotunjit; un scenariu comun mai multor legări (`desface`, `kronos-kgr`, `verifica-pachet`) rulează o singură dată.

| # | Legarea (dosar) | Ce adaugă | Nucleu atins | Ce NU atinge | Testul | Timp |
|---|---|---|---|---|---|---|
| 0 | `pachet/aduce.sh` | crate-ul `pachet_kronos` (e25-pachete, commit `3a3d9249d`) în `pachet_kronos/` | — | — | suma crate-ului | 5 s |
| 1 | `pachet/` | `antrenare pachet-refa <dosar> <harta.json>`: ferestrele pachetului trase din nou, fără Python | `shell/antrenare_pachet_refa.rs` (nou), `shell/mod.rs` | `antrenare pachet`, `copiaza-pachet`, antrenarea | `antrenare-pachet-refa`, `antrenare-pachet` | ~6 min |
| 2 | `telecomanda/cec3/` | codorul `CEC3` lângă `CEC2`, ales la salut (`salut 1 cec3`) | `net/telecomanda.rs`, `net/telecomanda_cadre.rs` (nou), `net/mod.rs`, `main.rs` (proba) | salutul, cheia, criptarea, `CEC2`, parola unică | `telecomanda-cec3`, `telecomanda`, `telecomanda-fereastra`, `telecomanda-releu`, `telecomanda-reporneste` | ~12 min (toate 5) |
| 3 | `telecomanda/intrari/` | mouse, taste, text de la distanță (`m` / `k` / `t` / `sus`), doar cu control | `net/telecomanda*.rs`, `net/telecomanda_intrari.rs` (nou), `ui/mod.rs`, `ui/server.rs`, `main.rs` (proba) | parola, cine are control, criptarea, rândurile vechi | `telecomanda-intrari` | ~5 min |
| 4 | `telecomanda/schimb/` | text copiat și fișiere în ambele sensuri | `net/telecomanda.rs`, `net/telecomanda_schimb.rs` (nou), `net/telecomanda_intrari.rs` (1 rând), `main.rs` (proba) | `copiaza` / `lipeste` / `primeste` de azi, regula numelor-cheie | `telecomanda-schimb` | ~5 min |
| 5 | `note-ec1/` | `run kronos … --note-ec1 <dosar>`: notele EC-1 (N1–N5, raportul, cele 20) ca unealta Kronos; o rulare oprită se reia (EC1-3) | `main.rs` (proba) | motorul, tokenizerul, `--examen`, antrenarea | `kronos-note-ec1`, `kronos-kgr` | ~12 min |
| 6 | `desfacere/` | `run desface …`: examenele desfăcute fără Python, la octet | `main.rs` (proba) | `kronos`, lista albă a modului automat | `desface`, `lansator` | ~4 min |
| 7 | `verifica-pachet/` | `antrenare verifica-pachet [nume\|dosar] …`: e bun pachetul pentru o noapte? | `shell/antrenare_verifica_pachet.rs` (nou), `shell/mod.rs` | `antrenare pachet`, `copiaza-pachet`, lista albă | `verifica-pachet` | ~2 min |
| 8 | `note-r4/` | `run note-r4 noteaza\|scurgeri …`: nota R4 fără Python (și .parquet) | `main.rs` (proba) | `kronos`, `desface`, lista albă | `note-r4` | ~2 min |
| 9 | `desface-parquet/` | `run desface context … --parquet <fișier>`: C2 / C3 direct din parquet | `main.rs` (proba) | crate-ul `desface_examene`, `pagina`, mesajele vechi ale lui `desface` | `desface-parquet`, `desface` | ~4 min |
| 10 | `aduna-pachet/` | `antrenare aduna-pachet <vechi> <nou> <iesire> …`: pachetul nopții din dosarul vechi + cele 3 fișiere ale lui Kronos; și `verifica-pachet` la zi (opțiunile noi, `ATENTIE`) | `shell/antrenare_aduna_pachet.rs` (nou), `shell/antrenare_verifica_pachet.rs`, `shell/mod.rs` | `copiaza-pachet` (dosarul nopții e refuzat ca ieșire), antrenarea, lista albă | `aduna-pachet`, `verifica-pachet` | ~6 min |
| 11 | `note-examene/` | `run note-examene rationament\|planificare\|context\|cod …`: notele celor patru examene noi fără Python (și `--doar-c1` al contextului de la 24 dec) | `main.rs` (proba) | `kronos`, `desface`, `note-r4`, lista albă | `note-examene` | ~5 min |
| 12 | `construieste-r4/` | `run construieste-r4 --dest D [--al-doilea propriu]`: itemii R4 tăiați din PDF-uri fără Python (`construieste_r4` + `pdf_text_r4`), apoi `note-r4` pe același dosar | `main.rs` (proba) | `user/src/pdf.rs`, `note-r4`, rețeaua (`aduce.py` rămâne afară), lista albă | `construieste-r4` | ~5 min |
| 13 | `memoria/` **(NELEGAT)** | `run kronos … --memoria <tabel>`: amestecul `numarari` la alegerea greedy, oprit implicit | `main.rs` (proba) | `kgr.rs`, antrenarea, notele, `--gpu` | `kronos-memoria`, `kronos-kgr`, `kronos-note-ec1` | ~15 min |

**În total, fără `memoria`:** 12 legări, 19 scenarii QEMU; aici ~75 de minute plus ~5 minute de `cargo check` / teste de crate (`--fara-qemu` singur: 104 s, cu construirea dinainte). Pe TUF / cu KVM: mai repede. **Legările 7 și 10 merg împreună** cu crate-ul din `pachet/SUMA.txt`: `verifica-pachet` singur, cu crate-ul nou, își refuză pachetul de probă (amestecul cu spații, regula nouă `comanda_os`); a zecea îl aduce la zi.
Niciuna nu schimbă `kernel/src/` fără proba ei, în afară de: consola (`shell/`: legările 1, 7, 10, doar comenzi noi, citire de
fișiere și scriere doar în dosarul cerut la 10) și Telecomanda (`net/telecomanda*`, `ui/`: legările 2–4, toate după `salut 1 cec3`;
o pagină veche merge exact ca azi). Avertismentele nucleului: ca baza, cu toate legările (pe `8b2923cc` 44 / 116 / 108; pe `be9219b7` **45 / 116 / 108** — al 45-lea e al bazei).

## Ce a ieșit aici, a treia tură (24 dec, 20:57 – 23:00, bazele `b04649d1` și `49ad1288`)
**Ce s-a schimbat pentru voi:** reparațiile celui de-al doilea cititor sunt acum **în legări**. `reparatii-5/PK-2`, `DS-1` și `EC1-1-2` **nu se mai aplică separat** (s-ar bate).
| Legarea | Ce a intrat (codurile din `e25-revizie-os/LEGARI-CITITE.md`) |
|---|---|
| `pachet` | LG-1 / LG-2: fără revizia Cyber-GPU în context; `kernel/Cargo.lock` îl completează prima construire; PK-2 |
| `note-ec1` | EC1-1, EC1-2 (scenariul are acum `timeout=900`; aici a ținut 416 s) |
| `desfacere` | DS-1, DS-2 |
| `desface-parquet` | DP-1; un caz cu pagini v1 adevărate (scrisesem greșit că era deja: vezi `CITESTE.md`) |
| `aduna-pachet` | AP-1, VP-1 |
| `note-r4`, `note-examene`, `construieste-r4` | NE-1, CR-1, CR-3 (și aceeași scriere la `note-r4`) |

`cec3`, `intrari`, `schimb`: neschimbate. `verifica-pachet`, `memoria`: doar rândurile de context. Rămân: EC1-3 – EC1-5, SC-1, SC-2, IN-1, DS-3, NR-1, NR-2, DP-2.

| Proba | Rezultat |
|---|---|
| `aplica-toate.sh … --fara-qemu --cu-memoria` pe clone curate, la `b04649d1` și la `49ad1288` (P6-609) | **`TOATE TREC`** la amândouă: 13 legări, avertismente 45 / 116 / 108 = baza, `user/` 0 erori |
| doar aplicarea: pe `be9219b7` și pe o copie cu o revizie Cyber-GPU inventată în `kernel/` | se aplică toate 13 |
| QEMU la `b04649d1` (toate 13 legările) | 17 scenarii trec: toate din tabelul mare de sus, fără `antrenare-pachet`, `kronos-note-ec1`, `kronos-memoria` (nerulate acolo până la capăt: am șters eu din greșeală dosarul probei) |
| QEMU la `49ad1288` (P6-609 a schimbat `rename` / `remove` pe disc) | 7 / 7: `kronos-note-ec1`, `antrenare-pachet`, `kronos-memoria`, `desface`, `aduna-pachet`, `telecomanda-schimb`, `lansator`; celelalte 13 nu au fost rulate din nou pe baza asta |
| martorul: probele noi cu **codul vechi** (`desface`, `desface-parquet`, `note-r4`, `note-examene`, `construieste-r4`, `antrenare-pachet-refa`; DS-2 separat) | pică toate, fiecare la cazul ei nou, deci probele prind greșelile. Fără martor: EC1-1, EC1-2, AP-1, VP-1 |

## Ce a ieșit aici, a doua tură (24 dec seara, baza `be9219b7`)
| Proba | Rezultat |
|---|---|
| `main` s-a mișcat (`8b2923cc` → `be9219b7`, P6-607, Cyber-GPU `bed4c46`): legările de dinainte | 9 din 10 se aplicau; **`pachet/` se bătea** doar la rândurile de context din `kernel/Cargo.toml` / `kernel/Cargo.lock` (revizia `cyber-gpu`): refăcută pe baza nouă, aceleași adăugiri |
| `aplica-toate.sh … --fara-qemu --cu-memoria` pe o clonă curată (13 legări, cu `note-examene` și `construieste-r4`) | **`TOATE TREC`**: avertismente 45 / 116 / 108 = baza; `user/` 0 erori; teste: `codec` 9, `intrari` 8, `schimb` 8, `note_r4` 2, `note_examene` 1, `numarari` 11 (0 pică) |
| QEMU, pe copia cu cele zece + `note-examene`: `note-examene`, `note-r4`, `lansator`, `desface` | `note-examene` **60 / 60** = Python; `note-r4` 40 / 40, `lansator`, `desface` trec (tools/test.sh: 4 / 4) |
| QEMU `construieste-r4`, pe copia cu cele unsprezece + ea | **28 / 28** = `construieste.py` (sumele fișierelor, ecranul, codul); vezi `construieste-r4/CITESTE.md` |

## Ce a ieșit aici (24 dec, baza `8b2923cc`)
| Proba | Rezultat |
|---|---|
| `aplica-toate.sh … --fara-qemu` pe o clonă curată (10 legări) | **`TOATE TREC`**: 10 / 10 `git apply --check` + `git apply`; avertismente 44 / 116 / 108 = baza; `user/` 0 erori; teste: `codec` 9, `intrari` 8, `schimb` 8, `note_r4` 2 trec (0 pică); 104 s |
| aceeași copie față de cea probată în QEMU (mai jos) | aceleași fișiere, la octet (`diff -r`, fără `build/` și `Cargo.lock`) |
| `aplica-toate.sh` întreg (cu QEMU), primele 9 legări + crate-ul nou | 15 scenarii **trec**: `telecomanda`, `telecomanda-cec3`, `-schimb`, `-reporneste`, `-releu`, `-fereastra`, `lansator`, `desface`, `desface-parquet`, `note-r4` (40 / 40 = Python), `kronos-kgr` (118), `kronos-note-ec1` (= unealta Kronos, N1 ≤ 2,46e-7), `antrenare-pachet`, `antrenare-pachet-refa`, `telecomanda-intrari`* |
| \* `telecomanda-intrari` | a picat o dată cât rulam **două** QEMU-uri deodată (clientul a tăcut 30 s, sesiunea s-a închis: întârziere, nu cod); rulat din nou singur: **trece** |
| `verifica-pachet` vechi cu crate-ul nou (fără a zecea) | pică, cum am scris înainte în `aduna-pachet/PREDICTIE.md`: `OS-ul ar refuza comanda_windows: cuvantul "wiki=0.1,web=0.1,…"` — de aceea 7 + 10 împreună |
| cu a zecea (`aduna-pachet`): `verifica-pachet`, `aduna-pachet` | **trec** (23 + 23 de verificări, `after-aduna-pachet` OK); rândurile = programul Linux (`aduna-pachet/CITESTE.md`) |
| toate 11 (cu `memoria`) | se aplică; `cargo check`: 0 erori, 44 / 116 / 108; `user/` 0 erori (QEMU `kronos-memoria` rulat la 15:58 pe `4022d32b`, nu din nou acum) |

## Ce rămâne pentru sesiunea OS / Laborator (din `CITESTE.md` al fiecăreia)
- Lista albă a modului automat: niciuna nu o atinge (`run desface`, `run note-r4` intră odată cu scenariul lanțului întreg — hotărârea
  centrului 13:32; `antrenare verifica-pachet` / `aduna-pachet` — de hotărât, dacă le vreți într-un `teste.txt`).
- Pe workstation, înainte de noaptea B: `antrenare aduna-pachet …` pe dosarele adevărate, apoi `antrenare verifica-pachet <nume> --minute 304
  --forma 16x768` (vezi `aduna-pachet/CITESTE.md`).
- Scenariile noi nu sunt în `tests/durate-ci.txt`.
- Imaginea `tests/screens/telecomanda-fereastra.png` o rescrie `tools/test.sh`; scriptul o pune la loc (nu e a legărilor).

## A patra tură (25 dec, 00:10, fără depozitul OS): R15-1 și R16-2 sunt în legări
- `note-r4`, `note-examene`, `construieste-r4`: scrierea fișierului lasă o copie întreagă după orice oprire. `reparatii/R15-1/reparatie.diff` **nu se mai aplică**.
  Probat pe Linux, peste un disc simulat; `cargo check` pe OS doar pentru forma dinaintea lui R16-2 (de `e25-revizie-os`); **QEMU: nu**.
- **Întâi R16-1 (nucleu, `e25-revizie-os/reparatii-5/R16-1/reparatie.diff`, cu commit: scriptul cere o clonă curată), apoi legările.** Fără ea, o redenumire tăiată de curent poate strica un fișier la
  rularea următoare, cu codul vechi și cu cel nou. `aplica-toate.sh` vă avertizează dacă lipsește, dar nu se oprește. Avertismentul l-am probat pe un depozit fals.
- Crate-urile legate, comparate azi cu hub-ul: la zi, în afară de `telecomanda/schimb` (forma T1-d, oprită de centru) și `pachet_kronos` (în hub are module noi
  de curățare a textului; cele folosite de legări sunt neschimbate).

### Întrebări pentru sesiunea OS (cer codul OS-ului, pe care nu-l am)
1. Pe `main`-ul vostru de acum trece `aplica-toate.sh <hub> <clona> --fara-qemu`? Ultimul pe care am probat: `49ad1288`. Dacă scrie `PICA: git apply --check …`,
   ajunge să puneți rândul acela în hub: refac legarea după el.
2. Intră R16-1 înaintea legărilor? Dacă nu, spuneți, ca să scriu asta în fiecare `CITESTE.md`.
3. Trec `tools/test.sh note-r4 note-examene construieste-r4` cu forma nouă?

## A cincea tură (25 dec, 01:00–01:40, baza `49ad1288`): QEMU pentru forma R15-1 + R16-2, proba R16-1
Depozitul OS (public) s-a putut clona din nou, doar pentru citire, iar mediul de aici a putut construi imaginea și porni QEMU 8.2.2 (fără KVM; `tools/env-check.sh --install`).
Totul pe o clonă a mea, nimic urcat în depozitul OS. Predicția: `PREDICTIE-TURA5.md`.

| Proba | Rezultat |
|---|---|
| cele 8 reparații ale revizorului pe `49ad1288` (ordinea din `stare/e25-revizie-os.md`), commit local `0fb683cb` | se aplică toate |
| `aplica-toate.sh <hub> <clona> --fara-qemu --cu-memoria` pe `0fb683cb` | **`TOATE TREC`**, 13 legări, avertismente 45 / 116 / 108 = baza, `user/` 0 erori, testele crate-urilor 0 pică, 101 s |
| `tools/test.sh note-r4 note-examene construieste-r4 desface lansator`, pe aceeași copie | **5 / 5 trec**: `note-r4` 40 / 40, `note-examene` 60 / 60, `construieste-r4` 28 / 28 = Python (răspunsul la **întrebarea 3**: da) |
| `disc-propriu` + proba R16-1 în QEMU (`reparatii/R16-1-qemu/`), cu R16-1 | trece (22 de verificări); **martorul fără R16-1 pică** (`test: R16-1: dupa stergerea lui .part`) |
| aceeași probă peste cele 13 legări | se aplică; `disc-propriu` trece |

Nu am rulat din nou celelalte 15 scenarii ale lui `aplica-toate.sh` (telecomanda, pachetele, `kronos-*`) pe forma de acum: ultima lor rulare e cea dinaintea lui R15-1 (mai sus).
Întrebarea 1 (`--fara-qemu` pe `main`-ul vostru) are răspuns de la `e25-revizie-os` și de aici pentru `49ad1288`; rămâne doar dacă `main` se mișcă. Întrebarea 2 rămâne a voastră.

## A șasea tură (25 dec, 01:56–03:10, bazele `49ad1288` și `432463b0`): celelalte 15 scenarii și EC1-3
Tot pe clone ale mele, QEMU fără KVM, câte un scenariu odată. Predicțiile: `PREDICTIE-TURA6.md`, `note-ec1/PREDICTIE-EC1-3.md`.

**Ce s-a schimbat pentru voi:** doar `note-ec1/legare.diff`. O notare EC-1 oprită la mijloc (ceasul listei, pană de curent) nu mai pierde tot: **același rând** pus din nou
continuă de unde a rămas (EC1-3, locul 2 la `e25-revizie-os`). Nimic nou în nucleu în afară de probă. `memoria`: doar un rând de context. Vezi `note-ec1/CITESTE.md`.

| Proba | Rezultat |
|---|---|
| 8 reparații ale revizorului + 13 legări, `aplica-toate.sh --fara-qemu --cu-memoria`, pe `49ad1288` și pe `432463b0` (P6-610) | **`TOATE TREC`** la amândouă, avertismente 45 / 116 / 108 = baza |
| QEMU pe `49ad1288`: `telecomanda`, `-cec3`, `-intrari`, `-schimb`, `-reporneste`, `-releu`, `-fereastra` | 7 / 7 trec la prima rulare |
| QEMU pe `49ad1288`, cu EC1-3: `kronos-note-ec1` (747 s cu construirea), `kronos-kgr` (118 verificări), `kronos-memoria`, `desface-parquet`, `verifica-pachet`, `aduna-pachet`, `antrenare-pachet-refa`, `antrenare-pachet` | 8 / 8 trec la prima rulare |
| martorul EC1-3: proba nouă cu programul vechi | pică (nu există jurnal) |

Cu cele 5 din tura a cincea, **toate cele 20 de scenarii ale lui `aplica-toate.sh` au trecut pe forma cu R15-1 + R16-2 + R16-1**. Pe `432463b0` QEMU nu l-am rulat:
P6-610 schimbă doar `tools/verifica-rand.py` și două documente. Rămâne a voastră întrebarea 2 (R16-1 înaintea legărilor).

## A șaptea tură (25 dec, 03:55–04:26, baza `09b9240d`): P6-611 a pus în `main` trei reparații ale revizorului
`main` = `09b9240d` (P6-611 `39556887`: R14-1 + R10-1 + R10-3 în `gpu_i14.rs`; restul documente). Predicția: `PREDICTIE-TURA7.md`. Legările: **neschimbate**.

| Proba | Rezultat |
|---|---|
| `432463b0` + R10-1, R10-3, R14-1 ale revizorului, față de `09b9240d` | `gpu_i14.rs` identic la octet: cele trei **nu se mai aplică** |
| restul lanțului pe `09b9240d`: R5-1, R8-1, R8-2, R16-1 (`e25-revizie-os/reparatii-5/`) | se aplică toate patru |
| `aplica-toate.sh --fara-qemu --cu-memoria` peste ele | **`TOATE TREC`**, 13 legări, 45 / 116 / 108 = baza, 184 s |
| QEMU: `lansator`, `desface`, `kronos-note-ec1` | 3 / 3 trec la prima rulare; celelalte 17 nu le-am rulat din nou (P6-611 atinge doar drumul de antrenare pe placă, pe care nicio legare nu-l atinge) |

**Pe `09b9240d`, ordinea pentru voi:** R5-1, R8-1, R8-2, R16-1 (cu commit), apoi `aplica-toate.sh`. Întrebarea 1: da, pe `09b9240d`. Întrebarea 2 rămâne a voastră.

## A opta tură (25 dec, 04:56–05:15, doar din hub, fără depozitul OS): R20-1, R20-2 și cele 20 scrise întregi
**Ce s-a schimbat pentru voi:** doar `note-ec1/legare.diff` (`user/src/ec1.rs`, și `user/build.rs`, nou în legare). `reparatii-5/R20-1/` **nu se mai aplică separat**. Ordinea din a șaptea tură
rămâne: R5-1, R8-1, R8-2, R16-1 (cu commit), apoi `aplica-toate.sh`.

| Proba | Rezultat |
|---|---|
| codul notării din diferență, pe Linux, peste un disc simulat, tăiat la fiecare schimbare (`note-ec1/proba/test_reluare/`) | 4.608 / 4.608 = rularea neîntreruptă; a găsit și un defect (cele 20 rămâneau rupte), reparat |
| jurnalul altui motor | cheia veche: 3 / 633 note bune; cheia nouă: 633 / 633 |
| `aplica-toate.sh`, `cargo check`, QEMU pe forma asta | **nu** — rândurile din turele 6–7 pentru `kronos-note-ec1` sunt pe forma dinainte. De rulat: `tools/test.sh kronos-note-ec1` |

## A noua tură (25 dec, 05:56–06:16, doar din hub, fără depozitul OS): redenumirea tăiată lasă un nume gol (R21-1)
**Ce s-a schimbat pentru voi:** `note-ec1/legare.diff` (R21-1 al revizorului, neschimbată: `reparatii-5/R21-1/` **nu se mai aplică separat**), `desfacere/legare.diff` (același defect, găsit și
reparat aici; un caz nou în scenariul `desface`) și `aplica-toate.sh`: **se oprește dacă R16-1 nu e în nucleu** (înainte doar avertiza; `--fara-r16-1` îl lasă să meargă). Fără R16-1, forma nouă
poate strica un fișier străin după o pană. Celelalte legări: neschimbate.
**Ordinea, pe `09b9240d`:** R5-1, R8-1, R8-2, R16-1 (`e25-revizie-os/reparatii-5/`), commit, apoi `aplica-toate.sh`. Întrebarea 2 are răspuns de la revizor: R16-1 întâi, da.

| Proba (SIMULARE pe Linux, disc ca un FAT, tăiat și în stările din mijlocul redenumirii) | Rezultat cu R16-1 |
|---|---|
| `note-ec1` (`proba/test_reluare/`) | 4.608 / 4.608 și 288 / 288; martorul fără R21-1: 222 / 260 |
| `desface` (`desfacere/proba/test_taiere/`, nouă) | 0 blocate din 736 de combinații (cinci examene); codul vechi: 128 din 668 |
| `note-r4`, `note-examene`, `construieste-r4` (`reparatii/R15-1/proba/`, lărgită) | 0 discuri stricate din 172 + 79, 172 + 79 și 17.194 + 15.921 de combinații; codul neschimbat |
| `aduna-pachet`: doar citit | refuză dosarul cu `.incomplet` și spune de ce: nimic de reparat |
| crate-urile legate față de hub | la zi, în afară de `telecomanda/schimb` (forma T1-d, oprită de centru); `pachet_kronos` are module noi, cele folosite de legări sunt neschimbate |
| `aplica-toate.sh`: oprirea fără R16-1, `--fara-r16-1`, trecerea cu R16-1 | probate pe un depozit fals, doar până la prima legare |
| `git apply` pe OS, `cargo check`, QEMU pe forma turei 9 | **nu**. De rulat: `tools/test.sh kronos-note-ec1 desface desface-parquet` |

`telecomanda/schimb` (oprită, doar citit): un fișier primit poate rămâne și el gol dacă pana cade exact la redenumire; de văzut când se reia legarea.
P6-612 (`8da513c`, `--rata-pe-pas`) nu l-am probat cu legările: `stare/cyber-universe.md` îl dă drept candidat; e pe drumul antrenării, pe care legările nu-l ating (probabil).

## A zecea tură (25 dec, 06:55–06:57, doar din hub, fără depozitul OS): nicio legare schimbată
**Ordinea de acum, pe `767590ae` (P6-612):** aceeași — R5-1, R8-1, R8-2, R16-1 (`e25-revizie-os/reparatii-5/`), commit, apoi `aplica-toate.sh`. Opțional, separat: R22-3 al revizorului.

| Ce | Rezultat | Cine |
|---|---|---|
| lanțul de patru + 12 legări (forma turei 9, fără `memoria`), `aplica-toate.sh --fara-qemu`, pe `767590ae` | **`TOATE TREC`**, 45 / 116 / 108 = baza, `user/` 0 erori, 123 s | `e25-revizie-os`, trecerea 22 (nu eu) |
| `note-ec1` și `desfacere` din tura 9, citite de al doilea cititor | corecte, nimic de reparat (`desfacere`: „probabil”, citită o dată) | `e25-revizie-os` |
| crate-urile legate din hub (`e25-note`, `e25-pachete`, `e25-memoria`, `telecomanda`) de la tura 9 | niciun fișier schimbat; `codec` și `intrari` au sumele predate; `schimb` tot în forma T1-d, oprită | eu |
| fișierele atinse de cele patru reparații și de R22-3, față de cele atinse de legări | niciunul comun | eu |
| QEMU pe forma turei 9 | **nu, de nimeni**. De rulat: `tools/test.sh kronos-note-ec1 kronos-kgr desface desface-parquet` | sesiunea OS |

DS-3, NR-2, DP-2, EC1-4, EC1-5 (mărunte sau lente, nicio pierdere de date) rămân dinadins: o schimbare acum ar strica forma abia probată pe `767590ae`, iar aici nu o pot compila pe OS.

**`telecomanda/avertizare` (T2-c): nelegată.** Mi-a fost predată și mie, cu „da”-ul centrului din 24 dec 22:39, dar nu e în lista de mai sus: atinge salutul și cine are controlul, pe care sarcina mea
le oprește, și cere codul OS-ului. Întrebarea e la centru. Suma e cea predată (`9b134bf4…`), 7 / 7 teste trec aici (rulare fără predicție scrisă). Dacă o leagă cineva, vine după `cec3` și `intrari`, iar
sesiunea OS răspunde întâi la cele patru întrebări din `telecomanda/CONTROL-CU-AVERTIZARE.md` §E.
