# Predicția trecerii 28 — scrisă 2026-12-25 ~14:15, înaintea oricărei citiri de cod

Întrebarea centrului (nota 13:03): cererea `c579448` — rândul scurt O + R-3 cu `--punct-513 200`, `--pasi-513 1600`, `reia 1`, `ceas 9`.

P1. Rândul (1.600 ≤ 26.000 pași = probă) nu scrie, nu mută, nu redenumește și nu șterge `punct.ck` pe niciun drum (pornire, tăiere, `reia 1`, eroare, capăt) (90 %).
P2. `reia 1` reia din `punct-proba.ck` (același `ckpt_513_place` dă calea și la scriere și la citire), nu din `punct.ck` (85 %).
P3. Un `punct-proba.ck` mai vechi cu altă semnătură: la prima rulare (start de la 0, fără punct de reluat) e suprascris la primul punct (pasul 200); dacă rularea l-ar citi pentru reluare, e refuzat curat pe semnătură (70 %).
P4. `punct-proba.ck` rămas după probă nu încurcă reluarea nopții A2 (26.000+ pași → `punct.ck`, alt fișier) (90 %).
P5. R25-1 e în `c579448` la octet față de `reparatii-5/R25-1/` (+ adaosul peste R24-2) (90 %).
