# Rețeta „Wikisource RO — literatura veche” v1 (tura a nouăsprezecea, 25 dec 2026)

Fișa raftului: `biblioteca/rafturi/wikisource-ro.md` §7. Unealta nouă: `biblioteca/unelte/curata_texte/` (Rust; 3 teste
+ proba de la capăt la capăt pe texte inventate, `tests/proba/ruleaza.sh`). Ea nu are reguli de curățare proprii: cheamă
crate-ul `curatare` al lui `e25-note` (`echipa-25/e25-note/curatare`, `REGULI-CURATARE.md` §1 și §2; **fără** §2b).
**PREDARE → centru (rețetă sub 1 GB):** arhiva paginilor e deja pe TUF (B3, 24 dec); se aduc doar două tabele mici.

## 1. Sursa și licența
- `https://dumps.wikimedia.org/rowikisource/20261201/`: `rowikisource-20261201-pages-articles-multistream.xml.bz2`
  (**deja pe TUF**, 53.322.417 o., SHA-1 `0c985df9957681120848bfa5c58baeccf3dd9d63`, SHA-256
  `485baae8a7a304f26dcf425deeb3045830cf598d0996b556271d226fc1c3b93c`), plus **de adus** (1,4 MB împreună):
  - `rowikisource-20261201-categorylinks.sql.gz` — 808.239 o., SHA-1 `7a3bbab00952154402a9964cd5a273a0ab83dc2a`,
    SHA-256 `eb81e5edc770ec8ed2219e0f0ffdb98ff4831d07b552f7b7bfc0f4ec8bff05c2`;
  - `rowikisource-20261201-linktarget.sql.gz` — 589.988 o., SHA-1 `df21a1a32e5d23e7062db5e306db4544fae32cb2`,
    SHA-256 `86cee087db730240ea10ba76afadbe6a3f58d3bd1e7bda119640b35e73c3f312`.
  SHA-1 = lista publică `rowikisource-20261201-sha1sums.txt` (MĂSURAT aici, 25 dec 16:39; SHA-256 MĂSURAT aici).
- Licența paginilor: CC BY-SA 4.0 + GFDL (`https://dumps.wikimedia.org/legal.html`, citit 24 dec 18:44). Operele:
  regula celor 70 de ani a centrului (24 dec 18:01), pusă în lucru de `pachet_kronos::drepturi`. Mențiunea de ținut lângă
  date: „Text de la contribuitorii Wikisource în limba română (`ro.wikisource.org`), CC BY-SA 4.0; operele sunt în
  domeniul public (autorii și traducătorii morți de peste 70 de ani).”
- Fără nume de utilizatori, fără istoric: arhiva are doar ultima revizie a paginilor.

## 2. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta asta)
```sh
D=<dosarul bibliotecii>/wikisource-ro-20261201; mkdir -p $D    # dosar nou, gol
# 0. cele două tabele (o cerere la 2 s, --limit-rate 2M), apoi sumele de mai sus
# 1. programele
(cd $H/echipa-25/e25-pachete/pachet_kronos && cargo build --release --offline)
(cd $H/biblioteca/unelte/curata_texte && cargo test --release --offline && sh tests/proba/ruleaza.sh)   # „proba trece”
(cd $H/echipa-25/e25-note/curatare && cargo build --release --offline)
PK=$H/echipa-25/e25-pachete/pachet_kronos/target/release; CT=$H/biblioteca/unelte/curata_texte/target/release
CU=$H/echipa-25/e25-note/curatare/target/release; R=$H/biblioteca/retete/wikisource-ro
# 2. textele vechi, cu regula celor 70 de ani (11 s, MĂSURAT aici)
$PK/texte_vechi --arhiva rowikisource-20261201-pages-articles-multistream.xml.bz2 \
  --categorylinks rowikisource-20261201-categorylinks.sql.gz --linktarget rowikisource-20261201-linktarget.sql.gz --iesire $D/tv
# 3. curățarea prin program (§1 + §2) și limba, doar pe cele care intră (8 s)
$CT/curata_texte --texte $D/tv/texte.jsonl --doar regula_70=intra --limba-ro --iesire $D/p1
# 4. dublurile (§3, §3b) pe textele curățate (30 s)
$CU/curata --dubluri $D/p1/curat.jsonl $D/p1/d
# 5. raftul: fără dubluri și fără cele 7 acte de lege (merg la raftul „legi istorice”, Î21) (8 s)
$CT/curata_texte --texte $D/p1/curat.jsonl --scoate $D/p1/d.dubluri.jsonl --scoate $R/legi_scoase.jsonl --iesire $D/raft
```
Memorie: sub 400 MB (texte_vechi ~194 MB pe TUF la B3; `curata --dubluri` ține bucățile în memorie). Timp: ~1 minut.

## 3. Cum se verifică (toate MĂSURATE aici, 25 dec, hub la `fca6f1b79`, `pachet_kronos` la `18951c02b`, `curatare` la `ef1743bf7`)
| fișier | SHA-256 | numere |
|---|---|---|
| `tv/texte.jsonl` | `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368` | 12.689 rânduri, 145.127.074 o.; `manifest.json`: intră 9.112 / 101.651.032 o. |
| `tv/regula_70.tsv` | `692112ad9f80ad78bf8c98c026804119a1365d185f17b58100bae43c6064c72e` | — |
| `p1/curat.jsonl` | `24aa527765ee7a707a7c6f4a6e715f2da59df8aac0cffe8fd73d231a921afba6` | 9.088 texte; `afara.tsv`: `ALTA_LIMBA` 24 / 4.865 cuvinte |
| `p1/jurnal.jsonl` | `61c6355b3b6ec87e43442d478774f93677ff301d5c3fe967ad8fc558453f6b2f` | 120.685 de corecturi (rămâne pe TUF: de aici se întorc) |
| `p1/d.dubluri.jsonl` | `66806092cd55c2f9281cc5ee6d610f0409d0866da5e30a9132d3e3e5905bfcb5` | păstrate 8.909: identice 14, aproape 55, cuprinse 110 |
| **`raft/curat.jsonl`** | **`edc0bdea836e68a471ea92ee48792f1b2ab283893e2808f46e72e705fba68668`** | **8.902 texte, 15.510.960 cuvinte, 100.893.951 o.**; `numaratori.json`: `texte_schimbate` **0** (a doua trecere nu mai schimbă nimic), `SCOS_DIN_LISTA` 186 / 396.303 |
| `raft/afara.tsv` | `eeab8d216078cb6242153d148dda821490c8c1d701dd112b90286b66de1d5e88` | 186 de rânduri |
Altă sumă → oprire și scris centrului (nu se predă nimic). **În hub vin doar** cele trei `numaratori.json` (`p1`, `raft`) și
`d.dubluri-rezumat.json`, în `laborator-tuf/biblioteca/wikisource-ro-20261201/` — fără text, fără titluri.

## 4. Ce face fiecare regulă și cât (MĂSURAT aici; pe larg în fișă, §7)
- **§1 diacritice și codări:** sedila → virgula (`ş ţ` → `ș ț`) 1.937 în 20 de texte; `ã` → `ă` 84 în 3 texte (texte bătute
  cu `ã` în loc de `ă`); semne cp1252 rămase din citiri greșite 143 în 34; BOM 3. Ortografia veche (`ĭ ŭ ĕ`, „sînt”)
  **nu se schimbă** (punctul 5 al regulilor).
- **§2 forma:** spațiile de la capăt de rând 93.496 (2.860 de texte), spațiile duble 10.289, spațiile ciudate 13.358,
  spațiu pus după punctuație lipită 821 (119), cuvinte rupte la capăt de rând lipite 148 (în cel mult 62 de texte), rânduri goale în plus 400.
- **`ALTA_LIMBA`:** `curatare::limba` spune „altceva” **și** textul are sub 10 semne românești la mia de litere → 24 de
  texte (poezii franceze ale unor autori români, originale franceze puse lângă traduceri, o listă de cărți în franceză).
- **Dublurile:** aceeași poezie pusă de două ori, o variantă a ei, un articol cuprins într-o culegere mai mare (se
  păstrează cea mai mare) → 179.
- **`LEGE`:** cele 7 acte din `legi_scoase.jsonl` (constituțiile din 1948 și 1952, trei acte din 1863, două statute de
  partid din 1945 și 1948), alese după regula din `rafturi/legi.md` §4 (categoriile și începutul titlului) → raftul de legi.
- **Nu se folosește `--lipeste` (§2b):** pe Wikisource lipește versurile lungi (13 din 15 lipiri luate la întâmplare erau
  în poezii) — fișa §7.

## 5. Pentru versiunea următoare a raftului (Î53 (2 iii), hotărât 27 dec 07:06 „cum recomanzi”) — NU se rulează acum
Raftul v1 rămâne cel predat (sumele din §3 nu se schimbă). La versiunea următoare a raftului (oricând se reface, de exemplu
la o arhivă Wikisource nouă), pasul 5 primește `--fara-note-goale` (regula din `curata_texte`, încercată 26 dec): ies
rândurile „Note” goale de la sfârșitul a **217 texte** (2,4 % din raft, MĂSURAT). Partea (i) a lui Î53 (anul morții la
subpagini, în `drepturi`) a căzut odată cu oprirea lui `e25-pachete` (Adrian, 27 dec 02:16). Până atunci, restul e de spus
lui Kronos ca rest știut.
