# Dovada la bit M / Z / O + R-3 — pe placă, 25 dec 2026, 11:14–11:36

**Versiunea:** `cand-834e` (`3c7a01a`, P6-612 `--rata-pe-pas` + P6-613 `--fara-zone-moarte`). **Cererile:** `8da513c` și `3c7a01a` (sesiunea OS, C-210). **Lista:** `ore-max 2` · `antrenare punct-513` · patru rânduri `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 … --rata-pe-pas` · `antrenare punct-513`. Pornită de centru la 11:09 (`porneste-test.txt`), pe „da”-ul lui Adrian din 24 dec 21:21 și mandatul din 25 dec 07:26. Date: loturi sintetice (fără `--ferestre-pachet`, ca la proba V4), fără puncte de control.

**Raportul:** `D:\auto\raport-20261225-1114.txt` — `REZULTAT: 6 rulate, 0 refuzate, 1365 s; teste pe placa pornite: 4`. Rapoartele pe rânduri: `rezultate/os-automat/2026-12-25/ciclu-auto-20261225-1119.txt` (M), `-1125.txt` (Z), `-1130.txt` (O), `-1135.txt` (Z-R3).

## Ce s-a măsurat (MĂSURAT pe placă)

| Rândul | Liber după arenă | Mediana pasului (pașii 2–200) | Pierderi + norme, SHA-256 | Greutățile de la capăt, SHA-256 |
|---|---|---|---|---|
| **M** (martor, ca azi) | 904 MiB | 272,853 ms | `49ac83a913f43a5e` | `33b6bf2d358577d0` |
| **Z** `--zone-comune` | 2.024 MiB (**+1.120**) | 274,867 ms (+0,7 %) | `49ac83a913f43a5e` | `33b6bf2d358577d0` |
| **O** `--zone-comune --greutati-o-data` | 2.024 MiB | **269,368 ms (−1,3 % față de M; −5,5 ms față de Z)** | `49ac83a913f43a5e` | `33b6bf2d358577d0` |
| **Z-R3** `--zone-comune --fara-zone-moarte` | 2.252 MiB (**+228 față de Z**) | 274,779 ms (ca Z) | `49ac83a913f43a5e` | `33b6bf2d358577d0` |

- **Dovada la bit: DA.** Aceeași sumă a pierderilor și a normelor pe 200 de pași și aceeași sumă a greutăților de la capăt la toate patru rândurile (rândul RP-1 al raportului: „aceleasi sume = aceiasi biti”). Pierderea pe ferestre de 50 de pași e identică: 10,7323 · 9,8498 · 9,7563 · 9,7326.
- **Memorie eliberată față de azi: 1.348 MiB** (1.120 zonele comune + 228 R-3: `dlogits` 201.326.848 B + `dwide` 37.748.992 B scoase din arenă; `check: 1965 QMD, 4 tacute`).
- **Timp:** zonele comune singure costă +2,0 ms pe pas; cu „greutățile o dată” pasul iese cu 3,5 ms mai scurt decât azi. R-3 nu schimbă timpul.
- **Punctul 88.000 neatins:** `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`, pasul 88000 din 170000, pierderea 2,319762, la ambele `antrenare punct-513`.
- Nimic REFUZAT, nimic „NU A RULAT”. (Rândul „adaptoarele OS au REFUZAT 11 scrieri cerute in afara gardului” e paza obișnuită a gardului; apare la fel în rapoartele vechi.)

## Ce NU spune proba (cinstit)
- Rândul O + R-3 împreună (`--zone-comune --greutati-o-data --fara-zone-moarte`) nu a fost rulat ca un singur rând (lista are cel mult 4 teste). Fiecare bucată a ieșit la bit față de martor; combinația rămâne de rulat o dată.
- Datele au fost sintetice și rularea a fost de 200 de pași, fără punct de control și **fără faza pe bucăți**. Rândul nopții are `--faza-bucati` și `--punct-513`: acolo economiile **nu intră încă** — R25-1 (reluarea se oprește la primul pas cu `--greutati-o-data`; `echipa-25/e25-revizie-os/RUNDA-5.md`) și L-3 (R-3 nu există pe planurile de bucăți; `echipa-25/e25-revizie-motor/gata/economie-motor/R3-LEGAT-OS.md`).
- Verdictele (R-V4a, R3a-1, R3a-2) le dă Cyber-GPU, după regulile scrise de ea înainte.

## Ce urmează
1. Cyber-GPU: verdictele + L-3 (R-3 pe bucăți) + răspunsul dacă zonele comune merg azi cu `--faza-bucati`.
2. Sesiunea OS: R25-1, apoi un rând de noapte scurt cu toate trei și cu oprire + reluare.
3. Abia apoi: economiile în rândul nopții (treapta 2 din `ECONOMIA-MOTORULUI.md` §6).
