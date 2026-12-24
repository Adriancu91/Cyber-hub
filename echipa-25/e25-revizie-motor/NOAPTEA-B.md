# Runda a cincea, nota 13:32 (2) — Foaia de citire a nopții brațului B (16 × 768, drumul W), scrisă dinainte

**e25-revizie-motor · 24 dec 2026, 14:38–14:44, înaintea oricărui rând al lui B · doar citire de cod și de rapoarte (cloud, fără placă).**
- **Codul:** OS `main` = `4022d32b` (P6-603), Cyber-GPU `253b531`. **Adus la zi 24 dec 17:36 pe `fa2e17d` (P6-605: L2 + L5 au intrat)**: vezi B-0a și rândul B-8.
- **Reperele, MĂSURATE:** faza 1 a lui A2 = `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1418.txt` („`1418` r. N”); raportul listei nopții 1
  `ciclu-20261224-0325.txt` („`0325` r. N”, pentru rândurile „pe parcurs”). Faza 2 a lui A2 și raportul listei Q-25 nu sunt încă în hub: rândurile lor se iau
  din noaptea 1 (`NOAPTEA-MA.md`), aceleași texte.
- **Rândul de coadă:** Q-B1 din `B-PORNIRE.md` (`--lot-513 3 … --adunare-loturi-8 … --faza-bucati --zone-comune`). Perechea (a): start = noaptea 1 mărită,
  `ferestre.bin` = al lui A2, comparat cu A2. Verificările W 1–6 rămân în `B-PORNIRE.md`; aici e ordinea pe ceas, cifrele așteptate și semnele de „pornit greșit”.
- CALCUL / DEDUS = socoteală, nu măsurătoare. „Sigur” = urmărit de două ori.

## B-0. Pe `main` de azi, rândul Q-B1 **nu pornește** (sigur) — și asta e corect
Bucla ia forma plăcii `train::M513` (12 straturi, `gpu_i14.rs:15273`), iar `--start-pachet` cere ca rețeta să aibă forma aceea (`antrenare_mini.rs:1169-1174`).
Pe `main`, în primul minut: „--start-pachet: modelul retetei (16 straturi, 12 capete, E 768, context 512) nu e cel de pe placa (12 straturi, …)”, apoi
„NU A RULAT … nimic trimis”, **fără rândul semnăturii**. Copia (`antrenare copiaza-pachet`) și `verifica_noapte --forma 16x768` trec totuși (`VERIFICA-NOAPTE.md` r. 23).
Deci: **B se pune în coadă doar pe candidatul cu L2.** Tot ce urmează presupune acel candidat; textele rândurilor sunt cele de pe `main` (probabil neschimbate de L2).

## B-0a. Pe `fa2e17d` (L2 + L5, P6-605): ce se schimbă la pornire (sigur, citit de două ori)
- **L2:** cu `--start-pachet`, pe placă, forma vine din `reteta.json` (12 sau 16 straturi; altceva refuzat, `antrenare_mini.rs`, `recipe_arch_513`). Rând nou, înaintea oricărui pas: `forma din reteta pachetului (L2, P6-605): 16 straturi x E 768, 12 capete, context 512 (modelul marit de Kronos in Windows)`. La A2 scrie `… 12 straturi … = forma #513`.
- Un model de 16 straturi **fără** `--zone-comune` la capătul rândului: `forma din reteta (16 straturi) cere zonele comune …; NU A RULAT, nimic trimis` (fără pagubă). Q-B1 are cuvântul.
- **L5 (memoria, nota 16:45 (2), R8-1 de la `e25-revizie-os`): la B memoria se citește din rândul `forma din reteta (L5, P6-605): poarta (model_mare::preflight): 16 x E 768 la 3 x 8 cu zonele comune = T MiB (arena … MiB, acc … MiB, zonele … MiB), liber MASURAT F MiB, rezerva 256 MiB -> INCAPE / LA LIMITA / NU INCAPE (marja M MiB); … pasul DEDUS … ms`, NU din rândul `lot`** (`gpu_i14.rs` @`fa2e17d` r. 16116-16141). F = VRAM-ul liber MĂSURAT înaintea arenei; T = CALCUL Cyber-GPU (`model_mare::budget`), nu măsurătoare.
- **Așteptat (CALCUL, probabil):** T ≈ 4.794 MiB. F ≈ 9.960 MiB (la A2: arena 2.493 + liber 7.474, `1418` r. 292) → marja ≈ 4.900 MiB → `INCAPE`. **`LA LIMITA` (marja sub 512 MiB) oprește noaptea B:** rândul are 170.000 de pași, deci nu e probă → `NU A RULAT: poarta spune LA LIMITA si randul nu e o proba` (`model_mare::may_start`). Fără pagubă, dar noaptea nu pornește.
- Poarta stă înaintea pasului 1, deci un „nu încape” nu mai e un refuz la alocare la mijloc (B-8, adus la zi). Ea nu vede vârful din timpul pasului (punctul 3 de la „Ce nu se poate citi”).

## Ce trebuie să apară (B față de A2)
| # | Rândul (primele cuvinte) | Unde / când | La A2 (MĂSURAT) | La B (așteptat) | Cât de sigur |
|---|---|---|---|---|---|
| B-1 | `#513: semnatura punctelor de control:` | raportul listei, „pe parcurs”, la ~3–6 min (`0325` r. 52: 3 min 28 s) | (801k, fără amprentă) `… straturi 12 …; lot 6 x 128; … adunare 4; loturi diferite in adunare 4; ferestre pachet; bucati 4` | `vocabular 16384 E 768 capete 12 straturi 16 context 512; pasi 170000; lot 3 x 128; date sintetice; mixt 1; F7 0; rata kronos 6e-4 912 4560 18240; start pachet; adunare 8; loturi diferite in adunare 8; ferestre pachet; bucati 4` + coada `; date ferestre a9e175fd…8192cb1 index fb5501ec…` (64 de cifre fiecare) | textul: sigur (`gpu_i14.rs:17977-18020`, `22172-22186`); fără „marit 12 -> 16” (acela e doar drumul O, `17991-17993`) |
| B-2 | `pasul 1: pierderea X` | raportul fazei 1, la capătul ei (`1418` r. 340) | **7,3962**, norma 6,9629 | **7,40 ± 0,02** (același model ca funcție, aceleași 24 de ferestre la pasul 1; diferă doar rotunjirile pe 8 biți la micro-loturi de 3); norma **mai mare** decât 6,96 (straturile noi primesc gradient pe ieșirile puse la zero) | pierderea: probabil (DEDUS); peste 7,50 = start greșit sau mărire greșită; ~9,70 (= ln 16.384) = pornire de la zero |
| B-3 | `pasul 2: … rata R` | idem (`1418` r. 344) | 4,489809e-5 (ceasul ~68,2 s la pasul 2: D1) | mai mare: pornirea lui B e mai lungă (arena, 8 micro-loturi); între 4,5e-5 și 1,0e-4 (= ceas 68–152 s) | probabil; nu e motiv de oprire, e D1 (L12 neschimbat) |
| B-4 | `modelul vocabular 16384, context 512, E 768, 12 capete, … straturi (… greutati), lot …` | idem (`1418` r. 293) | `12 straturi (98032128 greutati), lot 6 x 128, AdamW lr 1e-3, taiere 1,0` | `16 straturi (126383616 greutati), lot 3 x 128` | cifrele: CALCUL (12 · 768² + 13 · 768 = 7.087.872 pe strat) |
| B-5 | `startul din pachetul Kronos …` | idem (`1418` r. 291) | `start_f32.kgr 392361792 octeti, SHA-256 98c154eb04181477... = SHA256SUMS, kronos_gpt F32, 148 tensori` | octeții = mărimea din lista S232 (505.534.464 + antetul, ≈ 505,77 milioane dacă antetul e cât la A), SHA-256 = suma lui Kronos la S232, **196 tensori** (4 + 16 × 12) | sigur (ordinea și numărul: `kgr1.rs:252-265`) |
| B-6 | `punctele de control (--punct-513 4000 …): … pornesc de la pasul 1` | idem (`1418` r. 331) | „pornesc de la pasul 1 (punctul de pe disc e al altui rand …)” | la fel: „pornesc de la pasul 1”, m = v = 0; punctul = **~1.446 MiB** (3 × 505,5 MB; la A 1.121) | mărimea: CALCUL |
| B-7 | `adunarea N = 8 (--adunare-loturi-8, P6-602)` + `loturi diferite in adunare (--adunare-loturi-8 …)` | idem (ca `1418` r. 330, 335) | N = 4, „zona acc 373 MiB in arena + 3 copii ale zonelor lantului” | N = 8, **fără** copiile zonelor (zonele comune: „copii ale zonelor NU se mai fac”); `acc` ≈ 483 MiB (CALCUL Cyber-GPU) | textul exact: probabil (n-am citit rândul de la P6-602 de două ori) |
| B-8 | `arena aleasa … (lot 3 x 128) … VRAM liber …` | idem (`1418` r. 292); faza 2: ca `0324` r. 298 | faza 1: arena 2.493 MiB, liber 7.474 MiB | faza 2 totalul ≈ **4.794 MiB** (CALCUL Cyber-GPU, 3 × 8 cu zonele comune) → rămân **≥ 2.000 MiB** liberi (`PREDICTIE-MEMORIA.md` P6); faza 1 mai puțin | probabil. **Pe `fa2e17d` memoria lui B se citește din rândul porții L5, nu din acesta** (B-0a): `… poarta (model_mare::preflight): 16 x E 768 la 3 x 8 … -> INCAPE`. Pe un candidat fără L5, un „nu încape” se vede ca refuz la alocare (NU A RULAT) |
| B-9 | `pe parcurs …: #513 pasul 4000 din 170000: pierderea medie pe ultimii 4000 pasi L, pasul intreg mediu U us` | raportul listei, la ~12–17 min (`0325` r. 53: 11 min 52 s la noaptea 1) | noaptea 1: 5,2706 / 111.123 µs; **A2: media pașilor 1–4000 = 5,1902** (din cele 8 ferestre de 500, `1418` r. 2207) | **L = 5,19 ± 0,10**; **U între 120.000 și 165.000 µs** (rândul B-12) | probabil (DEDUS) |
| B-10 | `taierea normei la 1,000 pe media celor 8 micro-loturi … check_clip: DA` | la capătul fiecărei faze (`1418` r. 2237) | „… celor 4 micro-loturi …; check_clip: DA” | „… celor **8** …; check_clip: DA” | sigur (P6-602: `clip_threshold` pe media celor 8; `PARITATE-8.md` r. 1) |
| B-11 | `capatul fazei pe bucati … ultimul pas pe bucati P … (ceasul 7296.x s …); primul pas pe simboluri P+1, prima lui fereastra = inceput[24 × P]` | `1418` r. 2209 | P = 77.139, ceasul 7.296,4 s, `inceput[1851336]` | P ≈ 49.000–60.000; ceasul 7.296,x s; indicele = 24 × P exact | indicele: sigur (`antrenare_ferestre.rs:1-6`); P: DEDUS (B-12) |
| B-12 | Pașii (faza 1, faza 2, total) | capătul fiecărei faze | A2 faza 1: 77.139 (pasul mediu 93,700 ms, `1418` r. 1402); noaptea 1 faza 2: 39.799 la 273,148 ms | vezi § „Pașii lui B” | DEDUS |
| B-13 | Oprirea la buget, totul finit, modelul | capătul fazei 2 (ca `0324` r. 2102, 2273) | — (A2 faza 2 încă rulează) | ceasul ≥ 18.240 s; „toate pierderile si normele numere: DA”; 126.383.616 greutăți finite | — |

## Pașii lui B (banda e a lui Kronos, la S232 pasul 2; aici doar verificarea ei)
- **Pe faze, nu pe toată noaptea:** la A pasul fazei pe simboluri e de **2,916 ori** pasul fazei pe bucăți (273,148 / 93,667 ms, `NOAPTEA-MA.md` r. 82-83). La B, cu
  `s1` = pasul fazei 1: **N_B ≈ 7.296 / s1 + 10.944 / (2,916 × s1) − ~(pornirile)**. Raportul r = s1_B / 93,7 ms decide totul.
- **Ce se știe despre r (DEDUS, nimic măsurat la 16 × 768 sau la 3 × 8):** greutățile ×1,289, straturile ×1,333 (capul la fel); 3 × 8 face de două ori mai
  multe lansări, fiecare pe jumătate de lot (la A: 1.960 de lansări pe pas în 8 părți, `1418` r. 338). Cyber-GPU: 16 × 768 la 6 × 4 cu zonele comune
  ~356 ms (B16-7, `raspuns_C-210_nota0744_B16.md` r. 25, 38, fără faza pe bucăți). Kronos (pre-înregistrarea S222 § 5): raportul 411 / 273,4 = **1,503** → **77.965 de pași, ±5 % = 74.067–81.863**.
- **Banda mea de încredere pentru r: 1,30 … 1,60** → N_B ≈ **73.500 … 90.400** (faza 1 ≈ 48.700 … 59.900; faza 2 ≈ 25.000 … 30.800; CALCUL din formula de mai sus).
  **Constatarea (probabil):** banda ±5 % a lui Kronos cuprinde doar r între ~1,43 și ~1,58. Un r măsurat de 1,35 (posibil: capul nu crește) ar da ~86.000 de pași
  → B ar ieși **„nevalid” deși a rulat corect**, iar comparația B / A2 ar cădea pe o socoteală, nu pe o greșeală. **Propunerea (→ kronos, prin centru):** la S232 pasul 2,
  r să vină dintr-o **măsurătoare** făcută înaintea nopții: rândul (b) al probei DP (16 × 768, 6 × 4, zonele comune, 200 de pași; `B-PORNIRE.md` Q-DP) dă pasul pe simboluri
  la 16 × 768; un rând scurt la 12 × 768 cu `--adunare-loturi-8 --zone-comune` (200 de pași) dă cât costă 3 × 8 față de 6 × 4. Fără ele, banda stă pe DEDUS.

## „Pornit greșit”: ce se vede în primele 5 și 30 de minute
Raportul fazei vine abia la capătul ei (~2 h 30 min). Devreme se văd doar rândurile „pe parcurs” ale raportului listei (și pasul pe care îl citește centrul).
| Când | Semnul | Ce înseamnă | Ce faci |
|---|---|---|---|
| ≤ 6 min | **Niciun rând de semnătură**, raportul listei se termină cu „NU A RULAT” | rândul a căzut înaintea pasului 1 (B-0 pe `main`, `VERIFICA-NOAPTE.md` r. 9, 14, 17-19, 23-24) — fără pagubă | se citește motivul; nu se reia până nu e lămurit |
| ≤ 6 min | semnătura are `straturi 12` / `lot 6 x 128` / `adunare 4` | alt pachet sau alt rând | oprire |
| ≤ 6 min | coada `date ferestre …` ≠ `a9e175fd…` / `index` ≠ `fb5501ec…`, sau lipsește | alte ferestre decât A2 (perechea ruptă) sau candidat fără P6-599 | oprire (verificarea 3) |
| ≤ 6 min | semnătura are `marit 12 -> 16` | drumul O, nu W (refuzat oricum cu faza pe bucăți) | — |
| 12–30 min | rândul „pasul 4000”: L ≥ 5,50 | startul nu e modelul nopții 1 mărit (sau mărirea strică funcția) | oprire; se pune B-2 lângă proba DP |
| 12–30 min | L ≈ 9,7 sau peste 7 | pornire de la zero / start greșit | oprire |
| 12–30 min | L nu e număr / rularea s-a oprit la primul punct (P6-599: `.nefinit`) | **nu** rotunjirea greutăților puse la zero: o coloană toată zero ia scara 1,0, nu 0 (sigur, citit de două ori: Cyber-GPU `tools/nak/q8_div.glsl:9-12, 33-36`, folosit de `q8_wscale.comp:43`), deci dă 0, nu NaN. Altă cauză (rata, datele). Nu e tăcut: se oprește | oprire; se citește rândul punctului |
| 12–30 min | U < 100.000 µs | nu sunt 16 straturi | oprire |
| 12–30 min | U > 250.000 µs în faza 1 | ceva greu în pas (copii ale zonelor, drumul prin RAM) — nu strică învățarea, dar B face puțini pași | se notează; B va ieși sub bandă |
| 12–30 min | punctul de control ~1.121 MiB în loc de ~1.446 | 12 straturi | oprire |
| 12–30 min | „recitit” lipsește sau scrierea punctului > 120 s; heap-ul crește de la un rând la altul | disc / memorie | se notează; nu e motiv de oprire singur |
| 12–30 min | „paznicul pe nucleu: ARMAT … hranit de N ori” lipsește | — (ca la noaptea 1, `0325` r. 54) | se notează |

## NaN (adăugat 24 dec 16:10, după A2: `NOAPTEA-A2.md` 2b)
- A2 a căzut în faza 2 la pasul 90.290 cu norma NaN, fără niciun semn înainte (normele obișnuite). La B, micro-lotul de 1.536 de rânduri face gradienții cu scară de ~2 ori mai mari decât la A (S / n = 10,7 față de 5,3; S = 16.384 la fel): **NaN probabil mai des la B**, mai ales în faza 2.
- **Cum se vede:** raportul fazei scrie „norma gradientului NaN nu e un numar (scara S prea mare?)”, iar coada dă `ESUAT · … NU A TERMINAT`. Punctul de pe disc rămâne ultimul bun (la 4.000 de pași); `ultimul-513` e refuzat, deci nicio notă nu se ia pe un model greșit (sigur, `NOAPTEA-A2.md` 2b).
- **Ce faci (adus la zi 24 dec 16:40, după reluarea lui A2):** căderea e **deterministă** (`NOAPTEA-A2.md` 2c): o reluare neschimbată a lui B ar cădea iar la același pas. Deci reluarea are rost doar **cu ceva schimbat**: lotul sărit (P0), S mai mic (P5) sau paza automată (P1 / P1g) din `PAZA-NAN.md`. Reluarea rămâne **doar** rândul de antrenare (cu schimbarea aceea) plus `antrenare punct-513`, **fără** `antrenare punct-nou`. Valabilitatea o hotărăște Kronos.
- **Riscul mai mare la micro-loturi mai mici (sigur aritmetica, probabil efectul):** S e fix 16.384 și la B (OS `gpu_i14.rs:16034`), deci fiecare gradient cu scară e de 2 ori mai mare decât la A (S / rânduri = 10,67 față de 5,33), iar drumul înapoi are 16 straturi, nu 12. Marginea până la 65.504 e **pe jumătate**; cât de des cade nu se poate spune dintr-un singur caz (la A: 1 în ~53.000 de pași în faza 2), dar poate fi mult mai des decât de 2 ori, fiindcă depășirea e la coada distribuției. **Propunerea pentru B înainte de noapte:** S = 8.192 (aceleași mărimi cu scară ca la A; putere a lui 2, deci aceiași biți pe 8 biți și pe f16 în afara subnormalelor, `PAZA-NAN.md` P5) și pasul sărit automat (P1 / P1g). Fără ele, o cădere la ora 3 înseamnă o noapte pierdută.
- **De citit în raportul lui B, nou:** rândul cu S (azi nu e scris pentru B separat; dacă intră P5, raportul trebuie să scrie „S = 8192”) și, dacă intră P1, numărul de pași săriți (0 = noaptea e pe motorul de azi; > 0 = de trecut în verdict, cu pașii).

## Ce **nu** se poate citi din raport
1. Că startul e chiar noaptea 1 mărită: raportul dă doar SHA-256 = `SHA256SUMS` (B-5); suma cerută e a lui Kronos (S232). Că mărirea păstrează funcția: doar B-2 (la capătul
   fazei 1), proba DP înaintea nopții și notele „fără niciun pas” ale lui Kronos (S232 pasul 3). Niciun gard al OS-ului nu le leagă (`VERIFICA-NOAPTE.md` r. 29-30).
2. Ce fac straturile noi (nicio normă pe strat în raport): o rată prea mare pe ele s-ar vedea doar ca pierdere mai proastă decât A2, nu ca rând.
3. Vârful de memorie din timpul pasului: raportul scrie liberul **înainte** de zone, nu cel mai mic liber din pas.
4. Efectul rotunjirii mai fine a lui dW la 3 × 8 (`PARITATE-8.md` P8-a): se vede doar în note, amestecat cu efectul mărimii.
5. Notele (româna, N1, N2, N4): doar din Q-B2 / Q-B3 și din Windows (S233-B). Raportul nopții nu le are.
6. Dacă B e „valid” după banda lui Kronos: pașii se citesc aici, banda e la S232 (§ „Pașii lui B”).
