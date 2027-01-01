# Noaptea 1 a liniei noi (16 × 768, de la zero, pachetul `linia_noua_16x768`) — ANTRENAREA ÎNCHEIATĂ LA BUGET

Centrul, 1 ian 2027, 04:20. Pornită 31 dec 14:48 („da”-ul lui Adrian 14:46), OS pornit 14:54, stația înapoi în Windows 1 ian 04:04.
Candidatul `cand-908k` = `cc24ac5`. Lista pusă: `LISTA-PUSA-ore-max-13.txt` (lista OS-ului `5a8c6d76…` cu `ore-max 13`, `bfdd2c60…689b`).
Surse (MĂSURAT): raportul brut `D:\auto\raport-20261231-1454.txt` (6.153 de rânduri, citit de centru), ciclurile
`rezultate/os-automat/2026-12-31/ciclu-auto-20261231-1944.txt` (rândul 6) și `rezultate/os-automat/2027-01-01/ciclu-auto-20270101-0221.txt` (rândul 7),
`echipa-25/e25-revizie-motor/N1-RAND1-1944.md` și `N1-RAND7-0221.md` (predicțiile scrise înainte: 11 DA, 1 NU mărunt; PS-4 NU mărunt).

| Rând | Ce a ieșit |
|---|---|
| [1/9] `copiaza-pachet` | PACHET BUN pe discul OS-ului |
| [2/9] `verifica-pachet --forma 16x768` | BUN: pachetul se poate folosi pentru noapte |
| [3/9] `punct-513` | punctul vechi: pasul 117.064 (12 straturi), `20a67755…1c8c` |
| [4/9] `punct-deoparte` | GATA: copiat la `/disk/antrenare/deoparte/punct-513-pas117064.ck`, 1.122 MiB, recitit, **aceeași sumă** `20a67755…1c8c` |
| [5/9] `punct-nou 117064` | ACORD scris |
| [6/9] rândul nopții, faza pe bucăți | 15:00 → 19:44; rulare nouă (de la zero); pierderea pasului 1 = 9,8539; încheiată după pasul 129.526 (ceasul 15.001 s); 33 de puncte, toate recitite |
| [7/9] rândul nopții, faza pe simboluri | 19:44 → 02:21; din punctul fazei pe bucăți; pasul 349,46 ms (mediana); **oprită la bugetul rețetei după pasul 193.803 din 196.607** (ceasul 37.500,6 s); 17 puncte, toate recitite; `model_513_pas_193803.kgr` scris și recitit „ACEIASI OCTETI” (505.773.728 o., `7dd7f930…ba14`) |
| [8/9] `punct-513` | `punct.ck`: pasul 193.803, capătul rulării DA (oprită: buget), pierderea la pas 2,306467, `b3f998af…9d50`, 16 straturi, 1.447 MiB; paza: scara 16384, 193.803 pași buni, 0 refaceri; niciun acord rămas pe disc; `punct-proba.ck` neatins (pasul 4.000) |
| [9/9] `model-pe-stick` (fără pas) | **TĂIAT**: pornit 02:22:42, niciun rând scris în 92 de minute; `ore-max 13` l-a oprit la 03:54:36 (nivelul 1 neîncheiat în 9 min → încheiat ca nivelul 2 la 04:03:41, fără punct nou); Windows a revenit 04:04 |

## Cifrele nopții
- Pași: **193.803** (98,6 % din 196.607). Rețeta s-a oprit după ceas (37.500 s), cum e scrisă.
- Pierderea: **9,8539 → 2,3065**; media pe ferestre de 500 de pași: 8,1175 → 2,2628; ultimul sfert (145.354 … 193.803): 2,505.
- 50 de puncte de control, 0 erori; 0 pași săriți; toate pierderile și normele numere.
- Lista: 14:54 → 02:21 pentru antrenare (11 h 27 min); apoi 92 de minute pierdute în rândul 9.

## Ce rămâne deschis
1. **Modelul nou pe stick.** Rândul 9 fără pas recitește toate modelele vechi și scrie rândurile abia la capăt; a fost tăiat. Centrul a pus la 04:16
   lista scurtă `LISTA-MODEL-PE-STICK.txt` (`punct-513`, `model-pe-stick 193803`, `punct-513`). Rezultatul: mai jos, când vine.
2. Notele lui Kronos pe modelul nopții 1 și paza română (pragul S265): ale lui Kronos.
3. A doua antrenare (Adrian 04:04 / 04:12): nota C-216 de la 04:05 și 04:16.

## Adăugat 1 ian 05:30 — modelul e pe stick (lista scurtă, raportul brut `D:\auto\raport-20270101-0418.txt`)
- `antrenare model-pe-stick 193803`: `/usb/kgr-din-os/model_513_pas_193803.kgr` **COPIAT ȘI RECITIT de pe stick, ACEIASI OCTETI** (505.773.728 o., `7dd7f930…ba14`).
- **A ținut 3.688 s (61 de minute)**: ~137 KB/s la scrierea pe stick din OS. De aceea rândul 9 al nopții nu se încheiase nici după 92 de minute.
  `ore-max 1` a oprit lista după rândul 2 (2 rulate, 0 refuzate, 3.735 s); rândul 3 (`punct-513`) nu a mai rulat; `punct.ck` citit la rândul 1: pasul 193.803, `b3f998af…9d50`, neschimbat.
- În această pornire a OS-ului nu a ajuns în hub nicio tură live (04:19 → 05:21). Pentru OS: scrierea pe stick e foarte lentă; turele lipsă.
- Pentru Kronos (S267): modelul e pe stick la `D:\kgr-din-os\model_513_pas_193803.kgr` (în OS `/usb/kgr-din-os/`), 505.773.728 octeți, SHA-256 întreg `7dd7f9306548ec21710336e2191544d47b5ec1143facc72e9d9ad23de204ba14`.
