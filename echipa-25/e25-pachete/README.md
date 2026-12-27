# e25-pachete — pachetul de antrenare Kronos fără Python și fără Windows

- `FORMAT.md` — formatul pachetului, câmp cu câmp, scris din cod, cu întrebările (§7).
- `pachet_kronos/` — crate Rust (`no_std + alloc`, fără dependențe): trage ferestrele exact ca unealta lui Kronos, scrie și
  citește `ferestre.bin` (KFE1 v1), scrie `FORMAT.md`, scrie și verifică `SHA256SUMS` (SHA-256 al nostru), codează textul în simboluri cu tokenizerul W2 (`tokenizer::Tokenizer`).
  Din pașii 6–8: scrie șirul pe bucăți (`bucati`), pachetul întreg cu `reteta.json` (`reteta::pachet_os`) și pachetul S219
  pe șirul unic W2 + conversație (`s219`), cu generatorul lui Python (`pyrandom`) și JSON-ul scris ca Python (`pyjson`).
  Verificare: `cd pachet_kronos && cargo test` (59 de teste, unul doar cu `--include-ignored`; proba de aur în `tests/aur.rs` și `tests/pachet_intreg.rs`
  — text → pachet întreg —, tokenizerul în `tests/tokenizer.rs`, Python în `tests/python.rs`; testele citesc și
  `integrare/kronos/vectori/` din hub).
- `proba/` — programele Python care au scos datele de aur din PyTorch 2.14.1+cpu și din unealta `unelte/pachet_os.py`:
  `python3 -I valori_generator.py`, `python3 -I proba_aur.py <clona cyberspace> <dosar gol>` (cer `pip install torch==2.14.1 numpy`
  de la indexul CPU al PyTorch); `python3.12 -I tabel_unicode.py`, `python3.12 -I valori_tokenizer.py <clona cyberspace> <hub>`;
  `python3.12 -I valori_python.py` (doar biblioteca standard), `python3.12 -I proba_aur_2.py <clona cyberspace> <hub>
  <dosar gol>` (cu torch; rulează uneltele pe o copie a clonei).
- `LANT-DATE.md` (runda a treia) — inventarul lanțului din fața pachetului: de la sursa publică brută la șirul de simboluri,
  unealtă cu unealtă, cu rândurile, ce e determinist și ce nu, întrebările Î9–Î12. Prima verigă (curățarea textului brut,
  `unelte/curata_date_ws.py`) e portată: `pachet_kronos::curatare`, cu proba în `tests/curatare.rs` (`proba/proba_aur_3.py`,
  `proba/valori_curatare.py`, `proba/tabel_curatare.py`; cer pyarrow==25.0.1 și fișierul Wikipedia, vezi `PROVENIENTA.md`).
- Runda a patra: veriga 4 (textul cu numere, `unelte/numere_ws.py`) → `pachet_kronos::numere`, proba în `tests/numere.rs`
  (`tests/aur/valori_numere.py`; cazul de 260 MB cu `cargo test --release --test numere -- --include-ignored`); veriga 5
  (amestecul W2, `scrie_amestecul`) → `pachet_kronos::amestec`, proba în `tests/amestec.rs` (`tests/aur/proba_aur_4.py`).
  Veriga 3 (pregătirea TinyStories, `module/date_tinystories.py`) → `pachet_kronos::tinystories`, proba în
  `tests/tinystories.rs` (`tests/aur/proba_aur_5.py`, pe text de umplutură). Restul verigii 2 (perechile OPUS, codul din The
  Stack) → `curatare::perechi`, `curatare::curata_cod`, proba în `tests/curatare_r4.rs` (`tests/aur/proba_aur_6.py`, cere
  pyarrow 25.0.1). Veriga 7 (amestecul → simboluri, numele din cache, SHA-1) → `pachet_kronos::simboluri`, proba în
  `tests/simboluri.rs` (`tests/aur/valori_simboluri.py`). Veriga 6 (antrenarea tokenizerului) e doar măsurată
  (`proba/ordine_set_bpe.py`, Î14). Veriga 9 (harta surselor) → `pachet_kronos::harta`, proba în `tests/harta.rs`
  (`tests/aur/proba_aur_7.py`, cere numpy 2.5.2). Celelalte probe cer doar biblioteca standard a lui Python 3.12.
- Runda a cincea: motorul de expresii regulate `pachet_kronos::rex` (ca `re` din Python 3.12, pe subsetul folosit de
  lanțul conversației), cu inventarul tiparelor în `inventar_re.json` (`proba/inventar_re.py`) și proba în `tests/rex.rs`
  (`proba/valori_rex.py`, doar biblioteca standard; 216 tipare × 835 de texte); FORMAT.md §22.
- Rundele a șasea și a șaptea: conversația C2 — `pachet_kronos::wiki` (filtrul articolelor), `ortografie`, `fapte`
  (faptele și pasul `perechi` cu `Random(1126)`); probele în `tests/wiki.rs`, `tests/wiki2.rs`, `tests/ortografie.rs`,
  `tests/fapte.rs` (`proba/valori_wiki*.py`, `valori_ortografie.py`, `valori_fapte.py`); FORMAT.md §23–§24.
- Runda a opta: conversația C3 fără examene — `pachet_kronos::formulari` (șabloanele S124 / S127, generatoarele cu
  `Random(1131)`, filtrele de scurgeri pe mulțimi date, amestecul `formulari4` / `formulari3`); proba în `tests/formulari.rs`
  (`proba/valori_formulari.py`, `proba/tabel_formulari.py`, doar biblioteca standard + tokenizerul public); FORMAT.md §25.
- Runda a noua: `antrenare_info.json` al lui C3 (`formulari::antrenare_info`, cu verificarea finală; FORMAT.md §26,
  `proba/valori_formulari_info.py`); **`WIKI-NOU.md`** — drumul Wikipediei noi, cu `pachet_kronos::wiki_nou` și programul
  `cargo run --release --bin wiki_nou` (FORMAT.md §27; proba în `tests/wiki_nou.rs`, `proba/bucata_wiki_nou.py`,
  `proba/valori_wiki_nou.py`, `proba/masura_wiki_nou.py`); **`FERESTRE-NOI.md`** — nota pentru a doua noapte pe ferestre
  noi (`tests/ferestre_noi.rs`).
- Runda a zecea: **bz2** (`pachet_kronos::bz2`, `tests/bz2.rs`, vectorii din `proba/vectori_bz2.sh`), **cititorul XML**
  (`pachet_kronos::xml_wiki`, `tests/xml_wiki.rs`, aurul din `proba/valori_xml_wiki.py`), **desfacerea wikitext-ului**
  (`pachet_kronos::wikitext`, regulile în **`WIKITEXT.md`**, `tests/wikitext.rs`, măsura stilului `proba/masura_stil_w2.py`)
  și capătul: programele `desface` (arhivă → `articole.jsonl`) și `wiki_nou --arhiva` (arhivă → bucată + manifest,
  `tests/capat.rs`; WIKI-NOU.md §7).
- Runda a unsprezecea: **a doua noapte fără Windows** — `pachet_kronos::a2` (`reordoneaza` + `verifica`, ca
  `unelte/pachet_os_a2.py`; cititorul KGR1 `pachet_kronos::kgr`; programul `cargo run --release --bin a2`; proba în
  `tests/a2.rs`, datele din `proba/valori_a2.py`; FORMAT.md §28) și **conversația din paginile de discuții**
  (`pachet_kronos::discutii`, programul `discutii`, regulile în **`DISCUTII.md`**, `tests/discutii.rs`,
  `proba/aduce_discutii.sh`, `proba/verifica_discutii.py`; FORMAT.md §29); **Î14 în Rust** — antrenarea tokenizerului
  în ambele variante reproductibile (`pachet_kronos::bpe`, `tests/bpe.rs`, `proba/valori_bpe.py`; FORMAT.md §30).
- `PREDICTIE.md`, `PROVENIENTA.md`.

Folosire din Rust (ce ar face OS-ul):
```rust
let p = pachet_kronos::Parametri { samanta: 1163, pasi: 16_296, adunare: 2, lot: 12, context: 512, k: 4 };
let t = pachet_kronos::Tragere::PeGrupe { grupe /* din harta_surse_w2.json */, ponderi /* tragere::citeste_amestec */ };
let fis = pachet_kronos::fisiere_pachet(&p, &t, pachet_kronos::Randuri::Windows)?; // FORMAT.md, ferestre.bin
// tot lanțul, ca uneltele (exemplul complet: pachet_kronos/tests/pachet_intreg.rs)
let simboluri = tok.codifica(text);
let (bucati, index) = pachet_kronos::bucati::scrie_sir(&simboluri, Tip::Int16, 50_000_000, &metadate, Randuri::Windows)?;
let pachet = pachet_kronos::reteta::pachet_os(&intrare /* rezultat.json, harta, referințe */, Randuri::Windows)?;
```
- Runda a douăsprezecea: **`numara_pachet`** (`pachet_kronos::numara`) — tabelul memoriei numărate (S229) direct din
  pachet, pe felii `MEMFELv1` pentru `numarari::uneste` (FORMAT.md §31, `tests/numara.rs`, `MASURA-NUMARA.md`);
  **`w2_id_titlu`** (`pachet_kronos::parquet`, cititorul nostru de Parquet; FORMAT.md §32, `tests/parquet.rs`);
  **`RULARE-TUF.md`** (`wiki_nou` + `discutii` pe arhiva de pe TUF); **`masura_fire`** (DISCUTII.md §7, `tests/masura_fire.rs`).
- Runda a treisprezecea: **`numara_pachet --taiat <regula>`** — tabelul tăiat `MEMNUMv2` direct din pachet, pe intervale ale
  ultimului simbol, fără felii, cu RAM ales (`pachet_kronos::numara_taiat`, FORMAT.md §33, `tests/numara_taiat.rs`, măsura în
  `MASURA-NUMARA.md`); **`verifica_noapte <dosar>`** — e bun pachetul de pus pe stick pentru o noapte (cod 0 / 1;
  `pachet_kronos::noapte`, FORMAT.md §34, `tests/noapte.rs`).
  Și veriga **C4** a conversației (`pachet_kronos::c4`, programul `c4`; identic cu `unelte/s217_conversatie_pas.py`, LANT-DATE §10).
- Runda a paisprezecea: **`aduna_pachet`** (pachetul unei nopți din dosarul vechi + cele 3 fișiere noi ale lui Kronos, la octet,
  verificat înainte și după copiere, fără să scrie peste ceva; FORMAT.md §37, `tests/aduna.rs`); **cititorul Parquet întregit**
  cu DELTA_LENGTH_BYTE_ARRAY / DELTA_BYTE_ARRAY, GZIP (`inflate`, Flate-ul lui e25-note + gzip) și **ZSTD scris de noi**
  (`zstd`, RFC 8878), probat și pe FineWeb-2 adevărat (FORMAT.md §38, `tests/parquet.rs`, `tests/zstd.rs`); **`verifica_noapte`
  adus la zi** după `VERIFICA-NOAPTE.md` (`--start`, `--ferestre`, `--pasi`, vocabularul plăcii, comanda citită ca OS-ul, faza pe
  bucăți, atenționările; FORMAT.md §34).
- Runda a cincisprezecea (cititoarele bibliotecii): **`categorii`** + **`raft`** — categoriile fiecărui articol (scrise și puse
  sigur de formate), arborele categoriilor și potrivirea „categorie → raft” (`pachet_kronos::categorii`, `pachet_kronos::raft`,
  **`CATEGORII.md`**, `tests/categorii.rs`, exemplul `biblioteca/potrivire_exemplu.tsv`); **`texte_vechi`** — textele
  bibliotecii libere de texte vechi, cu paginile scanate corectate, fără autorii încă sub drepturi (`pachet_kronos::texte_vechi`,
  **`TEXTE-VECHI.md`**, `tests/texte_vechi.rs`); **`proverbe`** și **`dictionar`** (doar definițiile scrise, fără intrările de
  formă; `pachet_kronos::proverbe`, `pachet_kronos::dictionar`, **`PROVERBE-DICTIONAR.md`**, `tests/proverbe_dictionar.rs`);
  `RULARE-TUF.md` §B. Toate patru rulate pe arhivele întregi din 1 dec 2026.

- Runda a șaisprezecea: **`anonimizeaza`** — numele de utilizator scoase din firele de discuții pornind de la arhivă (vorbitorii
  din semnături), cu fraza pusă la loc fără nume și fără `[utilizator]`; unde nu se poate, `[NUME]` și semnul `NUME`
  (`pachet_kronos::anonim`, **`ANONIM.md`**, `tests/anonim.rs`); **`discutii --spatiu 1`** — discuțiile articolelor cu regulile
  din `biblioteca/retete/discutii-articole/RETETA.md` §3 (`DISCUTII.md` §8, `tests/discutii_articole.rs`); **`texte_vechi`
  cu regula celor 70 de ani** — anii morții și ai publicării din tabelul public al categoriilor sitului, verdictul „intră / nu
  intră / neclar” (`pachet_kronos::drepturi`, `TEXTE-VECHI.md` §5, `tests/drepturi.rs`); **`raft`** cu `AFARA-automat` (pe
  niciun raft) și `SEMN-in-viata` în a patra coloană (`tests/categorii.rs`); `RULARE-TUF.md` §C.
- Runda a șaptesprezecea: **desfacerea plină** — `pachet_kronos::plin` (tabelele `{| |}` în rânduri de text cu celulele
  despărțite de ` | `, `rowspan` umplut, coloanele de imagini scoase; ~60 de șabloane de valori desfăcute după regulile
  noastre; șabloanele necunoscute din fraze → `[…]`, numărate; `SCHELET` pentru articolele rămase fără text), cu
  `desface --plin` și `wiki_nou --plin`; `desface` de azi (forma W2) neschimbat la octet. Măsura pe arhiva întreagă și
  proba pe 30 de articole: **`TABELE-SABLOANE.md`** (programul `masura_sabloane`, `examples/proba30.rs`, `tests/plin.rs`).
- Runda 18: **`verdicte_ramase`** (ce texte citite au rămas la octet aceleași după `--plin`, după id, doar cu amprente;
  `pachet_kronos::verdicte`), **`goluri_tipare`** (câte texte mai au goluri, pe tipare date din fișier), **`pricini_goluri`**
  (de ce rămâne fiecare `[…]`: felul paginii „Format:” a șablonului); Natura 2000 după `--plin` și foaia pentru Kronos:
  **`RAMASE.md`**, **`PENTRU-KRONOS-PLIN.md`**, `tests/ramase.rs`, `RULARE-TUF.md` §E; numerele în `ramase_20261201.json` și
  `pricini_goluri_20261201.json`.
- Runda 18, partea a doua (nota 01:44): **`fraze_noi`** (doar frazele noi / schimbate, cu o frază de context, + rândul de
  rezumat și economia de cuvinte; `pachet_kronos::fraze`, `tests/fraze.rs`), **`proverbe --plin`** (`tests/proverbe_dictionar.rs`)
  și **`proba_w2`** (40 de felii trase din textul W2 curățat, direct din parquet; `pachet_kronos::proba_felii`,
  `tests/proba_w2.rs`): `RAMASE.md` §5–§7, `RULARE-TUF.md` §F, numerele în `ramase_fraze_20261201.json`.
- Runda 18, formulele (nota 03:41): **`--formule gol|latex`** la `desface --plin` / `wiki_nou --plin` (`<math>`, `<chem>`:
  (a) `[…]`, implicit, sau (b) sursa LaTeX între `\(` … `\)` / `\[` … `\]`; `plin v2`), programul `formule_masura`, `tests/formule.rs`:
  **`FORMULE.md`** (66.465 de formule în 3.770 de articole; numerele în `formule_20261201.json`).
- Nota 07:12: **`proba_w2 --octeti-invatati N`** doar din textul văzut de Kronos (N = 522.949.142): N trebuie să cadă exact
  pe un text (altfel refuz), `--octeti-doriti` verificat cu `amestec::inceputul`, `--scrie-invatat` (bucata însăși);
  `Taietura` în `pachet_kronos::proba_felii`, `tests/proba_w2.rs` (8): `RAMASE.md` §8, `RULARE-TUF.md` §H, numerele în
  `invatat_w2_20231101.json` (200.326 de texte, SHA-256 `d37b44ee…`).
- Nota 09:47 (Adrian: pachetele noi cu textul reparat): **`w2_plin`** — bucata `wikipedia_ro` a unui pachet nou cu
  **aceleași articole ca W2** (după id, în ordinea W2, împărțirea antrenare / validare ca în W2), textul desfăcut din nou
  (`desface --plin`, sau fără, pentru brațul de control); `--buget texte|octeti`, `--lipsa veche|scoate`, `--tokenizer`;
  `tests/w2_plin.rs` (5): **`PENTRU-KRONOS-PLIN.md`** §2, `RULARE-TUF.md` §I, numerele în `w2_plin_20261201.json`.
- Nota 10:06 (stricăciunile noi ale `--plin`, Laboratorul M-57): **`plin v3`** — `langx` fără „în” dublat, `sort` cu text
  gol, `Flag` cu `name=`, coloanele goale (steag, stemă, semne) scoase și sub rânduri de titlu / cap; programul
  **`semne_stricaciuni`** (`pachet_kronos::semne`: dublări, „în în”, celule goale, `[…]`); `tests/plin.rs` (`v3_*`, 7 noi):
  **`SEMNE.md`**, `PENTRU-KRONOS-PLIN.md` §0, `RULARE-TUF.md` §J, numerele în `semne_plin_v3_20261201.json`.
- Nota 11:55 (lista cititorilor M-61, `laborator-tuf/biblioteca/stricat-m57.md`): **`plin v4`** — celulele doar cu
  `&nbsp;` / spații / apostrofuri goale (și un șablon singur înaintea barei = atribut), rândul „rowspan singur” nescris de
  două ori, capul pe mai multe rânduri unit într-unul, tabelele de așezare (stemă, liste pe coloane) ca text, `, ` între
  elementele unei celule (`<br>`, listă), `{{ill|…{{!}}Text}}`, șabloanele de culoare a textului, celulele `colspan` peste
  coloane goale păstrate fără să le umple; `tests/plin.rs` (`v4_*`, 11 noi): **`SEMNE.md` §5** (verdictele pe exemplele
  cititorilor), `PENTRU-KRONOS-PLIN.md` §0 + §4 (trei brațe W2 · A′ · B la același buget de octeți), `RULARE-TUF.md` §K,
  numerele în `semne_plin_v4_20261201.json` și (brațul B din nou, ambele bugete) `w2_plin_v4_20261201.json`. Unealta de lucru `examples/plin_un.rs` (un articol pe intrare → textul plin).
- **Nota 13:03 (cererea bibliotecii, Î45 c) — `desface --plin --cod pastrat`** (`COD.md`): `<syntaxhighlight>` / `<source>` /
  `<pre>` și parametrul `code=` al șabloanelor rămân literă cu literă, între ``` (bloc, cu limba) sau ` (în rând); `<code>` între `;
  fără opțiune ieșirea e la octet v4. Wikimanuale: 47 de articole schimbate, 2.251 de bucăți de cod, `[…]` 3.984 → 3.574, cartea
  de LaTeX 32 / 32. `tests/cod.rs` (9), `RULARE-TUF.md` §L.
- **Nota 17:17 — `plin v5`** (`SEMNE.md` §6): șabloanele-piesă de tabel (`{{s-start}}` … `{{s-end}}`, `Casetă succesiune`,
  tabelul comunelor franceze, medaliile) puse la loc cu parametrii lor (`src/plin_piese.rs`: `{{{x|y}}}`, `#if`, `#ifeq`,
  `#switch`; datele în `src/plin_date.rs`, scrise de `proba/plin_date.py`), apoi desfăcute ca tabele; `{{flagicon}}` singur în
  celulă → numele țării (doar dacă nu e deja în rând); `{{Drapel}}` → numele; rândurile `|-` / `|}` singure scoase. Arhiva:
  7.710 articole schimbate (1,40 %), marcaj în text 151.097 → 90 de rânduri, `[…]` +0,006 %; `desface --plin` → `8fb5e950…`.
  `tests/plin.rs` (`v5_*`, 10 noi), `RULARE-TUF.md` §M (v4 → v5 doar cu frazele schimbate), `PENTRU-KRONOS-PLIN.md` §6 (workstation).
- **Nota 19:41 — `fraze_noi` v2** (`RAMASE.md` §9): frazele în care doar s-a pus o valoare (≤ 10 cuvinte, în locul unui gol
  tăcut sau al unui `[…]`) ori s-a schimbat albul nu se mai citesc; merg în `<felie>.valori.tsv` (valoarea + 5 cuvinte de o
  parte și de alta, semnele `dublat` / `marcaj` / `fara_litere` / `gol_marcat` / `inlocuit`). MĂSURAT aici: articolele din
  afara W2 38,6 % → **18,6 %** de citit (88,6 % din rest = rânduri de tabel noi); felii W2 învățate 43,2 % → 35,1 %. Cifrele
  de 104–107 % ale Laboratorului nu vin din desfacere (`c76ae37` = azi, la octet): sumarul are acum
  `procent_fraze_vechi_regasite_intocmai` ca să se vadă. `tests/fraze.rs` (12; 5 noi), `RULARE-TUF.md` §N, `fraze_v2_20261201.json`.
- **Nota 22:01 — `plin v6` + `discutii --desfacere plin`** (`SEMNE.md` §7, `DISCUTII.md` §9): v5 **nu** atinge dublarea
  din eșantion (18 din 20 de „dublări” sunt în sursă). v6 (`src/plin_repetari.rs`): elementul repetat dintr-o enumerare,
  bucata lipită de ea însăși, categoria scrisă de două ori — doar copii exacte, cu praguri strânse după ce am citit
  exemplele de pe arhivă; plus capul întins peste ≥ 3 coloane scris o dată, `{{fb}}` / `{{FlagIOC}}` → țara, `nowrap|`,
  `{{s|2}}`, `{{nobreak}}`. Arhiva: 6.487 articole schimbate (1,18 %), `[…]` −7,39 %; 19 din 20 de dublări din listă și 25 din
  47 de articole atinse; `desface --plin` → `7836acbd…`. `discutii --desfacere plin --formule latex --cod pastrat`: 9.230 / 9.230
  de fire cu id-urile de pe 24 dec, 2.131 cu alt text. `tests/plin.rs` (`v6_*`, 11 noi), `tests/discutii.rs` (+1),
  `RULARE-TUF.md` §O, `PENTRU-KRONOS-PLIN.md` §0 (B din versiunea care trece măsura), `semne_plin_v6_20261201.json`.
- **Nota 01:04 (26 dec) — `plin v7`** (`SEMNE.md` §8): din lista „altele” (M-68, 38 de rânduri): categoriile de urmărire în
  engleză scoase (`Articles with hCards` …, 620 de legături), capul `{{AchievementTable}}` pus (528 de tabele), entitățile HTML
  cu nume (`&nu;` → ν), `{{AFI|cod|transcriere|lang}}` → transcrierea, `{{TBA}}`, golul `[…]` care închidea legături (`]` rămas: 1.061 → 72); 14 rânduri reparate, 7 SURSA; arhiva: 3.653
  articole schimbate, `desface --plin` → `9e32259c…`. `tests/plin.rs` (`v7_*`, 6 noi), `RULARE-TUF.md` §P,
  `PENTRU-KRONOS-PLIN.md` §0, `semne_plin_v7_20261201.json`; §8.4: golurile din Wikidata (`{{dbio}}` 71.369, `{{este}}` 31.582).
- **Nota 08:40 (26 dec) — `plin v8`, regresia habitatelor** (`SEMNE.md` §9): v6 scotea al doilea habitat cu același nume
  din 340 de liste Natura 2000 (copii identice în sursă: două habitate diferite, același nume românesc). Regula 3 scoasă, regula 2
  nu mai trece peste „, ”; liste mai scurte decât în v5: **0**; 531 de articole schimbate (doar text adăugat), `desface --plin` →
  `eb942e37…`. `tests/plin.rs` (`v8_*`), `examples/habitate.rs`, `RULARE-TUF.md` §Q, `semne_plin_v8_20261201.json`.
- **Nota 07:07 (26 dec), punctele 1–2 — `plin v9`** (`SEMNE.md` §10): `{{dbio}}` scris din categoriile paginii (41.426) sau scos cu
  paranteza lui când lipsesc date (29.770; 24.843 cu paranteza), `{{este}}` → „este” / „a fost” (31.582 / 7.740), toate categoriile
  ascunse scoase (3.300 de categorii, 49.446 de legături); `[…]` 846.625 → 743.855; `desface --plin` → `84892f80…`. `src/plin_bio.rs`,
  `src/plin_ascunse.rs` (din `proba/categorii_ascunse.py`), `tests/plin.rs` (`v9_*`), `RULARE-TUF.md` §R, `semne_plin_v9_20261201.json`.
- **Nota 07:07 (26 dec), punctul 4 — `plin v10`, Î50 (i) de la bibliotecă** (`SEMNE.md` §11), pas separat: `[adresă]` fără etichetă →
  adresa (24.751 în articole; spre pagina / contribuțiile unui utilizator → `[NUME]`, 85 + 66 în discuții), `mw` / `wmf` / `voy` nu
  mai sunt limbi, `{{f}}` / `{{tl}}` → `{{X}}`, `{{ill2|A|…}}` → `A`; desfacerea veche la octet; discuții: 1.576 / 9.230 fire cu alt
  text, `[…]` 4.078 → 1.966; `desface --plin` → `b268fe62…`. `examples/masura_v10.rs`, `tests/plin.rs` (`v10_*`), `RULARE-TUF.md` §S,
  `semne_plin_v10_20261201.json`.
- **Nota 12:50 (26 dec) — testul `w2_plin` care pica pe Windows (S247):** cauza e în test, nu în program. Două teste scriau în
  același dosar temporar (`w2_plin_ies_veche_<proces>`). Reprodus pe Linux: 19 căderi exact ca la Kronos, din 300 de rulări.
  Reparat cu o pază care oprește orice nume temporar dat de două ori, la fel pe orice sistem. v4 + fișierul nou: 237 trec.
  Detalii: `TEST-WINDOWS.md`.
- **Nota 08:40 (26 dec), pasul 2 — `plin v11`, cele 47 de texte neatinse de v7 (M-70)** (`SEMNE.md` §12): tabelele de traseu
  (fără cap și în sursă): pictograma mică cu text → textul („Ieșire 18 - …”, „Intersecție”), cu paze (sigle, engleză, cuvânt deja
  în celulă, cap, `rowspan`); în tabelele fără cap, celulele goale din față nescrise și rândurile repetate scoase; coloana goală
  scoasă și din capul scris cu `|`; `p.<ref/>.` → `p.`; `{{nbsp}}` → spațiu. 15 din cele 47 schimbate, 11 `SURSA`; arhiva: 4.166
  articole, rânduri cu „ | ” în față 25.531 → 16.768, 0 dublări noi; `desface --plin` → `cb0dba6a…`; desfacerea veche la octet.
  `examples/masura_v11.rs`, `tests/plin.rs` (`v11_*`), `RULARE-TUF.md` §T, `semne_plin_v11_20261201.json`.
- **Nota 08:40 (26 dec), pasul 2, partea a doua — `plin v12`, cele 14 texte necercetate din M-70** (`SEMNE.md` §13): `<br>` din
  textul obișnuit → spațiu (Faraoani); semnul de notă `<sup>1</sup>` lipit de un nume scos, exponenții păstrați (Nemzeti
  Bajnokság II); rândul doar cu o imagine din mijlocul unui paragraf scos (Royal Rumble). 3 reparate, 9 `SURSA`, Roderick Strong
  nereparat (după `)` poate fi exponent), 3 nelămurite; arhiva: 1.763 articole, `desface --plin` → `3e86b1ca…`; desfacerea veche
  la octet. `src/plin_v12.rs`, `examples/masura_v12.rs`, `tests/plin.rs` (`v12_*`), `RULARE-TUF.md` §U, `semne_plin_v12_20261201.json`.
- **`plin v13` — șabloanele-țară cu cod** (`SEMNE.md` §14; §13.1 d): `{{FRA}}`, `{{SWE}}`, `{{ROU}}` … fără parametri → numele
  afișat de pagina lor („Franța”), din tabelul de 392 de coduri scos din cele 596 de pagini „Format:” cu 3 majuscule ale arhivei
  (`proba/sabloane_tara.py` → `src/plin_tari_cod.rs`); paza „alături” (`{{RUS}} [[Rusia]]` → o dată). Arhiva: 2.785 articole,
  `[…]` 740.941 → 666.486, 6 dublări noi (toate așa și pe pagină); `desface --plin` → `dd4591cf…`; desfacerea veche la octet.
  `examples/masura_v13.rs`, `tests/plin.rs` (`v13_*`), `RULARE-TUF.md` §V, `semne_plin_v13_20261201.json`.
- **`plin v14` — conținutul ascuns** (`SEMNE.md` §15; §14.4): etichetele cu `display:none` / `visibility:hidden` (cheile de
  sortare din tabele, resturile uneltei de traducere, semnele puse doar pentru aliniere) scoase cu tot conținutul, cu
  imbricare; neînchise pe rând = neatinse. Arhiva: 203 articole, 5.073 etichete, dublări 71.474 → 71.469, 13 celule goale ca pe
  pagină; `desface --plin` → `88fe45a8…`. `src/plin_v14.rs`, `examples/masura_v14.rs`, `tests/plin.rs` (`v14_*`),
  `RULARE-TUF.md` §W, `semne_plin_v14_20261201.json`.
- **`plin v15` — listele planetelor minore** (`SEMNE.md` §16; §14.4): `{{…/header1}}` / `{{…/Helper}}` ca piese de tabel (doar
  partea de tabel din paginile arhivei, `proba/plin_date.py`), etichetele `<noinclude>` / `<onlyinclude>` scoase înaintea
  șabloanelor, paza paginilor-index (`main=yes`). Arhiva: 1.266 articole, rânduri cu `||` 121.231 → 5.375; `desface --plin` →
  `d472a956…`; desfacerea veche la octet. `src/plin_v15.rs`, `tests/plin.rs` (`v15_*`), `RULARE-TUF.md` §X,
  `semne_plin_v15_20261201.json`.
- **`plin v16` — tabelele de episoade** (`SEMNE.md` §17; §16.4): `{{Episode list}}` scris ca rând de tabel (celulele în ordinea
  șablonului, rezumatul pe rând separat), `{{Episode table}}` ca tabel cu capul din „Modul:Tabel de episoade”, `<includeonly>` scos
  cu tot conținutul, `{{Start date}}`, `{{StoryTeleplay}}`, crucile, `{{Episode cast}}`. Arhiva: 657 articole, 11.586 de rânduri de
  episod în 375 de articole, `[…]` −7.104; `desface --plin` → `30f6ba9f…`; desfacerea veche și discuțiile la octet.
  `src/plin_v16.rs`, `examples/masura_v16.rs`, `tests/plin.rs` (`v16_*`), `RULARE-TUF.md` §Y, `semne_plin_v16_20261201.json`.
- **`plin v17` — rândurile cu `||` rămase** (`SEMNE.md` §18; §17.4): acoladele fără pereche din sursă ca litere (tabelul din jur
  se vede; celula ruptă arată ce arată pagina), 9 piese noi (`Tabel cast`, `Awards table`, `Fb cl header` …), tabelele neînchise
  închise după ultimul rând, paza textului și întoarcerea la v16. Arhiva: 499 articole, rânduri cu `||` 4.982 → 1.194; `desface
  --plin` → `46b8e285…`; desfacerea veche la octet; 15 fire de discuție schimbate. `src/plin_v17.rs`, `examples/masura_v17.rs`,
  `examples/bare_pricini.rs`, `tests/plin.rs` (`v17_*`), `RULARE-TUF.md` §Z, `semne_plin_v17_20261201.json`.
