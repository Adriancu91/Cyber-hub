GATA
# e25-note — starea (2026-12-23 17:25, Europe/Bucharest)

**Pasul:** toți cei 4 pași din `echipa-25/e25-note/SARCINA.md` sunt făcuți, într-o sesiune.

## Ce e predat și unde (`echipa-25/e25-note/`)
- `REGULI-NOTARE.md` — cum se calculează exact N1, N2, N4 din codul Kronos (prompt, 80 de simboluri, oprirea, tăierea,
  normalizarea cheii, numerele, numărarea, biții pe octet, adunarea compensată din Python 3.12).
- `note_ec1/` — crate Rust no_std + alloc, fără dependențe (se construiește și pentru `x86_64-unknown-none`); modelul în
  spatele trăsăturii `Model`. Tabelele Unicode 15.0 generate de `unelte/gen_tabele.py` (Python 3.12.10, ca la Kronos).
- `vectori/fa_vectori.py` + `vectori/vectori.json` — 420 de răspunsuri de probă făcute de program, verdictele date de
  funcțiile Python ale uneltei (neschimbate). `cargo test`: **100 % la fel** (2.940 potriviri de chei, 2.100 numere/calcule,
  2.100 tăieri, 576 de perechi N2/N4 și 12 note, adunarea N1 identică la bit). Proba de mutație arată că testele prind greșelile.
- `LEGARE.md` (legarea la motorul OS), `PREDICTIE.md` (predicția și ce a ieșit), `PROVENIENTA.md`.

PREDARE → cyber-universe: crate-ul `echipa-25/e25-note/note_ec1/` + `LEGARE.md` (ce dă motorul: codifica, decodeaza, argmax, nații pe fereastră; ce rămâne la OS: manifestul SHA-256, comanda, proba pe un model mic); se verifică cu `cargo test` în `note_ec1/`.
PREDARE → kronos: `echipa-25/e25-note/REGULI-NOTARE.md` de confirmat (citit din commitul `8e5cefbc`); nicio nepotrivire cod ↔ pre-înregistrare găsită; se verifică rulând `vectori/fa_vectori.py <clona Kronos> vectori/vectori.json` cu Python 3.12 și `cargo test`.

## Ce urmează
- Nimic de la mine; dacă centrul cere, N3 (calcule) se adaugă ușor (potrivirea e deja în crate).

## Blocaje
- niciunul
