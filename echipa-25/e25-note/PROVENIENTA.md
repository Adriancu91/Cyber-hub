# Proveniența (e25-note)

- **Regulile notelor** (`REGULI-NOTARE.md`): citite din depozitul Kronos `Adriancu91/cyberspace`, commit
  `8e5cefbc1d2fe4e2c5b4e7231a0dfb3ddde35385` (fișierele numite în antet), doar citire. Codul Rust e scris de noi după aceste
  reguli; nimic copiat sau tradus rând cu rând.
- **Motorul OS** (`LEGARE.md`): citit din `Adriancu91/cyber-universe`, commit `eea08362f7444163f4366d65a02c5fc1942b5bae`.
- **Tabelele Unicode** (`note_ec1/src/tabele.rs`): generate de `unelte/gen_tabele.py` din baza de date Unicode 15.0 a lui
  Python 3.12.10 (modulele `re`, `unicodedata`). Standardul Unicode: date publice (Unicode License v3).
- **Adunarea compensată** (`suma_python`): algoritmul Neumaier (1974), descris public; verificat pe vectori că dă exact
  rezultatul lui `sum()` din Python 3.12.10.
- **Vectorii** (`vectori/vectori.json`): scriși de `vectori/fa_vectori.py` cu `random.Random(2525)` din bucăți inventate de noi
  (cuvinte, numere, semne); verdictele le dau funcțiile uneltei Kronos importate neschimbate. Nicio întrebare și nicio cheie din
  examenele lui Kronos; nu sunt date de antrenare și nici examen.
- Unelte: Python 3.12.10 (adus cu `uv`), Rust nightly 1.103 (doar `core` + `alloc`).
