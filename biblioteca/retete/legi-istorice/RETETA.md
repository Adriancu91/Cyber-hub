# Rețeta „legi istorice” din Wikisource RO v0.4 (tura a treizecea, 27 dec 2026) — FĂRĂ DESCĂRCARE NOUĂ

Fișa: `biblioteca/rafturi/legi.md` §8–§9, §12 și §13. Hotărârile: Î21 (24 dec 20:40), Î54 (27 dec 07:06) și **Î58
(27 dec 11:39, „(a) la toate”)**. **Starea:** `ro` — **gata** (Î58 (1) (a); Laboratorul a confirmat cele 9 sume ale v0.3
la 27 dec 12:21, M-72; v0.4 nu schimbă nimic la `ro`) → `PREDARE → kronos`, cu eticheta anului și „niciodată legea de
azi”. `md` — **v0.4: `md_4.jsonl`** (4 acte, 2.360 de cuvinte, proba 3 / 4), în afara oricărui set până hotărăște Adrian:
Codul silvic iese (Î58 (2) (a)), iar la proba din 27 dec am găsit note ale bazei lor de date oficiale și în **Constituția
R. Moldova** („[Art.17 în redacția Legii …]”, de 65 de ori) și în **legea limbilor din 1989** („Notă: vezi Hot. Parl. …”)
— după aceeași regulă (Î54 (2 b): „doar fără niciun semn al portalului”) ies și ele. `md_7.jsonl` rămâne în dosar ca
istoria v0.3. `--lipeste` nu mai trebuie: pe cele 4 acte nu schimbă nimic (încercat, la octet).
Ce rămâne din v0.3 (neschimbat): (1)(a)(i) îndreptările de mână în `corecturi.tsv` (3 acte, 9 cuvinte); (1)(b) și (1)(c)
cele 2 acte scoase, în `scoase.jsonl`.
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
(cd $H/biblioteca/unelte/curata_texte && cargo test --release --offline && sh tests/proba/ruleaza.sh)   # 7 verzi, „proba trece”
(cd $H/echipa-25/e25-note/curatare && cargo build --release --offline)
AL=$H/biblioteca/unelte/alege_legi/target/release/alege_legi; CT=$H/biblioteca/unelte/curata_texte/target/release/curata_texte
CU=$H/echipa-25/e25-note/curatare/target/release/curata; R=$H/biblioteca/retete/legi-istorice
# 0. dacă $D/tv/texte.jsonl lipsește: pașii 0–2 din rețeta wikisource-ro (11 s)
# 1. alegerea și etichetele (sub 1 s)
$AL --texte $D/tv/texte.jsonl --ani $R/ani.tsv --iesire $L/ales
# 2. curățarea (câteva secunde): `ro` cu cele 2 scoase și cele 3 îndreptări de mână; `md` doar cele 4 (v0.4)
O="--limba-ro --fara-note-goale --fara-coada-wiki --def-wiki"
$CT --texte $D/tv/texte.jsonl --lista $L/ales/ro.jsonl --scoate $R/scoase.jsonl --corecturi $R/corecturi.tsv $O --iesire $L/p_ro
$CT --texte $D/tv/texte.jsonl --lista $R/md_4.jsonl $O --iesire $L/p_md
for r in ro md; do $CU --dubluri $L/p_$r/curat.jsonl $L/p_$r/d; done
```
Memorie: sub 100 MB. Timp: sub 15 s după `tv/`.

## 3. Cum se verifică (MĂSURATE aici, 27 dec 2026, din nou în tura a treizecea, la octet: arhiva și tabelele aduse din nou, sumele = `wikisource-ro` §1; `pachet_kronos` și `curatare` la HEAD-ul hub-ului de azi)
| fișier | SHA-256 | numere |
|---|---|---|
| `D/tv/texte.jsonl` | `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368` | 12.689 rânduri (= v0.2) |
| `ales/ro.jsonl`, `ales/md.jsonl` | `d3ab298b…8f3a`, `2fcaebc1…f91f` | 29 și 17 acte (= v0.2) |
| **`p_ro/curat.jsonl`** | **`9546869922401b83c5ab68b6ef2c6c38624c724828971672766a485b424e5248`** | **27 de texte, 65.844 de cuvinte**; `afara.tsv` 2 × `SCOS_DIN_LISTA` (`7f054ff1…7618`); `d.dubluri.jsonl` gol |
| `p_ro/numaratori.json` | `e192957350d4e8022c06d3bd346dbda41e615b22e454db2244575397172fc339` | `proprii.corectura_mana` 3 texte / 3 îndreptări; `coada_wiki` 4, `cap_wiki` 1, `def_wiki` 2 |
| `p_ro/jurnal.jsonl` | `5fb5f3eeae3bafa4689f0bf693043b2c219956173fd9822d2febe1c60a6e566e` | rămâne pe TUF (are și cele 3 îndreptări: locul, cum era, cum e) |
| `p_md/curat.jsonl` (v0.4, `md_4.jsonl` `e32b62ce…c7ee`) | `ab0288822bf7b05df0ba20191e977d9efc18a7adef13bfcfdb0297a1722e7d27` | 4 texte, 2.360 de cuvinte; `d.dubluri.jsonl` gol; `afara.tsv` gol |
| `p_md/numaratori.json` (v0.4) | `6c62f2bffbc25fb1ffb53b0acf805153ffd36ede73c060fbda3195dc1a5ebb0b` | — |
| (v0.3, istoria) `p_md/curat.jsonl` cu `md_7.jsonl` | `64a4d9569dab9217e3abea915aa83caad07a0aa507fac263a33c3d75df288b56` | 7 texte, 26.143 de cuvinte (refăcut la octet 27 dec, tura a treizecea) |
Fără `--corecturi`, `curata_texte` 0.5.0 dă la octet ieșirea lui 0.4.0 (încercat azi: `p_ro` fără cele două liste noi =
`000b6665…44df`, ca în v0.2). Altă sumă → oprire și scris centrului. În hub vin doar `numaratori.json` și
`d.dubluri-rezumat.json`.

## 4. Ordinea de citire (`CITITOR.md`)
Toate textele întregi (sunt puține): întâi cele 27 `ro`, în ordinea anilor; apoi cele 4 `md`.
