# Proba „VITEZA nr. 4 + zonele comune” pe placă — 24 dec 2026, 21:33–21:51 (economia motorului, R-1)

**Versiunea:** `cand-834b` (`be9219b`). **Cererea:** `1017dd3` (sesiunea OS, C-210), rulată **fără `--ferestre-pachet`** (pachetul S230 de pe disc are faza pe bucăți). **Lista:** `ceas 60` · `ore-max 2` · `antrenare punct-513` · M · Z (`--zone-comune`) · O (`--zone-comune --greutati-o-data`) · `antrenare punct-513`. Forma: 12 × 768, lot 6 × 4, 200 de pași fiecare. **Rapoartele:** `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2139.txt` (M), `-2144.txt` (Z), `-2150.txt` (O); raportul listei `raport-20261224-2133.txt` (pe stick, citit de centru). Toate cele 5 rânduri au rulat; nimic refuzat.

## Ce a ieșit
| | M (ca azi) | Z (zone comune) | O (zone comune + greutățile o dată) |
|---|---|---|---|
| copiile zonelor lanțului | 3 × 372 MiB făcute | **nu se mai fac: 1.144.176 KiB (1.117 MiB) rămași liberi** | la fel ca Z |
| mediana pasului | 272,754 ms | 274,969 ms (+2,2 ms, +0,8 %) | **269,257 ms** (−5,7 ms față de Z; −3,5 ms, −1,3 % față de M) |
| lansări trimise pe pas | 1.965 | 1.965 | 1.953 (−12) |
| pasul 1: pierderea / norma | 11,4370 / 10,0553 | 11,4370 / 10,0553 | 11,4370 / 10,0553 |
| pasul 2: pierderea / norma | 11,4469 / 9,8549 | 11,4469 / 9,8549 | 11,4469 / 9,8549 |
| rata la pasul 2 | 4,343889e-5 | 4,446672e-5 | 4,331383e-5 |
| pasul 200: pierderea | 9,7135 | 9,7132 | 9,7132 |

## Față de predicțiile Cyber-GPU (scrise înainte)
- **„copiile zonelor nu se mai fac (~1,1 GiB)”: DA, măsurat** — 1.117 MiB.
- **R-V4b „mediana pasului la O −4 … −6 ms față de Z” (60 %): DA** — −5,7 ms.
- **R-V4a „pierderile celor 200 de pași la bit cu M” (90 %): NU SE POATE JUDECA pe aceste rânduri.** Cu `--rata-kronos`, rata merge după ceasul rețetei, iar ceasul n-a fost la fel la cele trei rulări (vezi rata la pasul 2). La pașii 1 și 2, unde greutățile sunt încă aceleași (rata la pasul 1 e 0), **pierderea și norma gradientului adunat sunt aceleași la toate cifrele tipărite**; de la pasul 3 rulările se despart din pricina ratei. Verdictul îl dă Cyber-GPU; pentru dovada pe 200 de pași trebuie rânduri cu rată care nu depinde de ceas.

## De ținut minte
- Datele au fost **loturi sintetice** (fără `--ferestre-pachet`): pierderea pornește de la 11,44 și merge spre ln 16.384 = 9,70. Proba măsoară memoria și timpul, nu învățarea.
- **Punctul 88.000: neatins** — sha256 `e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la început și la sfârșit.
- La forma nopții, liberul plăcii în timpul antrenării urcă de la ~907 MiB la ~2.024 MiB.
