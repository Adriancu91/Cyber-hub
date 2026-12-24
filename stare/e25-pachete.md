GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 12:27 (ora României) · a douăsprezecea sesiune (nota centrului 24 dec 11:16). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–11: pachetul, lanțul W2, `wiki_nou`, `bz2`, `xml_wiki`, `wikitext`, `a2`, `discutii`, `bpe` (vezi `README.md`, FORMAT.md §1–§30).
- **Runda a douăsprezecea, scrise de noi, biblioteca `no_std + alloc`, fără dependențe:**
  - (1) **`numara_pachet`** (`pachet_kronos::numara`): numărările „ce urmează după ultimele 1–4” din exact ferestrele văzute
    (`ferestre.bin` + `index.json` + bucăți, primii N pași), pe felii `MEMFELv1` ale lui e25-memoria (a / b = vederi). **Identic
    din prima** cu `numara` a lui Kronos (S229) pe 6 pachete făcute de unealta lui; feliile unite cu `numarari::uneste` = tabelul
    numărării în memorie, la octet (FORMAT.md §31, `tests/numara.rs`). Măsurat pe 14,15 M simboluri Wikipedia adevărate
    (`MASURA-NUMARA.md`): 0,5 µs pe poziție, 19–26 o. pe poziție pe disc, 58–595 MB RAM → pachetul întreg: **11–13 min pe un
    fir, 26–35 GB de felii**; unirea (a lor) ține tabelul în RAM.
  - (2) **`RULARE-TUF.md`**: `wiki_nou` + `discutii` + `masura_fire` pe arhiva de pe TUF, comenzile rulate aici pe bucăți mici;
    în hub doar manifestele. Ca să nu mai trebuiască Python acolo: **`w2_id_titlu`** cu cititorul nostru de Parquet
    (`pachet_kronos::parquet`, Thrift compact + Snappy): lista id⇥titlu W2 **identică la octet cu pyarrow** din prima
    (442.389 de rânduri, `e8d226b4…`; FORMAT.md §32, `tests/parquet.rs`); `wiki_nou` merge acum și fără `--w2-curat`.
  - (3) **`masura_fire`** (DISCUTII.md §7): pe proba de 5 fluxuri, 60 / 86 de fire cu un răspuns de peste 20 de cuvinte
    (47 până în 2022), 48.931 de simboluri (`discutii_masura_5fluxuri.json`).
- `cargo test --release`: 108 verzi + 4 doar la cerere. `PREDICTIE.md` scrisă înainte de fiecare probă, rezultatele dedesubt.

PREDARE → kronos: `numara_pachet` — tabelul memoriei numărate din tot pachetul, fără Python (FORMAT.md §31; verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test --release --test numara`); de știut: marginea S229 (p < 13 nenumărate, `--margine-s229`) și netezirea de la nivelul 0 diferită de `numarari`.
PREDARE → laborator-tuf: `RULARE-TUF.md` (o pagină: comenzi, ce iese, ce rămâne pe TUF, ce urcă); verificare: `cargo test --release --offline --test parquet --test wiki_nou --test discutii --test masura_fire`.
PREDARE → e25-memoria: feliile lui `numara_pachet` intră neschimbate în `uneste` (a / b în vederi; N = vederi).

## Ce urmează
- Nimic deschis din runda 12. Dacă centrul vrea: `numara_pachet` pe pachetul adevărat S225 (unde e șirul) și unirea pe felii (e25-memoria).
- Neportat și notat: C1, C4, tipul „personaj”, `construieste_examen`.

## Blocaje
- Aștept centrul: Î3, Î4, Î8, Î16 (la Kronos), confirmările lui Kronos la Î6 / Î9, Î18, Î20, alegerea la Î14 (a / b); Î11 la Adrian; intrarea `discutii` / Wikipedia nouă în antrenare e hotărârea lui Adrian.
