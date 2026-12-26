# Rețeta „religie, limbă veche” — Biblia de la București (1688) v1 (tura a douăzeci și treia, 26 dec 2026)

Fișa raftului: `biblioteca/rafturi/religie-veche.md`. Unealta nouă: `biblioteca/unelte/biblia_veche/` (Rust, 5 teste).
**PREDARE → centru (rețetă fără descărcare):** totul e deja pe TUF; se rulează doar două programe peste ieșirea rețetei
`wikisource-ro` v1. **Raftul nu se predă lui Kronos înainte de Î51** (licența transcrierii din 1988) și de declararea „gata”.

## 1. Sursa și licența
- Intrarea: `tv/texte.jsonl` din `laborator-tuf/biblioteca/wikisource-ro-20261201/` (pasul 2 al rețetei `wikisource-ro`),
  SHA-256 `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368`, 12.689 de rânduri (MĂSURAT aici azi: la fel).
  Ea vine din arhiva `rowikisource-20261201-pages-articles-multistream.xml.bz2` (`485baae8…c93c`), deja pe TUF.
- Paginile: CC BY-SA 4.0 + GFDL. Opera: Biblia tipărită în 1688 (domeniu public). **Transcrierea: a ediției din 1988 —
  întrebarea Î51.** Mențiunea de ținut lângă date: „Text de la contribuitorii Wikisource în limba română
  (`ro.wikisource.org`), CC BY-SA 4.0; Biblia de la București (1688), după transcrierea din ediția tricentenară (1988), cum
  scrie pagina; fără rezumatele de capitol din 1914.”

## 2. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta asta)
```sh
W=<dosarul bibliotecii>/wikisource-ro-20261201          # are deja tv/texte.jsonl
D=<dosarul bibliotecii>/religie-veche-20261201; mkdir -p $D    # dosar nou, gol
sha256sum $W/tv/texte.jsonl                              # = c2590b58… (altfel oprire)
# 1. programele
(cd $H/biblioteca/unelte/biblia_veche && cargo test --release --offline)        # 5 teste verzi
(cd $H/biblioteca/unelte/curata_texte && cargo test --release --offline && sh tests/proba/ruleaza.sh)   # „proba trece”
BV=$H/biblioteca/unelte/biblia_veche/target/release/biblia_veche; CT=$H/biblioteca/unelte/curata_texte/target/release/curata_texte
P='Biblia(Biblia de la București)'
# 2. paginile Bibliei, fără pagina-cuprins, fără rezumatele de capitol și fără semnele [n.↟] (sub 1 s)
$BV --texte $W/tv/texte.jsonl --prefix "$P" --fara-titlu "$P" --fara-rezumate --iesire $D/b1
# 3. curățarea prin program (§1 + §2) și limba (sub 1 s)
$CT --texte $D/b1/texte.jsonl --limba-ro --iesire $D/raft
# 4. a doua trecere, ca dovadă că regulile sunt stabile (rezultatul se aruncă)
$BV --texte $D/b1/texte.jsonl --prefix "$P" --fara-rezumate --iesire $D/x1 && grep '"paragrafe": 0' $D/x1/numaratori.json
$CT --texte $D/raft/curat.jsonl --limba-ro --iesire $D/x2 && grep '"texte_schimbate": 0' $D/x2/numaratori.json
```
Memorie: sub 100 MB. Timp: sub 10 s (MĂSURAT aici: sub 1 s fiecare pas).

## 3. Cum se verifică (toate MĂSURATE aici, 26 dec, `texte_vechi` reconstruit din hub la `1cdc3e1fa`)
| fișier | SHA-256 | numere |
|---|---|---|
| `b1/texte.jsonl` | `aae1fd3cd15c6956fbb835203655fd96a4b4acfdc0e941c7a8e18a645607c24f` | 86 de rânduri |
| `b1/afara.tsv` | `930d98f354588c505d55faae773e97f3c6ea607abce3edae1784ec3d0a68e6ac` | `FARA_TITLU` 1, `REZUMAT_CAP` 75 |
| `b1/numaratori.json` | `a289582c96fe75ce0510a7d4d4693ed836cd166f49e4b3713c836dade1edb1ab` | alese 87 / 856.957 cuv.; `REZUMAT_CAP` 1.201 paragrafe / 10.685 cuv. (1.208 titluri `CAP`); `SAGETI` 244 în 4 texte; păstrate 86 / 846.081 |
| **`raft/curat.jsonl`** | **`3fc0ba7d68839900ee905b8b6898032b0a1c7367c19ae267cab7ed319edf3996`** | **86 de texte, 846.082 de cuvinte, 5.288.397 o.** |
| `raft/jurnal.jsonl` | `3327ba8a914479e612ca76e856fedc16592ad4b12c4cee31e2c84e331c2411cc` | 15 corecturi (rămâne pe TUF) |
| `raft/afara.tsv` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | gol (`ALTA_LIMBA` 0) |
| `raft/numaratori.json` | `93c0a688fe240edcd27973a7c7b5e49b31d89a9e63021d07265ff8fde6efb948` | 10 texte schimbate: `forma.spatii_capat` 14, `forma.lipite` 1 |
Altă sumă → oprire și scris centrului (nu se predă nimic). **În hub vin doar** cele două `numaratori.json` (`b1`, `raft`), în
`laborator-tuf/biblioteca/religie-veche-20261201/` — fără text, fără titluri.

## 4. Ce face fiecare regulă (pe larg în fișă, §2)
- **`FARA_TITLU`:** pagina-cuprins (lista cărților, nota „titlurile capitolelor au fost preluate din Biblia ortodoxă din 1914”,
  adresele surselor) — nu e text din 1688.
- **`REZUMAT_CAP`:** rândul de după `CAP <n>` care nu e verset, se termină ca o propoziție și are cel mult 300 de caractere
  — rezumatele editorilor (din 1914). Psalmii nu se ating (inscripțiile lor sunt din 1688).
- **`SAGETI`:** semnele de trimitere `[n.↟]` ale paginii (244), cu un spațiu de lângă ele.
- **`curatare` §1 + §2** (e25-note), fără `--lipeste`: aceleași reguli ca la `wikisource-ro`.
- **Neatinse, cu bună știință:** completările editorului între paranteze drepte („[la]”, „[nu]”; 40 de locuri, 47 de cuvinte,
  13 cărți) — întrebarea Î51 (2); ortografia transcrierii.
