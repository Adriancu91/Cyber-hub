# Rețeta „legi istorice” din Wikisource RO v0.2 (tura a douăzeci și cincea, 26 dec 2026) — FĂRĂ DESCĂRCARE, NU E ÎNCĂ DE RULAT

Fișa: `biblioteca/rafturi/legi.md` §8–§9. Hotărârea: Î21 (24 dec 20:40). **Starea: raftul `ro` nu e „gata”** (proba a
doua 24 / 29, sub 9 din 10); rețeta e scrisă ca să se poată verifica sumele, dar **nu se predă Laboratorului** până nu
răspunde centrul la Î54. Raftul `md` așteaptă Î54 (2).

## 1. Sursa și licența
- Aceeași arhivă și aceleași două tabele ca rețeta `wikisource-ro` (§1 acolo: adresele, octeții, SHA-1 și SHA-256);
  **nimic nou de adus**. Paginile: CC BY-SA 4.0 + GFDL (`https://dumps.wikimedia.org/legal.html`). Textele de lege
  românești: libere după Legea 8/1996 art. 9 lit. b) (§1 al fișei); ale Republicii Moldova: Legea 139/2010 art. 8 lit. a)
  (§7 al fișei, forma în vigoare DE RECITIT). Actele de partid rămase (1945, 1948) trec regula celor 70 de ani.
- Mențiunea de ținut lângă date: „Text de la contribuitorii Wikisource în limba română (`ro.wikisource.org`), CC BY-SA 4.0;
  actele oficiale nu sunt ocrotite de dreptul de autor (Legea 8/1996, art. 9 lit. b).”

## 2. Pașii (`H` = hub-ul la commitul care are rețeta asta; `D` = dosarul rețetei `wikisource-ro`, cu `tv/` deja făcut)
```sh
L=<dosarul bibliotecii>/legi-istorice-20261201; mkdir -p $L     # dosar nou, gol
(cd $H/biblioteca/unelte/alege_legi && cargo test --release --offline)                                  # 4 teste verzi
(cd $H/biblioteca/unelte/curata_texte && cargo test --release --offline && sh tests/proba/ruleaza.sh)   # 6 verzi, „proba trece”
(cd $H/echipa-25/e25-note/curatare && cargo build --release --offline)
AL=$H/biblioteca/unelte/alege_legi/target/release/alege_legi; CT=$H/biblioteca/unelte/curata_texte/target/release/curata_texte
CU=$H/echipa-25/e25-note/curatare/target/release/curata; R=$H/biblioteca/retete/legi-istorice
# 0. dacă $D/tv/texte.jsonl lipsește: pașii 0–2 din rețeta wikisource-ro (11 s)
# 1. alegerea și etichetele (sub 1 s)
$AL --texte $D/tv/texte.jsonl --ani $R/ani.tsv --iesire $L/ales
# 2. curățarea, pe fiecare raft (câteva secunde)
for r in ro md; do $CT --texte $D/tv/texte.jsonl --lista $L/ales/$r.jsonl --limba-ro --fara-note-goale --fara-coada-wiki \
  --def-wiki --iesire $L/p_$r && $CU --dubluri $L/p_$r/curat.jsonl $L/p_$r/d; done
```
Memorie: sub 100 MB. Timp: sub 15 s după `tv/`.

## 3. Cum se verifică (MĂSURATE aici, 26 dec 2026; hub la commitul acestei rețete, `pachet_kronos` la `367d85297`, `curatare` la `bd4f59703`)
| fișier | SHA-256 | numere |
|---|---|---|
| `D/tv/texte.jsonl` | `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368` | 12.689 rânduri (ca la `wikisource-ro`) |
| `ales/ro.jsonl` | `d3ab298b4756b9dca256bf9dbe833ca2617be48a139729c4f4cc55d47ad58f3a` | 29 de acte |
| `ales/md.jsonl` | `2fcaebc1bd6aef829c974818d197e269e38851487841afb9bea9c322a14ed91f` | 17 acte |
| `ales/afara.tsv` | `50295f56606a5b7c77d6df970d5b3e6333ba8f6d778d21b61230495d7754a361` | 61: `LISTA` 52, `FARA_DIACRITICE` 4, `SCURT` 2, `PARTID_NECLAR` 2, `NERECUNOSCUT` 1 |
| `ales/numaratori.json` | `d9eebb2d689af16b1d877b4a6dd4decfb3a3045016b854413caf8bbca17784c6` | `candidati` 107 |
| **`p_ro/curat.jsonl`** | **`000b666522c9e83108e171f99cfdeb04b4bec927b34015035802194fa66b44df`** | **29 de texte, 72.447 de cuvinte**, 535.275 o.; `d.dubluri.jsonl` gol |
| `p_ro/jurnal.jsonl` | `7835420a8a80a2a853455e9b7bf26fa41d35bd8a95d8fc8fd0a45e17c090c821` | rămâne pe TUF |
| `p_ro/numaratori.json` | `d0f4dfad8e97ca279d8fba3b3b1b19cda105023d4473ead8d86020863ca7935c` | `proprii.coada_wiki` 4, `cap_wiki` 1, `def_wiki` 2 texte |
| `p_md/curat.jsonl` | `b295f127e81cc14a708b5531fb40b87e3aeb082691e6bead4c928d8ca8403505` | 17 texte, 125.406 cuvinte; `d.dubluri.jsonl` (`a9a144db…`): 1 cuprins (forma din 2001 în cea cu modificări) |
Altă sumă → oprire și scris centrului. În hub vin doar cele trei `numaratori.json` și `d.dubluri-rezumat.json`.

## 4. Ordinea de citire (`CITITOR.md`)
Toate textele întregi (sunt puține): întâi cele 29 `ro`, în ordinea anilor; `md` doar după Î54 (2).
