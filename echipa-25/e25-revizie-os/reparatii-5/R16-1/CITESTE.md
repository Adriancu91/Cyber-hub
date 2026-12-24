# R16-1 · ștergerea unui nume rămas după o redenumire tăiată eliberează datele celuilalt nume

**Baza:** OS `main` `49ad1288`. **Diferența:** `reparatie.diff` (doar `kernel/src/fs/fat32.rs`, funcția `remove`, 26 de rânduri).
Găsită citind reparația R15-1 a lui `e25-integrator` (`echipa-25/e25-integrator/legari/reparatii/R15-1/`), trecerea 15.

## Constatarea (pierdere de date, rară; mecanismul: sigur)
`fat32.rs` `rename` (rândurile 1016-1050 la `49ad1288`) scrie întâi numele nou, golește discul, apoi șterge numele vechi și golește iar.
O tăiere de curent între cele două goliri lasă **un fișier cu două nume** în același dosar. `remove` (991-1012) eliberează lanțul de clustere
**fără să se uite dacă un alt nume îl folosește**. Nucleul se apără doar în `bucati::recover` (Z9-1, `drop_name_if_shared`); programele din
`user/` nu au această apărare (nu e apel de sistem). Asta e mecanismul din Z9-3, acum găsit pe un drum nou:
- **legările de azi** (`note-r4`, `note-examene`, `construieste-r4`): tăiere în `rename(.part → X)` → rularea următoare începe cu
  `remove(X.part)` → datele lui `X` sunt eliberate; fișierul nou le reia, apoi `remove(X)` eliberează lanțul celui nou → `X` și **un alt
  fișier scris după** ajung pe aceleași clustere (în model: `note.txt` împărțit cu `raport.txt`).
- **cu R15-1:** aceeași tăiere, în a doua redenumire (`X.part → X`; în model scrierile 22-24 din 33) → `remove(X.part)` de la începutul
  rulării următoare eliberează datele lui `X`; `X` rămâne cu clustere libere, pe care primul fișier nou le ia. O tăiere în prima redenumire
  (`X → X.vechi`) iese curat în model, fiindcă `.part` e scris înainte ca `remove(X.vechi)` să elibereze ceva.
R15-1 e corectă pentru ce își propune (o copie întreagă după fiecare pas), dar proba ei presupune că o redenumire se face „întreagă sau deloc”
(`CITESTE.md` al ei) — pe discul OS-ului nu e așa. Nu R15-1 a adus greșeala: e și în legările de azi.

## Ce schimbă
`remove`: înainte de a elibera lanțul unui fișier (nu dosar, cluster nenul), citește dosarul părinte; dacă un **alt** nume de fișier din
același dosar are același prim cluster, se șterge doar numele (ca `drop_name_if_shared`), lanțul rămâne celuilalt.
Prinde toate programele și toate locurile din nucleu care șterg un nume rămas (`.part`, `.vechi`, `.nou`), fără schimbări în `user/`.

## Ce NU schimbă
- Ordinea scrierilor din `rename` și `remove` (Z9-2), `recover` / `drop_name_if_shared` (Z9-1): rămân cum sunt.
- Două nume în **dosare diferite** (o mutare tăiată între dosare): nu sunt prinse (ar cere citirea întregului disc). Rămân pentru Z9-3
  (verificarea discului la pornire).
- Costul: o citire în plus a dosarului părinte la fiecare `remove` de fișier (dosarul e deja citit de `lookup`).

## Ce am probat (pe procesor, NU în OS, NU în QEMU)
- `test/` (modelul FAT32 din `reparatii/teste/disc.rs`, scris de mine, cu un comutator nou `r16_1`), ieșirea în `IESIRE.txt`: tăiere după
  fiecare scriere a primei rulări, apoi o rulare întreagă și un fișier nou. Legările de azi: **3 din 29** stări rele; cu R15-1: **3 din 34**;
  cu R16-1, la amândouă: **0**. Rulare: `cargo run --release` în `test/`.
- `cargo check --release` în `kernel/` cu diferența: 0 erori, avertismente 45 / 116 / 108 = baza. Se aplică și peste cele 13 legări + R15-1,
  și împreună cu R10-1, R10-3, R14-1, R12-1, R5-1, R8-1, R8-2 (0 erori).

## Proba în QEMU care mai trebuie (sesiunea OS)
Cu `test-disc-propriu` și `fat32::RENAME_CUT` (deja în `main` din P6-609): pe `/disk`, `a.txt` („unu”), apoi `rename(a.txt.part → a.txt)` tăiat
la treapta 2 (cele două nume spre același cluster); `remove("a.txt.part")`; `fs::read_all("a.txt")` = conținutul lui; un fișier nou `b.txt`
de câteva clustere; din nou `read_all("a.txt")` neschimbat. După oprire, `fsck.fat -n` pe imagine: fără „cluster folosit de două ori” și
fără lanțuri spre clustere libere. Pe codul de azi proba trebuie să pice la a doua citire sau la `fsck`.
