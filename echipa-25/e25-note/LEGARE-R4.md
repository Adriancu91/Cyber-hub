# Legarea lui `note_r4` la OS (pentru sesiunea cyber-universe) și regulile R4 citite din cod (pentru Kronos)

*e25-note, 24 dec 2026, runda R4 (nota centrului de la 07:30). SIMULARE pe procesor / citire de cod: nimic pe placă.*
Programele citite: `examene/r4/program/noteaza.py`, `scurgeri.py`, `comun.py` din hub, commit `428d66cfd`
(SHA-256: `40a65aa7ebf11ca2…`, `c5d12ccf73aa093a…`, `e540631685533961…`). Vectorii sunt făcuți cu ele, neschimbate.

## Ce face
`note_r4/` = nota examenului R4 fără Python: `noteaza.py` întreg, `scurgeri.py` (din runda R5 și cu .parquet) și tot `comun.py`,
scrise de noi în Rust. Ieșirea e **identică la octet** cu programele Python: fișierul notei (`nota_r4.json`), fișierul
scurgerilor (`scurgeri_r4.json`), ce se scrie pe ecran, codul de ieșire, refuzurile (`REFUZ: …`, același text) și numele
excepțiilor. `no_std + alloc`, fără dependențe; `src/bin/note_r4.rs` (cu `std`) e doar pentru disc.

| Python (fișier:rând) | Rust |
|---|---|
| `noteaza.py:31` `wilson`, `:40` `credit`, `:46` `noteaza`, `:91` `main` | `noteaza::{wilson, credit, noteaza, principal}` |
| `scurgeri.py:47` `normal`, `:51` `amprente` | `text::{normal, amprente, amprente_unice}` (`lower` = `str.lower()` cu sigma finală) |
| `scurgeri.py:63` `data_publicarii`, `:71` `texte_examen`, `:156` `judeca` | `scurgeri::{texte_examen, judeca}` (+ `data` pentru datele ISO) |
| `scurgeri.py:92` `bucati_txt`, `:121` `bucati_jsonl`, `:141` `gaseste` | `text::{TaietorTxt, TaietorJsonl}`, `scurgeri::Cautare` |
| `scurgeri.py:207` `main` | `scurgeri::principal` |
| `comun.py:29` `normalizeaza` (NFC), `:54` `scrie_jsonl`, `:69` `alta_proba_e_c`, `:76` `clasifica`, `:120` `cheie_pereche`, `:129` `prompt_alegere`; `citeste_jsonl`, `sha256_*` | `comun::*`, `json::citeste_jsonl`, `sha256` |

## Cum se cheamă
- **Nota:** `noteaza::principal(&Intrari { manifest, itemi, excluse, raspunsuri, nume_raspunsuri })` — octeții lui
  `DEST/MANIFEST.json`, `DEST/itemi_r4.jsonl`, `scurgeri_r4.json`, `biti.jsonl` (`None` = lipsește) și `Path.name` al lui
  `--raspunsuri` (intră în nota.json la `_.raspunsuri`). Întoarce `RezNota { ecran, fisier, iesire }`: `fisier` se scrie la
  `--iesire`, `ecran` e același text (Python îl tipărește). `biti.jsonl`: un rând `{"id", "biti", "octeti"}` pentru
  fiecare rând din `itemi_r4.jsonl` — biții doar pe `raspuns`, cu `prompt` în față, tăiat din stânga dacă nu încape
  (regula e a lui Kronos; crate-ul doar verifică `octeti` = lungimea UTF-8 a răspunsului).
- **Scurgerile, simplu:** `scurgeri::principal(disc, antrenare, data_surse, caractere, ceas)` — `disc.citeste("itemi_r4.jsonl")`
  dă examenul, `disc.citeste(cale)` fiecare fișier de antrenare (cu calea dată); `ceas()` = secundele de la început (doar
  pentru rândul de pe ecran). Întoarce `RezScurgeri { ecran, fisier, iesire }`.
- **Scurgerile, pe fișiere mari (cum ar trebui în OS):** `texte_examen(&itemi)` → `amprente_examen` → `Cautare::nou`;
  pentru fiecare fișier: `TaietorTxt::nou(caractere)` (sau `TaietorJsonl`), `adauga(octeti, |b| cautare.bucata(b))` pe
  bucăți oricât de mici (proba `tests/bucati.rs`: tăiat la întâmplare = identic), `gata(…)`; la sfârșit
  `judeca(&itemi, &cautare.gasite, data::din_iso(data_surse)?)`. Rândul de ecran al fiecărui fișier:
  `"  {nume}: {citite/1e9:.2f} miliarde de caractere, {secunde:.0f} s"`.
- **.parquet (din runda R5, în crate):** `scurgeri::bucati_parquet(octeti, caractere, |b| cautare.bucata(&b))` face exact
  ce face `bucati_parquet` din Python: coloana `text`, grup cu grup de rânduri; la capătul unui grup, dacă s-au strâns
  ≥ `caractere` caractere (puncte de cod), se dau lipite cu `\n` și se golește; la sfârșit, restul. Fără suprapunere
  între bucăți. Cititorul e `src/parquet.rs` (copie a celui scris de `e25-pachete`, cu citirea pe grupuri adăugată, vezi
  `PROVENIENTA.md`); citește fișierul întreg din memorie (Python îl mapează în memorie): pentru fișierele de câțiva GB,
  OS-ul ar trebui să dea pe rând doar grupul de rânduri (pozițiile sunt în metadatele de la coadă). Excepțiile (măsurate la
  pyarrow 27.0.0): coada stricată → `ArrowInvalid` / `OSError`; fără coloana `text` → `IndexError`; altă coloană decât
  text (număr, octeți, structură, listă) cu rânduri → `TypeError`; în grup: întâi octeții UTF-8 stricați
  (`UnicodeDecodeError`), apoi valoarea lipsă (`TypeError`); stricat înăuntru → `OSError`.
- Programul: `note_r4 noteaza --dest D --raspunsuri biti.jsonl --excluse s.json --iesire nota.json` și
  `note_r4 scurgeri --dest D --antrenare a.txt b.jsonl … [--data-surse AAAA-LL-ZZ] [--caractere N] --iesire s.json`.
  Refuz / excepție → textul pe stderr, codul 1. Pe 20 MB de text: ~0,7 s (Python ~4,9 s), același fișier.

## Regulile, din cod (ce a confirmat crate-ul la octet)
**Nota** (`noteaza.py`): (1) `MANIFEST.json → desfacute → itemi_r4.jsonl → sha256` trebuie să fie suma lui `itemi_r4.jsonl`;
(2) scurgerile: `potriviri_ramase_in_ce_se_noteaza` lipsă sau ≠ 0 → refuz; (3) id dublu în răspunsuri → refuz; id-urile
din răspunsuri = cele din itemi (altfel refuz cu primele 5 lipsă / în plus, sortate); (4) pe fiecare rând, în ordine:
`int(octeti)` = octeții UTF-8 ai lui `raspuns`, apoi `float(biti)` finit și ≥ 0; (5) grupurile din `excluse` se sar;
(6) alegere: variantele unui grup sortate după numărul de după ultimul `-v`; exact 4 și exact una `corect`; credit
`1/k` dacă varianta corectă e printre cele k cu valoarea ≤ minim + 1e-12 (`acc_norm` pe biți/octet, `acc_brut` pe biți);
fiecare grup se adună și la partea lui, și la `R4-EN`; sansa 0,25; Wilson z = 1,96 pe `acc_norm`; rotunjiri la 4 zecimale;
`principala` din tabel (parte necunoscută → `KeyError`); (7) Bac: `bpb` = Σ biți / Σ octeți, rotunjit la 6 zecimale
(`null` dacă Σ octeți = 0); (8) ieșirea `json.dumps(…, ensure_ascii=False, indent=1, sort_keys=True)`, cu `_` = examen, suma,
`len(excluse)`, `ani_scosi` și `data_surse` copiate din scurgeri, numele fișierului de răspunsuri.
**Scurgerile** (`scurgeri.py`): textul unui grup = enunțul (din `prompt`, fără `Text: …\nÎntrebare: ` și fără
`\nRăspuns:`) + `\n` + fiecare variantă, sau `raspuns` la Bac; pasajul = ce e între `Text: ` și `\nÎntrebare: `.
Normalizare: ș/ț cu virgulă, `str.lower()`, `\s+` → un spațiu. Amprenta unei ferestre de 50 de caractere =
Σ (cod + 1)·1.000.003^(49−k) modulo 2^64. Motivele, în ordine: data publicării (examen → 1 iunie A, simulare → 1 martie A,
model → 1 octombrie A−1) ≤ data surselor; anul (partea `EN`/`BAC` + an) cu ≥ 2 grupuri găsite; o amprentă a textului
găsită; pasajul găsit ≥ 50 %. Fișierele .txt: bucăți de `caractere` caractere (implicit 10 milioane) cu ultimele 49 ale
bucății dinainte în față; .jsonl: valorile text de la primul nivel al fiecărui dicționar, lipite cu `\n`.

## Limitele crate-ului (se opresc cu „nesuportat”, nu ghicesc)
Întregi JSON peste 64 de biți; `id` / `grup` / `examen` care nu sunt texte (Python ar merge uneori mai departe);
surogate Unicode singure în .jsonl de antrenare; în .parquet: arhivările GZIP, LZO, BROTLI, LZ4, ZSTD, LZ4_RAW și codările
DELTA_LENGTH_BYTE_ARRAY, DELTA_BYTE_ARRAY (pyarrow le citește; cititorul nostru nu). Niciuna nu apare în fișierele scrise de
`construieste.py` / unealta Kronos.

## Verificarea
În `note_r4/`: `cargo test --release` (6 teste, ≈ 1 s): `tests/vectori.rs` — **460 din 460** de cazuri identice
(260 nota, 200 scurgeri; aproape jumătate refuzuri sau excepții); `tests/bucati.rs` — citirea pe bucăți; `tests/lower.rs` —
`str.lower()` / `normal()` pe 4.000 de texte; `tests/comun.rs` — NFC + `normalizeaza` pe 3.009 texte, `clasifica` /
`cheie_pereche` / `alta_proba_e_c` pe 3.000 de nume, `scrie_jsonl` pe 60 de liste. Vectorii se refac cu
`python3.12 -I vectori/fa_vectori_r4.py <hub>/examene vectori/r4.json`, `fa_vectori_lower.py`, `fa_vectori_comun.py`
(și numpy). Proba de mutație: nota + scurgeri **31 din 34** greșeli puse în crate prinse, comun **24 din 28**; cele 7 rămase
sunt echivalente (în `PREDICTIE.md`). Pe disc, programul și Python au dat fișiere identice (`cmp`) la o notă și o scurgere.
**Runda R5 (.parquet):** `tests/vectori.rs` citește și `vectori/r4_parquet_*.json` (240 de cazuri, `fa_vectori_parquet.py`,
pyarrow 27.0.0): în total **691 din 691** identici (236 cu .parquet), plus 9 cazuri cu o arhivare / codare necunoscută
oprite cu „nesuportat”, cum trebuie. O a doua probă, cu altă sămânță (3535, nesalvată în hub), tot identică. Mutații pe
partea nouă: **11 din 15** prinse, 4 echivalente (`PREDICTIE.md`). Pe disc: un .parquet de 8,3 MB (13,9 milioane de
caractere, 15 grupuri) → fișier și ecran identice cu Python, ~0,65 s (Python 3,8–5,5 s).

## De știut pentru Kronos (confirmarea regulilor; nu am reparat nimic)
1. **`potriviri_ramase_in_ce_se_noteaza` iese mereu 0 din `scurgeri.py`** (sigur, drumul urmărit de două ori: orice grup
   cu o amprentă găsită primește cel puțin motivul „enunț găsit”, deci e scos). Refuzul din `noteaza.py` prinde doar un
   fișier de scurgeri stricat sau scris de mână, nu o scurgere nescoasă; paza reală e ca `scurgeri.py` să fi rulat pe toate
   sursele (pre-înregistrarea §2.2).
2. **Din .jsonl se caută doar textele de la primul nivel al unui dicționar** (`{"a": "…"}`); textele din liste sau din
   dicționare puse unul în altul nu se caută (probabil fără efect azi: perechile scrise de `unelte/conversatie_chat.py` din
   depozitul Kronos, citite la commit `2501580`, au textele la primul nivel).
3. Normalizarea se face pe fiecare bucată de antrenare: o Σ chiar la începutul unei bucăți nu-și vede vecinul din bucata
   dinainte (σ / ς pot ieși altfel decât în textul întreg) — doar la granițele bucăților de 10 milioane de caractere.
4. Un examen numit chiar `R4-EN` s-ar număra de două ori la `R4-EN`; o parte care are și alegere, și biți ar păstra doar
   nota de biți. `construieste.py` nu scrie astfel de nume, deci azi nu se întâmplă.
5. Nicio nepotrivire între cod și `PREINREGISTRARE.md` §2 și §4 (datele, pragurile 50 de caractere / 50 % / 2 itemi,
   alegerea pe biți/octet, egalitatea împărțită, ghicitul 0,25, principala `acc_norm` pe R4-EN).
