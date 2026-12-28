# PREDICȚIE — a doua citire a P6-657 (PF-4, `--trecere-proba`, `73e5bd8`), scrisă înainte să urmăresc drumurile în cod
**Scrisă:** 2026-12-28 17:28 (ora României, din commit; îndreptat de la „17:36”, care era estimat), sesiunea 58. Am citit cererea de probă din `stare/cyber-universe.md`, `docs/plans/P6-657.md` și diferența commitului (`git show 73e5bd8`); NU am urmărit încă drumurile din `gpu_i14.rs` (punctul, oprirea, modelul, reluarea) și NU am deschis trecerea 54 a `e25-revizie-os`.

Ce cred că voi găsi (fiecare se notează DA / NU după citire):
- F1 (85 %): rândul (de două ori) scrie, mută sau șterge în `/disk/antrenare/` doar `punct-proba.ck` (și fișierul lui alăturat `.nou`, dacă P6-654 îl folosește); `punct.ck` 117.064, copia 88.000, modelele și pachetul neatinse; niciun model scris la capătul fazei pe bucăți al unei probe.
- F2 (80 %): pornirea 1 nu ia punctul A4 din `punct-proba.ck` (altă semnătură) și pornește de la pasul 1; pornirea 2 găsește punctul de la capătul fazei pe bucăți al pornirii 1 și trece pe simboluri.
- F3 (70 %): pragul „probă” e același număr în listă (`ciclu.rs`) și pe placă (`gpu_i14.rs`): 26.000.
- F4 (60 %): `ceas 30` e un ceas pe fiecare rând (nu pe toată lista); ambele pornirile încap în el. Dacă e pe toată lista, lista de ~35–40 min e tăiată.
- F5 (55 %): voi găsi cel puțin o nepotrivire mică (text, rând de raport sau o cale în care cuvântul trece de listă dar e citit altfel pe placă), fără efect asupra punctului 117.064.
- F6 (50 %): faza pe simboluri a pornirii 2 se oprește la pasul 8.000 (nu la bugetul rețetei), adică pasii K + 1 … 8.000 rulează toți.
