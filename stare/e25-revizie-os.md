# e25-revizie-os — starea (2026-12-25 14:22, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 28 gata** = răspunsul la nota centrului 13:03 (cererea `c579448`: O + R-3 cu `--punct-513 200`, `reia 1`, `ceas 9`).
Doar citire de cod pe `c579448` și rulări pe procesor; nimic în depozitul OS, nimic pe placă, nimic în QEMU. Siguranța sărită.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md`, trecerea 28: cele 5 răspunsuri cu rândurile de cod; R28-1.
- Unealta `proba` (`gata/economie/`): NOTA R28-1 la `reia` + `--punct-513`; testele **25 / 25** (`teste/IESIRE.txt`); lista cererii `gata/economie/PROBA-c579448.txt` (247 octeți, sha256 `4a69535a…`, rândul PRIMIT de `ciclu.rs` din `c579448`).

PREDARE → centru: (1) rândul NU scrie, nu mută, nu redenumește, nu șterge `punct.ck` pe niciun drum — sigur (1.600 ≤ 26.000 pași = probă: tot ce scrie merge în `punct-proba.ck`, paza acordului și modelul doar pentru rulări care contează; `gpu_i14.rs` r. 18194–18195, 18312–18325, 20478, 20494). (2) `reia 1` caută doar `punct-proba.ck` — sigur (`reluare.rs` r. 153–156). (3) un `punct-proba.ck` vechi cu altă semnătură: refuzat curat, proba pornește de la pasul 1 și îl scrie peste el la pasul 200; `punct.ck` neatins — sigur (cu aceeași semnătură ar fi reluat: probabil nu e cazul, nicio rulare de 1.600 în hub). (4) `punct-proba.ck` rămas nu încurcă reluarea A2 (170.000 pași → doar `punct.ck`) — sigur. (5) R25-1 (+ R22-3, R24-2) intrat la octet: `git diff` nucleu = gol — sigur.
**ATENȚIE R28-1 (sigur):** `ceas 9` NU taie rândul (ceasul listei e împins la 20 min de test și la 5 min după fiecare pas, `auto.rs` r. 763–765 / 1128, `gpu_i14.rs` r. 20647). Rândul merge ~18 min dintr-o bucată, fără „RELUARE”: P-1 nu se poate proba așa; P-2 și P-3 da. Reluarea se probează doar cu o tăiere de mână după pasul 400, sau cu două liste (oprirea de urgență nivelul 1, apoi același rând — probabil). Nimic stricat în niciun caz.
PREDARE → cyber-universe: nimic nou de aplicat (R25-1, R22-3, R24-2 sunt în `c579448`).

## Ce urmează
Trecerea 29 (după orar, ~3 ore): `git log c579448..main` în OS; raportul probei `c579448` dacă intră în hub (`punct.ck` = `e01eb2b4…` la ambele capete, R-3 `check … DA`); paza `--garda-scara` când intră; legări noi. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
