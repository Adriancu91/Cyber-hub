# C-216 nota 1 ian 04:05 / 04:16 — partea OS-ului pentru a doua antrenare (16 × 768, după pasul 193.803)

Sesiunea OS, 1 ian 2027, 04:38–04:50, P6-736. Citit în codul lui **`cc24ac5` (cand-908k)**, nu pe `main`. Nimic nu a rulat pe placă.
**Lista de pornit e acum `LISTA-NOAPTEA-2-CONTINUARE.txt` (varianta A-scurt, §0).** §4 „Varianta B” e greșită pe `cc24ac5` (vezi §0).

## 0. ÎNDREPTARE (sesiunea OS, 1 ian 05:40–06:10, P6-738) — citiți întâi aceasta; bate §4 „Varianta B” și rândul 1 din §7
- **Greșeala mea din 04:50: varianta B NU merge pe `cc24ac5`.** Revizia motorului a găsit-o (`echipa-25/e25-revizie-motor/RETETA-N2.md` §1) și am
  urmărit-o și eu în cod: `pachet_kronos/src/noapte.rs` r. 484–486 pune refuz pentru orice `reteta` ≠ 1 („noaptea (--faza-bucati) cere rețeta 1”),
  iar la rețeta 0 K-ul cerut e 1 (r. 475), pe când `ferestre.bin` al lui Kronos are K 4 → încă un refuz (și în `copiaza-pachet`). Pe placă:
  `verifica-pachet` = `REFUZAT`, rândul nopții `NU A RULAT`, `punct.ck` neatins — se pierdea doar o pornire. Am scris B fără să-l trec prin
  `noapte::verifica`; `verifica-rand.py` citește doar cuvintele rândului, nu pachetul. **Am rulat din nou `sim-n2/` al reviziei** pe `pachet_kronos` din `cc24ac5` și
  `gpu-compute` `29fecfc`: ieșirea e **identică la rând** cu `rezultat_n2.txt` (B-KRONOS, B-K1, A-ZERO: REFUZAT; **A-SCURT: BUN**, `check_windows` bun).
  De acum orice listă nouă a mea trece și prin `verifica` pe o rețetă de probă, nu doar prin `verifica-rand.py`.
- **Lista bună pe `cc24ac5`, fără cod nou = varianta A cu o fază pe bucăți foarte scurtă („A-scurt”):** fișierul **`LISTA-NOAPTEA-2-CONTINUARE.txt`**
  (763 o., SHA-256 **`cd0e7b02d05c7322fec64b2065036a2744606791a9cf761a6ff5b165b113251c`**, și în `.sha256`) cu cifrele lui Kronos:
  `<NUME>` = `linia_noua_16x768_n2`, `<PASI>` = `126500`, `<ORE>` = `15`. Rândul plăcii de două ori, cu `--faza-bucati`, **fără** `--adunare-fara-acc`
  (OS-ul îl refuză lângă bucăți, P6-671). `tools/verifica-rand.py` pe codul lui `cc24ac5`: **PRIMIT** toate rândurile (10 rânduri, 0 refuzate).
- **Ce trebuie să scrie Kronos în `reteta.json` (S267), ca să treacă `verifica-pachet`:** `reteta` **1**, `k` **4**, `minute` 720, `minute_bucati` **> 0**
  (revizia a simulat 1 minut: BUN; codul cere doar > 0, r. 129), `faze.bucati_secunde` = `minute_bucati` × 60, `faze.k_bucata` 4, `comanda_windows`
  făcută de unealtă din argumente (cu `--reteta 1 --minute-bucati …`). `ferestre.bin` cu K 4 rămâne cel făcut (`9352609e…144a`): unealta de amestec nu citește rețeta.
  Rata, încălzirea (36 min) și răcirea (180 min) rămân ale lui Kronos; faza de 1 minut cade în primul minut al încălzirii (rata ≤ ~3 % din vârf, greutățile abia se mișcă).
  **Înainte de stick:** `reteta.json` final trece pe procesor prin `noapte::verifica` (unealta lui Kronos cu `--os`, sau `sim-n2/` al reviziei) — `BUN` acolo = `BUN` pe placă.
- **Prețul lui A față de B:** fără „fără `acc`” pasul are ~349,5 ms, nu ~344,6 ms → în 12 h ~123.950 de pași (~1,4 % mai puțini), tot sub 126.500, deci se oprește ceasul, nu ferestrele.
  „Fără `acc`” pentru noaptea 3 = cod nou (rețeta 0 cu K 1 în `verifica-pachet` + o probă) — îl pun în coada OS, nu pentru noaptea 2.
- **Ce se citește acum în raport (înlocuiește rândul 1 din §7):** rândul 1 = faza pe bucăți (~1 min, ~500 de pași): pierderea lui **nu** e pe simboluri,
  deci „2,0–3,0” nu se aplică aici (în noaptea 1 faza s-a încheiat pe la 5,2). Dovada startului: rândul `startul din pachetul Kronos … start_f32.kgr 505773728 octeti,
  SHA-256 7dd7f930…`. Rândul 1 se încheie cu punctul de la capătul fazei (~1–2 min după pornire). **Pierderea de judecat = primul pas al rândului 2 (pe simboluri):
  ~2,3–2,6**; pe la 9,85 = startul nu e modelul nopții 1 → oprim.
- **RO84-2 (revizia OS) pe `cc24ac5`, doar de mână:** un `punct-deoparte: NU` nu oprește rândul, iar cu faza de 1 minut primul punct scrie peste `punct.ck` la ~1–2 min.
  Deci centrul citește rândul `punct-deoparte` (`GATA` sau „e deja deoparte”) **înainte** de a lăsa lista să treacă de el; dacă a rămas un `.nou` de la o pană, lista
  nu se pune din nou până nu se hotărăște (se pierd doar m și v; greutățile lui 193.803 sunt pe disc, pe stick și în start). Oprirea automată = candidatul următor (diff-ul `reparatii-5/T84/`).
- **Proba de 200 de pași (cererea lui Kronos):** codul nu o cere (lista pornește cu `verifica-pachet`; orice refuz oprește înaintea oricărei scrieri). Dacă centrul o vrea,
  e gata: **`LISTA-PROBA-200-N2.txt`** (417 o., `746a7461…3340d`, PRIMIT), ca proba din 31 dec pe pachetul nou: fără `--punct-513`, nu scrie `punct.ck`, ~15 min.
  Ea vede startul (pierderea pasului 1 **clar sub 9,85**), nu faza pe bucăți și nici trecerea. Părerea mea: nu e nevoie; `verifica` pe procesor prinde ce ar fi prins ea.
- **După noapte, modelul pe stick (nota centrului 05:26 (1) și R83-1): listă separată, `ore-max 2`** — `LISTA-MODEL-PE-STICK-N2.sablon.txt`
  (`ceas 30` · `ore-max 2` · `antrenare punct-513` · `antrenare model-pe-stick <N>` · `antrenare punct-513`), cu `<N>` citit din raport. Nu în lista nopții:
  pasul de capăt nu se știe dinainte. Scrierea pe stick (~137 KB/s, 3.688 s pentru 505 MiB) o caut și o repar în C-221 (B), pentru un candidat nou.

## 1. START sau PUNCT — răspunsul limpede: **din START** (pe `cc24ac5` nu se poate altfel)
- **Din PUNCT (greutăți + m + v + pasul AdamW) NU se poate fără cod nou.** `punct.ck` de acum (pasul 193.803) are `oprit: buget`. Pe `cc24ac5`
  (`gpu_i14.rs`, `ckpt_513_find`, r. 24876–24879) un punct oprit la buget e „al unei rulari terminate … il rescriu”: niciun rând nu-l continuă.
  Și un rând cu altă rețetă sau alt pachet (rată nouă, ferestre noi, altă sămânță) are altă semnătură / alt start (r. 24863–24869) → la fel, nu-l ia.
  Deci „continuare din punct cu rețetă nouă” cere cod nou pe placă → nu pentru noaptea 2 (regula centrului: fără cod nou).
- **Din START = merge acum, fără cod nou:** pachetul nou are ca `start_f32.kgr` **chiar modelul nopții 1**, `model_513_pas_193803.kgr`
  (505.773.728 o., `7dd7f930…ba14`), pus **neschimbat** (doar redenumit). Pe `cc24ac5` el trece: e KGR1 `kronos_gpt` F32, are cheile startului nopții 1
  (modelul le poartă, doar `sursa` e înlocuită: `antrenare_model513.rs` `carried_keys`), forma 16 × 768 (`start_params_513`, `antrenare_mini.rs` r. 1116–1146).
- **Ce înseamnă pentru ceas și rețetă:** rularea e NOUĂ: pasul 1, ceasul rețetei de la 0, **m și v de la zero** (AdamW „rece”). Greutățile învățate rămân
  (pierderea ar trebui să pornească pe la ~2,3–2,5, nu de la 9,85). Pentru că m și v pornesc de la zero, **rețeta are nevoie iar de o încălzire** (scurtă —
  cât, spune Kronos); rata de vârf și răcirea sunt ale lui Kronos. Nicio oră nu se pierde cu „recitirea” punctului: startul se citește în câteva secunde.
- **Datele amestecate din nou (condiția 1 a lui Adrian):** `ferestre.bin` nou, făcut de Kronos cu altă sămânță, pe **același** `index.json` (aceleași 38 de bucăți).
  Semnătura rândului are amprenta noului `ferestre.bin` (K5), deci nu se poate amesteca cu rularea nopții 1.

## 2. Pachetul pe stick — ce se copiază de fapt
- Forma pachetului = ca în noaptea 1 (`P6-717`, probată pe placă: `PACHET BUN`, `BUN`): dosar nou pe stick `E:\antrenare\pachete\<NUME>\`
  (propun `linia_noua_16x768_n2`), **cu toate fișierele lui**: `FORMAT.md`, `ferestre.bin` (nou), `reteta.json` (nou), `start_f32.kgr` (= modelul nopții 1),
  `index.json` (același), cele 38 de bucăți (aceleași) și `SHA256SUMS` peste toate.
- **Pe discul OS-ului se copiază doar ce s-a schimbat** (`antrenare_copiaza_pachet.rs` r. 255–261): bucățile și `index.json` sunt deja în
  `/disk/antrenare/pachet` cu aceeași sumă → `deja pe disc, acelasi SHA-256` (se recitesc doar, ~1 GB, zeci de secunde); se copiază `ferestre.bin`, `reteta.json`,
  `FORMAT.md` și `start_f32.kgr` (~0,5 GB).
- **Dar pe stick bucățile trebuie să fie în dosarul nou** (r. 177–180: fiecare nume din `SHA256SUMS` se caută în sursă; lipsa unuia = `nimic scris`), iar
  `verifica-pachet <NUME>` cere ca `SHA256SUMS` să acopere exact fișierele dosarului. Deci centrul pune pe stick dosarul întreg (~1,5 GB), nu doar fișierele noi.
  Dosarul vechi `linia_noua_16x768` poate rămâne (nu se șterge nimic).

## 3. Acordul, copia punctului, `punct-nou`
- **FĂRĂ `antrenare punct-nou`.** Rândul nou scrie peste `punct.ck` fără acord, fiindcă modelul acelui punct e deja scos și are aceleași 16 straturi
  (`ckpt_513_guard`, `gpu_i14.rs` r. 24563–24566): raportul va spune `; punctul vechi (pasul 193803) e scos ca model: /disk/antrenare/punct-513/model_513_pas_193803.kgr (C-201 p.1)`.
  (În noaptea 1 acordul trebuia doar pentru că punctul vechi avea 12 straturi — T46-2.)
- **CU `antrenare punct-deoparte`, propus (~2–3 min):** copiază `punct.ck` 193.803 (1.447 MiB, cu m și v) la `/disk/antrenare/deoparte/punct-513-pas193803.ck`,
  recitit, aceeași sumă `b3f998af…9d50`. Nu e cerut de cod; e singura cale ca m și v ale nopții 1 să nu se piardă (dacă vreodată se scrie „continuare din punct”).
  Loc: ~216 GB liberi. Fără el lista merge la fel. **Centrul / reviziile aleg** — eu îl pun în șablon.
- O pană **înainte de primul punct al rândului 1** (~10–25 min): `reia 2` nu reia (punctul de pe disc e tot 193.803, al altei rulări) → centrul pune **din nou aceeași listă**;
  acum merge fără acord (modelul e scos), deci rândul 1 pornește iar de la pasul 1. `punct-deoparte` spune atunci `e deja deoparte … aceeasi suma; nimic scris`.
  Orice pană după un punct: `reia 2` continuă singur, ca în noaptea 1.

## 4. Șablonul listei — `LISTA-NOAPTEA-2-CONTINUARE.sablon.txt`
Trei cifre vin din pachetul lui Kronos: `<NUME>` (dosarul de pe stick), `<PASI>` = `ferestre.pasi` din `reteta.json` (și `--pasi` din `verifica-pachet`),
`<ORE>` din tabelul de mai jos. **Varianta A (faza pe bucăți din nou, ca în noaptea 1 — rândul scris de două ori):**
```
ceas 30
ore-max <ORE>
reia 2
antrenare copiaza-pachet <NUME>
antrenare verifica-pachet <NUME> --forma 16x768 --pasi <PASI>
antrenare punct-513
antrenare punct-deoparte
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 <PASI> --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250
<același rând, a doua oară>
antrenare punct-513
```
**Varianta B (fără faza pe bucăți — doar simboluri, un singur rând, cu „fără `acc`”) — REFUZATĂ pe `cc24ac5` (§0), nu se pune:**
```
ceas 30
ore-max <ORE>
reia 2
antrenare copiaza-pachet <NUME>
antrenare verifica-pachet <NUME> --forma 16x768 --pasi <PASI>
antrenare punct-513
antrenare punct-deoparte
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 <PASI> --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250 --adunare-fara-acc
antrenare punct-513
```
- **`tools/verifica-rand.py` pe codul lui `cc24ac5`:** PRIMIT pe toate rândurile de mai sus (cu `<PASI>` = 240000 ca probă; limita e 600.000), și pe
  `copiaza-pachet linia_noua_16x768_n2`, `punct-deoparte`, `model-pe-stick`.
- **Alegerea A / B e a lui Kronos** (dacă face iar faza pe bucăți). Pe `cc24ac5` `--adunare-fara-acc` e refuzat lângă `--faza-bucati` (P6-671), deci în A nu intră.
- **`model-pe-stick` NU e în listă, cu bună știință.** „Cu pasul” nu se poate scrie dinainte: pasul la care se oprește rețeta după ceas nu se știe
  (noaptea 1: 193.803 din 196.607). Fără pas, comanda recitește toate modelele vechi și scrie rândurile abia la capăt (noaptea 1: tăiată după 92 min).
  Deci după noapte centrul pune lista scurtă de azi, cu pasul citit din raport: `ceas 30` · `ore-max 2` (R83-1; era 1) · `antrenare punct-513` · `antrenare model-pe-stick <N>` · `antrenare punct-513`.
  (Codul nou — `model-pe-stick ultimul` și rândurile scrise pe parcurs — e sarcina OS următoare, pentru un candidat nou; nu pentru noaptea 2.)

**`ore-max` (~90 min peste socoteală).** Noaptea 1: 625 min de rețetă → 14:54 → 02:21 = 687 min de listă (+10 %: puncte, pornire). Noaptea 2 are în plus
~15 min fixe (copia startului, recitirea bucăților, `punct-deoparte`). Socoteala: `ore = ⌈(minute × 1,10 + 15 + 90) / 60⌉`.

| `minute` în rețeta lui Kronos | lista ține (socotit) | `ore-max` |
|---|---|---|
| 600 (10 h) | ~11 h 15 min | 13 |
| 660 (11 h) | ~12 h 21 min | 14 |
| 720 (12 h) | ~13 h 27 min | 15 |
| 780 (13 h) | ~14 h 33 min | 17 |
| 840 (14 h) | ~15 h 39 min | 18 |

„13–14 ore” de placă (Adrian) ≈ `minute` 660–720 de antrenare. Dacă Adrian a vrut 13–14 h de antrenare, rândul 780–840.

## 5. Tabelul OS (ce e în rândul nopții 1 · ce se poate adăuga acum, probat · ce nu și de ce) — doar steaguri care există pe `cc24ac5`
| Steag / ce a cerut Adrian | În rândul nopții 1? | Pentru noaptea 2 | Temei (măsurat) |
|---|---|---|---|
| „38 min cât 60” = faza pe bucăți K 4 (`--faza-bucati`) | DA | rămâne, dacă Kronos o vrea (varianta A) | noaptea 1, 250 min pe bucăți |
| viteza (`--viteza-513`, `--pas-q8-adunare-2`, `--zone-comune`, `--greutati-o-data`, `--p-impaturit`) | DA | rămân | noaptea 1, 349,5 ms / pas pe simboluri |
| „săritul părților” (`--fara-zone-moarte`) | DA | rămâne | noaptea 1 |
| paza (`--garda-scara --garda-creste 250`) | DA | rămâne | noaptea 1: 0 refaceri, scara 16384 |
| **„fără `acc`” (`--adunare-fara-acc`)** | NU | **DA, doar în varianta B** (pe bucăți OS-ul îl refuză) | `cand-886c`, 29 dec: identic la bit cu martorul, +434 MiB liberi, pasul 348,2 → 343,4 ms (−1,4 %) |
| „refolosirea calculelor” (`--act-comun`, `--ln-comun`) | NU | NU: nu grăbesc, doar eliberează memorie (+557 / +827 MiB) și **încetinesc** pasul (347,9 → 361,6 / 370,0 ms); ajută doar la un lot mai mare | `cand-908d`, 29 dec, identic la bit |
| lot mai mare în memoria eliberată | NU | NU acum: lotul și adunarea sunt ale pachetului (`ferestre.bin`: adunare 4, lot 6) și nicio rulare lungă cu alt lot nu e măsurată la 16 × 768 | (Cyber-GPU spune dacă are cifră) |
| `--adunare-loturi-8` (8 loturi pe pas) | NU | NU: cere alt pachet (lot 3 × 8), nemăsurat ca noapte la 16 × 768 | — |
| „ajutor din RAM / procesor” (`--ram-vram`, `--adam-ram`, `--stare-ram`, `--lot-ram`) | NU | NU: există doar pe lanțul vechi `--antrenare-mini`, nu pe rândul #513 | — |
| `--pierderi-ferestre` (pierderea fiecărei ferestre pe disc) | NU | NU: niciodată rulat pe placă; harta E-1 care l-ar folosi a picat în simulare | — |
| `--rata-pe-pas`, `--nefinit-unde`, `--trecere-proba`, `--ecran-ab`, `--mareste-*` | NU | NU: cuvinte de probă (nu scriu punct.ck / nu merg cu `--punct-513`) sau alt model | — |
| șabloanele, lista scurtă din RAM (A-1b) | — | țin de răspuns (C-220), nu de antrenare | nota centrului 04:16 |

## 6. De știut pentru Kronos (o socoteală din pachetul nopții 1, nu o măsurătoare nouă)
`reteta.json` al nopții 1: `ferestre` = 4.718.568 ferestre × 513 simboluri ≈ **2,42 mld. de simboluri văzute**, pe un șir de **482,6 mil.** → în medie
**~5 treceri** prin text deja în noaptea 1 (inegal pe surse: `gutenberg-t6t7` și `wikipedia-ro-w2` au câte ~1,7 mil. ferestre), nu una. O a doua noapte de
aceeași mărime ar face ~10 treceri în medie. Pentru paza „tocește pe de rost” contează cifra aceasta, nu „a doua trecere”.

## 7. Ce se așteaptă în raport (scris înainte; orice rând altfel = oprim și citim)
| Rândul | Așteptat |
|---|---|
| `copiaza-pachet <NUME>` | `reteta.json`, `ferestre.bin`, `start_f32.kgr`, `FORMAT.md` copiate; cele 38 de bucăți + `index.json` `deja pe disc, acelasi SHA-256`; `PACHET BUN` |
| `verifica-pachet … --forma 16x768 --pasi <PASI>` | `BUN: pachetul se poate folosi pentru noapte` |
| `punct-513` (întâi) | pasul 193803, 16 straturi, `oprit: buget`, `b3f998af…9d50`, 1.447 MiB |
| `punct-deoparte` | `GATA: … (pasul 193803) copiat la /disk/antrenare/deoparte/punct-513-pas193803.ck: 1447 MiB …; sha256 b3f998af…9d50 la amandoua` |
| rândul 1 | `startul din pachetul Kronos … start_f32.kgr 505773728 octeti, SHA-256 7dd7f930…`; `punctul vechi (pasul 193803) e scos ca model`; pornește de la pasul 1. Pierderea pasului 1: **B ~2,3–2,6**; **A** (pe bucăți, altă sarcină decât cea pe care s-a oprit modelul) mai sus, dar **clar sub 9,85** — pe la 9,85 = startul nu e modelul nopții 1 → oprim |
| A: rândul 2 / B: — | ca în noaptea 1: simbolurile din capătul fazei pe bucăți, oprit la bugetul rețetei |
| `punct-513` (capăt) | `punct.ck` pasul N, 16 straturi, `oprit: buget`; `model_513_pas_N.kgr` scris și recitit |
