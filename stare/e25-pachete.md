GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 15:38 (ora României) · a paisprezecea sesiune (nota centrului 24 dec 14:40). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–13: pachetul, lanțul W2, `wiki_nou`, `bz2`, `xml_wiki`, `wikitext`, `a2`, `discutii`, `bpe`, `numara(_taiat)`, `parquet`, `verifica_noapte`, `c4` (README.md, FORMAT.md §1–§36).
- **Runda a paisprezecea:**
  - (1) **`aduna_pachet <vechi> <nou> <iesire> [--forma 16x768]`** (`aduna`, FORMAT.md §37): `SHA256SUMS` cel nou decide; rețeta, startul și sumele
    trebuie să vină din dosarul nou; totul verificat cu `verifica_noapte` **înainte** de a scrie; copia la octet (`.incomplet` → nume), recitită,
    apoi verificată încă o dată de pe disc. 3 perechi bune = pachetul întreg la octet; 16 stricate refuzate **fără să scrie nimic**. Din prima.
  - (2) **Parquet** (FORMAT.md §38): DELTA_LENGTH_BYTE_ARRAY, DELTA_BYTE_ARRAY (+ DELTA_BINARY_PACKED), GZIP (Flate-ul lui e25-note + gzip
    RFC 1952), **ZSTD scris de noi** (`zstd`, RFC 8878, + XXH64). 11 fișiere pyarrow + 14 cadre zstd 1.6.0 identice din prima; **FineWeb-2
    adevărat la fel ca pyarrow** (4 grupuri din `train/000_00000` și tot `test/000_00000`: 160 MB de text). Din cozile fișierelor publice:
    doar FineWeb-2 e ZSTD, restul SNAPPY; **BROTLI / LZ4 nu le cere nimic din lanț** (refuzate cu numele).
  - (3) **`verifica_noapte` la zi** după `VERIFICA-NOAPTE.md`: `--start` / `--ferestre <sha>` (perechea hotărâtă), `--pasi N`, vocabularul
    plăcii (implicit 16.384), comanda citită **cu regulile OS-ului** (cuvinte necunoscute, `--amestec-2`), faza pe bucăți (rețeta 1, K 2–4);
    `ATENȚIE` (cod tot 0) la forma ≠ 12 × 768 (L2) și K ≠ 4. 7 stricări noi.
- `cargo test --release`: **133 verzi** + 4 doar la cerere. `PREDICTIE.md` înainte la (1) și (2); la (3) scrisă după (notat acolo).

PREDARE → centru / cyber-universe: pentru B (S232): `aduna_pachet D:\…\S230_A2_v1_t304 <cele 3 ale lui Kronos> <dosar nou> --minute 304 --forma 16x768 --start <sha S232> --ferestre a9e175fd…`; cod 0 = cele 6 fișiere la octet; verificare `cargo test --release --test aduna --test noapte`. ATENȚIA „doar 12 × 768” rămâne până la candidatul cu L2.
PREDARE → kronos: `SHA256SUMS` al lui S232 trebuie să aibă toate cele 5 rânduri (altfel `aduna_pachet` refuză, ca OS-ul); comanda să nu aibă spații într-o valoare (`--amestec a, b`): OS-ul o refuză (prins acum de unealtă).
PREDARE → e25-integrator / laborator-tuf: `pachet_kronos::zstd` + `parquet::coloana_text_din` (cu `Rar`, pe grupuri) citesc FineWeb-2 la fel ca pyarrow; verificare `cargo test --release --test zstd --test parquet`.

## Ce urmează
- Dacă centrul vrea: cititorul parquet pe grupuri direct de pe disc (memorie mărginită, pentru fișierele de 4,8 GB); `aduna_pachet` pe dosarele adevărate (Windows, centrul).

## Blocaje
- Aștept centrul: Î3, Î4, Î8, Î16 (la Kronos), confirmările lui Kronos la Î6 / Î9, Î18, Î20, alegerea la Î14 (a / b); Î11 la Adrian; intrarea `discutii` / Wikipedia nouă în antrenare e hotărârea lui Adrian.
