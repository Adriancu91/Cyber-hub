# e25-pachete — pachetul de antrenare Kronos fără Python și fără Windows

- `FORMAT.md` — formatul pachetului, câmp cu câmp, scris din cod, cu întrebările (§7).
- `pachet_kronos/` — crate Rust (`no_std + alloc`, fără dependențe): trage ferestrele exact ca unealta lui Kronos, scrie și
  citește `ferestre.bin` (KFE1 v1), scrie `FORMAT.md`, scrie și verifică `SHA256SUMS` (SHA-256 al nostru), codează textul în simboluri cu tokenizerul W2 (`tokenizer::Tokenizer`).
  Verificare: `cd pachet_kronos && cargo test` (26 de teste; proba de aur în `tests/aur.rs`, tokenizerul în `tests/tokenizer.rs`; testele citesc și `integrare/kronos/vectori/` din hub).
- `proba/` — programele Python care au scos datele de aur din PyTorch 2.14.1+cpu și din unealta `unelte/pachet_os.py`:
  `python3 -I valori_generator.py`, `python3 -I proba_aur.py <clona cyberspace> <dosar gol>` (cer `pip install torch==2.14.1 numpy`
  de la indexul CPU al PyTorch); `python3.12 -I tabel_unicode.py`, `python3.12 -I valori_tokenizer.py <clona cyberspace> <hub>`.
- `PREDICTIE.md`, `PROVENIENTA.md`.

Folosire din Rust (ce ar face OS-ul):
```rust
let p = pachet_kronos::Parametri { samanta: 1163, pasi: 16_296, adunare: 2, lot: 12, context: 512, k: 4 };
let t = pachet_kronos::Tragere::PeGrupe { grupe /* din harta_surse_w2.json */, ponderi /* tragere::citeste_amestec */ };
let fis = pachet_kronos::fisiere_pachet(&p, &t, pachet_kronos::Randuri::Windows)?; // FORMAT.md, ferestre.bin
```
