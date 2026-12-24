# Runda a cincea (1) — Foaia de pornire a brațului B (16 × 768) pe drumul W, pentru centru

**e25-revizie-motor · 24 dec 2026, 09:33–09:45; adus la zi 10:35–11:05 pentru perechea (a) (nota centrului 10:10, `DECIZII.md` 09:36, Kronos `plan/coada.md` S232 „START B CONFIRMAT” 10:20) · doar citire de rapoarte și de cod (cloud, fără placă).**
- **Ce s-a schimbat la 11:05:** § „Perechea (a)” (jos) și rândurile 1, 3, 5 ale tabelului. Codul citit în plus: OS `antrenare_copiaza_pachet.rs`, `antrenare_ferestre.rs`, `antrenare_mini.rs:1116-1184`, `ciclu.rs:3963-3985`; Cyber-GPU `kgr1.rs:250-265`, `train.rs:90-181`, `model_mare.rs:702, 741-778`; Kronos `unelte/mareste_model.py` r. 1-105.
- **Codul citit:** OS `main` la `d6a92c8` (P6-601 inclus), Cyber-GPU `g0-g2-fundatie` la `ec9ead9`, Kronos `cyberspace` la `df6b791`.
- **Modelul rândurilor:** raportul fazei 1 a lui A `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-0007.txt` (aici „`0007` r. N”),
  al fazei 2 `ciclu-auto-20261224-0324.txt` („`0324` r. N”), raportul listei Q-20 `ciclu-20261224-0325.txt` („`0325` r. N”).
  La B rândurile au **același text**; se schimbă doar cifrele (numerele rândurilor vor fi altele: se caută după primele cuvinte, scrise aici).
- „Sigur” = urmărit de două ori (cod + raport, sau de două ori în cod). „Probabil” = citit o dată sau dedus. Nimic de aici nu a rulat pe placă.

## Pe scurt
1. **B încă nu poate porni azi** (sigur): pe `main` bucla nopții ia tot forma #513 de 12 straturi (`gpu_i14.rs:15273`, L2) și doar 2 / 4
   micro-loturi (`15472`, L3). Foaia de mai jos e pentru candidatul care le va avea (P6-602 `--adunare-loturi-8`, anunțat în `docs/plans/P6-601.md`).
2. **Drumul O (`--mareste-16`, P6-601) NU poate face noaptea B** (sigur, condiția citită de două ori: `gpu_i14.rs:15562-15563` refuză
   „nu cu faza pe bucati”; `patch_k` / `after_k` de la `15266-15269` sunt > 0 în ambele faze ale unui rând `--faza-bucati`). Rămâne doar **W**.
   P6-601 ajută totuși W: proba DP (verificarea 5) și rândul nou „pierderea pasului 1 … (biti 0x…)” (`gpu_i14.rs:20463-20468`).
3. **Verificarea 3 nu se poate citi în raportul fazei** (sigur): suma lui `ferestre.bin` e verificată față de `SHA256SUMS` (refuz dacă diferă,
   `shell/antrenare_ferestre.rs:151-175`), dar nu e scrisă nicăieri în `0007` / `0324`. Se citește în **raportul listei**, în semnătura
   punctelor de control, unde de la P6-599 apare „`; date ferestre <64 de cifre> index <64 de cifre>`” (`gpu_i14.rs:18001-18012`, Cyber-GPU
   `ckpt_guard.rs:20-21, 137-149`). La A nu apare, fiindcă `cand-801k` e dinaintea lui P6-599 (`0325` r. 52 se termină la „bucati 4”).
4. **HOTĂRÂT (10:10): perechea (a)** — start = noaptea 1 (`98c154eb…`) mărită, `ferestre.bin` = al lui A2 (`a9e175fd…`), comparat cu A2. Textul de mai jos (scris la 09:40, înainte de hotărâre) rămâne doar ca istorie: **Startul și ferestrele trebuie să fie o pereche** (aceeași întrebare pe care a pus-o Kronos la S232, `plan/coada.md` r. 217):
   **(b)** K-C1 mărit (`cf929935…`) + `ferestre.bin` S225 (`8e516596…`) → B se compară cu noaptea 1 a lui A; **(a)** noaptea 1 mărită
   (`98c154eb…`) + `ferestre.bin` A2 (`a9e175fd…`) → B se compară cu A2. Nota centrului 08:54 (`COMENZI.md` r. 130) amestecă (98c154eb + S225):
   B ar învăța a doua oară, în aceeași ordine, ferestrele nopții 1 (exact F1). **Pre-înregistrările Kronos arată spre (b):** S222
   („același model mărit … aceleași date și aceeași ordine a ferestrelor”, `docs/preinregistrari/2026-12-23_marire_16x768.md` r. 30-36) și A2
   („comparația mărit / nemărit se face cu notele nopții 1”, „noaptea 2 nu e brațul B”, `2026-12-24_bratA_noaptea2.md` r. 48-50, 91). Hotărăsc centrul și Kronos.

## Înainte de rânduri (centrul, pe stick)
- Candidatul are: forma din rețetă (L2), 8 micro-loturi cu împărțirea 12 × 2 → 3 × 8 (L3, P6-602), zonele comune la 8 (L4), P6-599 (amprenta datelor), P6-601 (rândul DP).
- Pachetul B pe stick, ca la A: toate fișierele recitite = `SHA256SUMS` (`sha256sum -c`) și `cmp` cu `pentru-centru\S232_B_16x768_t304\`.
  **La perechea (a), dosarul `D:\antrenare\pachete\S232_B_16x768_t304\` trebuie să aibă 6 fișiere, nu 3** (sigur, din cod): Kronos pune în `pentru-centru` doar
  `start_f32.kgr`, `reteta.json`, `SHA256SUMS` (S232 pasul 5: `ferestre.bin` „deja pe stick”), dar `antrenare copiaza-pachet <nume>` copiază **doar dosarul cu numele lui** și
  cere ca `SHA256SUMS` să aibă `FORMAT.md`, `ferestre.bin`, `reteta.json`, `start_f32.kgr` (`antrenare_copiaza_pachet.rs:162-166`, `antrenare_pachet.rs:27`) și ca fiecare fișier
  din listă să fie lângă el (`171-173`); altfel „nimic scris”. Deci centrul copiază din `D:\antrenare\pachete\S230_A2_v1_t304\` lângă cele 3 ale lui Kronos:
  `ferestre.bin` (`a9e175fd…`), `index.json` (`fb5501ec…`), `FORMAT.md` (`57dac49b…`) — ca la S230, când a luat `index.json` / `FORMAT.md` din S225. **De cerut lui Kronos:** `SHA256SUMS`
  al lui S232 să aibă toate cele 5 rânduri, cu sumele lui S230 pentru cele trei luate de acolo (altfel copia e refuzată la Q-B1, înainte de pasul 1, fără pagubă — dar se pierde seara).
- Proba DP a lui P6-601 trecută pe placă (verificarea 5 a).

## Cele 6 verificări (W)
| # | Ce | Unde se citește (rândul la A) | La A (MĂSURAT) | La B (așteptat) | Dacă pică |
|---|---|---|---|---|---|
| 1 | **Startul = pachetul B** | rândul „startul din pachetul Kronos … (--start-pachet, P6-435 b)”: `0007` r. 291 și `0324` r. 301 (cod: `shell/antrenare_mini.rs:1149-1184`) | `start_f32.kgr 392361792 octeti, SHA-256 cf929935833db115... = SHA256SUMS, kronos_gpt F32, 148 tensori` | octeții = mărimea din lista S232 (≈ 505,8 milioane: 126.383.616 × 4 = 505.534.464 + antetul, CALCUL); primele 16 cifre = suma S232; **196 tensori** (sigur: `train.rs:153-181`, 2 + 12 pe strat + 2; OS-ul cere numele și forma în ordinea aceasta, `kgr1.rs:252-265`); „sursa „mareste_model 12->16 din …”” (textul pus de `mareste_model.py` r. 98, tăiat la 80 de semne); aceeași sumă în ambele faze | sumă ≠ `SHA256SUMS` → OS-ul refuză singur înainte de pasul 1 (sigur, `antrenare_mini.rs:1159-1166` și `1116-1121` în `start_params_513`). Suma ≠ cea scrisă de Kronos, sau „148 tensori” → alt fișier pe stick: lista se oprește, pachetul se recopiază și se reverifică |
| 2 | **Rețeta de 16 straturi, ceasul lui A** | „rata dupa ceasul retetei Kronos”: `0007` r. 288; „faza pe bucati … tine cat reteta”: r. 289; „modelul vocabular 16384 …”: r. 293 (faza 2: `0324` r. 299, 303); „acum pe bucati: … pasi x … loturi x … ferestre”: r. 290; „loturi diferite in adunare”: r. 335 | vârf 6e-4, încălzire 912 s, răcire 4560 s, buget 18240 s; bucăți 7296 s; „12 straturi (98032128 greutati), lot 6 x 128”; „4 loturi x 6 ferestre de 516”; „4 loturi de 6 x 128 … (24 ferestre pe pasul optimizatorului)” | aceleași 5 cifre ale ceasului; „**16 straturi (126383616 greutati), lot 3 x 128**” (faza 2: „lot 3 x 512”); „**8 loturi x 3 ferestre** de 516”; „8 loturi de 3 x 128 … (24 ferestre …)” (textul nou al lui P6-602: probabil) | rețeta de 12 straturi e refuzată singură doar dacă OS-ul nu știe 16 (`antrenare_mini.rs:1167-1172`); orice cifră a ceasului diferită de A → B nu se mai compară: lista se oprește, întrebare la Kronos; altă împărțire decât 3 × 8 → memoria nu mai e cea socotită (vezi rândul 7) |
| 3 | **Ferestrele = perechea startului** | raportul listei (`ciclu-<data>-<ora>.txt`): „pe parcurs …: #513: semnatura punctelor de control: …” (`0325` r. 52, scris la 5 min de la pornire) și la sfârșit „antrenare punct-513: semnatura: …” (`0325` r. 2145); în faza 2 și „trecerea la simboluri … prima lui fereastra = inceput[i]” (`0324` r. 342) | fără amprentă (`cand-801k`); `inceput[1851936]` = 77.164 × 24 la pasul 77.165 | **perechea (a):** semnătura conține „straturi 16”, „adunare 8”, „lot 3 x 128” și se termină în „`; date ferestre a9e175fd0adb64c392e4a0b3ef410bbb319cb0787a9ba3fdaa07fddef8192cb1 index fb5501ecbe5f459ee9fa15edd1b21c098ac8f7dbfb2875e253eb8bd22533ef25`” — **la caracter aceeași coadă ca în semnătura lui A2** (A2 rulează pe `cand-801n` = `1017dd3`, care are P6-599, deci raportul listei Q-26 o va scrie: e modelul de pus lângă B); în faza 2: `i` = (pasul trecerii − 1) × 24 | `ferestre.bin` ≠ `SHA256SUMS` → refuz singur (sigur). Suma bună dar alta decât perechea startului → OS-ul **nu** refuză (fișierul e corect pentru el): lista se oprește imediat, la ~5 min, înainte să învețe pe date greșite |
| 4 | **Tăierea pe 8 micro-loturi** | „taierea normei la … pe media celor … micro-loturi”: `0007` r. 2237, `0324` r. 2119 (apare la **sfârșitul** fiecărei faze) | „la 1,000 pe media celor 4 micro-loturi (Cyber-GPU clip_threshold; Kronos: 1,0); check_clip: DA (2 lansari de norma)” | „la 1,000 pe media celor **8** micro-loturi …; check_clip: DA” | prag ≠ 1,000 sau `check_clip` lipsă → e K1 din nou (tăiere greșită, fără eroare): faza 2 nu mai pornește, noaptea nu se notează ca B. Atenție: „taiere 1,0” din r. 293 e un text vechi (M1), nu verificarea |
| 5 | **Mărirea nu schimbă funcția (DP)** | (a) proba DP a lui P6-601, cele două rânduri (r) și (b): „pierderea pasului 1 X (biti 0x…; referinta probei DP, P6-601)” în (r) și rândul DP + `judge_grow_probe` în (b) (`gpu_i14.rs:20463-20490`); rândul (b) mai scrie „SHA-256 al greutatilor marite (f32 LE, in ordinea tensorilor) …” (`15594-15597`). (b) noaptea B scrie și ea „pierderea pasului 1 … (biti 0x…)” (rulare lungă din pachet, fără mărire) | — (P6-601 nu era în niciun candidat) | (a) DP-1 **pe pachetul S230 (startul = modelul nopții 1, `98c154eb…`), nu pe K-C1** (nota 10:10; vezi § „Perechea (a)”): biții pasului 1 la (b) = la (r) (regula Cyber-GPU, `P6-601.md` „Proba pe placă”); (a′) **suma greutăților mărite din rândul (b) = suma datelor tensorilor din `start_f32.kgr` B (f32 LE, în ordinea fișierului, fără antet)** — pe S230 rândul (b) mărește exact modelul din care face Kronos B: dovada că fișierul W = mărirea OS, la octet; (b) în noaptea B: pierderea pasului 1 aproape de cea a modelului nemărit pe același prim lot (informativ; la bit doar cu același lot și aceeași împărțire) | DP-1 pică → placa nu calculează la fel un strat cu ieșirile la zero: B nu pornește, întrebare la Cyber-GPU. Sumele (a′) diferă → altă mărire în Windows decât în OS (alt „Spread” / alt strat copiat): B nu pornește, întrebare la Kronos |
| 6 | **Optimizatorul gol (m = v = 0, t = 1)** | „punctele de control … pornesc de la pasul 1 (…)” + „punctul vechi (pasul N) e scos ca model”: `0007` r. 331; „pasul 1: … rata 0.000000e0”: r. 340; „pasul 2: … rata …”: r. 344; faza 2: „REIAU … m, v, pasul AdamW si ceasul merg mai departe”: `0324` r. 342-343 | pasul 1 rata 0; pasul 2 rata 4,498334e-5 (ceasul 68,4 s = pasul 1, D1) | faza 1: „pornesc de la pasul 1”, rata 0 la pasul 1, la pasul 2 = 6e-4 × (durata pasului 1) / 912 (mai mare decât la A: pasul 1 de 16 straturi e mai lung, L12); faza 2: „REIAU de la … dupa pasul N” cu N = ultimul pas pe bucăți | „REIAU” în faza 1 → a găsit un punct al aceluiași rând (lipsește `antrenare punct-nou`): lista se oprește, B nu e „de la zero”. Faza 2 „pornesc de la pasul 1” → punctul fazei 1 lipsă: faza 2 e refuzată singură (sigur, `gpu_i14.rs:18042-18048`) |

**Două citiri în plus, scurte (nu sunt din cele 6, dar opresc o noapte proastă):**
- **7. Memoria:** „lot 3 x 128 (--lot-513 3): arena … incap in cea mai lunga bucata libera” (`0007` r. 292; faza 2 `0324` r. 298 — la A faza 2 cere de 2,2 ori arena fazei 1)
  și „adunarea N = 8 … VRAM liber inainte …” (ca `0007` r. 334). Cyber-GPU socotește 4.794 MiB pe placă la 3 × 8 cu zonele comune (CALCUL,
  `integrare/cyber-gpu/C-210/raspuns_C-210_nota0744_B16.md` § 3). Pe drumul W **nu există poarta `model_mare::gate`** înaintea pasului 1 (L5;
  la P6-601 poarta e doar sub `--mareste-16`): dacă nu încape, rularea se oprește cu mesaj la alocare, nu strică în tăcere (probabil).
- **8. Discul:** rândul Z4-2 dinaintea pasului 1 (`gpu_i14.rs:18079-18085`): un punct B = 12 × 126.383.616 octeți ≈ 1.446 MiB (CALCUL); trebuie ~2 puncte + modelul + 256 MiB ≈ 3,6 GiB liberi.

## Rândurile de coadă (șablon; numele cuvântului pentru 8 micro-loturi îl dă P6-602)
```
- Q-B1 · cand-<cu L2, P6-602, P6-599, P6-601> · lista          (antrenarea, 304 min de ceas + pornirile + punctele)
  ceas 60
  ore-max 7
  reia 2
  antrenare copiaza-pachet S232_B_16x768_t304
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 3 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-8 --ferestre-pachet --faza-bucati --zone-comune
  antrenare punct-513
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 3 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-8 --ferestre-pachet --faza-bucati --zone-comune
  antrenare punct-513

- Q-B2 · același candidat · lista          (notele, lista 1: româna, ~53 min CALCUL)
  ceas 120
  run kronos --model ultimul-513 --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt

- Q-B3 · același candidat · lista          (notele, lista 2: restul, ~78 min CALCUL)
  ceas 120
  run kronos --model ultimul-513 --examen-bpb /usb/antrenare/examen_bpb/validare.txt --martor cod=/usb/antrenare/martori/cod/validare.txt --martor numere=/usb/antrenare/martori/numere/validare.txt --martor fabule=/usb/antrenare/martori/fabule/validare.txt

- Q-B4 · același candidat · lista          (modelul pe stick, ~37 min CALCUL; rândul își împinge singur ceasul, ca Q-22)
  ceas 20
  antrenare model-pe-stick <ultimul pas al lui B>
```
- Rândul Q-B1 = rândul Q-20 al lui A (`placa/coada-os.md` r. 75-84) cu trei schimbări: `--lot-513 3`, 8 micro-loturi în locul lui `--adunare-loturi-4`,
  `--zone-comune` la capăt (fără zonele comune 16 × 768 nu încape nici la 6 × 4, CALCUL Cyber-GPU § 3). `ore-max 7` ajunge: 18.240 s de buget + punctele
  (la A 974 + 565 s; la B ×1,29 ≈ 2.000 s, CALCUL) + două porniri ≈ 5,9 h (CALCUL).
- Căile notelor = cele pe care le folosește `--note-kronos /usb/antrenare` (`user/src/bin/kronos.rs:439-447`, umplute la `565-578`; forma
  `--martor nume=fisier` la `535-541`). Q-B2 și Q-B3 dau împreună exact cele 7 texte ale lui Q-21 (sigur, aceleași căi). Între Q-B1 și Q-B3 nu rulează
  altă antrenare (`ultimul-513` s-ar muta). Nota „română” = rândul „EXAMEN: bpb … pe grupul de 3 texte” din Q-B2 (L7 a din `DRUMUL-B.md`).
- `ultimul-513` ia modelul de 16 straturi: numele fișierului rămâne `model_513_pas_<N>.kgr` (probabil; de citit în raportul listei Q-B1, ca „modelul de la capatul rularii … model_513_pas_116964.kgr scris” la `0325` r. 860).

## Ordinea citirii, pe ceas (la A: pornit 21:44, faza 1 gata 00:07)
1. **~5 min de la pornire:** verificarea 3 (semnătura în raportul listei). Dacă pică, lista se oprește acum.
2. **La trecerea în faza 2 (~2 h 25 min):** raportul fazei 1 → verificările 1, 2, 4, 6 și citirile 7, 8. Dacă pică una, faza 2 nu mai merită pornită.
3. **La sfârșit:** raportul fazei 2 → 1, 2, 4, 6 încă o dată (aceleași cifre; faza 2 „REIAU”), oprirea la buget, pașii; apoi Q-B2, Q-B3, Q-B4.
4. Verificarea 5 (proba DP) e **înaintea** nopții, ziua; ea nu se mai citește noaptea.

## Perechea (a) — ce se schimbă (nota centrului 10:10)
**B = modelul nopții 1 (`98c154eb041814773893…899208a7`) mărit la 16 × 768, pe `ferestre.bin` al lui A2 (`a9e175fd0adb64c3…8192cb1`), comparat cu A2.**
> **Îndreptare 24 dec 12:45 (nota centrului 11:42):** A2 rulează ca **Q-25 pe `cand-801k`**, fără P6-599, deci raportul lui A2 **nu** are coada „; date ferestre …”. Verificarea 3 a lui B se face față de sumele din `SHA256SUMS` al lui S230 (`ferestre.bin` `a9e175fd…`, `index.json` `fb5501ec…`), verificate de A2 la `copiaza-pachet`. Detaliile: `NOAPTEA-A2.md` § „Îndreptarea din 12:45”. Unde scrie mai jos „Q-26 … Q-28 ale lui A2”, se citește „Q-25 (antrenarea) și Q-26 (notarea)”.

1. **Verificarea 3 are acum un model sigur: raportul listei lui A2.** *(depășit, vezi îndreptarea)* A2 (Q-26) rulează pe `cand-801n` (`D:\VERSIUNE` = `1017dd3`, `placa/COADA.md` 10:15), care conține P6-599
   (`8be0404`, înaintea lui `1017dd3` în istoria OS). Deci rândul „#513: semnatura punctelor de control: …” din raportul listei Q-26 se va termina deja în
   „`; date ferestre a9e175fd… index fb5501ec…`” (probabil: codul `gpu_i14.rs:18001-18012` citit o dată pentru A2; la A lipsea, `cand-801k`). **La B, coada semnăturii,
   de la „; date ferestre” până la capăt, trebuie să fie la caracter cea a lui A2.** Restul semnăturii diferă, cum e firesc (straturi 16, lot 3 x 128, adunare 8).
   Dacă diferă coada: B nu învață pe ferestrele lui A2 → comparația B / A2 nu mai e cinstită → lista se oprește la ~5 min (ca în tabel).
   Suma startului B **nu** e în semnătură (acolo scrie doar „start pachet”, `gpu_i14.rs:22169-22171`); ea se citește în rândul „startul din pachetul Kronos …” (verificarea 1)
   și în cheia `start` a punctului de control (`22199-22201`) = suma pe care o scrie Kronos la S232.
2. **Proba DP pe S230, nu pe K-C1.** Cererea de probă a OS-ului (`stare/cyber-universe.md`, `8890844`) spune „aceeași pornire (K-C1 / 1.9 în pachet)”. La perechea (a), DP-ul are două
   foloase dacă pachetul activ e **S230** (startul `98c154eb…`, rețeta de 12 straturi — `--mareste-16` cere rețeta de 12, `antrenare_mini.rs:1169-1174`, deci nu se poate pe S232):
   - **DP-1 față de modelul nopții 1:** (r) și (b) pornesc din același model și iau același prim lot (primele ferestre din `ferestre.bin` S230, 6 × 4); biții pasului 1 trebuie să fie aceiași.
   - **(a′) la octet, fără nicio presupunere:** rândul (b) scrie SHA-256 al greutăților mărite, „f32 LE, în ordinea tensorilor” (`gpu_i14.rs:15580-15597`). Ordinea e cea a
     `Arch::tensors` (`model_mare.rs:753-771` le pune în ordinea arhitecturii), iar OS-ul primește un `start_f32.kgr` **doar** dacă tensorii lui sunt exact în ordinea aceasta
     (`kgr1.rs:252-265`, refuz altfel). Deci: **SHA-256 al datelor celor 196 de tensori din `start_f32.kgr` B, puse cap la cap (f32 LE, ordinea din fișier, fără antet și fără
     umplutura dintre ele) = suma din rândul (b) pe S230** — dacă mărirea lui Kronos (S221, `mareste_model.py`) e aceeași cu a OS-ului. Am pus cele două reguli una lângă alta
     (sigur, citite de două ori): straturile noi după vechile 3, 6, 9, 12 (Kronos: „după vechile 2, 5, 8 și 11”, numărate de la 0, r. 8-9; OS: „harta: 1 2 3 nou(3) …”);
     strat nou = copia celui de dedesubt; pe zero `atentie.out_proj` (greutate + bias) și `mlp.2` (greutate + bias) la Kronos (r. 5-7) = indicii 4, 5, 10, 11 ai stratului
     (`model_mare.rs:702`, `train.rs:90-103`) la OS. **Ce rămâne neverificat:** dacă drumul Kronos kgr → `model.pt` → mărire → kgr păstrează fiecare f32 la bit (probabil da: totul e f32).
     Asta o spune tocmai (a′). **Propunere pentru Kronos (S232 pasul 3):** să scrie și suma aceasta (datele tensorilor, fără antet), nu doar suma fișierului.
   - Rândurile probei, ca listă (pe candidatul care are P6-601; `cand-801n` nu îl are), **după** Q-26 … Q-28 ale lui A2:
     ```
     - Q-DP · cand-<cu P6-601> · lista
       ceas 30
       antrenare copiaza-pachet S230_A2_v1_t304
       test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 20 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --zone-comune
       test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --zone-comune --mareste-16
     ```
     Rândurile (r) / (b) sunt cele din cererea OS-ului, neschimbate; doar pachetul e altul. Fără `--punct-513` ele nu scriu punct de control și nici model
     (`ciclu.rs:3963` pune pasul punctelor la 0 pe fiecare rând; `gpu_i14.rs:17959` le oprește) → `ultimul-513` rămâne modelul lui A2 (sigur, citit de două ori).
     `--mareste-16` refuză faza pe bucăți, deci rândurile n-au `--faza-bucati` (cum sunt și în cerere). `antrenare copiaza-pachet S230…` pus explicit, ca proba să nu depindă
     de ce pachet a rămas pe disc.
   - **Așteptat la (r):** „start_f32.kgr 392361792 octeti, SHA-256 98c154eb04181477... = SHA256SUMS, kronos_gpt F32, 148 tensori” (ca la A2). **La (b):** în plus
     „marit (--mareste-16 …): 12 -> 16 straturi x E 768, 98032128 -> 126383616 greutati; harta: 1 2 3 nou(3) 4 5 6 nou(6) 7 8 9 nou(9) 10 11 12 nou(12)” (cifrele: CALCUL,
     12 × 768² + 13 × 768 = 7.087.872 pe strat × 4 = 28.351.488) și suma de 64 de cifre pentru (a′).
3. **Comparația „la 608 min”:** A2 = noaptea 1 + noaptea 2 (304 + 304 min de la K-C1); B = noaptea 1 + noaptea B (304 + 304). Cele două nopți a doua pornesc „doar din greutăți”
   (m = v = 0, `t` = 1, încălzire nouă), din **același** model, pe **aceleași** ferestre în **aceeași** ordine → singura diferență e forma (12 / 16 straturi) și împărțirea lotului
   (6 × 4 / 3 × 8; aceleași 24 de ferestre pe pas). Verificarea 6 la B se pune deci lângă rândurile **lui A2** (pasul 1 rata 0, „pornesc de la pasul 1”), nu ale lui A.
   **De citit la A2 (după ~17:20), pentru B:** pașii lui A2 (banda pre-înregistrării 111.116–122.812) și durata pasului 1 (D1) — la B pasul 1 e mai lung, deci la același ceas B face
   mai puțini pași; Kronos o socotește la S232 pasul 2 („±5 %”), din ms / pas al lui A2 și DEDUS Cyber-GPU.
