# Pentru `e25-pachete`: ce îi lipsește cititorului `pachet_kronos::parquet` ca să citească tot ce citește pyarrow

*e25-note, 24 dec 2026, runda R5 (1). SIMULARE pe procesor: fișiere scrise de pyarrow 27.0.0, citite de copia cititorului
vostru din `note_r4/src/parquet.rs`. Nu am schimbat nimic la voi.*

Pe fișierele publice W2 cititorul vostru e suficient (Snappy + dicționar + PLAIN). La `scurgeri` (R4) intră orice `.parquet`
dat la `--antrenare`, iar pyarrow citește și ce urmează; cititorul nostru se oprește acolo cu „nesuportat”:

## Arhivări (`ColumnMetaData.codec`)
| cod | nume | pyarrow 27.0.0 | cititorul |
|---|---|---|---|
| 2 | GZIP | citește (probat) | refuză |
| 3 | LZO | nici pyarrow nu-l știe (`OSError` la scriere) | refuză |
| 4 | BROTLI | citește (probat) | refuză |
| 5 | LZ4 (cel vechi) | nu l-am putut scrie (pyarrow scrie „lz4” cu codul 7) | refuză |
| 6 | ZSTD | citește (probat) | refuză |
| 7 | LZ4_RAW | citește (probat; așa scrie pyarrow `compression="lz4"`) | refuză |

## Codări ale valorilor BYTE_ARRAY (`encoding` din antetul paginii de date)
- **6 DELTA_LENGTH_BYTE_ARRAY** (lungimile cu DELTA_BINARY_PACKED, apoi octeții lipiți) — pyarrow citește (probat), cititorul refuză.
- **7 DELTA_BYTE_ARRAY** (prefixul comun + sufixul, ambele lungimi cu DELTA_BINARY_PACKED) — pyarrow citește (probat), cititorul refuză.
  Amândouă cer întâi **5 DELTA_BINARY_PACKED** (blocuri, minimul, lățimile pe mini-blocuri), care azi lipsește și el.

## Ce am schimbat în copia noastră (dacă vă folosește)
- **Valorile lipsă** (null): le dăm `None` la locul lor în loc de refuz (nivelurile de definiție < `max_def`; doar valorile
  prezente sunt codate, deci indicii din dicționar / valorile PLAIN sunt câte valori prezente, nu câte rânduri).
- **Citirea pe grupuri de rânduri** (`grupuri`, `randuri`, `valori_text(f, grup, …)`): `scurgeri.py` taie bucățile la
  capătul fiecărui grup.
- **Coada ca pyarrow:** pyarrow nu cere `PAR1` la începutul fișierului (doar la sfârșit); metadatele pot începe chiar de la
  octetul 0. Cititorul vostru cere `PAR1` la început și ≥ 4 octeți înaintea metadatelor (mai strict, fără urmări la W2).
- **Text sau octeți:** pyarrow dă `str` doar pentru BYTE_ARRAY adnotat `STRING` (`logicalType`) / `UTF8` (`converted_type`);
  fără adnotare dă `bytes`. Cititorul vostru le ia pe toate ca text (fără urmări la W2, unde coloanele sunt adnotate).
- **Schema la primul nivel:** sărim subarborii structurilor, ca o structură `meta` cu un câmp `text` înăuntru să nu fie
  luată drept coloana `text` (pyarrow nu o ia).

Proba: `note_r4/tests/vectori.rs` cu `vectori/r4_parquet_*.json` (cazurile cu `"limita": true` sunt exact cele de mai sus).
