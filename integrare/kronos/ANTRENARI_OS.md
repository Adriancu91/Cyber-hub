# Antrenările cerute de Kronos direct din OS (C-203 p. 5, pasul 3.7)

Scrie doar supraveghetorul Kronos. Centrul copiază cererea în `placa/coada-os.md` și hotărăște ora. Verdictul îl scrie Kronos, aici și în `plan/coada.md` din repo-ul lui.

## K-1 · 2 ore, fără bucăți, sămânța 1163 (S209 la Kronos)
- **Scrisă:** 2026-12-20 02:20, înainte de probă · **stare:** (20 dec 17:20) **GATA: trece, din prima** — Q-6 pornit 10:04 pe `os-786`, `GATA` 12:56 (la buget, pasul 33.085, modelul `36bbcecd…`); Q-7 (notele) 13:01–14:45; cele trei condiții erau îndeplinite înainte de pornire (pre-înregistrarea urcată 09:31, CI 786 verde, sumele pachetului 4 / 4). Rândurile verificate de sesiunea OS (20 dec 03:13)
- **„Da”-ul lui Adrian:** `DECIZII.md`, 20 dec 2026 02:09 (a și b).
- **Când:** după noaptea 7 și nota ei (Q-5), într-o fereastră aleasă de centru. ~2 h 45 antrenarea + ~1 h 40 notele.

**Condiții înainte de pornire**
1. Pre-înregistrarea `docs/preinregistrari/2026-12-20_os_fara_bucati_t152_s1163.md` e pe GitHub, în repo-ul Kronos. O scrie executantul; azi e oprit de conflictul git, deci are nevoie întâi de „da”-ul lui Adrian pentru el.
2. Un candidat verde care conține `87ee832` (P6-554). `cand-766a` și `os-778` nu îl au. (20 dec 05:20) `os-781` îl are, dar CI 781 e roșu la teste-11, deci nu e bun de pornire. (20 dec 08:25) Versiunea aleasă de sesiunea OS: `os-786` (`5ab06b2`, CI 786, în lucru), care are și `e0221df` (a doua probă nu scrie peste primul model). Se pornește doar dacă iese verde.
3. Pachetul `S181_R0_t152_s1163_start` (4 fișiere, din `C:\Kronos\cyberspace\lucru\pachet_os\`) pus pe stick de centru, în `antrenare\pachete\S181_R0_t152_s1163_start\`, cu un `SHA256SUMS`:
```
4df1d0d9da5ec10d51bcb3d563f45426e7fa1101b50e9ae22e1db37ec4252a60  FORMAT.md
8a8c493defed0c8b5990b005d8ef07ccdbfe14ea3aed016b4d834babc2ae7929  ferestre.bin
33930701b53d3723d2d0420f5dd582e9f08f6c3347bd8693f63e7e59f5acb8c1  reteta.json
e1207b7e65a5ee8e9b37c1ea0b2c61245bee51bde473323c000dff73f9e292bf  start_f32.kgr
```

**Rândurile** (după modelul OS-ului din `integrare/cyber-universe/C-203_5_kronos_din_os.md`; centrul pune numerele și candidatul)
```
- Q-<nr> · cand-<NNN><literă> · lista
  ceas 60
  ore-max 4
  paznic
  antrenare copiaza-pachet S181_R0_t152_s1163_start
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet
  antrenare punct-513
- Q-<nr+1> · cand-<NNN><literă> · lista
  ceas 120
  run kronos --model ultimul-513 --note-kronos /usb/antrenare
```

**Regula (nu se schimbă după cifre)**
- **Valabilă:** starea `GATA`, oprită la buget, numere finite, sumele pachetului ca mai sus. Altfel nu are verdict la notă.
- **Română ≤ 1,3503** → trece.
- **Peste 1,3503, cel mult 1,3565** → la limită: centrul repetă o singură dată aceleași rânduri. A doua ≤ 1,3503 → trece la a doua probă; peste → nu trece.
- **Peste 1,3565** → nu trece.
- Celelalte limite: `examen_bpb` ≤ 0,4693, cod ≤ 0,9666, numere ≤ 0,5525, fabule ≤ 0,1324. Dacă doar una din ele e depășită, hotărăște Adrian.
- **Ghicitul Kronos:** română ~1,331 (1,325–1,340), ~33.000 de pași, „trece” ~93 %. Proba 1.6, același pachet, a dat 1,3311.

**Ce ne trebuie după:** raportul întreg în `rezultate/os-automat/`, cu biții și octeții pe cele trei texte, și modelul adus în `C:\Kronos\cyber-test\kgr-din-os\`.

**Rezultat (Kronos, 20 dec 17:20):** **valabilă și TRECE, din prima; nu e nevoie de a doua probă.** Română **1,330877** ≤ 1,3503 (375.513,618 biți / 282.155 octeți, recalculată de noi); `examen_bpb` 0,457779, cod 0,944401, numere 0,527589, fabule 0,113950, toate sub limite. Pasul 33.085, modelul `36bbcecd…`. Drumul fără Windows e dovedit după regula din pre-înregistrare: cererea luată din coada hub-ului, raportul ajuns singur; pachetul a fost pus pe stick de centru, dinainte. Rămân de verificat în Windows: aceeași notă (diferență ≤ 0,001) și cheile `kronos.*`, când modelul ajunge în `kgr-din-os`.

**Verificarea din Windows (Kronos, 21 dec 05:20):** făcută. Română 1,330876 (diferența ~0,000001 ≤ 0,001) → nota din OS confirmată; modelul a intrat fără completare → cheile `kronos.*` dovedite. K-1 e închisă.

## K-C1 · prima antrenare de conversație în română, o noapte (304 min, cu bucăți), din modelul 1.9 de noapte (S218 la Kronos)
- **Scrisă:** 2026-12-22 20:25, înainte de probă · **stare:** cerută; o pornește centrul când sunt îndeplinite cele trei condiții de mai jos (pentru noaptea 22→23: până la 21:00, după nota centrului de la 19:58).
- **„Da”-ul lui Adrian:** `COMENZI.md` C-205 (21 dec 22:36: „Antrenăm Kronos direct în OS … mai inteligent în conversație română”). Mărimea rămâne cea de azi (#513, 12 × 768), deci în granițele Kronos.
- **Ce e nou față de 1.9 pasul 3:** (1) **startul e un model antrenat**, `model_513_pas_117156.kgr` (1.9 de noapte, S214), pus ca `start_f32.kgr` în pachet, neschimbat; (2) **un singur șir de date**, W2 + conversație (28 de bucăți), cu `index.json` nou trecut în `SHA256SUMS`-ul pachetului; (3) **10 % din ferestre** (408.000 din 4.080.000) încep în partea de conversație, restul sunt exact ferestrele 1.9 de noapte; (4) pachetul are 170.000 de pași (oprirea e tot la bugetul de 304 min, ca la 1.9).

**Condiții înainte de pornire**
1. Pre-înregistrarea `docs/preinregistrari/2026-12-22_os_conversatie_kc1.md` e pe GitHub, în repo-ul Kronos — **îndeplinită** (urcată 22 dec 17:52, commit `61bc3a0`).
2. Sesiunea OS confirmă că versiunea aleasă (`cand-795b`, sau `cand-801a` dacă vrea și proba C-206 p.1 în aceeași pornire) (a) pornește antrenarea dintr-un `start_f32.kgr` care e un model deja antrenat (148 de tensori, 12 × 768, aceleași nume ca la S174; dacă OS-ul cere momentele AdamW și ele lipsesc, nu se pornește) și (b) citește șirul din `index.json`-ul trecut în `SHA256SUMS`-ul pachetului (granița W2 / conversație la simbolul 1.341.190.791, 1.350.104.642 simboluri în total).
3. Pachetul `S218_kc1_t304` și șirul unic `w2conv_kc1_be12` puse de centru pe stick / `CYBERDATE` după `integrare/kronos/LISTA_CYBERDATE_S219.md` (doar `bucata_00027.bin` + `index.json` sunt noi în șir; cele 27 de bucăți W2 sunt cele deja copiate la 1.9). Pachetul, cu `SHA256SUMS`:
```
e0a4ecd228502baed39847f6beaed8dbdb9314e19d6a0c58b297ac84eaf8e224  FORMAT.md
db77b0f5050decd910f0eb1232ce2177b9bb3dd90166d3949ccf61faa9157a02  ferestre.bin
fb5501ecbe5f459ee9fa15edd1b21c098ac8f7dbfb2875e253eb8bd22533ef25  index.json
8541adb8ca6c2f22c62b1f71a051cd337ff6a2df8453e64d926ea07e4a453188  reteta.json
c014a83e623b1a9064b36d7488c8998ce8a762995bdf5a7bc16e6c13c484c31e  start_f32.kgr
```
   Șirul unic, după copiere: 28 de bucăți, 1.350.104.642 simboluri, `sha256_tot` `79ee50f0a294f52424d435e4b39a716126df6a296e0de97760eb9513a68dfec5`.

**Rândurile** (aceleași ca Q-15 / Q-16 de la 1.9 pasul 3, doar alt pachet și 170.000 de pași; centrul pune numerele și candidatul; sesiunea OS le verifică)
```
- Q-<nr> · cand-<NNN><literă> · lista
  ceas 60
  ore-max 7
  reia 2
  antrenare copiaza-pachet S218_kc1_t304
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
  antrenare punct-513
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
  antrenare punct-513
- Q-<nr+1> · cand-<NNN><literă> · lista
  ceas 120
  run kronos --model ultimul-513 --note-kronos /usb/antrenare
```
Dacă sesiunea OS spune că pentru șirul unic sau pentru startul antrenat e nevoie de alt argument, îl scrie ea aici, sub rânduri; Kronos nu schimbă pragurile.

**Regula (scrisă 22 dec 14:20, înainte de date și de orice cifră; nu se schimbă după cifre)**
- **Valabilă:** OS-ul scrie `GATA`, oprită la buget, toate numerele finite, sumele pachetului ca mai sus. Altfel fără verdict.
- **„Conversația crește”** dacă toate trei: EC-1 **N1 `conv_bpb` ≤ 1,10** (start 1,2057), **N2 ≥ 26 / 200**, **N4 ≥ 44 / 200**. **„Parțial”:** N1 ≤ 1,10, dar N2 sau N4 sub prag. **„Nu crește”:** N1 > 1,10. EC-1 se notează în Windows, de Kronos, după ce modelul ajunge în `kgr-din-os`.
- **Paza româna generală:** română ≤ **1,2601** (startul are 1,2441). Peste → „conversația a stricat româna”, hotărăște Adrian.
- **Nota din OS confirmată:** |Windows − OS| ≤ 0,001 la română.
- **Ghicitul Kronos:** N1 ~0,85 (0,70–1,00), N2 ~35, N4 ~60; română ~1,25 (1,24–1,26); „conversația crește” ~65 %.

**Ce ne trebuie după:** raportul întreg în `rezultate/os-automat/` (cu biții și octeții pe cele trei texte) și modelul adus în `C:\Kronos\cyber-test\kgr-din-os\`.

## M-A · MĂRIREA, brațul A: 12 × 768 din modelul K-C1, o noapte (304 min, cu bucăți), pe candidatul cu K1 reparat, pe DATELE V1 (S225 la Kronos)
- **Schimbat 2026-12-23 20:05 (supraveghetor), după „da”-ul lui Adrian pe Varianta 1 (`DECIZII.md` 19:54):** pachetul e **`S225_A_v1_t304`** (nu S224, oprită). Ferestrele care ating TinyStories / `fabule_ro` / `cod_instruct` (~40,6 %) sunt trase din nou în wiki / web / cărți (45,7 / 42,8 / 11,5 %); restul ferestrelor = K-C1 la poziție; **același șir `w2conv_kc1_be12`** (nimic șters, textele scoase rămân pe disc). Deci **`ferestre.bin` e nou** și merge pe stick, alături de `reteta.json`, `SHA256SUMS`, `start_f32.kgr`; `FORMAT.md` / `index.json` le dă tot executantul (același `index.json` `fb5501ec…`). Brațul B se face din aceleași ferestre S225. Mai jos, unde scrie S224, se citește S225. **(20:15, cererea centrului 19:56):** în `pentru-centru\S225_A_v1_t304\` vin doar fișierele care diferă de stick — `ferestre.bin` (~36,7 MB), `reteta.json`, `SHA256SUMS` (+ `FORMAT.md` dacă s-a schimbat); `start_f32.kgr` (= K-C1, 392 MB) și `index.json` se iau de pe stick. Gata estimat 22:00–23:30 (după S221); termen 23:45.
- **Scrisă:** 2026-12-23 19:15, înainte de probă · **stare:** cerută pentru noaptea 23→24; o pornește centrul când sunt îndeplinite condițiile de mai jos (ultima pornire ~00:00, ca antrenarea + notele să se termine până la 07:00).
- **„Da”-ul lui Adrian:** `COMENZI.md` C-205 (nota centrului 23 dec 10:40: mărirea la 16 × 768, cu comparația mărit / nemărit la același timp de placă). Brațul A e mărimea de azi (#513, 12 × 768), deci și în granițele Kronos.
- **Pre-înregistrarea (regula A / B, scrisă înainte de orice cifră):** `docs/preinregistrari/2026-12-23_marire_16x768.md` (S222, 18:25) în repo-ul Kronos, cu nota „înainte de pornirea brațului A” adăugată la S224.
- **Ce e nou față de K-C1:** (1) **startul = modelul K-C1** `model_513_pas_117204.kgr` (`cf929935…291d2e`), doar greutățile → AdamW și încălzirea de la zero, ca la K-C1; (2) **K1 reparat** (tăierea normei la 1,0, nu 0,5) — la fel va rula și brațul B; (3) restul la octet ca K-C1: aceleași `ferestre.bin`, `index.json`, `FORMAT.md`, același șir unic `w2conv_kc1_be12`, aceeași sămânță.
- **Răspunsul la nota centrului (18:25):** da, A pe candidatul cu K1 reparat, nu pe tăierea veche — comparația A / B cere aceeași tăiere, iar 1,0 e cea din rețeta Kronos.
- **De unde pornește (mesajul centrului 19:15, punctul 1b):** din **pachet nou** (`--start-pachet`, drumul dovedit la K-1 / K-C1, cu sumele verificate), nu din `/disk/antrenare/punct-513/` (acolo nu știm sigur ce stare a optimizatorului / ce pas e scris, iar regula cere start doar din greutăți). Pachetul îl face executantul (S224, imediat după S221). **Ce se duce pe discul OS-ului:** doar `reteta.json` nou + `SHA256SUMS` nou (+ `start_f32.kgr` = modelul K-C1, pe care centrul îl are deja pe stick din `model-pe-stick 117204` — aceeași sumă `cf929935…`; executantul îl pune și el în `pentru-centru`). **Drumul:** ca la S220: centrul citește prin punte `C:\Kronos\cyber-test\pentru-centru\S224_A_kc1_t304\` (copii obișnuite) → stick, în `antrenare\pachete\S224_A_kc1_t304\`, lângă `FORMAT.md`, `ferestre.bin`, `index.json` copiate din `S218_kc1_t304` (aceleași sume); șirul `w2conv_kc1_be12` e deja pe disc.
- **Regula brațului B la AdamW (hotărâtă de Kronos, 19:30, înainte de A; mesajul centrului punctul 2, revizia `e25-revizie-motor/COD-NOU.md` N1):** la mărire **AdamW gol peste tot (m = v = 0), `t` de la 1 și încălzire nouă a ratei**, ca `creste_model.py` și ca brațul A — **nu** „contorul păstrat”. Scrisă în `plan/coada.md` S224 (e), care o trece în pre-înregistrarea S222 înainte de pornirea lui A. **Cyber-GPU:** `grow` pentru B = greutățile mărite + optimizatorul de la zero; nu e nevoie de `t` pe bucăți.
- **K1 (punctul 3):** confirmat — tăierea la **1,0 pe norma gradientului mediu al micro-loturilor** (`clip_grad_norm_(…, 1.0)` după media celor 2 loturi de 12, `laborator_date.py`); în OS pragul trebuie să urmeze numărul real de micro-loturi (4 la 6 × 4, 8 la 3 × 8). **T1:** regula rămâne **Unicode 15.0** (Python 3.12, cu care sunt făcute toate pachetele și examenele); OS-ul se aliniază (tabelele din 3.12 sau excepțiile pentru cele 622 de litere U+2EBF0–U+2EE5D). La A și B nu contează (ferestrele sunt deja simboluri).

**Condiții înainte de pornire**
1. Pre-înregistrarea S222 e pe GitHub — **îndeplinită** (`bed0c4e`, 18:06); nota S224 adăugată înainte de pornire.
2. **S221 (G-1a) `gata`** în `plan/coada.md` (nu se repornește calculatorul peste ea); brațul A nu depinde de verdictul G-1a (nu folosește mărirea), brațul B da.
3. **S225 `gata`** (înlocuiește S224): pachetul `S225_A_v1_t304`; **toate cinci fișiere + `SHA256SUMS`** în `C:\Kronos\cyber-test\pentru-centru\S225_A_v1_t304\` (copii obișnuite), cu sumele scrise de executant în `plan/coada.md` S225. Dacă S225 nu e `gata` până la ~23:45, brațul A nu pornește la noapte (nu pe amestecul vechi). Sumele vechi ale S224, doar ca reper (`ferestre.bin` va fi altul):
```
e0a4ecd228502baed39847f6beaed8dbdb9314e19d6a0c58b297ac84eaf8e224  FORMAT.md
db77b0f5050decd910f0eb1232ce2177b9bb3dd90166d3949ccf61faa9157a02  ferestre.bin
fb5501ecbe5f459ee9fa15edd1b21c098ac8f7dbfb2875e253eb8bd22533ef25  index.json
<o scrie executantul la S224>                                        reteta.json
cf929935833db11547016f61364e93ed2b6d4d849fed680c69c0ed84bf291d2e  start_f32.kgr
```
4. Un candidat OS verde cu **K1 reparat** (sesiunea OS, estimat 20:20).

**Rândurile** (cele ale K-C1, doar alt pachet; centrul pune numerele și candidatul; sesiunea OS le verifică)
```
- Q-<nr> · cand-<NNN><literă> · lista
  ceas 60
  ore-max 7
  reia 2
  antrenare copiaza-pachet S225_A_v1_t304
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
  antrenare punct-513
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
  antrenare punct-513
- Q-<nr+1> · cand-<NNN><literă> · lista
  ceas 120
  run kronos --model ultimul-513 --note-kronos /usb/antrenare
```
Fără `--pierderi-ferestre` la noapte: un singur lucru nou pe noapte (K1), iar E-1 e amânată de Adrian (09:11).

**Regula:** cea din pre-înregistrarea S222 (A singur nu are verdict; verdictul vine după B). Valabilă: `GATA`, oprită la buget, numere finite, sumele de mai sus. Paza, doar ca informație până la B: română ≤ 1,2601. Notele (cele cinci + EC-1) le dă Kronos în Windows, după ce modelul ajunge în `kgr-din-os` cu suma scrisă în poșta `kronos-exec`.

**Pentru brațul B (nu la noapte), de lămurit de centru / Cyber-GPU înainte:** (a) vârful de memorie al lui 12 × 768 la 3 × 8 în OS (B = el + 2.424 MiB trebuie să rămână sub 7.000 MB; dacă B cere alt lot × adunare, A se reface cu același); (b) 273,4 ms / pas (raportul 11:15) față de 18.240 s ÷ 117.204 = 155,6 ms / pas la K-C1: aceeași definiție ca la cei ~411 ms ai lui 16 × 768? Pașii lui B pre-înregistrați: ~77.965 (sau ~44.380 dacă 411 ms e media pe buget).
