# Rândul scurt O + R-3 cu punct (cererea `c579448`) — pe placă, 25 dec 2026, 14:39–14:58

**Versiunea:** `cand-834f` (`c579448`, P6-615: R25-1 + R22-3 + R24-2). **Lista:** `reia 1` · `ceas 9` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 1600 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --fara-zone-moarte` · `antrenare punct-513`. Pornită de centru la 14:35 (`DECIZII.md` 14:34). Revizia `e25-revizie-os` înainte: cinci răspunsuri „sigur” (rândul scrie doar în `punct-proba.ck`).

**Raportul:** `D:\auto\raport-20261225-1439.txt` — `REZULTAT: 3 rulate, 0 refuzate, 1152 s; teste pe placa pornite: 1`. Pe rânduri: `rezultate/os-automat/2026-12-25/ciclu-auto-20261225-1457.txt`.

## Ce a ieșit (MĂSURAT pe placă)
- **Cele trei economii împreună, cu puncte de control scrise: merg.** 1.600 de pași rulați din 1.600; punctele la fiecare 200 de pași în `/disk/antrenare/punct-513/punct-proba.ck` (1.121 MiB fiecare).
- **Liber după arenă: 2.252 MiB** (ca la Z-R3 de la 11:35; azi fără economii: 904). `R-3: -228,0 MiB … check: 1953 QMD, 4 tacute (… dead_zones::check: DA)` → **P-2 DA**.
- **Mediana pasului: 268,385 ms** pe pașii 2–1.600 (martorul de la 11:19: 272,853 → **−1,6 %**).
- **P-3 DA: punctul nopții A2 neatins** — `punct.ck`, pasul 88000 din 170000, pierderea 2,319762, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la ambele `antrenare punct-513`. Un `punct-proba.ck` mai vechi, al altui rând, a fost refuzat curat („pornesc de la pasul 1”), cum scrisese revizia.
- Fără `NU A RULAT`, fără `REFUZAT`.

## Ce NU a ieșit: reluarea nu s-a întâmplat → **P-1 NEDECIS**
Ceasul de 9 minute **nu a tăiat** rularea: `ceasul de siguranta al listei (P6-425): impins de 1600 ori (dupa fiecare pas, la 5 min de acum)`. Ceasul e o pază împinsă înainte la fiecare pas, deci o rulare care merge nu e tăiată de el. Presupunerea cererii („ceasul taie pe la pasul ~1.000”) a fost greșită. Nu apare `== RELUARE 1 din 1`. **R25-1 (primul pas al unei rulări reluate) rămâne neprobat pe placă.** După regula scrisă înainte (trece doar cu toate trei DA): proba **nu e trecută**, nici picată — reluarea trebuie provocată altfel.

## Ce urmează
1. Sesiunea OS: o cerere nouă în care rularea chiar e întreruptă la mijloc (cum anume hotărăște ea, cu revizia: de exemplu oprirea de urgență din hub la un pas știut), apoi pornirea a doua cu reluarea. De ținut minte: pe disc e acum un `punct-proba.ck` **terminat** (pasul 1.600 din 1.600) al aceluiași rând.
2. Cyber-GPU: L-3 (R-3 pe bucăți) și răspunsul despre `--faza-bucati`; paza NaN.

---

# Adaos — RELUAREA, probată (25 dec 2026, 18:33–20:02, `cand-834f`, două porniri ale aceleiași liste)

Drumul: propunerea `e25-revizie-os` (R29-1 p. 3), fără cod nou. Lista: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul O + R-3 cu `--pasi-513 13000 --punct-513 1000` · `antrenare punct-513`. `DECIZII.md` 18:28.

| | Lista 1 (18:33–19:35) | Lista 2 (19:43–20:02) |
|---|---|---|
| Raportul | `D:\auto\raport-20261225-1833.txt` · `ciclu-auto-20261225-1934/1935` | `D:\auto\raport-20261225-1943.txt` · `ciclu-auto-20261225-2001` |
| Ce a făcut | pașii 1–10.628, **oprită de `ore-max 1`** (oprirea de urgență nivelul 1): pasul în lucru terminat, punctul de probă scris | **`REIAU de la punctul din /disk/antrenare/punct-513/punct-proba.ck (dupa pasul 10628 din 13000 …): … pasii continua de la 10629 cu aceleasi loturi`** → `13000 / 13000 pasi, toate pierderile si normele numere: DA` |
| Liber după arenă | 2.252 MiB | 2.252 MiB |
| Mediana pasului | 269,209 ms (10.627 de pași) | 268,658 ms (2.371 de pași) |
| `NU A RULAT: greutati o data` | — | **0 apariții** (R25-1 reparat: primul pas al rulării reluate merge) |
| `R-3 … check` | — | `check: 1953 QMD, 4 tacute (… dead_zones::check: DA)` |
| `punct.ck` (A2, pasul 88000) | `sha256 e01eb2b4…` la citirea de la început (a doua n-a rulat: oprirea de urgență închide lista) | `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` **la ambele citiri**; `REZULTAT: 3 rulate, 0 refuzate, 1131 s` |

**P-1 DA · P-2 DA · P-3 DA.** Cele trei economii (`--zone-comune --greutati-o-data --fara-zone-moarte`) țin la scrierea punctelor, la oprire și la reluare: 2.252 MiB liberi (904 azi), pasul ~269 ms (272,9 azi), pe 13.000 de pași.

**Ce mai lipsește pentru rândul nopții:** economiile pe `--faza-bucati` (L-3 la Cyber-GPU pentru R-3; răspunsul despre zonele comune) și hotărârea lui Kronos pentru eroarea de calcul (paza sau S = 8192). Datele probei au fost sintetice.
