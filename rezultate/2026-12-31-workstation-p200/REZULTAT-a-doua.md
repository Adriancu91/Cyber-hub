# Proba de 200 de pași pe pachetul nou, A DOUA OARĂ (`proba-p200b`) — TRECE după regula scrisă înainte

Centrul, 31 dec 2026. Pornită 13:22, stația înapoi în Windows ~13:40. Candidatul `cand-908k` = `cc24ac5` (neschimbat pe stick de la 09:33,
recitit și comparat octet cu octet înainte). Lista: `integrare/cyber-universe/C-216/LISTA-PROBA-200-PACHET-NOU.txt` (`54262ede…fb54`, aceeași ca
dimineață). Pachetul: `linia_noua_16x768` cu `reteta.json` îndreptată (Kronos S264 b, 13:11). Temei: mandatul lui Adrian din 24 dec 21:21.
Regula: `integrare/cyber-gpu/C-216/regula_C-216_proba_pachet_nou.md` §2 (scrisă pe 30 dec, înaintea oricărei cifre).
Ciclul: `rezultate/os-automat/2026-12-31/ciclu-auto-20261231-1334.txt`; raportul brut al listei: `D:\auto\raport-20261231-1323.txt` (citit de centru; MĂSURAT tot ce urmează).

## Lista: 5 rulate, 0 refuzate, 742 s

| Rând | Ce a ieșit |
|---|---|
| [1/5] `antrenare copiaza-pachet linia_noua_16x768` | 43 de fișiere în `SHA256SUMS` (`0c86cfd0…8964`), 1.513.524.671 octeți; 42 găsite deja pe disc cu aceeași sumă, 1 copiat (`reteta.json`, 24.059 o.); 18,6 s; `GATA: /disk/antrenare/pachet = PACHET BUN` (recitit de pe disc) |
| [2/5] `antrenare verifica-pachet … --forma 16x768` | 268 s; bun `SHA256SUMS` 43 / 43; bun `index.json` 482.623.688 simboluri, 38 bucăți; bun `ferestre.bin` 196.607 pași × 4 × 6 = 4.718.568 ferestre; **bun `reteta.json`** (rețeta 1, 16 × 768, 12 capete, context 512, lot 6 × adunare 4, 625 min, bucăți 250 min, K 4; comanda = argumentele); bun `start_f32.kgr` (126.383.616 parametri, toate finite); **`BUN: pachetul se poate folosi pentru noapte`**; 1 ATENȚIE (text vechi, vezi jos) |
| [3/5] `antrenare punct-513` | `punct.ck` pasul 117.064, `20a67755…1c8c`; `punct-proba.ck` pasul 4.000, `b468e68c…b91f` |
| [4/5] rândul plăcii (200 de pași, start din pachet) | TRECE (amănunte jos) |
| [5/5] `antrenare punct-513` | `punct.ck` pasul 117.064, `20a67755…1c8c` — **aceeași sumă**; `punct-proba.ck` neatins |

## Regula, rând cu rând

| # | Ce | Rezultat |
|---|---|---|
| PN-P | pachetul BUN | DA |
| PN-0 | versiunea | DA — `sistem OS commit cc24ac5…` (candidat mai nou, cu P6-703 / P6-717; reviziile: trecerea 78 „sigur”) |
| PN-1 | forma din rețetă | DA — `forma din reteta pachetului (L2, P6-605): 16 straturi x E 768, 12 capete, context 512`; niciun rând de mărire; modelul 16 straturi, 126.383.616 greutăți, lot 6 × 512 |
| PN-2 | poarta | DA — 5.985 − 228,0 − 504,0 = 5.253 MiB; total 6.182 MiB; liber MĂSURAT 7.474 MiB → ÎNCAPE, marja 1.035 MiB |
| PN-3 | mersul | DA — 200 / 200 pași, toate pierderile și normele numere; niciun `MMU_FAULT_QUEUED` / `RC_TRIGGERED` / „nu a terminat”; spațiul micro-loturilor 77.824 B, verificarea pe pas DA; zona de comenzi 124.080 octeți, 200 / 200, 0 amânări |
| PN-4 | memoria plăcii | DA — arena aleasă 5.737 MiB + zona lansărilor 3.924 KiB; liber după arenă 1.280 MiB |
| PN-5 | discul | DA — `punct.ck` la fel la ambele capete; `punct-proba.ck` neatins |
| PN-6 | lista | DA — 0 refuzate, niciun program căzut |
| PN-7 (inf.) | pasul | 349,005 ms pasul întreg (placa 347,211 ms) — în banda 348 ± 3,5 |
| PN-8 (inf.) | sumele și pierderea | sumele RP-1 `77f87f4ffe48ba64` / `26fefcac764d1510` (altele decât ale martorului, cum era prezis: alt start); pierderea pasului 1 = 9,8590 (`pornire de la zero, in 2 % de ln V: da`), ultimul pas 9,7357; pe ferestre de 50: 9,8488 → 9,8127 → 9,7775 → 9,7460 |

**Verdictul centrului după regulă: PN-P și PN-0 … PN-6 toate DA → TRECE.** Drumul „16 straturi din rețetă, start din pachetul nou” e bun pe
placă cu `cc24ac5`. Verdictul scris al Cyber-GPU pe ciclul 1334 rămâne de dat (sesiunea lui).

## De știut

- Rândurile „adaptoarele OS au REFUZAT 11 scrieri cerute in afara gardului” sunt cele cunoscute (la fel la `b976dc1` și `7cfb89d`).
- `verifica-pachet` scrie încă `ATENTIE reteta e 16 x 768: OS-ul de azi (main / cand-801k) porneste din pachet doar 12 x 768 …`. E un text
  rămas din decembrie: candidatul ia forma din rețetă (PN-1 DA). Pentru OS: de îndreptat textul după pornire (fără cod nou înainte).
- Proba a mers pe loturi sintetice (așa e rândul plăcii). Ferestrele adevărate ale pachetului (`ferestre.bin`) au fost verificate de
  `verifica-pachet`, dar primii pași pe ele îi face abia rândul nopții.
- `/disk/antrenare/pachet` are din nou un pachet întreg (cel nou).
- Nimic nu a scris `punct.ck`.
