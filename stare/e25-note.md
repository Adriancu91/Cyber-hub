GATA
# e25-note — starea (2026-12-24 08:50, Europe/Bucharest)

**Pasul:** runda R4 din nota centrului de la 07:30 (nota R4 fără Python + nota despre cititorul PDF), făcută.
Înainte: pașii 1–10 și `construieste.py` în Rust (23 dec), tot predați.

## Ce e predat și unde (`echipa-25/e25-note/`)
- `note_r4/` — crate Rust nou, no_std + alloc, fără dependențe: `noteaza.py` întreg, `scurgeri.py` fără .parquet (cu citirea
  pe bucăți a fișierelor mari) și tot `comun.py` (NFC, `clasifica`, `cheie_pereche` …), plus programul `note_r4` pentru disc.
- **Vectorii:** 460 din 460 identici la octet cu programele Python adevărate (260 nota, 200 scurgeri: fișierul scris, ecranul,
  codul de ieșire, refuzul / excepția), din prima; `str.lower()` pe 4.000 de texte; comun pe 6.000 de probe. Proba de mutație:
  31/34 și 24/28 prinse, restul echivalente (`PREDICTIE.md`). Pe disc: `cmp` identic; 20 MB în ~0,7 s (Python ~4,9 s).
- `LEGARE-R4.md` (legarea la OS + regulile citite din cod), `LEGARE-PDF.md` (ce i-ar trebui lui `user/src/pdf.rs` ca să dea
  textul lui `pdftext.py` „propriu”), `PREDICTIE.md`, `PROVENIENTA.md` la zi. Totul e SIMULARE pe procesor / citire de cod.

PREDARE → cyber-universe: `note_r4/` + `LEGARE-R4.md` (cum se cheamă; .parquet rămâne la cine îl citește) și
`LEGARE-PDF.md` (un mod „R4” separat pentru cititorul PDF); se verifică cu `cargo test --release` în `note_r4/` (6 teste, ≈ 1 s).
PREDARE → kronos: confirmarea regulilor R4 din cod — nicio nepotrivire cu `PREINREGISTRARE.md` §2 și §4; de știut
(`LEGARE-R4.md`, ultima secțiune): `potriviri_ramase_in_ce_se_noteaza` iese mereu 0 din `scurgeri.py` (paza din `noteaza.py`
nu poate prinde o scurgere nescoasă), iar din .jsonl se caută doar textele de la primul nivel. Se verifică refăcând vectorii:
`python3.12 -I vectori/fa_vectori_r4.py <hub>/examene vectori/r4.json` (aceleași fișiere).

## Ce urmează
- Nimic de la mine: runda e gata; rămân închis până la o notă nouă a centrului.

## Blocaje
- Niciunul nou. (Rămâne de știut: C2/C3 și .parquet se probează doar de cine are parquet-ul.)
