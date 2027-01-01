# T89 — RO89-1: `timp` în fața rândurilor care păzesc pachetul și acordul (doar citire)

**Ce schimbă `ro89-1.diff`** (față de `main` `0b0db90e`, doar `kernel/src/shell/auto.rs`): în `allowed`, un braț nou înaintea lui
`["timp", rest @ ..]`: `timp antrenare verifica-pachet | punct-nou | punct-deoparte | copiaza-pachet …` = REFUZAT, cu motivul; cele
patru rânduri intră în lista `bad` a lui `self_test`. `git apply --check` trece pe `0b0db90e`.
**Ce NU schimbă:** rândurile fără `timp` (primite ca azi), `timp` în fața oricărui alt rând (`timp uptime` primit), pazele din listă,
nimic pe disc, pe stick sau pe placă. `tools/verifica-rand.py` copiază `allowed` din `auto.rs`, deci dă singur același verdict.
**Proba pe procesor:** `sh ruleaza.sh <clona cyber-universe>` → `rezultat_t89.txt`: azi cele patru rânduri cu `timp` sunt PRIMITE (0),
reparat REFUZATE (1); cele cinci rânduri-martor PRIMITE la amândouă. Unealta s-a construit cu reparația (copia lui `allowed` se compilează).
**Proba în QEMU (a sesiunii OS):** o listă ca `auto-lista-noaptea-1` cu `timp antrenare verifica-pachet --forma 16x768` pe pachetul de
test (2x16): azi raportul are `REFUZAT` la verificare, dar `antrenare punct-nou` scrie `acord-punct-nou.txt` (PICĂ); reparat, rândul e
`REFUZAT … (RO89-1)`, niciun acord, punctul neatins. Plus construirea `test-auto` (se rulează `self_test`).
