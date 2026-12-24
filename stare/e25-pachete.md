GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 10:46 (ora României) · a unsprezecea sesiune (nota centrului 24 dec 09:34). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–10: pachetul (FORMAT.md §1–§14), lanțul W2 (§15–§21), `rex`, C2, C3, `wiki_nou`, `bz2`, `xml_wiki`, `wikitext` (§22–§27, WIKITEXT.md, WIKI-NOU.md, FERESTRE-NOI.md).
- **Runda a unsprezecea, toate trei părțile, scrise de noi, `no_std + alloc`, fără dependențe:**
  - (1) **a doua noapte fără Windows:** `pachet_kronos::a2` (`reordoneaza` + `verifica`, ca `unelte/pachet_os_a2.py`) + cititorul
    KGR1 al startului (`kgr`) + programul `cargo run --release --bin a2`. **Identic la octet din prima:** 8 dosare (toate fișierele),
    7 refuzuri cu același mesaj, 13 rapoarte `verifica`, 2.871 de `round(x, 4)` (FORMAT.md §28, `tests/a2.rs`).
  - (2) **conversație scrisă de oameni din paginile de discuții** (Oracol, Cafenea): `pachet_kronos::discutii` + `--bin discutii`
    (arhivă → `fire.jsonl` + `perechi.jsonl` în forma veriga Kronos + `manifest.json`); regulile în **`DISCUTII.md`**. Pe 5 fluxuri
    ale arhivei din 1 dec 2026: 86 de fire, 470 de răspunsuri, 83 de perechi (până în 2022: 65 / 389 / 63); 0 date de semnătură,
    0 legături spre utilizatori, nume simple rămase în 1 text din 556; 30 de fire citite cu ochii: 27/30 la prima citire, 30/30
    după reparații, plus 7 fire noi: 5/7 → 7/7 (DISCUTII.md §4, cu reparațiile scrise cinstit în §5).
  - (3) **Î14 în Rust, ambele variante** (`pachet_kronos::bpe`): 560 / 560 de liste de lipiri identice cu Python — (a) cu
    `sorted(unde.pop(…))`, (b) pe frecvențe întregi (FORMAT.md §30, `tests/bpe.rs`).
- `cargo test --release`: 98 verzi + 3 doar la cerere. `PREDICTIE.md` scrisă înainte de fiecare probă, rezultatele dedesubt.

PREDARE → kronos: (1) `a2 reordoneaza` / `verifica` — a doua / a treia noapte se pot face fără Windows (FORMAT.md §28; verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test --release --test a2`); (2) `DISCUTII.md` + `--bin discutii` — de hotărât dacă forma `perechi.jsonl` e bună pentru veriga lui (`cargo test --release --test discutii`); (3) Î14: alegerea între (a) și (b), ambele gata în Rust (`--test bpe`).
PREDARE → cyber-universe: `a2`, `kgr`, `discutii`, `bpe` se pot lega în OS (biblioteci fără `std`).
(Predările vechi rămân, vezi `README.md`.)

## Ce urmează
- Nimic deschis din rundele 1–11. Dacă centrul vrea: `discutii` pe arhiva întreagă (pe TUF, DISCUTII.md §6) și `a2` pe pachetul adevărat S225 → S230.
- Neportat și notat: C1, C4, tipul „personaj”, `construieste_examen`.

## Blocaje
- Aștept centrul: Î3, Î4, Î8, Î16 (la Kronos), confirmările lui Kronos la Î6 / Î9, Î18, Î20, alegerea la Î14 (a / b); Î11 la Adrian; intrarea `discutii` în antrenare (`conversatie-2`) e hotărârea lui Adrian.
