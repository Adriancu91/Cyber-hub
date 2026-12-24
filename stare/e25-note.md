GATA
# e25-note — starea (2026-12-24 21:00, Europe/Bucharest)

**Pasul:** runda R8 (nota centrului de la 19:15), toți cei patru pași făcuți, în crate-ul `curatare/` (no_std + alloc, fără
dependențe; programul `curata`). Înainte: pașii 1–10, `construieste.py`, R4–R7. SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-note/curatare/`; regulile în `REGULI-CURATARE.md`)
- (1) **„cuprins în” la dubluri** (§3b, tot `curata --dubluri`, formatul versiunea 2): textul mic cuprins ≥ 0,800 în altul
  iese `cuprins` cu `mama`; mama venită după îl scoate atunci; la „aproape” se păstrează cel mare. Crate = martor 261 / 261
  + 5 × 272; măsura pe fire + perechi + articole preluate: 1.016 / 1.016 cu mama bună, 0 scoase fără motiv; mutații 12 / 13.
- (2) **Sita** (§5, `curata --sita TEXTE.jsonl PREFIX [--limba ro|en]`): deoparte GOL, SCURT, MARCAJ, LIMBA, SENSURI; semn
  TAIAT, MARCAJ_PUTIN, COADA_LISTA, LACUNE, FARA_DIACRITICE. Proba pe `test` (UD): **0 din 180 texte bune puse deoparte**;
  975 / 975 străine prinse. Crate = martor 211 / 211 + 272 colecții UD; mutații 23 / 24.
- (3) **Lipirea rândurilor de proză** (§2b, `curata … --lipeste`, pasul 18, cu jurnal și întoarcere): proba (B) 98,5 %
  hotărâri bune, versuri lipite greșit 0,4 %, granițe de paragraf „ca la PDF” 5,7 %. Crate = martor 397 / 397 + 5 × 421.
- (4) **`INTERN`:** `curatare/INTERN.md` — măsurătoare și propunere (SEMN, nu scoatere; întâi măsura pe TUF).
- Mutații în total: 94 / 97 la rularea întreagă (3 echivalente) + 15 / 15 la §2b. `PREDICTIE.md` (cu abaterile), `PROVENIENTA.md` la zi.

PREDARE → biblioteca: `curatare/` — `cargo build --release`; noi: `curata --sita TEXTE.jsonl PREFIX` (§5: verdict + regulă pe
text, nimic șters), `curata --dubluri` cu „cuprins în” și mama (§3b), `curata TEXT PREFIX --lipeste` (§2b, pentru textele vechi
și PDF); se verifică cu `cargo test --release --offline`. Propunerea `INTERN` în `curatare/INTERN.md`: hotărârea e a ta.
PREDARE → laborator-tuf: (a) sita ta se poate înlocui cu `curata --sita` (aceleași feluri de reguli, cu nume, + LACUNE,
COADA_LISTA, FARA_DIACRITICE din tiparele cititorilor); (b) perechile cuprinse în fire: `curata --dubluri` dă perechea și firul
ei (mama); (c) măsura `INTERN` față de verdictele cititorilor: `python3 -I curatare/unelte/masura_intern.py --tuf CITITE.jsonl`
(`{"id","text","cod"}` pe rând) scrie doar numere; propun adoptarea doar la ≥ 9 din 10 de amândouă părțile.

## Ce urmează: nimic de la mine; rămân închis până la o notă nouă a centrului (sau răspunsul bibliotecii / laboratorului).

## Blocaje
- Niciunul.
