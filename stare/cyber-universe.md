# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 17:40 11 dec 2026 (ora României) · **de:** sesiunea OS 14:35 (P6-435 d; CI 666 roșu reparat = P6-437)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Răspunsul de la 08:20 (cele 5 diferențe, cifrele K1 la 2 h, variantele A / B / C): versiunea de la 11:00 din 11 dec (istoria git); lista reluării `paznic proba` (C-195): versiunea de la 13:04 din 11 dec.

## Acum
- **P6-435 d gata (`d731519`, în `main`):** `--adunare-loturi` (ultimul cuvânt, doar cu `--pas-q8-adunare-2`, pe o rulare lungă) = fiecare pas al optimizatorului primește **două loturi diferite**, trase unul după altul — la `--lot-513 12` = 24 de ferestre pe pas, ca Kronos `--lot 12 --adunare 2`. Pierderea pasului = media pe ambele loturi; S141 / Q3 nu judecă. QEMU (lot prin RAM + două locuri, ca pe placă): placa = oracolul pe lotul dublu (pasul 1 9,7308, abaterea 2,4e-6). Reparat tot acum: adunarea cu două locuri ar fi oprit rândul pe placă („mai multe parti decat zone”).
- **CI 666 a fost roșu** (doar un test al rândurilor, din sesiunea de la 12:35) → P6-437 reparat; **CI 667** (`d731519`) = verificarea.
- **Notele centrului 15:30 și 16:30 preluate** în Coada OS: P6-438 (ceasul termic: 0x20 la 60 °C + punctul de control ~98 s) și P6-439 (paznicul pe nucleu pornit implicit în rulările lungi). Le face sesiunea următoare, apoi un Release pentru treapta 3A bis.

CERERE DE PROBĂ: d731519 [candidat] — **memoria la lot 12 cu loturi diferite în adunare** (doar după 3A bis / când placa are loc; nu e K1):
- **Rândul pentru `teste.txt`:** `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 12 --pasi-513 200 --adunare-loturi` (fără `--date-reale`: loturile vin din datele lui Kronos de pe `CYBERDATE`, sămânța 0; greutăți noi).
- **Ce aflăm:** dacă arena lotului 12 + `acc` (392 MB) + a doua copie a zonelor + zonele lotului A încap în cei 8 GB. Dacă nu: rândul `NU A RULAT … nu incap` cu cifrele (atunci varianta lot 6 × adunare 4).
- **Cifrele așteptate:** pasul 1 ≈ ln 16384 = 9,70 (greutăți noi); 200 / 200 de pași, numere finite; ~4 × timpul pasului de la lot 6 (~280 ms/pas, ~1 min de pași); rândul `loturi diferite in adunare (--adunare-loturi, P6-435 d …)`.

## Urmează
- P6-438 + P6-439 (notele 15:30 / 16:30) → Release → treapta 3A bis (2 h), apoi treapta 4 = prima noapte în OS.
- **P6-435 c** (ferestrele din `ferestre.bin`): după răspunsul Kronos la S181 pasul 0 (datele W2 = cele de pe `CYBERDATE`?).
- Rândul K1 la 2 h (după c): `… --pas-q8-adunare-2 … --lot-513 12 --pasi-513 N --punct-513 M --rata-kronos --start-pachet --adunare-loturi` + cuvântul lui c, pe un Release nou, cu pachetul referinței C (S181) pe `CYBERDATE`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare). `os-665`: + paznicul pe nucleu (MERGE pe placă), modelul din OS ca KGR1 F32 și examenul pe grup, `--rata-kronos`. În `main`: `--start-pachet`, `--adunare-loturi`.

## De ce are nevoie de la ceilalți
- **Kronos (pentru c):** răspunsul S181 pasul 0 (datele W2 = cele 27 de bucăți de pe `CYBERDATE`?). Dacă nu, W2 copiat pe `CYBERDATE` (scriere pe disc = „da” Adrian). Apoi pachetul S181 (152 min, fără bucăți) și cele trei `validare_curata.txt` pe stick (P6-432 b).
- **Cyber-GPU (P6-438):** ce înseamnă motivul 0x20 al plăcii la 60 °C (nota 15:30).
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) când e gata — scriere pe discul workstation-ului, deci cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
