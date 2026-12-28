GATA
# e25-drum24 — starea (2026-12-28 18:30, ora României; o singură sesiune, cloud, fără placă)

**Pasul:** toți cei 5 pași din `SARCINA.md` (C-216) sunt făcuți. Doar citire de cod, CALCUL și SIMULARE pe procesor; nimic pe placă, nimic în depozitul OS.

**Ce e predat și unde** (`echipa-25/e25-drum24/`):
- `DRUM-24.md` — constatările, cu fișier și rând, „sigur” / „probabil”; lista QEMU și rândul probei (§5); nevăzutul (§7).
- `diff/` (cu `CITESTE.md`), baza OS `e34476c`, se aplică în ordine: `01-forma-proba.diff` (20 / 24 de straturi doar pe rând-probă; pe orice alt rând refuzul de azi, la literă), `02-lotul-probei-nu-coboara.diff`, `03-mareste-24-doar-proba.diff` (cuvântul `--mareste-24`, doar ≤ 26.000 de pași).
- `proba/` + `IESIRE.txt` — proba pe procesor: 30 de verificări, toate DA (codul de azi față de cel propus, scoase de program din fișierele OS; poarta cu biblioteca `367721c`).
- `VERIFICA-RAND-*.txt` — unealta OS-ului pe codul propus și pe cel de azi; `gata/LISTA-PROBA-24-marire.txt`, `gata/LISTA-PROBA-24-pachet.txt`.
- `PREDICTIE.md` (scrisă înainte; 6 din 9), `PROVENIENTA.md`.

**Pe scurt:** lotul 3 × 8 e primit deja azi peste tot (rând, `--lot-513`, ferestre, poartă); biblioteca plăcii nu trebuie schimbată. Poarta pe hârtie: 24 × 768 la 3 × 8 ÎNCAPE +833 MiB pe simboluri, +2.707 pe bucăți; 20 × 768: +1.811 / +3.398 (martorii cad pe cifrele plăcii). Două drumuri spre 24: (M) pachetul de azi crescut cu `--mareste-24` (diff 03), (P) un pachet de 24 de la Kronos (doar diff 01 + 02); 20 de straturi doar pe (P).

PREDARE → cyber-universe: cele trei diff-uri din `echipa-25/e25-drum24/diff/` (`CITESTE.md` spune ce schimbă fiecare și ce probă QEMU mai cere); se verifică cu `git apply` pe `e34476c`, `cargo check`, `tools/verifica-rand.py` pe `gata/*.txt`, apoi lista din `DRUM-24.md` §5. QEMU n-a rulat aici.
PREDARE → e25-revizie-motor: de citit diff-urile 01–03 și `DRUM-24.md` §3 (coborârea la lotul vechi există azi și la o rețetă de 16 straturi fără `--mareste-16`, probabil) și §6.
PREDARE → centru: de ales drumul (M sau P) și ordinea — în `rezultate/` nu am găsit niciun pas 3 × 8 măsurat pe placă (probabil nemăsurat); proba DP brațul (a), deja cerută, ar trebui să treacă înaintea probei de 24.

**Ce urmează:** nimic din partea mea; aștept o notă a centrului în `SARCINA.md` dacă mai e ceva.

**Blocaje:** niciunul. Fără constatare de siguranță.
Granița ținută: forma mare doar ca probă; nicio cale spre `punct.ck` sau spre un model. O antrenare adevărată peste 16 straturi rămâne „da”-ul lui Adrian.
