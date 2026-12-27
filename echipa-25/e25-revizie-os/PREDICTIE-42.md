# PREDICTIE-42 — trecerea 44 (2026-12-27 14:35), scrisă după ce am citit diff-ul P6-639, înainte de model și de unealta `proba`

Întrebarea: `wip/P6-639` (`7ebab605` + `01fdd308`, ZERO-ACC) față de `main` `ecb937d6`; raportul probei GC (`a9819f2`) față de `PREDICTIE-41.md` / trecerea 43.
1. Cu P6-639, zona `acc` e 0 la pasul 1 pe orice drum (pornire nouă, reluare din punct, `--din-deoparte`, al doilea rând din aceeași pornire, pe o placă cu VRAM murdar), pentru că urcarea arenei scrie fiecare octet din `[arena, arena + arena_bytes)` și `acc` stă înăuntru. Cred: DA (85 %).
2. Între urcarea arenei și pasul 1 nimic altceva nu scrie în `acc` (m / v la reluare, 1/(S·n), locul 1 de lot, zonele lansărilor). Cred: DA (85 %).
3. Verificarea nouă (`in_arena`, `weight_in`, `small_in`) nu refuză niciodată un rând care azi merge (adresele arenei din probă și cea mapată au aceeași aliniere). Cred: DA (80 %).
4. P6-639 nu adaugă nicio scriere în `/disk/antrenare/` și nu schimbă semnătura punctelor. Cred: DA (95 %).
5. (nu se numără: am rulat `git merge-tree` înainte) `wip/P6-639` se unește curat peste `main` (`ecb937d6`, P6-640).
6. (nu se numără: am citit raportul înainte) Proba GC (raportul centrului 12:55) s-a potrivit cu ce am predat la trecerea 43: rândul primit, nimic scris, ultimul `antrenare punct-513` nerulat din cauza `ore-max` (R40-3). 
7. Unealta `proba` pe rândurile cererii `a9819f2`, cu `--pe 7ebab60`: aceeași listă de 304 B, `4325c7b4…`, GATA. Cred: DA (85 %).

## După
1. DA: urcarea scrie toată arena, cu `acc` înăuntru (r. 16271–16279, 18719–18737); modelul T44: 0 murdare din 4.800.
2. DA: m / v în plan, 1/(S·n) la `res + 16`, locul 1 în plan, zonele verificate disjuncte (r. 18237).
3. DA: proba și planul mapat aliniate la pagină; modelul: 0 refuzate (după ce am îndreptat o greșeală a modelului, vezi `reparatii-5/T44/CITESTE.md`).
4. DA: diff-ul are doar verificarea și două rânduri de raport.
7. DA: 304 B, `4325c7b4…299c`, GATA (prima rulare a cerut `--ore-max`, ca la trecerea 43).
Nou, neprevăzut: T44-1 (mărunt) — ZQ-1 în SIMULARE nu poate prinde lipsa zerourilor; dovada din QEMU e rândul `N / N identice`.
