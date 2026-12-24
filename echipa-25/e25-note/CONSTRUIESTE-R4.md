# `construieste_r4/` — tăierea itemilor R4 fără Python (veriga 4 din `NOTARE-IN-OS.md`)

Scris de e25-note, 24 dec 2026, runda R6 (1). **SIMULARE pe procesor**: totul rulează pe Linux, în `cargo test`; nimic pe placă.

## Ce face
`examene/r4/program/construieste.py` (versiunea 1.9, commit `6b1d34eed`) în Rust, `no_std + alloc`. Din `--dest` citește
`MANIFEST_R4_SURSE.json` și PDF-urile din `fisiere/`, scoate textul cu cititorul „propriu” (`pdf_text_r4`) și scrie,
**identic la octet** cu programul Python:
`text/<sha256>.txt`, `itemi_r4.jsonl`, `previzualizare.txt`, `raport_construire.json`, `MANIFEST.json`, `SHA256SUMS`,
plus ecranul lui `main()`, refuzul `REFUZ: … nu are suma din manifest` și excepțiile Python necontrolate (numele lor).

- `src/taiere.rs` — `curata`, `sectiuni`, `titluri`, `itemi_numerotati`, `taie_variante`, `litera_din_barem` (cu `litera_doar`
  1.8 și `litera_dupa_raspuns_corect` 1.9), numărătorile pentru raport (`forma_barem_fara_litera`, `fel_barem`,
  `semne_variante`, `semne_necitite`), `pasaj_romana`, `_fara_punctaje`, `PUA_SYMBOL` (din tabelul Symbol al lui `pdf_text_r4`).
- `src/construieste.rs` — `_itemi`, `perechi` (sortate după `str(cheie)` ca în Python), `itemi_alegere`, `itemi_biti`,
  `construieste` (dublurile, `itemi_pe_parte`, raportul cu `indent=1`, manifestul, sumele, ecranul).
- `src/rex.rs` — motorul de expresii regulate al echipei (copiat din `e25-pachete/pachet_kronos/src/rex.rs`, cu
  `unicode_clase.rs` și tabelul `MICI`); **adăugat de mine**: steagul pe bucată `(?i: … )`, de care au nevoie trei tipare
  din `construieste.py`. Toate tiparele sunt scrise exact ca în Python.
- `src/bin/construieste_r4.rs` — programul pe disc: `construieste_r4 --dest D [--extractor propriu] [--al-doilea propriu]`
  (cod 0 = gata; 1 = refuz / excepție, ca Python; 3 = o limită a crate-ului).

Interfața pentru OS: `construieste(citeste, cititor, extractor, al_doilea)`; `citeste(cale)` dă octeții unui fișier din
`--dest`, `cititor(octeți)` dă textul PDF-ului (de obicei `cititor_propriu`, adică `pdf_text_r4`). Întoarce fișierele de
scris (cale, octeți), în ordinea în care le scrie Python, și ecranul.

## Limitele (se opresc cu `Eroare::Nesuportat`, nu ghicesc)
- Extractorul și al doilea cititor pot fi doar „propriu”: `pdftotext` și `pypdf` sunt programe străine.
- Cu `--al-doilea propriu`, dacă cele două citiri ar da grupuri diferite (se poate doar când două perechi au același `id`),
  raportul diferențelor cere `difflib` și numele Unicode ale semnelor: oprire.
- O excepție Python în cititorul PDF (`text_pdf` o face `PdfNecitit("propriu: Nume: mesaj")`; mesajul nu îl reproducem).
  `PdfNecitit` obișnuit (fișier criptat AES, „nu e PDF” …) merge, cu același mesaj.
- Câmpurile manifestului de alt tip decât scrie `aduce.py`: `fisiere` care nu e listă; `examen` / `proba` / `sesiune` /
  `fel` care nu sunt text; `an` care nu e întreg, text sau `null`.
- `repr()` al textelor din cheia perechii (pentru sortare) e cel al lui `note_r4` (bun pentru ASCII și diacritice; semnele
  Unicode netipăribile din numele fișierelor s-ar scrie altfel — `aduce.py` nu le scrie).

## Proba (vectori din programul adevărat; nimic din subiectele oficiale)
`vectori/fa_vectori_construieste.py` scrie „examene” inventate (cuvinte fără sens, în forma pe care o taie programul) și
manifeste ca ale lui `aduce.py`, rulează `construieste.construieste` ADEVĂRAT (importat neschimbat) și ține suma SHA-256 a
fiecărui fișier scris și a ecranului (sau refuzul / excepția). Două feluri:
- **A** (400 în hub, `construieste_r4_A.jsonl.z`): cititorul PDF înlocuit cu textul scris de program — multe tăieri;
- **B** (120 în hub, `construieste_r4_B.jsonl.z`): PDF-uri de probă scrise de program (WinAnsi + ToUnicode pentru
  diacritice și zona privată, pagini, fluxuri Flate sau nu, bucăți pe același rând), citite cap la cap de `pdftext.py`
  adevărat și de `pdf_text_r4`.

Rezultate: **520 din 520** identice (hub); probe nesalvate: **6.000 din 6.000** (5 × 1.000 A + 1.000 B), 0 limite atinse.
Proba de mutație (30 de greșeli pe regulile lui Python, de mână): vezi `PREDICTIE.md`, runda R6 (1).
Se verifică: `cargo test --release --offline` în `construieste_r4/` (≈ 1 s).
