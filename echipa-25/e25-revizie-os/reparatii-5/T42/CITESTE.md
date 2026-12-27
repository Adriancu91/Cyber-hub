# T42 — trecerea 42: modele pentru P6-636 (OS `84701ee`, biblioteca `367721c`)

Nu e o reparație: sunt două probe pe procesor pentru ce a intrat în `main` după `18126e15`.
- `model_t42.py` (A): regula cheii G (`resumed_with_grow`) pe punctele reale (copia 88.000, `punct.ck` 117.064) și pe cele pe care le va scrie noaptea cu G 250. 9 / 9 DA.
- `model_t42.py` (B): `finish_folded` cu zonele sortate și `first_inside` (`cb9f0e6`) față de vechea buclă, cu scutirea de la 0x708. 20.000 de încercări, 0 deosebiri.
Rulare: `python3 model_t42.py` (ieșirea în `IESIRE.txt`). SIMULARE pe procesor: nimic pe placă, nimic în QEMU.
