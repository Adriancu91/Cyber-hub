# Proveniența legărilor `e25-integrator`

Tot codul din `legari/` e scris de noi, peste biblioteci scrise tot de sesiunile proiectului: `telecomanda/codec`, `intrari`, `schimb`
(sesiunea `telecomanda`), `echipa-25/e25-note/note_ec1`, `echipa-25/e25-note/desface_examene` și `echipa-25/e25-pachete/pachet_kronos` (Echipa 25). Nicio implementare străină copiată sau tradusă.
Standardele după care s-au scris probele: protocolul din `telecomanda/PROTOCOL.md` (al proiectului); numele tastelor: W3C „UI Events KeyboardEvent code Values”
(doar numele, ca în protocol). Datele de probă ale pasului 3: pachetele de aur ale `e25-pachete`, făcute cu unealta Kronos pe intervale inventate; hărțile, din ele.
Datele de probă ale pasului 4: examene inventate de program (`e25-note/vectori/desfacere.json`), cu sumele scoase de programele Python neschimbate din `examene/`; niciun text de examen adevărat.
Runda nouă (24 dec, după nota centrului de 13:32): `verifica-pachet` leagă `pachet_kronos::noapte` (`e25-pachete`, hub commit `52e381e5f`); pachetele de probă sunt făcute
de `legari/verifica-pachet/proba/fa_pachete` din dosarul `a2/jumatate` al probelor de aur `e25-pachete` (făcut cu unealta Kronos), cu modelul mutat pe 2 × 16 și un start
inventat (numere fără sens). `note-r4` leagă `echipa-25/e25-note/note_r4` (commit `a00a4b36`); datele de probă sunt cazurile vectorilor `e25-note/vectori/r4_*_1.json`
(„date inventate”, răspunsurile programelor Python neschimbate din `examene/r4/program/`). Niciun text de examen adevărat; nicio sursă din afara proiectului.
`desface-parquet` (runda nouă, (3)): citirea pe grupuri din `user/src/desface_parquet.rs` e scrisă de noi după specificația publică Apache Parquet
(„File Format”, „Encodings”, `parquet.thrift`), peste `pachet_kronos::parquet` (Thrift, RLE, Snappy; `e25-pachete`, commit `52e381e5f`);
zstd = `pagina/src/zstd.rs` din depozitul OS (Navigator, RFC 8878), inclus cu `#[path]`, necopiat. Datele de probă: fișiere parquet mici scrise
de pyarrow 27.0.0 (`legari/desface-parquet/proba/fa_parquet.py`) din cele patru rânduri inventate ale probei `desface` + umplutură inventată.
Fișierul FineWeb-2 adevărat (ODC-By 1.0, `examene/context/MANIFEST_SURSE.json`) doar descărcat și citit în cloud; nimic din el în hub sau în diferență.
`memoria` (runda nouă, (4), pregătită, nelegată): `user/numarari/` = crate-ul `echipa-25/e25-memoria/numarari` (hub `a3d09e1ed`), neschimbat;
`user/src/kronos_memoria.rs` scris de noi (softmax cu `mate::exp` al OS-ului, amestecul = `numarari::amesteca`, regula din `e25-memoria/cod/simG_gen.py`).
Tabelele de probă: făcute de `legari/memoria/proba/fa_tabele` cu același crate, din simboluri inventate. Nicio sursă din afara proiectului.
`aduna-pachet` (runda 16:22, (2)): `kernel/src/shell/antrenare_aduna_pachet.rs` scris de noi după FORMAT.md §37 și programul `aduna_pachet` al
`e25-pachete` (citit ca idee, nu tradus); judecata = `pachet_kronos::aduna` + `noapte` (hub `3a3d9249d`), neschimbate. Datele de probă: făcute de
`legari/aduna-pachet/proba/fa_perechi` (codul nostru din `verifica-pachet/proba/fa_pachete`, refolosit) din `pachet_kronos/tests/aur/a2/jumatate`.
`aplica-toate.sh` și `LEGARI-TOATE.md`: scrise de noi. Nicio sursă din afara proiectului.

## `note-examene` (24 dec 2026, seara)
- Programul `user/src/bin/note-examene.rs`: scris de noi; pașii după `main()` / `incarca` din `examene/<examen>/program/noteaza.py` ale hub-ului
  (citite, nu traduse rând cu rând); notarea = crate-ul `note_examene` al `e25-note`, citirea JSON / SHA-256 = crate-ul `note_r4` al `e25-note`.
  Ajutoarele de disc (`write_out`, `read_opt`) sunt cele ale programului nostru `note-r4`.
- Cazurile probei (`note-examene/proba/fa_cazuri.py`): din vectorii `e25-note/vectori/examen_*.json` (structură, biți inventați), răspunsuri
  inventate; rezultatul așteptat = `noteaza.py` adevărat, Python 3.12. Niciun text de examen.

## `construieste-r4` (24 dec 2026, seara)
- Programul `user/src/bin/construieste-r4.rs`: scris de noi; opțiunile și ecranul după `main()` din `examene/r4/program/construieste.py` al hub-ului;
  tăierea = crate-ul `construieste_r4`, textul PDF = `pdf_text_r4`, ambele ale `e25-note`. Ajutoarele de disc sunt cele ale programului nostru `note-r4`.
- Cazurile probei (`construieste-r4/proba/fa_cazuri.py`): „examene” inventate de generatorul `e25-note/vectori/fa_vectori_construieste.py` (sămânța
  2424, 40, felul B); rezultatul așteptat = `construieste.py` adevărat, Python 3.12. Nimic din subiectele oficiale.
- `legari/desface-parquet/proba/pagini.py`, `fa_niveluri.py`, `legari/pachet/proba/fa_harta_rea.py` (24 dec, seara): scrise aici; antetele paginilor după specificația publică Apache Parquet (`parquet.thrift`) și Thrift Compact Protocol. Reparațiile PK-2, DS-1, EC1-1, EC1-2: codul lui `e25-revizie-os` (`reparatii-5/`); DS-2, NE-1, CR-1, CR-3, AP-1, VP-1, DP-1: scrise aici, după observațiile lui.

- `legari/reparatii/R15-1/` (24 dec): scris de noi, după constatarea `e25-revizie-os` (`RUNDA-5.md`, trecerea 14); fără surse de pe internet, fără dependențe externe.
- R16-2 (25 dec): scris aici, după observația `e25-revizie-os` (trecerea 15). Discul simulat cu lanțuri și două nume (`proba/cyber_user/`): scris aici, după descrierea din `reparatii-5/R16-1/CITESTE.md`, fără cod luat de acolo.
- `legari/note-ec1/proba/test_reluare/` (25 dec): scris aici, fără dependențe externe; SHA-256 din înlocuitor după FIPS 180-4 (constantele calculate, verificat pe „abc”). R20-1 din `legare.diff`: codul lui `e25-revizie-os`
  (`reparatii-5/R20-1/`), neschimbat. `write_whole` și R20-2: scrise aici.
- Tura a noua (25 dec): R21-1 din `note-ec1/legare.diff` e codul lui `e25-revizie-os` (`reparatii-5/R21-1/`), neschimbat. Discul simulat cu date împărțite de două nume din `test_reluare/cyber_user/`, proba
  `desfacere/proba/test_taiere/` și reparația din `desface.rs`: scrise aici, după descrierea stărilor redenumirii din foaia lui; fără surse de pe internet, fără dependențe externe.
