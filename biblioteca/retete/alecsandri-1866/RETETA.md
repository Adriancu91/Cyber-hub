# Rețeta „folclor cules de Alecsandri (1866)” v1 (tura a douăzeci și patra, 26 dec 2026)

Fișa: `biblioteca/rafturi/wikisource-ro.md` §9. Hotărârea: **Î19 (a)** (centrul, 24 dec 19:14): „intră culegerile lui
Alecsandri (cu anul și pagina citite)”. Unealta: `biblioteca/unelte/curata_texte` **0.3.0** (opțiunile noi `--lista` și
`--fara-note-goale`; fără ele ieșirea e la octet cea a lui 0.2.0 — încercat azi pe rețetele `wikisource-ro` și
`religie-veche`: aceleași sume).
**PREDARE → centru (rețetă fără descărcare):** totul e deja pe TUF; trei programe peste ieșirea rețetei `wikisource-ro` v1.
**Î53 (1): DA (a)** (centrul, 27 dec 07:06) — partea e „gata” după ce Laboratorul rulează §2 și confirmă sumele din §3
(întâi `raft/curat.jsonl` `a5b9a9fb…7903`, 189 de texte); apoi `PREDARE → kronos` ca adaos la „literatură veche RO”.

## 1. Sursa, anul și licența
- Intrarea: `tv/texte.jsonl` (SHA-256 `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368`) și `p1/curat.jsonl`
  (`24aa527765ee7a707a7c6f4a6e715f2da59df8aac0cffe8fd73d231a921afba6`) din `laborator-tuf/biblioteca/wikisource-ro-20261201/`
  (pașii 2 și 3 ai rețetei `wikisource-ro`). MĂSURAT aici azi: aceleași sume, refăcute din arhiva `485baae8…c93c`.
- **Lista** `alecsandri_1866.jsonl` (în hub, 193 de rânduri: id, titlu, anul, de unde; niciun text; SHA-256
  `6da5e69b8068b82b9cac624e0bbab72e679a1f2433c3aeab7032dd7ebd504916`). Regula după care e scrisă (refăcută de
  `martor_lista.py`, doar Python standard): pagina `Autor:Vasile Alecsandri` din aceeași arhivă, secțiunea
  „**Poezii populare ale românilor (1866)**” (citită de mine: cântece bătrânești, doine, hore, cântece); țintele
  legăturilor ei; o pagină de dezambiguizare e înlocuită cu intrarea ei „de Vasile Alecsandri”; din `tv/texte.jsonl`,
  rândurile cu acel titlu și `regula_70` = `neclar` (192 „fără nume și fără an” + 1 cu „autorul” scris „culeasă din
  popor”). Cele 4 din secțiune care intră deja (au autor) sunt pe raft.
- **De ce sunt libere:** poezii populare, culese, „prelucrate” (cum scriu chiar paginile) și tipărite de Vasile Alecsandri
  (mort în 1890) în 1866; notele de subsol sunt ale lui. Paginile: CC BY-SA 4.0 + GFDL. Mențiunea de ținut lângă date:
  „Text de la contribuitorii Wikisource în limba română (`ro.wikisource.org`), CC BY-SA 4.0; poezii populare culese de
  Vasile Alecsandri, *Poezii populare ale românilor* (1866), domeniu public.”

## 2. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta asta)
```sh
W=<dosarul bibliotecii>/wikisource-ro-20261201          # are tv/texte.jsonl și p1/curat.jsonl
D=<dosarul bibliotecii>/alecsandri-1866-20261201; mkdir -p $D    # dosar nou, gol
sha256sum $W/tv/texte.jsonl $W/p1/curat.jsonl $H/biblioteca/retete/alecsandri-1866/alecsandri_1866.jsonl   # = §1 (altfel oprire)
(cd $H/biblioteca/unelte/curata_texte && cargo test --release --offline && sh tests/proba/ruleaza.sh)   # 3 verzi, „proba trece”
(cd $H/echipa-25/e25-note/curatare && cargo build --release --offline)
CT=$H/biblioteca/unelte/curata_texte/target/release/curata_texte; CU=$H/echipa-25/e25-note/curatare/target/release
# 1. doar cele 193, fără rândul „Note” rămas gol, curățate (§1 + §2) și cu limba (sub 1 s)
$CT --texte $W/tv/texte.jsonl --lista $H/biblioteca/retete/alecsandri-1866/alecsandri_1866.jsonl --fara-note-goale --limba-ro --iesire $D/a1
# 2. dublurile față de raftul „literatură veche RO” (aceeași regulă ca acolo; ~30 s)
cat $W/p1/curat.jsonl $D/a1/curat.jsonl > $D/amb.jsonl
$CU/curata --dubluri $D/amb.jsonl $D/amb
# 3. partea de raft: fără cele cuprinse în texte mai mari de pe raft (sub 1 s)
$CT --texte $D/a1/curat.jsonl --scoate $D/amb.dubluri.jsonl --iesire $D/raft
# 4. a doua trecere, ca dovadă că regulile sunt stabile (rezultatul se aruncă)
$CT --texte $D/raft/curat.jsonl --limba-ro --fara-note-goale --iesire $D/x2 && grep '"texte_schimbate": 0' $D/x2/numaratori.json
rm $D/amb.jsonl     # copia de lucru (raftul + cele 193); nu trebuie păstrată
```
Memorie: sub 400 MB (pasul 2, ca la `wikisource-ro`). Timp: sub 1 minut.

## 3. Cum se verifică (toate MĂSURATE aici, 26 dec)
| fișier | SHA-256 | numere |
|---|---|---|
| `a1/curat.jsonl` | `b6b0c12a1b177988f5bfb1e037d80e2df1f286860b31c8a5282d1addb38f2b44` | 193 de texte |
| `a1/jurnal.jsonl` | `bcb23a40b7ac9f93ad13a8e0a008b614c036f0ee2bf3f1be3b3b3a3706c3274f` | 607 rânduri (rămâne pe TUF) |
| `a1/afara.tsv` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | gol (`ALTA_LIMBA` 0) |
| `a1/numaratori.json` | `7eee8129d722b3b23da178a23845cea652fec576e6255ad91af8c861bd531413` | 24 schimbate: `forma.spatii_capat` 596 / 16, `proprii.note_goale` 11 / 11 |
| `amb.dubluri.jsonl` | `ba81ff309b495140d4973ccb499f26d7b90d919155c00b17e575bd028d177b93` | 183 de rânduri |
| `amb.dubluri-rezumat.json` | `d1ad57af0147022c89e72404a005c539e14fb5411ed407cd2495cfcdfa999658` | 9.281 documente, păstrate 9.098, cuprinse 114 (110 ale raftului + 4 noi) |
| **`raft/curat.jsonl`** | **`a5b9a9fbdf8c6241bc5b3bc27fefa08327d3c79a51f66d72be3ebec9dec57903`** | **189 de texte, 38.902 cuvinte, 262.665 o.** |
| `raft/afara.tsv` | `03c65737414870acdeeb4274f28c21407644d522e8635cb9204fe28f459e9d31` | 4 rânduri `SCOS_DIN_LISTA` |
| `raft/numaratori.json` | `1cace03e7bdc26f5d02478bf7ded2e6cf599e034174f9dc559045427e1c2d0ee` | `SCOS_DIN_LISTA` 4 / 390 cuvinte |
Altă sumă → oprire și scris centrului. **În hub vin doar** `a1/numaratori.json`, `raft/numaratori.json` și
`amb.dubluri-rezumat.json`, în `laborator-tuf/biblioteca/alecsandri-1866-20261201/` — fără text, fără titluri.

## 4. Ce face fiecare regulă
- **`--lista`:** doar cele 193 de id-uri din listă (restul de 12.496 de rânduri sărite, numărate).
- **`proprii.note_goale`:** ultimul rând al textului e exact „Note” — titlul secțiunii de note, rămas gol după ce
  desfacerea scoate `<references/>` (pe probă: 2 din 30 de texte se terminau așa). Iese, cu rândurile goale dinainte;
  scris în jurnal (de unde se poate întoarce). Notele lui Alecsandri care au rămas în text (de ex. la „Ciuma”, „Năluca”,
  „Uncropul”) nu se ating: sunt ale lui, din 1866.
- **`curatare` §1 + §2** (e25-note), fără `--lipeste`, și `ALTA_LIMBA`: ca la `wikisource-ro`.
- **Dublurile:** 4 poezii („Șoimul și floarea fragului”, „Muierușcă din Brașău”, „Busuiocul”, „Bade Trandafir”) sunt
  citate întregi în două studii ale lui Titu Maiorescu deja pe raft; se păstrează textul mai mare (regula raftului).
- **Neatinse, cu bună știință:** un `:` la începutul primului vers în 4 texte (semnul de alineat al paginii, rămas de la
  desfacere — `<poem>:…`; cererea către `e25-pachete` e în fișă, §9); ortografia paginilor.
