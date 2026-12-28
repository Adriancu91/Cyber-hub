# T51-1 — verificarea lotului socotește forma de 12 straturi și când rândul are `--mareste-16` (mărunt, sigur)

**Unde:** OS `main` `31519f45`, `kernel/src/drivers/gpu_i14.rs`, `train_513_resident`: verificarea lotului r. 15559–15600 folosește `a`
de dinainte de mărire; `a` devine forma de 16 straturi abia la r. 15766–15779 (P6-601). Pe un model de 16 straturi din rețetă (A6) `a` e deja 16 (r. 15532), deci acolo e corect.

**Dovada pe placă:** rândul `lot 6 x 128 (--lot-513 6): arena 2119 MiB` apare la fel în rulările de 12 straturi și în A3 (`ciclu-auto-20261227-1909`) și A4 (`…20261228-0350`, `…-0425`), care erau de 16 straturi.
Socoteala pe procesor (`../../model_lot/IESIRE.txt`): 2.119 MiB e exact cifra de 12 straturi; la 16 straturi ar fi 2.713 (T = 128) și 5.986 (T = 512).

**Ce se poate întâmpla:** azi, nimic greșit în rulare — lotul 6 ar încăpea și cu cifra corectă (5.986 + 256 = 6.242 ≤ 7.474, rezervă 1.232 MiB), iar poarta `model_mare` / P-A judecă forma adevărată.
Dar rândul din raport minte despre loc: la noaptea de 16 straturi, la trecerea pe simboluri va scrie `arena 4689 MiB` (cifra de 12), nu ~5.986. Nu e un semn că încape la 16 straturi.
Dacă vreodată forma mărită n-ar mai încăpea la lotul cerut, verificarea n-ar trece rularea pe lotul 2, cum promite comentariul ei; refuzul ar veni doar de la poarta `model_mare`.

**Reparația (`reparatie.diff`, 4 rânduri):** în `need(...)` se folosește forma mărită (`ag`), când `TRAIN_513_GROW16` e pus — aceeași regulă ca la r. 15776 (12 → 16, altfel dublu).
Nu schimbă: nimic la rândurile fără `--mareste-16`; nimic pe disc; poarta; semnătura punctelor (are deja `lot 6 x …` și `marit 12 -> 16`).
`git apply --check` trece pe `31519f45`. N-am construit nucleul aici (doar citire); sesiunea OS hotărăște dacă o aplică.

**Proba în QEMU:** `--lungi -513-bucati-mareste`: rândul `lot … (--lot-513 6): arena N MiB` trebuie să arate N al formei mărite (în SIMULARE, modelul mic 2 → 4 straturi), nu al celei de pornire.
Pe placă, cu reparația: la A6 / noaptea de 16 straturi, pe bucăți `arena 2713 MiB`, la trecere `arena 5986 MiB` (± 1), `incap`.
