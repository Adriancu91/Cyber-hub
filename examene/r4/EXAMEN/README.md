# R4 — cum se rulează (pe workstation, unde rămân textele)

**Regula lui Adrian (23 dec 2026 10:48): doar examen, niciodată text de învățare; textele nu intră în hub.**
Toate comenzile citesc și scriu doar în `DEST` (un dosar al lui Kronos în afara hub-ului și în afara datelor de
antrenare, de exemplu `D:/kronos/examene_r4`). Programele sunt doar Python standard; `scurgeri.py` cere numpy
(îl are Kronos), iar la fișiere `.parquet` și pyarrow. Nu se instalează nimic.

| pas | comanda (din `examene/r4/program/`) | ce iese | durata |
|---|---|---|---|
| 0 | `python -m unittest test_r4` | 13 teste „OK” (unul se sare dacă lipsește `qpdf`) | secunde |
| 1 | `python aduce.py --dest DEST` | `DEST/fisiere/*.pdf`, `DEST/MANIFEST_R4_SURSE.json` (adrese, octeți, SHA-256, termenii de pe pagini) | ~10–30 min (pauză 1,5 s între cereri) |
| 2 | `python aduce.py --dest DEST --verifica` | „N / N ok” | secunde |
| 3 | `python construieste.py --dest DEST --al-doilea pdftotext` (fără `--al-doilea` dacă nu există `pdftotext`) | `itemi_r4.jsonl`, `raport_construire.json`, `previzualizare.txt`, `MANIFEST.json`, `SHA256SUMS` | minute |
| 4 | `python scurgeri.py --dest DEST --antrenare <W2 antrenare.txt> <conversația .jsonl> <hrana> … --iesire DEST/scurgeri_r4.json` | ce iese din examen și de ce; „potriviri rămase: 0” | ~1–2 h pe W2 |
| 5 | (unealta Kronos) biții pe fiecare rând din `itemi_r4.jsonl` → `biti.jsonl`: `{"id", "biti", "octeti"}`, biți doar pe `raspuns`, cu `prompt` în față tăiat din stânga | `biti.jsonl` | — |
| 6 | `python noteaza.py --dest DEST --raspunsuri biti.jsonl --excluse DEST/scurgeri_r4.json --iesire nota_r4.json` | nota pe părți | secunde |

Înapoi spre hub (pentru agentul `examene` și supraveghetor) merg **doar**: `MANIFEST_R4_SURSE.json` (adrese și sume, fără
texte), `raport_construire.json` (doar nume de fișiere și numărători), `SHA256SUMS`, și din `scurgeri_r4.json` doar numerele (`pe_parte`, `ani_scosi`, `motive`) — **niciodată** `itemi_r4.jsonl`,
`text/`, `previzualizare.txt` sau PDF-urile.

Dacă pasul 1 găsește 0 fișiere sau pasul 3 dă 0 perechi: paginile au altă structură decât am presupus (nu le-am putut
citi din cloud). Se trimite manifestul + raportul (fără texte) și programul se repară; nu se taie nimic de mână.

Formatul unui rând din `itemi_r4.jsonl`: `id`, `examen` (`R4-EN-MAT` / `R4-EN-RO` / `R4-BAC-MAT` / `R4-BAC-RO`), `grup`,
`conditie` (`alegere` / `biti`), `prompt`, `raspuns`, `corect` (la alegere: o singură variantă din cele 4 e `true`),
`pasaj`, `an`, `sesiune`, `url_subiect`, `url_barem`, `sha256_subiect`, `sha256_barem`, `temei`.
