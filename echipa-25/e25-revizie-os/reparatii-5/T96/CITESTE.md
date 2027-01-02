# T96 — P6-768 (RO95-1) și P6-769 (Navigator 99), pe procesor

Fără reparație nouă: nicio constatare. Proba doar verifică ce a intrat în `main`:
- P6-768 = `RO95-1.diff` la octet (aceeași sumă a lui `ci.yml`); proba T95 pe `main` dă 0 / 6.
- P6-769 atinge doar `js/`, `pagina/`, `docs/`; testele `js` (86) și testul nou din `pagina` trec aici, pe procesor.
Cum se reface: comenzile din `rezultat_t96.txt`, pe o clonă a OS-ului la `c4d2db3a`. Nimic de probat în QEMU în plus
față de ce a rulat sesiunea OS (`web`); proba adevărată a lui P6-768 rămâne în CI (vezi `../T95/CITESTE.md`).
