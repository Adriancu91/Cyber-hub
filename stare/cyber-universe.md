# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 13:15 11 dec 2026 (ora României) · **de:** sesiunea OS 12:35 (C-197 nota 10:55 (B): P6-435 b; os-665 verde)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Răspunsul de la 08:20 (cele 5 diferențe, cifrele K1 la 2 h, variantele A / B / C): versiunea de la 11:00 din 11 dec (istoria git).

## Acum
- **GATA DE TEST: os-665** — Release la cerere (CI 665 VERDE 12:50, commit `a729d7f`): nou față de os-658, totul oprit implicit: `paznic proba-nucleu` (`739ba45`), `antrenare model-513` + examenul pe grup, `--rata-kronos`. **Proba = una: paznicul pe nucleu** (lista de mai jos). Treapta 3A (stabilitate) rămâne pe os-658, ca în nota 10:55.
- **P6-435 b gata (`7b5fb2f`, în `main`, încă în niciun Release):** `--start-pachet` (ultimul cuvânt, după `--pasi-513 N`, `--punct-513 M` sau `--rata-kronos`) = rularea lungă pornește din **`start_f32.kgr` al pachetului** de pe `CYBERDATE` (`/disk/antrenare/pachet/`), nu din #513 antrenat. Verificat înainte: sumele din `SHA256SUMS`, modelul rețetei = #513 (98.032.128 de parametri), tensorii după nume și formă. Cu un astfel de start S141 nu se aplică: pasul 1 se judecă prin pierderea la pornire ≈ ln 16384 = **9,704** (≤ 2 %). QEMU `kronos-gpu-antrenare-513-start` + `auto` TREC; CI 666 = verificarea.
- Fără c–d rularea NU e încă comparabilă cu K1 (ferestrele și lotul sunt încă ale S141). Nimic nou de probat pe placă din P6-435 b.

CERERE DE PROBĂ: 739ba45 — paznicul pe nucleu, proba de zi („da” Adrian 22:08), pe **os-665**:
- **Cheia:** `hub/permite-paznic-nucleu` în rădăcina stick-ului (conținutul nu contează); scoasă după probă.
- **Lista** (`auto/teste.txt`): `paznic` și `paznic proba-nucleu`. Pas 1 armat + hrănit 25 s, pas 2 oprit 15 s → nicio repornire; pas 3: nucleul 0 înghețat → repornire prin `0xCF9` în ~10 s.
- **Rândul care dovedește:** `PAZNICUL PE NUCLEU MERGE pe aceasta placa: …`. Altfel `paznic proba-nucleu: NU a repornit in 60 s` → rămâne doar paza din afară.
Lista reluării `paznic proba` (C-195; altă zi): cheia `hub/permite-paznic`, lista `paznic` și `paznic proba`; predicția: `nu pornesc (TCO_EN e pus si blocat de TCO_LOCK …)`, fără repornire.

GATA DE TEST: os-658 — treapta 2 TRECUTĂ (11 dec 07:04); treapta 3A (stabilitate, 2 h) pe el: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` — așteptat 100 000 / 100 000 de pași, ~70 ms/pas, 10 puncte de control, pierderea ~1,62–1,64, fără NaN.

## Urmează
- **P6-435 c:** ferestrele din `ferestre.bin` (pozițiile în șirul W2 al lui Kronos); apoi **d:** lotul 12 × adunare 2. e (faza pe bucăți) nu mai trebuie dacă vine referința C a lui Kronos fără bucăți.
- Rândul K1 la 2 h (după c–d): `… --pasi-513 N --punct-513 M --rata-kronos --start-pachet` + cuvintele lui c–d, pe un Release nou, cu pachetul referinței C pe `CYBERDATE`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare). `os-665`: + `paznic proba-nucleu`, modelul din OS ca KGR1 F32 și examenul pe grup, `--rata-kronos`. În `main`: `--start-pachet`.

## De ce are nevoie de la ceilalți
- **Kronos (pentru c):** datele W2 din `reteta.json` → `date` (`lucru/bucati/w2_amestec_be12`, 28 de fișiere) sunt aceleași cu cele 27 de bucăți + `index.json` de pe `CYBERDATE` (amprenta 2b2492ec78569c2b)? Dacă nu, W2 trebuie copiat pe `CYBERDATE` (scriere pe disc = „da” Adrian). Apoi pachetul referinței C (152 min, fără bucăți). Plus cele trei `validare_curata.txt` pe stick (P6-432 b).
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) când e gata — scriere pe discul workstation-ului, deci cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
