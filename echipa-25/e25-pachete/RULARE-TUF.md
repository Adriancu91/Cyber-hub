# RULARE-TUF — `wiki_nou` și `discutii` pe arhiva Wikipediei de pe TUF (o pagină)

Pentru Laborator (TUF, Linux, procesor). Scris de `e25-pachete`, 24 dec 2026; fiecare comandă a fost rulată aici pe bucăți
mici (fluxuri din aceeași arhivă). Tot ce ies sunt **date pe TUF**; în hub urcă **doar** manifestele și numărătorile.

**Intrări:** arhiva `rowiki-20261201-pages-articles.xml.bz2` (796.568.860 o., SHA-256 `94929cf0156ff4557458b07cdac36185df4e56d353734d462ff8dd224b5291a2`,
deja pe TUF); hub-ul (`pachet_kronos`, tokenizerul W2 din `integrare/kronos/vectori/mic_f32.kgr`, același text ca
`bpe_16384.json`, SHA-256 `99ed5a5f…`); cele două fișiere parquet **publice** ale copiei W2 (descărcarea Wikipediei e aprobată:
Adrian, 23 dec 17:34). Nimic de la Kronos: titlurile ținute deoparte, EC-1, validările și examenele **rămân pe workstation**.

```sh
H=~/hub   # clona hub-ului (alt loc → se schimbă doar H)
P=$H/echipa-25/e25-pachete/pachet_kronos; K=$H/integrare/kronos/vectori/mic_f32.kgr
A=~/laborator-sim/wiki-nou/rowiki-20261201-pages-articles.xml.bz2; S=94929cf0156ff4557458b07cdac36185df4e56d353734d462ff8dd224b5291a2
D=~/laborator-sim/wiki-nou; R="nice -n 19 ionice -c3"
# 0. programele (fără dependențe; ~20 s)
cd $P && cargo build --release --offline --bin w2_id_titlu --bin wiki_nou --bin discutii --bin masura_fire
# 1. lista id⇥titlu a W2, fără Python (~467 MB descărcați, 2,5 s de lucru)
U=https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.ro
for f in train-00000-of-00002 train-00001-of-00002; do curl -sL -o $D/$f.parquet $U/$f.parquet; done
sha256sum $D/train-0000*.parquet   # 3caae45c692dfa9b205225d2700ab756922700e522c9824aefeb43a075ce653a  c8ee8de1caeac0abd6895db203c740fec4e699f54a3734239a4ec23bceaad565
$P/target/release/w2_id_titlu $D/train-00000-of-00002.parquet $D/train-00001-of-00002.parquet > $D/w2_id_titlu.tsv
sha256sum $D/w2_id_titlu.tsv       # e8d226b4e32cd75b5eb7c3995b5593cfb08c6f3baaa158f7260ee5f43325e31c (442.389 rânduri)
# 2. Wikipedia nouă: arhiva → bucata (articole cu id și titlu care NU sunt în W2), într-o comandă
$R $P/target/release/wiki_nou --arhiva $A --sha256-sursa $S --w2-id-titlu $D/w2_id_titlu.tsv --tokenizer $K \
   --scrie-articole $D/articole_noi_toate.jsonl --iesire $D/wiki_nou_20261201
# 3. discuțiile (Oracol, Cafenea): arhiva → fire.jsonl, perechi.jsonl, manifest.json; apoi măsura
$R $P/target/release/discutii --arhiva $A --sha256-sursa $S --tokenizer $K --iesire $D/discutii_20261201
$P/target/release/masura_fire $D/discutii_20261201/fire.jsonl --tokenizer $K > $D/discutii_20261201/masura_fire.json
```
(`--scrie-articole` scrie toate articolele desfăcute, ~1,1 GB, ca la `desface`; se poate lăsa deoparte.)

**Ce ies și unde rămân:**
| fișier | ce e | unde |
|---|---|---|
| `wiki_nou_20261201/antrenare.txt`, `validare.txt` | textul nou (curățat ca `wikipedia_ro`, fără dubluri) | **TUF** |
| `wiki_nou_20261201/manifest.json` | numărătorile fiecărui pas, simbolurile, sumele, 10 titluri publice | **hub** |
| `discutii_20261201/fire.jsonl`, `perechi.jsonl` | firele și perechile (fără semnături; pot rămâne mențiuni de oameni) | **TUF** |
| `discutii_20261201/manifest.json`, `masura_fire.json` | doar numere și numele paginilor de discuții | **hub** |
| `w2_id_titlu.tsv`, `train-*.parquet` | lista publică W2 (11,8 MB) și sursa ei | **TUF** |

În hub, în dosarul Laboratorului (de ex. `laborator-tuf/wiki-nou/`): cele trei JSON-uri + un rând cu timpul și RAM-ul fiecărui pas.

**Ce înseamnă rezultatul (de spus lângă cifre):** bucata de la pasul 2 e **preliminară**: are regulile 1, 2, 4 și 6 din
`WIKI-NOU.md` §3, dar **nu** regula 3 (titlurile ținute deoparte), nici regula 5 (EC-1, examenele, validarea W2), iar din
regula 4 lipsește „la fel ca un text din W2” după amprentă (manifestul arată `w2_curat`, `deoparte`, `ferit` goale). Nu intră în nicio
antrenare până nu o trece Kronos prin filtrul lui, pe workstation; intrarea în antrenare (și a lui `conversatie-2`) e
hotărârea lui Adrian.

**Cât ar trebui să dureze (socoteala, nu măsurat pe TUF):** pasul 2 și pasul 3 citesc fiecare arhiva întreagă, ca
`desface` (8 min 12 s pe TUF): ~8–12 min fiecare; memoria: pasul 2 ~100–200 MB (lista W2 + amprentele), pasul 3 sub 100 MB.
Pe bucata de aici (25 MB de arhivă): pasul 2 în 6,7 s cu 91 MB. **Dacă ceva se oprește:** suma arhivei greșită → programul
iese fără să lase nimic scris; dosarul de ieșire există deja → la fel (se alege alt nume). Verificarea programelor:
`cd $P && cargo test --release --offline --test parquet --test wiki_nou --test capat --test discutii --test masura_fire`.
