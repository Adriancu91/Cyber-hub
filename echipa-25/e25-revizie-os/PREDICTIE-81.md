# Predicția 81 (trecerea 83) — scrisă 2027-01-01 02:12, după prima citire a lui P6-734, înaintea probei pe procesor a filtrului din `tools/build.sh`

Proba: blocul `if … test-kronos-rezumat … || … test-kronos-fereastra …` din `tools/build.sh` (r. 177–181 la `bc8ede09`), rulat în bash pe un dosar făcut de mână cu cele 4 modele din `tests/kronos/` (goale), plus un `.KGR` cu litere mari, un fișier text și subdosarele `kronos-513/477/459`.

Ce cred că iese:
1. Cu `--features test-kronos-fereastra` rămâne în `kronos/` doar `mic_q8_0.kgr` (și fișierul text); `mic_f32`, `mini-f32`, `mini-q8` sunt șterse.
2. Un `X.KGR` (litere mari) e șters și el (`-iname`).
3. Subdosarele `kronos-513/`, `kronos-477/`, `kronos-459/` rămân întregi (`-maxdepth 1`).
4. Cu alt test Kronos (de ex. `test-kronos-note`) nu se șterge nimic.
5. Cu mai multe trăsături în listă (`qemu-test,test-kronos-fereastra`) se șterge la fel ca la 1.
6. Raportul nopții 1 nu e încă în hub.
