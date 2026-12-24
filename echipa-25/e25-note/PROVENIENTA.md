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

## Pașii 5–7 (23 dec 2026)
- **N3, N5, fișierele de rezultat** (`REGULI-NOTARE.md` §10–§12): citite din Kronos commit `bed0c4e` (`unelte/examen_calcule.py`,
  `unelte/romana_raspunsuri.py`, `unelte/ortografie_ro.py`, `unelte/examen_ec1.py`), doar citire; codul Rust (`n3.rs`, `n5.rs`,
  `raport.rs`, `pyfmt.rs`) scris de noi după reguli.
- **`aleator.rs`**: Mersenne Twister MT19937 după articolul public al lui Matsumoto și Nishimura (1998); semănarea
  (`init_by_array`) și `sample` / `_randbelow` după comportamentul documentat al lui Python 3.12, verificat pe vectori și pe
  identificatorii fișierului real `20_raspunsuri_S218_kc1.md`.
- **`pyfmt.rs`**: forma lui `repr(float)` și `round()` după documentația Python (cifrele cele mai scurte vin din formatarea
  Rust `{:e}`); scrierea JSON după documentația modulului `json`.
- **SHA-256 din `tests/raport.rs`**: după standardul public FIPS 180-4 (doar pentru teste).
- **Vectorii** (`vectori/raport.json`): scriși de `vectori/fa_raport.py` cu `random.Random(2626)`, din bucăți inventate de noi;
  notele și fișierele le scrie `examen_ec1.noteaza` neschimbat. Din fișierele reale ale lui Kronos intră doar 20 de
  identificatori (`chat_…`, `form_…`) și numărul perechilor; nicio întrebare, niciun răspuns.
- **`CINCI-NOTE.md`**: citit din Kronos `bed0c4e` și OS `6a08c8b1` (fișierele numite în antet).
- Unelte: Python 3.12.10 (adus cu `uv`), Rust stabil 1.97.0 (doar `core` + `alloc`).

## Runda a treia — `note_examene` (23 dec 2026)
- **Regulile** (`REGULI-EXAMENE.md`): citite din hub, `examene/{rationament,planificare,context,cod}/program/noteaza.py`
  (sumele în `REGULI-EXAMENE.md`) și README-urile din `EXAMEN/`; doar citire. Codul Rust scris de noi după reguli.
- **`pyfmt.rs`**: luat din crate-ul nostru `note_ec1` (scris tot de `e25-note`), cu `sorteaza` (`sort_keys`) și `repr` pentru
  texte și liste adăugate după documentația Python.
- **`radical.rs`**: rădăcina pătrată pe întregi (metoda cifră cu cifră în baza 4, din manuale), rotunjită după regula
  IEEE 754 (cea mai apropiată valoare, la egalitate cifra pară); probată față de `f64::sqrt` din `std`.
- **Vectorii** (`vectori/examen_*.json`): scriși de `vectori/fa_vectori_examene.py` cu `random.Random(2727)`; itemii sunt doar
  structură inventată (id-uri, grupuri) cu răspunsuri din litere la întâmplare; notele le scrie `main()` neschimbat al
  fiecărui program. Niciun text din examene; nu sunt date de antrenare și nici examen.
- **Proba pe structura reală** (`vectori/fa_real.py`): rulează local pe fișierele desfăcute adevărate; în hub nu intră nimic
  din ele (nici itemi, nici biți, nici note).
- Kronos `5ae9247` citit doar ca să caut unealta care dă biții pentru examenele noi (n-am găsit-o).
- Unelte: Python 3.12.10 (adus cu `uv`), Rust stabil 1.97.0 (doar `core` + `alloc`).

## Runda a patra (23 dec 2026): `desface_examene/`
- **Regulile**: citite din hub, `examene/{rationament,planificare,context,cod}/program/construieste.py` + `comun.py`
  (+ `planificare/program/aduna.py`, funcția `decizii`), la commitul hub-ului `ff431bb6e`, doar citire. Codul Rust e scris
  de noi după aceste reguli; nimic copiat sau tradus rând cu rând.
- **`clase.rs`**: generat de `unelte/gen_clase.py` cu Python 3.12.3 (Unicode 15.0.0, aceeași versiune Unicode ca 3.12.10 al
  lui Kronos): clasele `\d`, `\s`, `\w` ale modulului `re` și `str.isprintable()`, măsurate caracter cu caracter.
- **`sha256.rs`**: standardul public FIPS 180-4. **`mt.rs`**: MT19937 (Matsumoto și Nishimura, 1998) + semănarea și
  `shuffle` / `_randbelow` după comportamentul documentat al lui Python 3.12. **`json.rs`**: după documentația modulului `json`.
- **Vectorii** (`vectori/desfacere.json`, 924 KB): scriși de `vectori/fa_vectori_desfacere.py` cu `random.Random(2929)`, din
  bucăți inventate de noi; ieșirile le dă `main()` adevărat al fiecărui `construieste.py`, importat neschimbat. Nimic din
  fișierele adevărate ale examenelor; acelea le citește doar `tests/aur.rs`, din hub, fără să le copieze.

## Runda R4 (24 dec 2026) — `note_r4/`
- **Regulile**: citite din hub, `examene/r4/program/noteaza.py`, `scurgeri.py`, `comun.py` (commit `428d66cfd`) și
  `examene/r4/PREINREGISTRARE.md`, `EXAMEN/README.md`; doar citire. Codul Rust e scris de noi după reguli; `json.rs`, `py.rs`,
  `clase.rs`, `sha256.rs`, `pyfmt.rs`, `radical.rs` sunt luate din crate-urile noastre de dinainte (același autor).
- **Tabelele Unicode** (`litere.rs`, `tabele_comun.rs`): generate de `unelte/gen_litere.py` și `unelte/gen_comun.py` din
  baza de date Unicode 15.0 a lui Python 3.12.3 (`str.lower()` / `str.upper()`, `unicodedata`, `re`), măsurate caracter cu
  caracter. Algoritmii NFC (descompunere, ordonare canonică, recompunere, Hangul) după standardul public Unicode UAX #15;
  datele ISO după ISO 8601 și documentația `datetime`.
- **Vectorii** (`vectori/r4_noteaza_*.json`, `r4_scurgeri_*.json`, `r4_lower.json`, `r4_comun.json`): scriși de
  `fa_vectori_r4.py` (`random.Random(3030)`), `fa_vectori_lower.py` (3131), `fa_vectori_comun.py` (3232) din bucăți
  inventate de noi; verdictele le dau programele R4 importate neschimbate. Niciun subiect, barem sau adresă reală de
  subiect; nu sunt date de antrenare și nici examen.
- **Kronos** (pentru punctul 2 din `LEGARE-R4.md`): `Adriancu91/cyberspace` commit `2501580`, `unelte/conversatie_chat.py`,
  doar citire.
- Unelte: Python 3.12.3 + numpy 2.5.5, Rust stabil 1.97.0 (doar `core` + `alloc`).
## Runda R5 (1) (24 dec 2026) — `.parquet` în `note_r4/`
- **`note_r4/src/parquet.rs`**: copie a lui `echipa-25/e25-pachete/pachet_kronos/src/parquet.rs` (hub, commit `9d901656d`,
  SHA-256 `53bee073d05bfcdccaf64375c46b9c4457b684f73c25e6dd636e0f2c7e1b6f7d`), scris de `e25-pachete` după specificația
  publică Apache Parquet („File Format”, „Encodings”, `parquet.thrift`), protocolul Thrift compact și descrierea publică a
  formatului Snappy. Neschimbate: Thrift, Snappy, RLE / bit-packed, PLAIN. Scrise de noi: `deschide` (regulile cozii),
  `fel_coloana`, `grupuri`, `randuri`, `valori_text` (pe grup, cu valorile lipsă păstrate). Copie, nu dependență: crate-ul
  rămâne fără dependențe, iar ce am adăugat nu atinge fișierele lui `e25-pachete`.
- **Regula** `bucati_parquet`: citită din `examene/r4/program/scurgeri.py` (hub), doar citire. Excepțiile lui pyarrow
  (`ArrowInvalid`, `OSError`, `IndexError`, `TypeError`, `UnicodeDecodeError`) măsurate pe fișiere de probă, nu din memorie.
- **Vectorii** `vectori/r4_parquet_*.json`: scriși de `vectori/fa_vectori_parquet.py` (`random.Random(3434)`), din bucăți
  inventate de noi, fișierele .parquet scrise de pyarrow 27.0.0 (biblioteca Apache Arrow, licența Apache-2.0, instalată din
  PyPI doar pentru probă; nu intră în crate). Niciun subiect real; nu sunt date de antrenare și nici examen.
## Runda R5 (2) (24 dec 2026) — `pdf_text_r4/`
- **Regulile**: citite din hub, `examene/r4/program/pdftext.py` (commit `975cc3da6`, pdftext 1.7), doar citire; codul
  Rust e scris de noi după ele (`LEGARE-PDF.md`, `PDF-TEXT-R4.md`). Sintaxa PDF după standardul public ISO 32000-1
  (PDF 1.7); Flate după RFC 1950 și RFC 1951, cu regulile de margine măsurate la `zlib` din Python 3.12; MD5 după RFC 1321
  (constantele verificate prin probele RC4, care cer MD5 exact ca `hashlib`); RC4 după descrierea publică.
- **Tabelele** (`pdf_text_r4/src/tabele.rs`): scrise de `unelte/gen_pdf_tabele.py` din `pdftext.py` (`_GLIFE`, `_CIFRE`,
  `_SYMBOL`, `_PAD`) și din Python 3.12 (cp1252 cu înlocuire, `str.isspace`), nu din memorie.
- **Vectorii** `vectori/pdf_r4_*.tsv` (`fa_vectori_pdf.py`, `random.Random(3636)`) și `vectori/zlib_r4.tsv`
  (`fa_vectori_zlib.py`, 3838): PDF-uri și fluxuri scrise de programele noastre, cu cuvinte inventate; verdictele le dă
  `citeste_pdf` / `zlib` adevărat. Niciun subiect real; nu sunt date de antrenare și nici examen.
- `unelte/capteaza_pdf_teste.py`: rulează testele lui `test_r4.py` neschimbate, doar ca să vadă PDF-urile lor (de probă).
## Runda R6 (1) (24 dec 2026) — `construieste_r4/`
- **Regulile**: citite din hub, `examene/r4/program/construieste.py` (commit `6b1d34eed`, versiunea 1.9) și `comun.py`,
  doar citire; codul Rust e scris de noi după ele (`CONSTRUIESTE-R4.md`).
- **Motorul `re`** (`construieste_r4/src/rex.rs`, `unicode_clase.rs`, `unicode_mici.rs`): copiat din
  `echipa-25/e25-pachete/pachet_kronos/src/` (commit `8245074dd`, scris de echipa noastră după documentația publică a
  modulului `re`; tabelele generate acolo cu Python 3.12.3 / Unicode 15.0.0). Adăugat de e25-note: steagul pe bucată
  `(?i: … )`. Restul crate-ului folosește `note_r4` (normalizarea, `cheie_pereche`, JSON, SHA-256) și `pdf_text_r4`
  (cititorul și tabelul Symbol), ambele ale noastre, ca dependențe de cale.
- **Vectorii** `vectori/construieste_r4_{A,B}.jsonl.z` (`fa_vectori_construieste.py`, semințele 6969 și 7070): subiecte,
  bareme, PDF-uri și manifeste scrise de programul nostru, cu cuvinte inventate; verdictele le dă `construieste.py`
  adevărat (Python 3.12.3). Niciun subiect real; nu sunt date de antrenare și nici examen.
## Runda R6 (2) (24 dec 2026) — `biti_item/`
- **Regula**: citită din depozitul public al lui Kronos, `unelte/examen_ec1.py` (commit `dd6ebdb`, r. 59–61, 164–190),
  și din `noteaza.py` al examenelor din hub (octeții); doar citire. Ce nu e limpede: `BITI-PE-ITEM.md`.
- **Vectorii** `vectori/biti_item.jsonl.z` (`fa_vectori_biti.py`, sămânța 7171): itemi inventați de program + 38 de
  `itemi_r4.jsonl` scriși de `construieste.py` adevărat pe probele inventate 6969; verdictele le dă oracolul meu Python
  (scris separat de crate) cu un model de probă determinist (text mic scris de mine), iar ferestrele și
  `simboluri_notate` al lui Kronos, importat neschimbat. Niciun subiect real; nu sunt date de antrenare și nici examen.

## Runda R7 (24 dec 2026) — `curatare/` (partea 1: diacritice și codări; formatul jurnalului)
- **Regulile** (`curatare/REGULI-CURATARE.md`): scrise de noi; nu e portarea unui program al altcuiva. Standarde publice:
  UTF-8 după RFC 3629 (forme prea lungi, surogate, U+10FFFF); compunerea canonică a celor 14 litere după standardul Unicode;
  formele cu virgulă (U+0218–U+021B) față de cele cu sedilă (U+015E, U+015F, U+0162, U+0163), după standardul Unicode.
- **`src/tabele_cod.rs`**: generat de `curatare/unelte/gen_tabele_cod.py` din codecurile Python 3.13 (`cp1252`, `cp1250`,
  `iso8859-2`), care urmează fișierele de potrivire publicate de Unicode; verificat la toți cei 3 × 128 de octeți.
- **Martorul** (`curatare/martor/curata_martor.py`): scris separat, de noi, după aceleași reguli; oracolul vectorilor.
- **Vectorii** (`curatare/vectori/`): făcuți de `curatare/unelte/fa_vectori.py` (sămânța 7171; restaurarea 7272) din
  cuvinte scrise de mână de e25-note (românești și câteva străine), stricate cu codecurile adevărate ale lui Python.
  Niciun text din surse, nimic din examene; nu sunt date de antrenare.
- Unelte: Python 3.13.18 (al mediului din cloud), Rust stabil 1.97.0 (doar `core` + `alloc`; `pdf_text_r4::inflate`, tot al
  nostru, doar în teste, pentru vectorii arhivați).
- **§2 (forma textului, `curatare/src/forma.rs`, `curatare/martor/forma_martor.py`):** reguli scrise de noi; nicio sursă
  în afară de standardul Unicode (semnele de spațiu, U+00AD, U+2028 / U+2029). Vectorii: `fa_vectori.py` (sămânța 7474),
  măsura a doua: `unelte/masura_forma.py` (7575); textele, antetele și cuvintele compuse sunt scrise de mână de e25-note.
- **§3 (dubluri, `curatare/src/dubluri.rs`, `curatare/martor/dubluri_martor.py`):** metode publice, scrise de noi: asemănarea
  Jaccard; MinHash (Broder, 1997) cu benzi (LSH, descris public în manualele de căutare în date mari); FNV-1a pe 64 de biți
  (Fowler, Noll, Vo — domeniu public); SplitMix64 (Steele, Lea, Flood, 2014). Vectorii: `fa_vectori_dubluri.py` (7777),
  pragul: `alege_prag.py` (7676), măsura benzilor: `masura_dubluri.py` (7878); texte din cuvintele scrise de mână de e25-note.
- **§4 (limba, `curatare/src/limba.rs`, `curatare/martor/limba_martor.py`):** metoda (numărători de trigrame de litere,
  log-probabilități cu netezire „+0,5”) e publică și scrisă de noi. **Tabelele** `curatare/src/tabele_limba.rs`: numărători
  făcute din Universal Dependencies **UD_Romanian-RRT** (commit `806266ab`) și **UD_English-EWT** (`491be069`), împărțirea
  `train`, licența **CC BY-SA 4.0** (atribuire: autorii celor două treebank-uri, vezi README-urile lor; SHA-256 și numărătorile
  în `curatare/vectori/limba_tabele.json`); tabelele derivate rămân sub CC BY-SA 4.0. Proba: și UD_French-GSD (`7110d466`),
  UD_German-GSD (`f223fbc3`), UD_Portuguese-Bosque (`036da549`), UD_Turkish-BOUN (`09521f40`) — CC BY-SA 4.0 —, UD_Spanish-AnCora
  (`3ea1f747`) — CC BY 4.0. Textul lor n-a intrat în hub (nici bucăți); în hub doar cifrele.
- **§3b (cuprins în, runda R8):** cuprinderea (bucăți comune / bucățile celui mic) e măsura publică de „conținere” a lui
  Broder (1997), scrisă de noi; listele de căutare cu plafon sunt o idee de inginerie obișnuită, scrisă de noi. Pragul:
  `alege_prag_cuprins.py` (8282); măsura: `masura_cuprins.py` (8383); vectorii: `fa_vectori_dubluri.py` (7777); texte din
  cuvintele scrise de mână de e25-note.
- **§2b (lipirea rândurilor, `curatare/src/forma.rs` `pas_lipire`, `curatare/martor/lipire_martor.py`, runda R8):** regula
  (lățimea din lungimile rândurilor, rândul „plin”, retragerea și rândul scurt ca semne de paragraf) e scrisă de noi din ce se
  știe public despre ruperea lacomă a rândurilor; nicio implementare a altcuiva. Proba: `alege_prag_lipire.py` (1818 / 2828),
  vectorii: `fa_vectori_lipire.py` (6161); texte din propozițiile scrise de mână de e25-note.
- **`INTERN` (măsurătoarea, `curatare/unelte/masura_intern.py`, `curatare/INTERN.md`, runda R8):** lista de spații de
  nume vine din forma publică a legăturilor de wiki; cuvintele de lucru le-am scris eu. Exemplele (`exemple_intern.py`): 78 de
  replici **inventate de e25-note** (nicio sursă). Proba pe text adevărat: UD_Romanian-RRT și -Nonstandard (CC BY-SA 4.0), în
  afara hub-ului (9393).
- **§5 (sita, `curatare/src/sita.rs`, `curatare/martor/sita_martor.py`, runda R8):** regulile vin din ce au scris laboratorul
  și cititorii bibliotecii (`laborator-tuf/biblioteca/citire.md`, `biblioteca/CITITOR.md`, nota centrului din 24 dec 18:33) și
  din sintaxa publică a marcajului de wiki și HTML (entitățile, etichetele); scrise de noi. Proba (`proba_sita.py`, 9191 / 9292):
  UD_Romanian-RRT (`806266ab`) și **UD_Romanian-Nonstandard** (`b13eb26b`), UD_English-EWT, UD_French-GSD, UD_Portuguese-Bosque —
  CC BY-SA 4.0 —, UD_Spanish-AnCora — CC BY 4.0 —, în afara hub-ului; în hub doar cifrele (`vectori/sita_proba_*.json`).
  UD_Italian-ISDT l-am descărcat și **l-am șters fără să-l folosesc**: licența lui e CC BY-NC-SA 3.0. Vectorii
  (`fa_vectori_sita.py`, 5151): **propoziții scrise de mână de e25-note** (28 românești, 8 englezești, nicio sursă; nu sunt date
  de antrenare și nici examen) și cuvintele de la §1.
