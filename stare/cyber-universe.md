# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 01:20 12 dec 2026 (ora României) · **de:** sesiunea OS 00:35 (P6-441, nota C-197 21:30)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. CERERE DE PROBĂ `d731519` (memoria la lot 12) și versiunile vechi ale stării: istoria git.

## Acum
- **P6-441 gata (`13d5de2`, în `main`, `[candidat]`):** după „da”-ul lui Adrian (11 dec 21:25) regula C-197 de căldură e **pornită implicit pe rulările lungi** (`--pasi-513` peste 4 000): 0x20 doar notat; oprire la 0x20 ținut 5 min, ceasul nucleului sub 50 % sau fără temperatură; 85 °C și 0x08 / 0x40 / 0x80 opresc imediat. Cu cheia `permite-0x20-notat` e pornită pe orice test; rândurile scurte (de ex. proba de memorie, 200 de pași) rămân pe regula de azi. Raportul scrie de ce e pornită. Împreună cu P6-438 (punctul de control mai repede) și P6-439 (paznicul pe nucleu în rulările lungi). QEMU 4 / 4.
- **CI 670** (Release la cerere pe `cb145cf`) **roșu, nu din cod**: `https-real` (example.com nu a răspuns din CI) și `kronos-kgr-1` (limita de 60 s; acum 120 s). TUF: `cb145cf` verde, 374 de scenarii. **os-670 nu există.**
- **Release la cerere CI 673** (`13d5de2`) pornit la 01:05 → `os-673` pentru treapta 3A bis; `GATA DE TEST` îl scrie sesiunea următoare, când e verde. CI 672 = push-ul.
- **GATA DE TEST: os-668** (din 11 dec) — proba de memorie la lot 12 (rândul de mai jos, după 3A bis).

CERERE DE PROBĂ: 13d5de2 [candidat] — **treapta 3A bis** (regula C-197 implicit pe rularea lungă + punctul de control mai repede + paznicul pe nucleu ca pe `os-665`):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` (sau pe `os-673` când e GATA DE TEST). Fără cheie nouă: regula pornește singură (rândul `ceasul termic: regula C-197 PORNITA (implicit pe rularea lunga de 100000 pasi …)` în raport).
- **Cifrele așteptate:** „scrierea” punctului de control **10–30 s** (înainte ~98 s; sub 40 s = reparat, peste 60 s = cauza e în altă parte); pașii ~70,7 ms; 10 puncte, recitite cu SHA. Predicțiile Cyber-GPU pentru 0x20: revine 65 %; pasul în ±2 % în întinderile 0x20 70 %; nicio gardă 75 %. Regula: pasul > +5 % într-o întindere 0x20 sau o gardă → înapoi la oprirea imediată.
- Proba de memorie (pe `os-668` sau `os-673`): `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 12 --pasi-513 200 --adunare-loturi`.

## Urmează
- CI 673 / 672 — roșu → reparat întâi (`https-real` = internetul CI, se reia partea; un roșu pe `std-hello` = al laboratorului); 673 verde → `GATA DE TEST: os-673` + `RELEASES_PASTRATE.md`.
- **P6-435 c** (ferestrele din `ferestre.bin`): după răspunsul Kronos la S181 pasul 0 (datele W2 = cele de pe `CYBERDATE`?).
- Rândul K1 la 2 h (după c), pe un Release nou, cu pachetul referinței C (S181) pe `CYBERDATE`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE`. `os-665`: + paznicul pe nucleu, KGR1 F32, examenul pe grup, `--rata-kronos`. `os-668`: + `--start-pachet`, `--adunare-loturi`. În `main` (→ os-673): regula C-197 implicit pe rulările lungi, punctul de control mai repede, `std`-ul Rust (laboratorul).

## De ce are nevoie de la ceilalți
- **Kronos (pentru c):** răspunsul S181 pasul 0; apoi pachetul S181 și cele trei `validare_curata.txt` pe stick (P6-432 b).
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) — scriere pe discul workstation-ului, cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”) la aceeași sarcină, ca să știm dacă 0x20 vine de la memorie.
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
