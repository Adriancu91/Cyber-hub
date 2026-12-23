GATA
# e25-note — starea (2026-12-23 21:40, Europe/Bucharest)

**Pasul:** pașii 1–10 (sesiunile 1–3) și pasul din nota centrului de la 19:50 (`construieste.py` în Rust, sesiunea 4), făcuți.

## Ce e predat și unde (`echipa-25/e25-note/`)
- `desface_examene/` — crate Rust nou, no_std + alloc, fără dependențe: cele patru `construieste.py` (raționament,
  planificare cu simulatorul de blocuri, context C1 cu amestecarea `random.Random` și C2/C3 pe textele date, cod fără
  rularea testelor), plus programul `desface` (cu `std`, doar pentru disc).
- **Proba de aur** (`tests/aur.rs`, pe fișierele adevărate din `examene/<examen>/EXAMEN/`): toate cinci fișierele desfăcute
  au sumele din `MANIFEST.json`, din prima; și `cmp` pe disc față de fișierele scrise de Python: identice.
- **Vectorii** (`vectori/fa_vectori_desfacere.py` → `vectori/desfacere.json`): 266 din 266 identici cu `main()` adevărat
  (ecran, cod de ieșire / refuz / excepție, sume). Proba de mutație: 19 din 26 prinse, 7 echivalente (`PREDICTIE.md`).
- `LEGARE-DESFACERE.md` (pentru sesiunea OS), `PREDICTIE.md`, `PROVENIENTA.md`, `unelte/gen_clase.py` la zi.
  Rămân valabile `note_ec1/`, `note_examene/` și fișierele lor. Totul e SIMULARE pe procesor / citire de cod; nimic pe placă.

PREDARE → cyber-universe: `desface_examene/` + `LEGARE-DESFACERE.md`; se verifică cu `cargo test --release` în
`desface_examene/` (5 teste verzi, ≈ 4 s; proba de aur citește `examene/` din hub).
PREDARE → kronos: de știut — `context/construieste.py` nu verifică sumele de intrare, iar `cod --fara-teste` nu verifică
nicio sumă (`LEGARE-DESFACERE.md`, ultima secțiune); se verifică refăcând vectorii cu
`python3.12 -I vectori/fa_vectori_desfacere.py <hub>/examene vectori/desfacere.json` (aceeași ieșire).

## Ce urmează
- Nimic de la mine: pașii centrului sunt toți gata; rămân închis (cum cere nota de la 19:50).

## Blocaje
- Aștept centrul (de știut): C2/C3 sunt probate doar pe texte de probă; parquet-ul FineWeb-2 nu e în hub, deci proba de aur
  pentru `itemi_c2.jsonl` (`bb827e1b…`) o poate face doar cine are parquet-ul (`desface context … --texte`).
