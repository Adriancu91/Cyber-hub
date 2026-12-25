# Predicția pentru proba L-3 (`ca7f5cf`, R-3 pe faza pe bucăți), scrisă înaintea oricărui raport

Scrisă 2026-12-25 23:29 (ora României), sesiunea 35, înainte să existe vreun raport al probei. Pragurile nu se schimbă după cifre.
Listele sunt cele din `CITIRE-L3-ca7f5cf.md` §3 (L3-A: faza pe bucăți, probă scurtă; L3-B: faza pe simboluri, reluată din 88.000, fără nicio scriere).

| # | Ce prezic | Unde se citește | Cât de sigur |
|---|---|---|---|
| PL-1 | `punct.ck` are același sha256 `e01eb2b4…` la începutul și la sfârșitul ambelor liste | `antrenare punct-513`, primul și ultimul rând | 97 % |
| PL-2 | L3-A: `R-3 (… with_dead_zones_out) (faza pe bucati): … = -57,0 MiB` și `check: … DA` înaintea primului pas; punctele merg în `punct-proba.ck`, pornire de la pasul 1 | rândurile R-3 și „punctele de control” | 90 % |
| PL-3 | L3-A nu ajunge la trecerea spre simboluri (faza ține 7.296 s din ceas, adică ~77.000 de pași de ~94 ms) | lipsește rândul „trecerea la simboluri (P6-519 pasul 4)” | 99 % |
| PL-4 | L3-B: `REIAU … dupa pasul 88000`, rândul „fara amprenta datelor … PRIMIT DOAR pentru --nefinit-unde”, apoi `R-3 … (faza pe simboluri, dupa bucati): … = -228,0 MiB` și `check: … DA` la primul pas reluat | rândurile REIAU, R14-1, R-3 | 85 % |
| PL-5 | L3-B fără `--scara-513`: NaN din nou la pasul 90.290 cu pierderea 2,7153902 (zonele comune, greutățile o dată și R-3 nu schimbă biții pașilor) | rândul „nefinit (pasul 90290)” | 75 % |
| PL-6 | L3-B: `--nefinit-unde: puncte de control scrise in aceasta rulare: 0` | rândul de la capăt | 97 % |
| PL-7 | Niciun refuz de formă la `verifica-rand.py` pentru cele două rânduri | unealta sesiunii OS | 85 % |

Rezultatele negative sunt rezultate: dacă PL-5 pică (NaN în alt pas sau deloc), zonele schimbă biții pe drum lung, și asta e o constatare, nu o greșeală a probei.
