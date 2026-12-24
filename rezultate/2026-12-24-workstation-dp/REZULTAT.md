# Probele DP (r), (b), (m), (a) pe placă — 24 dec 2026, 17:59–18:10: NU AU RULAT

**Versiunea:** `cand-801p` (`ca2d946`). **Lista:** `ceas 90` · `antrenare punct-513` · (r) · (b) · (m) · (a) · `antrenare punct-513`, rândurile copiate literă cu literă din cererile `8890844` și `ca2d946`. **Rapoartele:** `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1801.txt`, `…-1804.txt`, `…-1807.txt`, `…-1809.txt`; raportul listei `raport-20261224-1759.txt` (pe stick, citit de centru).

## Ce a ieșit
- **Niciunul dintre cele 4 rânduri nu a ajuns la pașii de antrenare.** La fiecare, raportul scrie: `--ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati …; nimic trimis` (r. 237, 483, 730, 976 din raportul listei). Partea obișnuită a testului a trecut de fiecare dată (`toti pasii au trecut (3213 scrieri)`), dar ea nu e proba DP.
- **DP-1 … DP-4: NEMĂSURATE.** Nicio poartă `marit`, nicio pierdere de pas, nicio viteză.
- **Punctul 88.000: neatins, dovedit.** `antrenare punct-513` la început și la sfârșit: `pasul 88000 din 170000`, pierderea 2.319762, **același sha256 `e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`** (r. 12 și 1020). Niciun rând `punctele de control` / `REIAU` / `modelul de la capatul rularii`.

## De ce
Pe discul OS-ului e pachetul nopții A2 (S230), a cărui rețetă are faza pe bucăți (K = 4). Rândurile cererii au fost scrise pentru un pachet fără faze („K-C1 / 1.9”) și nu au cuvântul `--faza-bucati`; fără el, OS-ul refuză corect, înainte de orice trimitere. Revizia de motor semnalase deosebirea de pachet (`PUNCT-88000.md`, nota de la sfârșit); centrul a citit-o ca pe o diferență de cifre, nu ca pe un refuz. **Greșeala e a centrului:** înaintea unei probe cu `--start-pachet` / `--ferestre-pachet` trebuia verificat ce pachet e pe disc și dacă rândul i se potrivește.

## Ce urmează
Rânduri noi de la sesiunea OS (C-210): fie cu `--faza-bucati`, dacă merge la 20 / 200 de pași și cu `--mareste-16`, fie pe alt pachet — **fără `antrenare copiaza-pachet` peste S230**, cât timp diagnosticul NaN are nevoie de el. Timp pierdut pe placă: 11 minute.
