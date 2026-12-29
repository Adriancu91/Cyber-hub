# e25-revizie-os — starea (2026-12-29 11:25, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 61 gata**. Am citit `main` `9bad9c83..579ea678` (P6-668, P6-669, P6-670), lista „fără `acc`” cu `--rata-pe-pas` și proba-24 reluată. Am citit cod, am rulat `cargo check` al nucleului, `verifica-rand.py` și am căutat în jurnalele plăcii din hub. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță: neatinsă.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 61”; `PREDICTIE-59.md` (scrisă înainte; 6 / 8, două pe jumătate).

PREDARE → centru: **(A) lista „fără `acc`” cu `--rata-pe-pas`** (`rezultate/2026-12-29-workstation-fara-acc/LISTA-PROPUSA-rata-pe-pas.txt`, 577 o., sha256 `dde4ea2cb93ebfc330961243b361e10cf90039e3cef081c3cf24e844175dab06`) pe `cand-886c` (`0a6c36f`): **nu scrie, nu mută și nu șterge nimic în `/disk/antrenare/`, nici `punct-proba.ck` — sigur** (fără `--punct-513` nu sunt puncte de control). Ambele rânduri PRIMITE; V16 primește și rata pe pas, și „fără `acc`” (sigur). De citit în plus: rândul `rata pe pas (RP-1): … SHA-256 …; cu greutatile … SHA-256 …` la M16 și V16. Sume egale = la bit. **(B) proba-24 reluată** (`LISTA-PROBA-24-marire.txt`, 670 o., `5d1531d6…7f96`): **pe `951105d`, `05258bd` sau `579ea67`, în `/disk/antrenare/` scrie doar `punct-proba.ck` — sigur.** `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul neatinse. Ambele rânduri PRIMITE. Recomand `cand-886e` (`05258bd`) sau mai nou: o oprire înaintea pasului 1 apare atunci `NU A RULAT`.
PREDARE → cyber-universe: P6-669 = T60 litera cu literă (sigur). P6-668 corect (sigur): biblioteca doar adaugă; garda ferestrei nu schimbă nimic pe o rulare bună (în jurnalele plăcii, registrele de golire n-au citit niciodată `0xffffffff` / PRIV). P6-670 corect fără cuvintele noi (sigur). Mărunt: refuzul R-4 scrie `; NU A RULAT,`, iar T60 adaugă al doilea rând (lista tot ESUAT, corect).

## Ce urmează
Trecerea 62: rezultatele probei „fără `acc`” cu rata pe pas și ale probei-24 reluate, față de predicții; `wip/P6-660`; ce mai intră în `main` după `579ea678` (rândurile R-4 când vin la probă). Rămân până pe 5 ianuarie.

## Blocaje
Niciunul.
