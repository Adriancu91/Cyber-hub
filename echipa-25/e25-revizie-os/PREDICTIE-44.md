# PREDICTIE-44 — trecerea 46 (2026-12-27 20:25): ce cred că arată placa la A4, scrisă înaintea oricărei rulări A4

A4 = rândul A3 cu `--pasi-513 26000` (în loc de 4000), aceeași listă (`ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`), pe `cand-857h` (`2ea6c31`), pornită de două ori. Cifrele mele vin din raportul A3 (`rezultate/2026-12-27-workstation-a3/REZULTAT.md`) și din cod; nu din memorie.

**Lista 1**
1. Rândul pornește de la pasul 1: `punct-proba.ck` de acum (A3, `pasi 4000`) e „al altui rând” (pașii intră în semnătură). Rescris la pasul 2.000. Cred: DA (90 %).
2. Poarta: LA LIMITĂ, marja ~360 MiB, rândul pornește (26.000 ≤ 26.000 = probă). Cred: DA (90 %).
3. `ore-max 1` taie rularea între pașii **20.500 și 24.000** (socoteala mea: ~22.200). Cred: DA (75 %).
4. La tăiere: `OPRITA DE URGENTA … dupa pasul K din 26000 … punctul de control scris dupa el`; punctul K în `punct-proba.ck`, 1.446 MiB, recitit, cu `garda_creste 250`; niciun model. Al doilea `antrenare punct-513` NU rulează (lista se închide). Cred: DA (85 %).
5. `punct.ck` 117.064 (`20a67755…1c8c`) neschimbat la primul `antrenare punct-513`; copia 88.000 și modelul neatinse. Cred: DA (97 %).

**Lista 2 (aceeași, octet cu octet)**
6. `REIAU de la punctul din /disk/antrenare/punct-513/punct-proba.ck (dupa pasul K din 26000 …)`, pașii continuă de la K + 1, tot pe bucăți (ceasul ~3.300 s < 7.296 s). Cred: DA (85 %).
7. Paza reia cu S = 16.384 (sau S-ul din punct) și `garda_creste: punct 250, rand 250: DA`. Cred: DA (85 %).
8. 26.000 / 26.000 pași, toate numerele finite; ultimul punct la 26.000; lista 2 ține **15–22 min**. Cred: DA (75 %).
9. La ambele capete ale listei 2, `punct.ck` = același 117.064 și aceeași sumă. Cred: DA (97 %).
10. (informativ) Pasul median în lista 2 la ±3 % de cel din lista 1 (~114,7 ms). Cred: DA (70 %).
