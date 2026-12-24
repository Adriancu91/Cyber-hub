GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 13:47 (ora României) · a treisprezecea sesiune (nota centrului 24 dec 12:57). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–12: pachetul, lanțul W2, `wiki_nou`, `bz2`, `xml_wiki`, `wikitext`, `a2`, `discutii`, `bpe`, `numara`, `parquet` (README.md, FORMAT.md §1–§32).
- **Runda a treisprezecea** (biblioteca `no_std + alloc`, fără dependențe):
  - (1) **`numara_pachet --taiat <regula>`** (`numara_taiat`, FORMAT.md §33): tabelul tăiat `MEMNUMv2` direct din pachet, **fără felii**,
    pe intervale ale ultimului simbol din context, RAM ales cu `--ram-mb`; regulile `sL`, `pK`, `t`, `m` (și steagul `masa` nou al lui
    e25-memoria). **Identic la octet din prima** cu `numarari::uneste` peste felii (6 pachete Kronos × 2 margini × 12 tăieri × 4 bugete
    + sintetice). Măsurat pe 14,15 M simboluri (`MASURA-NUMARA.md`): `s3,t` 7,36 o./vedere, `s2,t` 7,04; 2,9–4,8 s; RAM 75–604 MB după
    buget; disc 1,11 × tabelul. SOCOTIT pentru S225: ~8–20 min pe un fir, tabel ≤ 10,7 GB, fără cele 26–35 GB de felii, buget ≥ ~3,5 GB.
  - (2) **`verifica_noapte <dosar> [--minute 304] [--forma 12x768]`** (`noapte`, FORMAT.md §34): sumele (toate fișierele, nimic în plus),
    `index.json` ↔ `ferestre.bin`, rețeta (comanda = argumentele, setări, faze, KFE1 = rețeta, `pe_grupe`, sume), startul (cheile OS,
    tensorii, mărimea = antet + 4 × parametri: 12 × 768 = 98.032.128, 16 × 768 = 126.383.616; NaN). Cod 0 / 1. 1 pachet bun + 18 stricate.
  - (3) **C4** (`c4`, programul `c4`, FORMAT.md §35, LANT-DATE §10): `unelte/s217_conversatie_pas.py curata` **identic din prima**
    (9 motive, 371.168 simboluri, și oprirea la căutare); **„personaj”** (FORMAT.md §36): identic pe 180 de articole (30 cu rezultat).
    **C1 nu se face aici:** își face singur un set de examen „ascuns” și cere examenele vechi (LANT-DATE §9).
- `cargo test --release`: **123 verzi** + 4 doar la cerere. `PREDICTIE.md` înaintea fiecărei probe (la `verifica_noapte` am uitat-o: scris acolo).

PREDARE → kronos: `numara_pachet --taiat s3,t` (tabelul de legat, fără felii; verificare: `cargo test --release --test numara_taiat`); `c4 --radacina <depozitul Kronos> --iesire <dosar nou>` pe fișierele lui → `sha256_sir_int16_le` trebuie = `conv_ec1_be12` (verificare aici: `--test c4`).
PREDARE → cyber-universe / centru: `verifica_noapte <dosar>` înainte de fiecare noapte (S230, S232: `--minute 304 --forma 12x768` / `16x768`); verificare: `cargo test --release --test noapte`.
PREDARE → e25-memoria: `numara_taiat` scrie exact `MEMNUMv2` al vostru (și bitul 4 `masa`), din pachet, cu memorie aleasă.
PREDARE → laborator-tuf: pentru pachetul întreg, `numara_pachet --taiat s3,t --ram-mb 4096` (MASURA-NUMARA.md, SOCOTIT).

## Ce urmează
- Nimic deschis din runda 13. Dacă centrul vrea: `--taiat` pe pachetul adevărat S225 (unde e șirul); C1 doar cu examenele lui Kronos, la el.

## Blocaje
- Aștept centrul: Î3, Î4, Î8, Î16 (la Kronos), confirmările lui Kronos la Î6 / Î9, Î18, Î20, alegerea la Î14 (a / b); Î11 la Adrian; intrarea `discutii` / Wikipedia nouă în antrenare e hotărârea lui Adrian.
