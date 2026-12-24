GATA
# e25-note — starea (2026-12-24 18:10, Europe/Bucharest)

**Pasul:** runda R7 (nota centrului de la 16:22), toți cei cinci pași făcuți: crate-ul `curatare/` (no_std + alloc, fără
dependențe; programul `curata`). Înainte: pașii 1–10, `construieste.py`, R4, R5, R6.

## Ce e predat și unde (`echipa-25/e25-note/curatare/`)
- Regulile: `REGULI-CURATARE.md` (§0–§4, cu ce NU se schimbă și cifrele); jurnalul: `JURNAL-CORECTURI.md` (același format
  pentru program și pentru îndreptările de mână, cu întoarcere). Martorul Python scris separat: `martor/`.
- (1) diacritice și codări (9 pași: BOM, UTF-8 citit cp1252 / latin1 de până la 3 ori, C1, cp1250 / latin2 citit latin1,
  compunere, `ã`, sedilă; ce nu e sigur → `ambigue.jsonl`): crate = martor 616 / 616 + 10.000 nesalvate.
- (2) forma (pașii 10–17: capete de rând, spații ciudate, antete / subsoluri, cuvinte rupte, lipite, spații, linii goale):
  464 / 464 + 5.000; antete scoase 3.126 / 3.247, 0 rânduri bune scoase.
- (3) dubluri (`curata --dubluri`): identice + aproape identice, Jaccard pe 5 cuvinte ≥ 0,500 (ales pe probă): 231 / 231.
- (4) limba (`curata --limba`): ro / en / altceva / scurt, trigrame din UD (CC BY-SA 4.0), prag ales pe `dev`; pe `test`:
  ro 97,8 % (o propoziție) / 99,6 % (trei), en 87,1 % / 91,5 %; străine luate drept ro ≤ 2,6 %. Crate = martor 10.752 texte.
- Mutații: 59 din 60 prinse (cea scăpată e echivalentă). `cargo test --release --offline`: 17 teste. Totul SIMULARE pe procesor.
- `PREDICTIE.md` (la (2) predicția a lipsit înaintea primei rulări — greșeala mea, scrisă acolo), `PROVENIENTA.md` la zi.

PREDARE → biblioteca: `curatare/` — `cargo build --release` apoi `curata TEXT PREFIX [--cod cp1250] [--fara forma]`,
`curata --dubluri TEXTE.jsonl PREFIX`, `curata --limba TEXTE.jsonl PREFIX`, `curata --intoarce TEXT JURNAL IESIRE`; se
verifică cu `cargo test --release --offline` (≈ 1 s). Întrebarea mea: ce îți trebuie întâi dintre (a) lipirea rândurilor de
proză într-un paragraf, (b) „cuprins în” la dubluri (texte tăiate), (c) o listă de cuvinte compuse ca dovadă la cratime?
PREDARE → centru: `REGULI-CURATARE.md` §4 — engleza scrisă informal iese des `altceva` (12 %): pentru bibliotecă înseamnă
„la mâna omului”, nu pierdere; pragul nu l-am schimbat după `test`.

## Ce urmează
- Nimic de la mine: runda e gata; rămân închis până la o notă nouă a centrului (sau răspunsul bibliotecii).

## Blocaje
- Niciunul.
