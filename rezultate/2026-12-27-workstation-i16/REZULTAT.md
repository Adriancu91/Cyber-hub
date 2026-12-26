# Proba I16: încăperea la 16 straturi × 768 cu toate economiile și paza — pe placă, 27 dec 2026, 00:19–00:27

**Versiunea:** `cand-857e` (`2e57096`, P6-632). **Cererea:** `2e57096` a sesiunii OS (rândul îndreptat, fără `--ferestre-pachet`). **Lista:** a e25-revizie-os (`gata/economie/PROBA-2e57096-I16.txt`, 275 de octeți, sha256 `f1c09294…`): `ceas 30` · `ore-max 1` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --mareste-16 --fara-zone-moarte --p-impaturit --garda-scara` · `antrenare punct-513`. Ambele revizii: „sigur”, nimic atins în `/disk/antrenare/`.

**Raportul:** `D:\auto\raport-20261227-0019.txt` — `REZULTAT: 3 rulate, 0 refuzate, 468 s; teste pe placa pornite: 1`; `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-0025`.

## Ce a ieșit
| | |
|---|---|
| Forma | `marit (--mareste-16 …): 12 -> 16 straturi x E 768, 98032128 -> 126383616 greutati` (straturile noi = copia celui de dedesubt cu ieșirile la zero) |
| Poarta | arena 5.985 MiB − R-3 228,0 MiB − R-8 504,0 MiB = 5.253 MiB; cu acc 482 MiB și zonele comune 447 MiB = 6.182 MiB; liber MĂSURAT 7.474 MiB, rezerva 256 MiB → **ÎNCAPE (marja 1.035 MiB)** |
| **Liber după arenă** | **1.280 MiB** (predicția I16-5: 1.100 – 1.450) |
| R-3 | `-228,0 MiB … check: 2577 QMD, 4 tacute … dead_zones::check: DA` |
| R-8 | `16 zone P impaturite … = -504,0 MiB din arena`; `rescrise 16/16/16 … 800 liste finale … finish_folded: DA` |
| Paza | S = 16.384 tot timpul, 0 refaceri, două locuri, cuvântul citit înapoi |
| Pași | 200 / 200, toate numere; pierderea medie 10,57 (pașii 1–50) → 9,72 (151–200) pe loturi sintetice (fără `--ferestre-pachet`: proba măsoară încăperea, nu învățarea) |
| **Pasul întreg** | **349,5 ms** (median; banc 349,457 ms = 8.790 simboluri pe secundă; predicția I16-7: 300 – 405; dedus de poartă: 356 ms) |
| Placa | 276,8 W din 290 W, încărcare 99 % |

→ **I16-5 DA, I16-6 DA, I16-7 DA: 16 × 768 încape pe placă la lot 6 × 4, cu 1.280 MiB liberi**, la ~350 ms pe pas (12 × 768: ~272 ms; +28 % pentru +29 % greutăți).

## Punctul nopții 2
`punct.ck`, pasul 117064, `sha256 20a677559ad9707d54dff4ec952a76aca3d8a5b51a3861970399ee33fdd31c8c` la ambele citiri. Modelul mărit nu s-a scris nicăieri. Windows înapoi 00:27; `laborator-ocupat` LIBER; pe stick `cand-857e`.

## Ce nu spune proba
E pe loturi sintetice și pe forma de bază (fără faza pe bucăți, fără ferestrele pachetului): rândul adevărat al unei nopți cu 16 straturi (brațul B) cere pachetul lui Kronos pentru 16 straturi și se mai probează o dată scurt înaintea nopții. Noaptea B = hotărârea lui Adrian + regula A / B a lui Kronos.

*Scris de centru, 27 dec 00:39.*
