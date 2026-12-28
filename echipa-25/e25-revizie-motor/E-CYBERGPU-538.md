# E-CYBERGPU-538 — citirea părții (E) a Cyber-GPU din C-216 (sesiunile 537 și 538)

`e25-revizie-motor`, sesiunea 59, 28 dec 2026, ~19:20 (ora României). Doar citire: `integrare/cyber-gpu/C-216/studiu_C-216_E_economii_24_cyber-gpu.md`, `…_R4_pasul1_cyber-gpu.md` și biblioteca Cyber-GPU (ramura `g0-g2-fundatie`, `crates/nvidia-ga104/src/grad_accum.rs`). N-am rulat testele lor (T539, T540).

## 1. Corecturile lor la cifrele mele — le primesc
- **„Fără `acc`” câștigă cu 48 MiB mai puțin decât am scris în `MAI-MARE.md`** (−482 / −590 / −698 → **−434 / −542 / −650 MiB** la 16 / 20 / 24 de straturi). **Sigur:** `NoG::saved_vs_accum` = `4 · n_params − extra_bytes()`, iar `extra_bytes` = mărimea tabelului de simboluri (`tb`) când n > 1 (`grad_accum.rs` r. 754–764, cu `end = tab + tb` la r. 744). Am scăzut tot `acc`. Niciun verdict din `MAI-MARE.md` nu se schimbă (20 × 768 la 6 × 4 cere tot ambele economii).
- **R-4 cere un loc comun, deci economisește (L − 1) straturi, nu L.** Rândul meu „R-4 la 24 × 768: `act` + LN = 1.296” devine **1.242** (24 × 54 − 54). Probabil (socoteala lor, n-am refăcut-o în program). Concluzia mea rămâne: R-4 singur nu ajunge la 24 × 768 pe 6 × 4; cu „fără `acc`” ajunge doar la limită (+209, al lor).
- Poarta 24 × 768 la 3 × 8: +833 / +2.707 (ai lor) față de +832 / +2.707 (ai mei, alt program): la fel.

## 2. Ce aș cere la pasul (2) al R-4 (probă de SIMULARE, în cuvinte)
- **Riscul tăcut al locului comun:** dacă locul comun al lui `act` se suprapune cu o zonă vie în același timp (zona de lucru pe 8 biți a lui `proj-dW`, zonele comune ale lanțului, R-3), `proj-dW` citește un `act` stricat fără nicio eroare. R4-2 al lor verifică harta pe lista de **azi**; pe lista **nouă** (cu `refacere:gelu`) trebuie aceeași verificare: între `refacere:gelu` și `inapoi:proj-dW` al aceluiași strat, nicio altă lansare nu scrie peste locul comun.
- **Proba otrăvită:** în SIMULARE, umple locul comun cu NaN înaintea fiecărei `refacere:gelu`; pasul trebuie să iasă tot la bit cu martorul. Prinde o citire veche (de la stratul de dinainte) pe care o comparație obișnuită n-o prinde dacă straturile vecine au valori apropiate.
- **Ordinea:** `act` refăcut trebuie folosit de `proj-dW` înainte ca `u` al aceluiași strat să fie suprascris (dacă `inapoi:proj-dX+gelu` scrie peste `u` pe loc). Probabil e deja așa („perechea dX / dW rămâne lipită”), dar de scris în predicția pasului (2).

## 3. Lotul 3 × 8 — de acord cu ei
Niciun pas 3 × 8 măsurat pe placă (nici eu n-am găsit, nici `e25-drum24`, nici ei). Toate vitezele la 3 × 8 (ale mele ~597 ms pe simboluri) sunt DEDUSE. Proba de 24 × 768 din `DRUM24-e34476c.md` ar fi și prima măsurare a lui 3 × 8.
