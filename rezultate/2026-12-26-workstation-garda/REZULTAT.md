# Proba pazei erorii de calcul (`--garda-scara`, reparată) — pe placă, 26 dec 2026, 02:53–03:55

**Versiunea:** `cand-834i` (`dec23d7`: P6-616 paza, P6-620 adunarea pe un singur loc de lot). **Cererea:** `dec23d7` (sesiunea OS, C-210). **Lista:** `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul nopții A2 + `--garda-scara --nefinit-unde` · `antrenare punct-513`. Pornită de centru la 02:48 (`DECIZII.md`). Înainte: ambele revizii, „sigur” că rândul nu atinge `punct-513/` (`e25-revizie-os/GARDA-dec23d7.md`, `e25-revizie-motor/PROBA-GARDA-dec23d7.md`, cu predicțiile lor).

**Rapoartele:** `D:\auto\raport-20261226-0253.txt`; `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-0354*.txt`.

## Ce a ieșit (MĂSURAT pe placă)
- **Paza a lucrat exact unde trebuia și rularea a mers mai departe:** reluată din punctul 88.000 (`REIAU … dupa pasul 88000 din 170000, pierderea 2.319762`), la **pasul 90.290** norma a ieșit NaN la S = 16.384; pasul a fost refăcut la **8.192 (tot NaN), 4.096 (tot NaN) și 2.048 (bun)**. La fiecare încercare stricată: `opt_step netrimis, w / m / v / pasul AdamW neatinse`. Refacerile: 336, 313, 322 ms.
- **Scara a urcat singură înapoi:** după 2.000 de pași buni la rând → 4.096 (după pasul 92.289), 8.192 (94.289), 16.384 (96.289). De la 96.290 la 97.297 a mers iar la scara de azi, fără nicio depășire.
- **97.297 / 97.297 de pași, toate pierderile și normele numere: DA**; 3 încercări sărite, toate la același pas. Pe parcurs (pierderea · norma): 89.000 2,5463 · 0,4638 — 90.000 2,3469 · 0,4480 — 91.000 2,3865 · 0,4551 — 92.000 2,2560 · 0,4103 — 93.000 2,5308 · 0,4602 — 94.000 2,1150 · 0,4111 — 95.000 2,2413 · 0,4415 — 96.000 2,6966 · 0,4560 — 97.000 2,2724 · 0,4359.
- **Cuvântul 1/(S·n) rescris și citit înapoi la fiecare schimbare** (7 scrieri): biții `0x37800000` (16.384), `0x38000000` (8.192), `0x38800000` (4.096), `0x39000000` (2.048); `aceeasi S: DA` de fiecare dată.
- **Locul stricăciunii, același ca la proba (a):** `straturi.1.atentie.in_proj_bias` (128 NaN, 1 −inf) și `straturi.0.atentie.in_proj_bias` (1.422 NaN, 20 +inf, 18 −inf); 131 de tensori de deasupra curați; cel mai mare |g| 1,308e5 în `straturi.1.atentie.in_proj_weight`; capul 10 al stratului 1.
- **Costul în forma de probă** (un singur loc de lot, pasul următor trimis abia după verdict): mediana pasului **338,567 ms** (azi 272,9 → +24 %). Forma pentru noapte (două locuri) e a sesiunii OS; costul ei intră la A / B.
- **Nimic scris:** `--nefinit-unde: puncte de control scrise in aceasta rulare: 0`. `punct.ck` la citirea de la început: pasul 88000, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`. A doua citire nu a rulat (oprirea de `ore-max` închide lista); se verifică la prima citire a probei următoare. Stick curat.

## Ce e nou față de proba (b)
La proba (b), cu S = 8.192 **de la pasul 88.001**, pasul 90.290 a trecut. Aici, cu S = 16.384 până la 90.289, același pas a cerut **2.048**. Deci „jumătate” nu e o margine sigură: depinde de drumul pe care au ajuns greutățile acolo. Paza coboară cât trebuie; o scară fixă la 8.192 pe toată noaptea nu are această plasă.

## Ce NU spune proba
- Nu spune cât costă la calitate pașii făcuți la scară mai mică (nimic nu s-a notat; nu există martor fără NaN de la același pas).
- Nu spune dacă mai apar depășiri după 97.297 (mai sunt 72.703 pași) și de câte ori.
- Nu e forma pentru noapte: acolo trebuie două locuri de lot și puncte de control cu cheile pazei.
