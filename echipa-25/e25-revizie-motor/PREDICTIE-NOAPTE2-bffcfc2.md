# Predicția mea pentru noaptea 2 pe `bffcfc2` (`cand-857a`), scrisă ÎNAINTEA raportului
**Scrisă:** 2026-12-26 14:35 (ora României), sesiunea 40, înainte să pornească vreo listă pe `bffcfc2`. Nu o schimb după cifre.
Lista: cea din `stare/cyber-universe.md` („LISTA NOPȚII 2”): `ceas 30` · `ore-max 7` · `antrenare punct-513` · `antrenare punct-deoparte` · rândul nopții cu economiile + `--garda-scara` · `antrenare punct-513`.

## Reluarea din 88.000 (varianta A)
| # | Ce cred că apare în raport | Cât de sigur |
|---|---|---|
| PN2-1 | Primul `antrenare punct-513`: `pasul 88000`, sha256 `e01eb2b4…94fde9a`; rândul `acordul:` = niciun acord sau „numește alt punct” (nu „PENTRU ACEST PUNCT”). | 95 % |
| PN2-2 | `antrenare punct-deoparte: GATA: /disk/antrenare/punct-513/punct.ck (pasul 88000) copiat la /disk/antrenare/deoparte/punct-513-pas88000.ck: 1122 MiB …; sha256 e01eb2b4…94fde9a la amandoua`. Copia + recitirea: 30–90 s. | 90 % |
| PN2-3 | La rândul nopții: `… PRIMIT pentru o rulare care scrie, fiindca are copia intreaga /disk/antrenare/deoparte/punct-513-pas88000.ck (sha256 e01eb2b4…) …`, apoi `REIAU … dupa pasul 88000 din 170000, pierderea 2.319762`, iar la paza `punctul de pe disc e fara cheile pazei: 16384 / 0 / 0`. Niciun rând `REFUZAT`. | 90 % |
| PN2-4 | Primul pas pe simboluri reluat (88.001) are aceeași pierdere ca la `-1624` și la P626b (la bit), iar la **pasul 90.290** paza reface pasul (cel puțin o dată, pe două locuri): `pasul 90290 REFACUT la S = 8192 …`, și ca `pe parcurs` `#513 paza scarii (P6-627): …`. | 85 % |
| PN2-5 | Puncte în `punct.ck` la 92.000, 96.000, … cu `cheile pazei (GR-3, P6-626): scara …`; primul (92.000) „intr-un fisier”, ~1122 MiB. | 90 % |
| PN2-6 | Rularea se oprește la buget (`oprirea la buget … atins`), nu la NaN și nu la `ore-max`; ultimul pas **116.300 ± 1.000** (în banda 111.116–122.812). Socoteala: ceasul rețetei reia la 10.331,8 s din 18.240 s, deci ~7.908 s de pași; faza a doua a lui A2 a mers ~279 ms pe pas (77.140 → 88.000 în 3.035 s). | 75 % |
| PN2-7 | Pasul mediu 272–290 ms (forma de noapte, două locuri; nu ~325–380 ms ca la probele cu `--nefinit-unde`). | 80 % |
| PN2-8 | Ultimul `antrenare punct-513`: alt sha256 decât `e01eb2b4…`, pasul final, oprit la buget, cu cheile pazei. Lista întreagă ~2 h 15 min – 2 h 45 min. | 85 % |
| PN2-9 | Niciun rând din raport nu citește copia din `deoparte/` la capăt (nu se poate judeca din raport că a rămas întreagă). | 95 % |

## De la capăt (varianta B), doar dacă se ajunge acolo
| # | Ce cred că apare | Cât de sigur |
|---|---|---|
| PB2-1 | `antrenare punct-nou` fără pas: **REFUZAT** (P6-623, 88.000 e neterminat și fără model). Cu `antrenare punct-nou 88000`: `ACORD scris …`. | 90 % |
| PB2-2 | Primul rând: faza pe bucăți de la pasul 1, rândul `--p-impaturit … pe faza pe bucati P ramane intreg`; punctul de la 4.000 scris peste `punct.ck`. | 85 % |
| PB2-3 | Trecerea la simboluri (al doilea rând) după ~77.100 de pași, cu `din punct: scara …`; capătul la ~116.000 ± 1.500; lista ~5 h 20 min – 6 h. | 70 % |
