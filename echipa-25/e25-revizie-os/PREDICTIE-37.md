# Predicția trecerii 39 (scrisă 2026-12-26 23:20, înainte de citirea diff-ului `01d203ac..2e570969..71eb14af`)

Nota centrului 20:33 (I16, cererea `2e57096`). Știu doar `git diff --stat` (P6-632: `gpu_i14.rs` +18/−3, `ciclu.rs` +56/−7; P6-633: `ciclu.rs` +71, `gpu_i14.rs` +10, `gpu_tur.rs` +4, `shell/mod.rs` +19) și că sesiunea OS a îndreptat rândul la 21:55 (fără `--ferestre-pachet`), după citirea celeilalte revizii. N-am deschis `PROBA-I16-2e57096.md` al ei; o citesc abia după ce scriu răspunsul meu.
1. (1) Rândul fără `--punct-513` nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` (90 %): punctele oprite, ca la R8P. Nu citește punctul 117.064 (90 %).
2. (1) Forma mărită pornește din `start_f32.kgr` al pachetului (12 straturi), mărită în memorie la 16; modelul mărit nu se scrie nicăieri (85 %).
3. (2) Rândul cu `--ferestre-pachet` și fără `--faza-bucati` e refuzat pe S230 înainte de pași (75 %, cum a pățit DP pe 24 dec); fără `--ferestre-pachet` e primit (70 %).
4. (2) Poarta `marit: … INCAPE` trece cu marja dată de economii (65 %); `liber dupa arena` între 1.100 și 1.450 MiB (50 %).
5. P6-633 (`--garda-creste`) nu schimbă nimic pentru rândul I16 fără cuvântul nou (85 %).
6. O constatare nouă cu pierdere de date: nu (80 %); o constatare măruntă în textul porții sau al refuzului (40 %).

## După citire (23:20)
1. DA (sigur): nimic scris, nimic citit din `punct-513/`. 2. DA (sigur): din `start_f32.kgr`, mărit doar în memorie. 3. DA / DA (sigur din cod; că pe disc e S230: probabil). 4. Poarta: nu se poate rula aici; socoteala mea grosieră dă ~1,2–1,4 GiB liber după arenă, deci probabil INCAPE. 5. DA (sigur). 6. Pierdere de date: nu. Dar a ieșit o constatare pe care n-o prevăzusem: R39-1, `verifica-rand.py` nu se mai compilează de la P6-633, și din cauza asta a picat candidatul `71eb14a`. Plus una măruntă: R39-2 (`DP-4` din raport nu e I16-7).
