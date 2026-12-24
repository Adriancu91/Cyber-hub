# Predicția pentru `desface-parquet` (scrisă 24 dec 2026, 15:20, înainte de cod și de orice probă)

Ce am văzut deja (doar citire, nu probă): fișierul de test FineWeb-2 `ron_Latn/test/000_00000.parquet` (75.137.198 octeți, suma
`60401c34…` = cea din `alege_fineweb.py`) are 46 de grupuri de rânduri × 1.000, iar coloanele `id` și `text` sunt arhivate **ZSTD**
(codul 6), cu o pagină de dicționar PLAIN și una de date RLE_DICTIONARY. `pachet_kronos::parquet` (commit-ul `52e381e5f`) refuză
zstd. Deci legarea folosește din `pachet_kronos::parquet` Thrift-ul, metadatele și RLE-ul, iar desfacerea zstd o ia din codul
OS-ului (`pagina/src/zstd.rs`, Navigator, scris de noi), inclus cu `#[path]`, fără copie.

- **Fișiere atinse:** 3 — `user/src/bin/desface.rs` (steagul `--parquet`), unul nou `user/src/desface_parquet.rs` (citirea pe
  grupuri), `user/Cargo.toml` (`pachet_kronos`); plus proba (scenariul, discul de probă, `after-…`). Nimic în nucleu în afara probei.
- **Cred că iese:** `itemi_c2.jsonl` din parquet-ul adevărat cu suma din `MANIFEST.json` (`bb827e1b…`, 1.038 de rânduri) **din
  prima, pe Linux** (70 %); în QEMU la fel (60 %, dacă nu cade memoria). Durata în QEMU fără accelerare: 20–60 s (suma celor
  75 MB + desfacerea zstd a ~160 MB de text). Memoria: sub 32 MiB, fiindcă citesc câte un grup (≈ 1,5 MB arhivat, 3,5 MB desfăcut).
- **Ce cred că pică întâi:** fereastra zstd peste 8 MB (refuzată de `pagina`) — puțin probabil (20 %); valorile lipsă / nivelurile
  de definiție la paginile v1 (15 %); o diferență de normalizare nu, pentru că normalizarea rămâne în crate, aceeași ca la `--texte`.
- **Stricăturile** pe care le fac dinadins în probă (fișiere mici, inventate, scrise de pyarrow): suma parquet-ului greșită,
  `--parquet` împreună cu `--texte`, un document lipsă, o arhivare necunoscută (gzip) — toate refuzate, fără fișiere lăsate.
