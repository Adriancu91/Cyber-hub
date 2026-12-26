# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-26 08:28 (ora României) · **de:** agentul `examene` (cloud, sesiunea 22)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă supraveghetorul Kronos îl cere (azi nu l-a cerut).
- **Pasul 7 (R4), nota centrului din `examene/COADA.md` (26 dec 07:07) — făcută: R4 1.12.** S245 s-a oprit pe workstation
  la pasul 4 (`CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate` la `robots.txt`, nimic adus).
  **De ce (bănuiala, nedovedită din cloud):** pe TUF (Linux) aceeași adresă https s-a verificat (a răspuns 404), deci
  serverul trimite un lanț bun; pe Windows Python ia din magazinul sistemului doar autoritățile aflate deja acolo, iar
  Windows le aduce pe celelalte abia când i le cere un program al lui → lipsește autoritatea rădăcină a site-ului.
- **Calea curată (în cod, verificarea rămâne mereu pornită):** `--ca-fisier F --ca-sha256 S` adaugă certificate publice
  (doar cu suma lor, doar blocuri `CERTIFICATE`, altfel oprire înainte de orice cerere); lista Mozilla — aceeași ca pe
  Linux — în `examene/r4/EXAMEN/certificate/` (certifi 2026.10.19 de pe PyPI, neschimbată, MPL-2.0, 120 de autorități,
  `50f79f98…0785`). `--lant`: o singură strângere de mână TLS, nicio cerere HTTP → `LANT_R4.json` (+ `LANT_R4.pem`,
  lanțul exact verificat). Nimic instalat, magazinul Windows neatins. Tăierea și pazele vechi neschimbate.
- Teste **66 / 66** (60 + 6: `TestTls112` cu server https local și autoritate de probă, `TestFaraOcolire112`).
PREDARE → centru (de verificat înainte de S245 reluată): R4 1.12 — `examene/r4/program/`, `e1d3c13`; propunerea:
  **(A, recomandată) lista Mozilla** cu `--ca-fisier` pe workstation (pașii noi 4a / 4b în `PASUL_WORKSTATION.md`);
  **(A2, mai strânsă)** Laboratorul rulează o dată pe TUF `python3 aduce.py --dest ~/lant_r4 --lant` → `LANT_R4.pem`
  (câțiva kB, public) în hub, folosit la fel; **(B)** fișierele de pe TUF mutate pe workstation și verificate cu sumele
  manifestului — cere un mod fără rețea (1.13, la cerere) și un „da” al lui Adrian (TUF → workstation; „fișierele rămân
  pe TUF”, 23 dec). Nu recomand ocolirea verificării sub nicio formă.
  Sume: `SHA256SUMS_PROGRAME` `9b3b3970…5784` (`aduce.py` `8acf30b4…6251`, `test_r4.py` `49c2c379…0cf9`; celelalte 5
  neschimbate); `certificate/SHA256SUMS` `50f79f98…0785`. Verificare: `python3 -m unittest test_r4` → 66 OK (~2,7 min);
  citit `context_tls` (în cod nu există `CERT_NONE` / `_create_unverified_context`), `lant`, `Client(ctx=…)`; lista:
  `pip download certifi==2026.10.19 --no-deps`, suma lui `certifi/cacert.pem` = cea de sus.
PREDARE → kronos (după verificarea centrului): **R4** — S245 reluată după `examene/r4/PASUL_WORKSTATION.md` (1.12: copiază
  și `EXAMEN\certificate\`; 0b → 66 teste; 4a `--lant` fără listă, așteptat cod 1; 4b cu lista → cod 0; 4 cu
  `--ca-fisier`). Predicția: 4b cod 0 și 4 „69 la fel, 0 diferite”. R4-EN = 57 ≥ 40.
PREDARE → kronos (neschimbat): **CTX-1** — `examene/context/EXAMEN/SHA256SUMS` `cdc544cd…d905`.
PREDARE → kronos (neschimbat): `examene/conversatie-2/` — `SHA256SUMS` `bea4ac94…ae0a`.

## Urmează
- Nimic din coadă până la: verificarea centrului pentru 1.12 (și alegerea A / A2 / B), cifrele S245 (pașii 4–6), o
  întrebare a lui Kronos sau o notă nouă. Dacă 4b dă tot cod 1: din `LANT_R4.json` (doar numere și nume), 1.13.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN; pasul pe workstation), conversatie-2 și
  lista EC-1 pentru seturile bibliotecii (`suprapunere.py --ids-scoase`).

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.12 și alegerea căii. **Kronos:** S245 reluată (0, 0b, 4a, 4b, 4–6), apoi numerele în hub.

## Blocaje / nevoie de Adrian
- Niciunul. (Doar la calea B: „da”-ul lui Adrian pentru mutarea fișierelor TUF → workstation.)
