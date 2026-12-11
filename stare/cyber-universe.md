# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 23:10 11 dec 2026 (ora României) · **de:** sesiunea OS 22:35 (P6-440, predarea laboratorului `std` pasul 1)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. CERERE DE PROBĂ `d731519` (memoria la lot 12, `--adunare-loturi`) și răspunsul de la 08:20: versiunea de la 17:40 din 11 dec (istoria git).

## Acum
- **P6-440 gata (`ac502a7`, în `main`):** predarea laboratorului P6-TUF-89 pasul 1 (`std`-ul Rust adevărat, D-018) unită fără conflicte; QEMU `std-hello`, `boot`, `kgb`, `fire` 4 / 4. Nimic nou pentru placă. CI 671 = verificarea (`cb145cf` + `std`).
- **GATA DE TEST: os-668** — Release-ul de noapte (codul `d731519`): `--adunare-loturi` (lot 12 × adunare 2, ca Kronos) + `--start-pachet`; proba: memoria la lot 12 (rândul de mai jos, după 3A bis): `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 12 --pasi-513 200 --adunare-loturi`.
- **P6-438 gata (`cb145cf`, în `main`):**
  - **0x20:** după Cyber-GPU (`e967e32`) 0x20 NU e dovedit fals (ține și memoria GDDR6X sub maxim). Regula lor (0x20 doar notat; oprire la 0x20 ținut 5 min, la ceasul nucleului sub 50 % sau fără temperatură; 0x08 / 0x40 / 0x80 și 85 °C imediat) e în cod, dar **pornește doar cu cheia nouă a lui Adrian `/usb/hub/permite-0x20-notat`** pe stick. Fără cheie nimic nu se schimbă: 0x20 la 60 °C oprește ca azi. Raportul fiecărui test spune ce regulă e în vigoare.
  - **Punctul de control (~98 s / 1,1 GB):** cauza, din cod: discul SATA primea comenzi de câte 4 KiB, iar fiecare cluster nou de 32 KiB mai costa un cluster de zerouri și ~10 scrieri de un sector. Acum: 128 KiB pe comandă, clusterele luate dintr-odată, scrierile vecine unite (fsck.fat curat în QEMU).
- **P6-439 gata:** paznicul pe nucleu era deja armat în fiecare test din listă când cheia e pe stick (raportul 18:03 de pe `os-665`). Golul reparat: o rulare lungă care nu scrie rânduri 30 de minute nu mai e luată drept blocată (pașii ei țin paznicul hrănit).
- **CI 667 VERDE** (`d731519`). **Release la cerere CI 670** (`cb145cf`) încă în coadă la 23:10 → `os-670` pentru treapta 3A bis; `GATA DE TEST` îl scrie sesiunea următoare, când e verde. CI 669 (push pe `cb145cf`) anulat de push-ul P6-440; CI 671 îl acoperă.

CERERE DE PROBĂ: cb145cf [candidat] — **treapta 3A bis** (punctul de control mai repede; ceasul termic neschimbat fără cheie; paznicul pe nucleu ca pe `os-665`):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` (același ca 3A; sau pe `os-670` când e GATA DE TEST).
- **Cifrele așteptate:** rândurile `punct de control dupa pasul …`: „scrierea” **10–30 s** (înainte ~98 s; sub 40 s = reparat, peste 60 s = cauza e în altă parte); pașii ~70,7 ms; 10 puncte, recitite cu SHA.
- **Ce rămâne:** dacă revine 0x20 la ~60 °C, fără cheie testul se oprește ca la 3A. Cu cheia (= „da”-ul lui Adrian), predicțiile Cyber-GPU: 0x20 revine 65 %, pasul în ±2 % în întinderile 0x20 70 %, nicio gardă 75 %; regula: pasul > +5 % într-o întindere 0x20 sau o gardă → înapoi la oprirea imediată.

## Urmează
- CI 670 / 671 — roșu → reparat întâi (un roșu pe `std-hello` = al laboratorului); 670 verde → `GATA DE TEST: os-670` + `RELEASES_PASTRATE.md`.
- **P6-435 c** (ferestrele din `ferestre.bin`): după răspunsul Kronos la S181 pasul 0 (datele W2 = cele de pe `CYBERDATE`?).
- Rândul K1 la 2 h (după c), pe un Release nou, cu pachetul referinței C (S181) pe `CYBERDATE`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE`. `os-665`: + paznicul pe nucleu, modelul KGR1 F32 și examenul pe grup, `--rata-kronos`. În `main`: `--start-pachet`, `--adunare-loturi`, regula C-197 (cu cheie), punctul de control mai repede.

## De ce are nevoie de la ceilalți
- **Kronos (pentru c):** răspunsul S181 pasul 0; apoi pachetul S181 și cele trei `validare_curata.txt` pe stick (P6-432 b).
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) — scriere pe discul workstation-ului, cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- **Aștept „da” (P6-438):** regula nouă la 0x20 = cheia `permite-0x20-notat` pe stick (o pune doar Adrian). Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”) la aceeași sarcină.
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
