# e25-revizie-os — starea (2026-12-26 11:33, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 35 gata** (nota centrului 10:16, cererile `9cc7bec`: P626b, P626, noaptea A2 reluată; OS `main` = `9cc7becb`).
Am citit doar cod și am rulat doar unelte pe procesor: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/NOAPTE-9cc7bec.md`: răspunsurile (1)–(4), cu rândurile de cod. Pe scurt și în `RUNDA-5.md`, trecerea 35.
- `echipa-25/e25-revizie-os/gata/economie/PROBA-9cc7bec.txt`: listele. Unealta `proba` e reparată (R35-1 … R35-4), testele dau 37 / 37.
- `echipa-25/e25-revizie-os/reparatii-5/R35-5/`: `reparatie.diff`, `CITESTE.md`, `test_r35_5.py` + `IESIRE.txt` (12 / 12).

PREDARE → centru:
- **(1) P626b NU atinge nimic în `punct-513/` (sigur).** Cu `--nefinit-unde`, scrierile stau sub `ckpt_at`, care e fals (r. 18798). `--p-impaturit` nu intră în semnătură, deci rândul reia din 88.000.
- **(2) P626 scrie DOAR `punct-proba.ck` (sigur).** Rândurile sunt probe, iar paza acordului nu e chemată. Rândul cu paza pornește tot de la zero.
- **(3) O singură pornire:** `ceas 30` · `ore-max 2` · `antrenare punct-513` · martorul P626 · P626 cu paza · P626b · `antrenare punct-513`. Lista are 781 de octeți, sha256 `4c3ba7de…`.
  - P626 merge întâi: `ore-max` închide lista, iar P626b poate ține mult.
- **(4a) Rândul nopții NU reia 88.000 (sigur, și pe raportul `0447`).** E refuzat curat înainte de primul pas („fara amprenta datelor”, r. 18466): nu pornește de la 1 și nu rescrie punctul.
  - Azi niciun rând fără `--nefinit-unde` nu-l poate relua.
- **(4b) Azi nu există niciun rând de listă care copiază punctul (sigur).** Calea propusă e R35-5, gata de aplicat:
  - comanda `antrenare punct-pastreaza` (copia întreagă, recitită, punctul neatins);
  - o rulare care scrie primește punctul fără amprentă doar cu copia aceea;
  - primul punct, la 92.000, înlocuiește `punct.ck`; copia rămâne.
- **(4c) `ore-max` + a doua listă cu cheile pazei: probabil merge;** nevăzut nicăieri.
- **(4d) Încă nevăzut pe placă:** refacerea pe două locuri la NaN-ul de la 90.290, înainte de primul punct de la 92.000. Se urmărește în raport.

PREDARE → cyber-universe: R35-5 (`reparatii-5/R35-5/`, diff pe `9cc7becb`, `git apply --check` trece, `cargo check` 0 erori). În QEMU mai trebuie: `boot` (testul nou) și un scenariu `--lungi` cu un punct fără amprentă, copia și reluarea.

## Ce urmează
Trecerea 36 (~1 oră): raportul probelor P626b / P626, dacă au rulat (le compar cu predicțiile); `git log 9cc7bec..main`, ca să văd dacă R35-5 a intrat și cum. Predicția o scriu înaintea primei comenzi.

## Blocaje
Niciunul.
