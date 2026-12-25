# Proba (b) a erorii de calcul: scara înjumătățită, din punctul 88.000 — pe placă, 25 dec 2026, 17:19–18:20

**Versiunea:** `cand-834f` (`c579448`; cuprinde `638d03c`, P6-608 `--scara-513`). **Cererea:** `638d03c` (sesiunea OS, C-210). **Lista:** `ceas 30` · `ore-max 1` · `reia 2` · `antrenare punct-513` · rândul nopții A2 + `--nefinit-unde --scara-513 8192` · `antrenare punct-513`. Pornită de centru la 17:17 (`DECIZII.md` 17:16). Foaia reviziei scrisă înainte: `echipa-25/e25-revizie-motor/PROBA-B-c579448.md`.

**Rapoartele:** `D:\auto\raport-20261225-1719.txt`; `rezultate/os-automat/2026-12-25/ciclu-auto-20261225-1819*.txt`.

## Ce a ieșit (MĂSURAT pe placă)
- **Cu scara S = 8192 (jumătate din cea de azi, 16.384), rularea a trecut de pasul 90.290 și a mers până la pasul 97.927, cu toate pierderile și normele numere.** `rularea lunga … 97927 / 97927 pasi …, toate pierderile si normele numere: DA`. La proba (a), cu S = 16.384, aceeași rulare dăduse NaN la pasul 90.290.
- Pe parcurs (pierderea · norma): 89.000 2,5563 · 0,4914 — 90.000 2,3406 · 0,4525 — 91.000 2,3841 · 0,4545 — 92.000 2,2580 · 0,4210 — 93.000 2,5311 · 0,4606 — 94.000 2,1006 · 0,4094 — 95.000 2,2498 · 0,4472 — 96.000 2,6953 · 0,4593 — 97.000 2,2699 · 0,4253. Rata 6e-4 pe tot intervalul.
- `scara S = 8192 (--scara-513 …; azi 16384): taierea la 1.000 pe media celor 4 micro-loturi`; `aceeasi S: DA`.
- Oprită de `ore-max 1` (oprirea de urgență nivelul 1, a listei) după pasul 97.927: `--nefinit-unde: niciun punct de control scris`; `puncte de control scrise in aceasta rulare: 0`.
- **Punctul 88.000:** la prima citire `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`. **A doua citire nu a rulat** (oprirea de urgență închide lista — prezis de revizie, B3). Stick-ul e curat (fără listă, fără semn). Suma se reverifică la prima citire a probei următoare (pornită 18:29).

## Ce înseamnă
- Pricina NaN-ului de la 90.290 **ține de scara erorii**: cu S / 2 depășirea nu mai apare, cel puțin pe 9.927 de pași. Predicția Cyber-GPU (scrisă înainte, 65 %): TRECE. Verdictul îl dă Cyber-GPU.
- Asta sprijină paza `--garda-scara` (pas refăcut la S / 2 când norma iese nefinit) și deschide și varianta simplă: noaptea întreagă la S = 8192. Care dintre ele intră în rețetă hotărăște regula A / B a lui Kronos (S239), nu centrul.

## Ce NU spune proba
- Nu spune dacă S = 8192 ține până la 170.000 (au mers 9.927 de pași din cei 82.000 rămași), nici cât costă la calitate față de S = 16.384 (pierderile pe pași nu se pot compara la bit: altă scară).
- Nimic nu s-a scris: rularea asta nu a continuat noaptea A2, doar a arătat că se poate trece.
