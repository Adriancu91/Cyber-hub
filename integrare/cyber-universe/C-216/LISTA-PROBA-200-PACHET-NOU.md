# Lista probei de 200 de pași pe pachetul nou al lui Kronos — FINALĂ (C-216 nota centrului 31 dec 07:17 (2))

Fișierul: `LISTA-PROBA-200-PACHET-NOU.txt` · SHA-256 `54262edeea880accbeb7969e8bd30d3e137cb2e2e9c65344cba152141afafb54` (și în `.sha256`).
Scrisă de sesiunea OS, 31 dec 2026 ~08:30. Înlocuiește lista din 30 dec 21:10 (`40351365…893b`, istoria git a fișierului).
**Candidatul: unul cu P6-717** (`copiaza-pachet` care primește bucățile trecute în `SHA256SUMS`, vezi §2). Pe `c00fdea` (`cand-908i`)
rândul `copiaza-pachet linia_noua_16x768` e REFUZAT (`bucata … are numele unui fisier al pachetului; nimic scris`) dacă Kronos
trece bucățile în `SHA256SUMS`, cum cere nota. Pe `7cfb89d` (`cand-908g`) și `verifica-pachet` e REFUZAT de lista albă.

## 1. Ce se schimbă față de lista din 30 dec
1. **primul rând de lucru `antrenare copiaza-pachet linia_noua_16x768`** (de pe stick, `D:\antrenare\pachete\linia_noua_16x768\` =
   `/usb/antrenare/pachete/linia_noua_16x768`, pe `/disk/antrenare/pachet`; copia verifică fiecare fișier la octet cu `SHA256SUMS`);
2. **`antrenare verifica-pachet linia_noua_16x768 --forma 16x768`** = verificarea **dosarului de pe stick, după nume**, nu a lui
   `/disk/antrenare/pachet`. Motivul: pe `/disk/antrenare/pachet` stă încă `bucata_00027.bin` de la S218 (copiată acolo de lista din
   23 dec, „1 langa pachet”); copia nu șterge nimic, iar biblioteca cere ca **orice** fișier din dosar să fie în `SHA256SUMS` →
   verificarea pe disc ar spune `REFUZ  bucata_00027.bin e in dosar, dar nu e in SHA256SUMS` (văzut în QEMU, §3). Octeții verificați
   sunt aceiași: copia trece numai cu sumele aceluiași `SHA256SUMS`, altfel `REFUZAT`, fără `SHA256SUMS` pe disc, iar `--start-pachet`
   refuză (`LIPSESTE PACHETUL`). Dacă bucățile noi se numesc `bucata_00000.bin` … și sunt cel puțin 28, a 28-a o înlocuiește pe cea veche
   și ar trece și pe disc — dar nu ne bazăm pe asta. Ștergerea restului vechi ar cere „da”-ul lui Adrian (nu-l cerem: nu e nevoie).
3. restul neschimbat: `punct-513` înainte și după (punctul 117.064 neatins), rândul plăcii fără `--mareste-16` și fără
   `--ferestre-pachet --faza-bucati` (cer `--punct-513`). Niciun `punct-nou` (RO73-3).

## 2. Forma pachetului pe care o citește OS-ul (răspunsul la nota 07:17 (2), confirmat în cod pe `main`)
Lista centrului e bună, cu **o îndreptare**: `FORMAT.md` **rămâne** în dosar și **intră în sume** (nu poate ieși: `copiaza-pachet` cere
ca `SHA256SUMS` să listeze `FORMAT.md`, `ferestre.bin`, `reteta.json`, `start_f32.kgr`; `verifica-pachet` cere în plus `index.json`).
Dosarul `linia_noua_16x768`, fără subdosare:
- `FORMAT.md`, `ferestre.bin` (cel de la S260 b, `3aa4ba21…0193`), `reteta.json` (`sha256` = sumele fișierelor, inclusiv `index.json`;
  `sir.simboluri_total` / `sir.sha256_tot` = ale indexului, dacă blocul `sir` e scris);
- `start_f32.kgr`: KGR1 `kronos_gpt` F32, cheile `sursa`, `kronos.setari`, `kronos.vocabular`, `kronos.ordine`, 16 straturi × 768,
  12 capete, context 512, vocabular 16.384: **126.383.616 parametri → 505.534.464 octeți + antetul**, 0 numere nefinite;
- `index.json` (versiunea 1, `tip` `int16`, `ordine_octeti` `little`, `partial` false, `simboluri_total` **482.623.688**, `sha256_tot`
  peste toate bucățile la rând, `bucati[]` cu `fisier` / `inceput` / `simboluri` / `sha256`, la rând fără găuri) = **șirul lipit al
  celor 32 de surse în ordinea rețetei** (pozițiile din `ferestre.bin` sunt în șirul acesta);
- **toate bucățile șirului**, lângă pachet, cu nume simple și unice (de ex. `bucata_00000.bin` … la rând), **toate în `SHA256SUMS`**
  (P6-717: copia le ia ca fișiere ale pachetului; suma din `SHA256SUMS` = cea din `index.json`, mărimea = simboluri × 2);
- `SHA256SUMS` peste toate fișierele de mai sus, nimic în plus, fără să se listeze pe el.

**W2 din `/disk/antrenare/date` NU e `wikipedia-ro-w2` al rețetei.** Pe disc e șirul vechi `w2_amestec_be12` (27 de bucăți,
1.341.190.791 simboluri, indexul `792e69dd…be29`, pus la 1.9 / S219); `wikipedia-ro-w2` din rețeta liniei noi are **219.306.770
simboluri** (`sha256_tot` `fd9cd9c572f2339a…`, 5 bucăți de 50 mil.), tăiat din nou la S260 (a), fără cele 8.437 de documente scoase.
Deci **și cele 5 bucăți W2 vin cu pachetul**, ca celelalte 31 de surse; din `/disk/antrenare/date` nu se ia nimic. (Dacă o bucată
lipsește de lângă pachet, antrenarea o caută după nume în `/disk/antrenare/date`, unde un `bucata_0000N.bin` vechi are altă sumă →
refuz la pornire, nu date greșite; de aceea toate lângă pachet.)

**Locul:** pachetul are ~**1,41 GiB** (start ~0,47 GiB + șirul 965.247.376 octeți ≈ 0,90 GiB + ferestre 40,5 MiB). Pe stick: ~1,41 GiB
(sunt ~16 GiB liberi). Pe discul OS-ului `CYBERDATE`: **~1,41 GiB + 64 MiB rezervă liberi** în afara pachetului vechi (care rămâne până
îl înlocuiește fișier cu fișier); `copiaza-pachet` socotește singur și, dacă nu încape, scrie `pe /disk sunt liberi … MiB, copia cere …;
nimic scris`. Timp: la ~5 MB/s cât a mers copia startului de pe stick (13 dec), copia ~5 min și verificarea pe stick câteva minute —
sub `ceas 30`.

## 3. Văzut în QEMU (P6-717, scenariul `auto-lista-pachet-bucati`)
Un pachet de test cu șirul lui lângă el (12 bucăți, 17 fișiere în `SHA256SUMS`), pe un disc cu `bucata_00027.bin` rămas:
`copiaza-pachet cu_bucati` → `12 bucati in SHA256SUMS, copiate cu pachetul` · `GATA: /disk/antrenare/pachet = PACHET BUN`;
`verifica-pachet cu_bucati` → `SHA256SUMS: 17 din 17 sume la fel` · `BUN: pachetul se poate folosi pentru noapte`;
`verifica-pachet` pe `/disk/antrenare/pachet` → `REFUZ  bucata_00027.bin e in dosar, dar nu e in SHA256SUMS`. Fără P6-717 copia
spune `REFUZAT: … bucata bucata_00000.bin are numele unui fisier al pachetului; nimic scris` (scenariul PICĂ).

## 4. Așteptat (de citit în primele minute)
- `antrenare copiaza-pachet: sursa /usb/antrenare/pachete/linia_noua_16x768: N fisiere in SHA256SUMS, ~1513000000 octeti`, apoi
  `sirul pachetului (P6-717): <n> bucati in SHA256SUMS`, `GATA: /disk/antrenare/pachet = PACHET BUN`;
- `antrenare verifica-pachet: /usb/antrenare/pachete/linia_noua_16x768: … BUN: pachetul se poate folosi pentru noapte`
  (`start_f32.kgr: kronos_gpt F32, 16 straturi x 768, … 126383616 parametri`); dacă nu: rândul plăcii `NU A RULAT …; nimic trimis`;
- `antrenare punct-513` la început și la sfârșit: aceeași sumă. Cifrele rândului plăcii: regula PN a Cyber-GPU (scrisă înainte).

## 5. Pentru noaptea 1
Aceeași pereche la începutul listei nopții (`LISTA-NOPTII.md` §8 din repo): `antrenare copiaza-pachet linia_noua_16x768`, apoi
`antrenare verifica-pachet linia_noua_16x768 --forma 16x768`, apoi `punct-513`, `punct-deoparte`, `punct-nou 117064` …
