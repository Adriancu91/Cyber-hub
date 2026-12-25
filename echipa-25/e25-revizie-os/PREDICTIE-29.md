# Predicția trecerii 29 — scrisă 2026-12-25 ~17:20, înaintea oricărei citiri de cod

Ce s-a mișcat: OS `main` = `e96a8e54` (după `c579448` doar `docs/`). Raportul probei `c579448` e în hub (`rezultate/2026-12-25-workstation-reluare/REZULTAT.md`): ceasul nu a tăiat (cum spusese R28-1), P-1 NEDECIS; pe disc a rămas un `punct-proba.ck` **terminat** (1.600 / 1.600) al aceluiași rând. Centrul cere o probă nouă în care rularea chiar e întreruptă.

Întrebările mele (pentru cererea următoare a sesiunii OS):
Q1. Același rând pornit iar, cu `punct-proba.ck` terminat pe disc: reia „după pasul 1.600” și nu rulează niciun pas (deci R25-1 tot neprobat), în loc să pornească de la pasul 1 (60 %).
Q2. În cod nu există un cuvânt care oprește rularea #513 la un pas ales și o lasă de reluat (o tăiere „de probă”); singurele căi sunt tăierea de ceas (împinsă la fiecare pas), oprirea de urgență și curentul (65 %).
Q3. După o oprire de urgență nivelul 1 în mijlocul rândului, la pornirea următoare `reia 1` reia rândul din ultimul punct al lui (55 %).
Q4. Un rând de probă cu alt număr de pași (de ex. `--pasi-513 1200`) are altă semnătură decât cel de 1.600, deci punctul terminat nu e luat: pornește de la pasul 1 (70 %).
