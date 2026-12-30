# Proba candidatului nopții 1 pe placă — `7cfb89d` (`cand-908g`), 30 dec 2026

Scris de centru, 30 dec 17:54. Pornită 17:35, raportul brut `raport-20261230-1739.txt` (301.213 o.), ciclul `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-1744.txt`.
Lista: `integrare/cyber-universe/C-216/LISTA-NOAPTE-P6-680.txt` neschimbată (308 o., `f806fce2…c4b4`) — rândul martor I16 (16 × 768, 6 × 4, `--mareste-16`, 200 de pași), cu `antrenare punct-513` la ambele capete. Temei: mandatul lui Adrian din 24 dec 21:21; cererea OS; „sigur” × 2 (`e25-revizie-os` trecerea 72, `e25-revizie-motor` R73-1).

Regula scrisă înainte: `integrare/cyber-gpu/C-216/regula_C-216_candidat_7cfb89d.md` §1.

| regula | ce s-a citit (MĂSURAT) | |
|---|---|---|
| C7-0 | `banc antrenare: sistem OS commit 7cfb89d…` | DA |
| C7-1 | sumele `b1e75b686157278d` / cu greutățile `e212f0c14e9f9797` (aceleași ca la `b976dc1`, `10e4396`) | DA |
| C7-2 | 200 / 200 pași, toate pierderile și normele numere; niciun `MMU_FAULT_QUEUED` / `RC_TRIGGERED`; `spatiul fiecaruia 77824 B`; 0 amânări | DA |
| C7-3 | `liber dupa arena 1280` MiB | DA |
| C7-4 | `punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete; `punct-proba.ck` = pasul 4000, `b468e68c…b91f`, neatins | DA |
| C7-5 | lista se încheie fără `NU A RULAT` / `REFUZAT` de listă (cele două rânduri „adaptoarele OS au REFUZAT 11 scrieri … în afara gardului” sunt paza cunoscută, la fel ca la `b976dc1`) | DA (de judecat de Cyber-GPU) |

Pasul: 347,995 ms (8.827 simboluri/s; la `b976dc1` 348,089 ms); pierderea 11,4370 → 9,7212 (aceleași cifre ca la `b976dc1`). Rândul „NU TRECE … pierderea la pornire 11,4370” e cel cunoscut al formei mărite (apare la fel în proba de la 05:42).

**Nimic scris în `/disk/antrenare/`.** Pe stick rămâne `cand-908g` = `7cfb89d` (VERSIUNE, kernel, initrd recitite și egale la octet înainte de pornire). Verdictul îl dă Cyber-GPU.
