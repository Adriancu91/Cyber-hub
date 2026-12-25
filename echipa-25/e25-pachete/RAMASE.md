# RAMASE — ce verdicte rămân, Natura 2000 după `--plin`, pricinile golurilor rămase (runda 18; e25-pachete, 25 dec 2026)

Nota centrului din 25 dec 00:56. Totul e SIMULARE pe procesor, pe aceeași arhivă publică ca în runda 17
(`rowiki-20261201-pages-articles-multistream.xml.bz2`, 859.470.269 o., SHA-256 `5294ee26…a095d`, CC BY-SA 4.0 + GFDL), adusă din
nou în sesiune. În hub: doar numere și nume de șabloane. Predicțiile: `PREDICTIE.md`, „Runda 18”, scrise înainte de rulări.
`tipare.txt` al Laboratorului nu e în hub (e pe TUF): numărătorul îl primește ca fișier; aici l-am rulat cu tiparele scrise de
mine din ce a descris Laboratorul în poștă (§4).
Verificare: `cargo test --release --offline --test ramase --test plin` (4 + 13 trec); `masura_sabloane` rulat din nou dă
exact același JSON ca în runda 17 (aceleași numere, la octet).

## 1. `verdicte_ramase` — ce nu mai trebuie recitit
```sh
verdicte_ramase --nou articole_plin_20261201.jsonl --vechi felie_0001.jsonl [--vechi …] [--verdicte verdicte_0001.txt …] \
                [--camp text] [--lista ramase.tsv] > sumar.json
```
- Leagă textele după `id`. Nu ține textele în memorie: doar două amprente SHA-256 pe text (a octeților și a formei curățate ca
  la `wiki_nou`: `strip` + `normalizeaza`). Desfacerea nouă e citită o dată, rând cu rând.
- Soarta fiecărui text citit: `ACELASI` (la octet același: verdictul rămâne), `ACELASI-CURAT` (același după curățarea lui
  `wiki_nou` — contează doar dacă felia a fost făcută din textul curățat; altfel tratați-l ca schimbat), `SCHIMBAT` (intră la
  citit), `LIPSA` (id-ul nu e în fișierul nou: de văzut de om).
- `--verdicte` (fișierele cititorilor, `id · cuvinte · VERDICT · cod · îndreptări`, despărțite cu `·`, tab sau `|`): sumarul
  spune și câte PĂSTREZ / SCOT / SEMN (și separat `SEMN · GAURA`) rămân și câte se schimbă. `--lista`: un rând pe text vechi, în
  ordinea feliilor (`id`, soarta, câte `[…]` are textul nou, verdictul, codul). Pe ecran doar numere.
- **MĂSURAT pe toată arhiva** (vechi = `desface`, forma de azi; nou = `desface --plin`; 2 min 10 s, un fir): din 551.002
  articole, **236.225 la octet aceleași (42,9 %)** + 169 la fel după curățare; **314.608 schimbate**; 0 lipsă.
- **MĂSURAT pe articolele care nu sunt în W2 după id** (109.840, cam „Wikipedia nouă” din care vin feliile `wiki-nou-rest`):
  **doar 9.769 la octet aceleași (8,9 %)**, 29 la fel după curățare, **100.042 schimbate (91,1 %)**; dintre ele 65.776 (59,9 %)
  au încă cel puțin un `[…]` (în fraze sau în celulele tabelelor noi). Deci la Wikipedia nouă aproape tot se recitește, iar
  după regula „`[…]` în frază = SEMN · `GAURA`” multe vor ieși tot `GAURA` (§3: sunt mai ales valori din Wikidata).

## 2. Natura 2000 („suprafață de ,”) după `--plin`
- Alegerea, aceeași ca la Laborator: „sit de importanță comunitară” sau „arie de protecție specială avifaunistică” în primele
  400 de caractere **și** „suprafață de ,” în text. **Pe toată arhiva: 25.925 de cioturi** (Laboratorul: 24.368 + 87 în
  `wiki-nou-rest`, o parte din arhivă).
- Pricina, citită în wikitext: „suprafață de `{{dim|15904.8|[[hectar|ha]]}}`” și „coordonatele `{{coord|45.48|25.22|display=i}}`”
  — șabloane de unități și de coordonate scrise chiar în articol, pe care desfacerea de azi le scotea cu totul.
- **După `--plin` (MĂSURAT): 25.925 din 25.925 ies cu valoarea** („suprafață de 15.904,8 ha”, „5291 ha”: mii despărțite doar
  de la 5 cifre, ca în română); coordonatele ies „45,484011°, 25,224625°”. Toate 25.925 sunt `SCHIMBAT` (niciun verdict vechi
  nu rămâne). Pe tiparele din §4: „suprafață de ,” 25.925 → **0**, „coordonatele .” 25.914 → **0**, „de ,” 25.925 → **0**.
- Ce mai rămâne în ele: **92 de texte**. 88 au „Situl X () a fost declarat…”: codul sitului e scris ca legătură
  `[[Cod:SCI:ROSCI0120|ROSCI0120]]`, iar desfacerea (pasul legăturilor, comun cu forma W2) ia „cod:” drept prefix de limbă și
  aruncă legătura — se poate repara, dar ar schimba și forma W2, deci n-am atins-o (doar notat). 4 au `[…]` (6 locuri): țara
  dintr-un șablon de steag și coordonatele scrise altfel.
- Lista Natura 2000 a Laboratorului se poate întoarce la citit după ce `wiki_nou --plin` / `desface --plin` rulează pe TUF.

## 3. Restul golurilor din fraze — primele 10 pricini (MĂSURAT, `pricini_goluri`, 3 min 20 s)
`pricini_goluri` numără fiecare `[…]` după șablonul care l-a lăsat (în frază / în celulă de tabel) și citește din aceeași
arhivă pagina „Format:” a șablonului (cu redirecționările urmate), ca să spună ce fel e. Numără 397.995 de goluri în fraze
(cele 362.705 din runda 17 + 35.290 de pe rânduri rămase doar cu `[…]`, pe care desfacerea le scoate apoi) și 504.363 în tabele.
| # | șablonul | goluri în fraze | articole | ce e (pagina „Format:”) | se poate fără să ghicim? |
|---|---|---|---|---|---|
| 1 | Date înlănțuite de la Wikidata | 90.447 (22,7 %) | 33.239 | `#invoke:Wikidata` | **nu** — valoarea e în Wikidata, nu în arhivă |
| 2 | Date biografice | 69.328 (17,4 %) | 69.320 | `#invoke:Biodata` | **nu** — datele nașterii / morții, *probabil* tot din Wikidata |
| 3 | Este | 31.583 (7,9 %) | 31.577 | `#invoke:IsOrWas` | **nu** — „este / a fost” după data morții, *probabil* din Wikidata |
| 4 | Listă de la Wikidata | 25.946 (6,5 %) | 20.516 | `#property` + `#invoke:Wikidata` | **nu** |
| 5 | Cod aeroport | 7.345 (1,8 %) | 7.345 | `#property:P238` (cu parametri locali) | **parțial**: doar unde codul e scris în articol |
| 6 | Ill-wd | 6.910 (1,7 %) | 1.452 | `#invoke:Ill-wd` | **nu** — fără text dat, se arată eticheta din Wikidata |
| 7 | Introducere așezare | 6.814 (1,7 %) | 6.800 | `#invoke:StandardWikidataIntro` | **nu** |
| 8 | `#if:` scris în articol | 5.752 (1,4 %) | 5.708 | funcție a analizorului | **da**, când condiția nu cheamă alt șablon necunoscut |
| 9 | `#invoke:` scris în articol | 5.652 (1,4 %) | 5.642 | program Lua | doar rescriind modulul chemat |
| 10 | Ill-WD | 5.396 (1,4 %) | 2.177 | `#invoke:Ill-wd` | **nu** (ca 6) |
- Primele 10 = **255.173 (64,1 %)** din golurile din fraze; **cele mai multe (#1–4, 6, 7, 10: 236.424, 59,4 %) sunt valori luate la afișare din
  Wikidata**: fără arhiva Wikidata (~100 GB) nu se pot pune, iar a le ghici (ex. „este” în loc de „a fost”) ar pune greșeli în
  text. Așa că `[…]` e alegerea cinstită pentru ele. Dintre cele 10, sigur se poate doar **#8** (și `Plural`, al 12-lea, 4.918:
  regula pluralului e scrisă în modulul lui, în arhivă).
- **Pe fel, tot ce rămâne** (fraze / tabele): `modul` 151.526 / 57.571 · `wikidata` 135.016 / 436 · **`simplu` 54.312 / 258.211** ·
  **`functii` 40.150 / 171.387** · funcție în articol 14.780 / 14.867 · fără pagină 2.211 / 1.891.
- **Ce se mai poate recupera fără să ghicim (SOCOTIT, margine de sus):** șabloanele `simplu` (text cu `{{{1}}}`, fără funcții —
  „Fb”, „N/a”, „Nu”, „Nom”, „Won”, codurile de țară „FRA” / „ITA” …) și cele cu `#if` / `#switch` / `#ifeq` (ex. `FlagIOC`,
  43.232 de celule) se desfac exact cum le desface MediaWiki, din paginile lor din arhivă: **până la ~94.000 de goluri din fraze
  (24 %) și ~429.000 din tabele (85 %)**. E un „desfăcător de șabloane” mic (parametri + `#if` / `#ifeq` / `#switch` + paginile
  „country data …”), de scris de noi; n-am apucat în runda asta — e cea mai mare bucată rămasă și o propun ca runda următoare.
- **Goluri nemarcate** (nu le prinde `[…]`): formulele `<math>` din mijlocul frazei — 48.890 în 3.575 de articole (din 66.410
  formule), scoase și azi, și cu `--plin`, fără semn (pasul 3, comun cu forma W2). 7.025 dintre ele sunt o singură literă sau cifră
  (se pot pune sigur); restul ar trebui marcate `[…]`. Asta explică „formulele pierdute” văzute de Laborator la felia 752.

## 4. „Câte texte mai au goluri” (MĂSURAT, `goluri_tipare`, 40 s pe 2 fișiere)
```sh
goluri_tipare [--tipare tipare.txt] [--ids lista.tsv] [--doar <subșir>] [--doar-inceput N] [--scrie f.jsonl] a.jsonl b.jsonl > n.json
```
Tiparele implicite (urmele unei valori scoase, după ce a descris Laboratorul): „suprafață de ,” / „.”, „coordonatele .” / „,”,
„( %)”, „()”, „( )”, „(, ”, „(; ”, „este o  ”, „este un  ”, „de  locuitori”, „de ,”, „din  ”; cele largi (`@spatiu-dublu`,
`@spatiu-virgula`) doar la cerere, fiindcă prind și greșelile de tastare ale autorilor. Laboratorul pune în fișier tiparele lui.
| pe toată arhiva (551.002) | `desface` (azi) | `desface --plin` |
|---|---|---|
| texte cu cel puțin un tipar (gol nemarcat) | **118.135 (21,4 %)** | **3.178 (0,6 %)** (−97,3 %) |
| texte cu `[…]` (gol marcat) | 292 (`[…]` scris de autori) | 156.282 (28,4 %), 880.039 de semne |
| texte cu oricare dintre ele | 118.316 | 158.385 (28,7 %) |
Cele mai multe rămase: „din  ” 1.826 texte, „()” 642, „de ,” 375 (pricina din §2 și formulele din §3). Pe cioturile Natura 2000:
25.925 → 88 (doar „()”), plus 4 cu `[…]`.
**Ce înseamnă:** după `--plin` aproape nimic nu mai lipsește *în tăcere*; ce lipsește e marcat. Dar 28 % din articole au cel
puțin un `[…]`, cele mai multe din Wikidata (§3) — dacă regula rămâne „`[…]` în frază = SEMN · GAURA”, ele rămân semnate. O
regulă mai blândă (ex. GAURA doar peste 1 `[…]` la 1.000 de litere) e hotărârea centrului / a bibliotecii, nu a mea.

## 5. `fraze_noi` — doar frazele noi sau schimbate (nota centrului 25 dec 01:44)
```sh
fraze_noi --nou articole_plin_20261201.jsonl --vechi felie_0001.jsonl [--vechi …] --iesire <dosar gol> \
          [--camp text] [--context 1] [--ids plin-schimbate-wiki-nou.tsv] > sumar.json
```
- Pentru fiecare text citit care s-a schimbat (aceeași legare după `id` ca `verdicte_ramase`; cele la octet aceleași nu intră),
  amândouă formele trec prin curățarea lui `wiki_nou`, se despart în fraze (un rând de tabel = o frază; un rând de text se
  taie după `.` `!` `?` `…` urmate de literă mare / cifră / ghilimea, afară de inițiale și prescurtări), apoi cel mai lung șir
  comun de fraze (pe biți). Ce nu e în el: `+` frază nouă, `~` frază schimbată (are cel puțin jumătate din cuvintele unei
  fraze vechi din același loc), `-` frază scoasă; în jur câte o frază de context (` `), iar `…` = fraze neschimbate sărite.
- Ce scrie: pentru fiecare felie `<felia>.de_citit.txt`, cu un rând de rezumat pe text — `### id · titlu · noi N (din tabel T) ·
  schimbate S (valori puse V) · scoase X · […] rămași G · cuvinte de citit C din W` — și `rezumat.tsv` (un rând pe text, cu
  aceleași numere). „Valori puse” = șirurile de cuvinte adăugate într-o frază veche (fără cele care sunt doar `[…]`).
  **Un text `SCHIMBAT` cu 0 cuvinte de citit** s-a schimbat doar la spații / rânduri goale: verdictul lui rămâne.
- Regulile sunt în `src/fraze.rs`; testele (`tests/fraze.rs`, 7) pe texte inventate, iar cel mai lung șir comun e verificat față
  de tabelul întreg pe 300 de cazuri întâmplătoare.
- **MĂSURAT pe articolele care nu sunt în W2** (109.840, „vechi” = `desface`, „nou” = `desface --plin`; 10 s, 380 MB RAM):
  | | texte | cuvinte de citit | din cuvintele textelor întregi |
  |---|---|---|---|
  | rămân la octet / după curățare | 9.769 + 29 | 0 | — |
  | schimbate | 100.042 (25 doar la spații) | **11.966.529** | **31.241.414 → 38,3 %** (economia: **61,7 %**) |
  | la fel, fără context (`--context 0`) | | 9.704.806 | 31,1 % |
  Ce se citește: rânduri de tabel noi 43,3 % din cuvinte (292.637 de rânduri), fraze schimbate 35,2 % (238.474, cu 186.842
  de valori puse), context 18,9 %, fraze noi de text 2,5 % (66.298), fraze scoase 0,1 % (2.265). Pe text: mediana 2 fraze
  noi sau schimbate, 90 % au cel mult 5. `[…]` rămași în ce se citește: 252.663 (aproape toți ai textelor: 252.758).
- **MĂSURAT pe toată arhiva** (551.002; 4 min): 314.608 schimbate (447 doar la spații); de citit 46.518.143 din 128.759.445 de
  cuvinte (**36,1 %**); 1.994.910 fraze noi (1.787.642 din tabele), 733.068 schimbate, 710.490 valori puse.
- **SOCOTIT pentru cele 19.507 texte schimbate ale Laboratorului** (din `wiki-nou-rest`): dacă seamănă cu cele 100.042 de mai
  sus, se citesc cam **38 % din cuvintele lor** în loc de tot. Cioturile Natura 2000 (MĂSURAT, toate 25.925): 2.012.451 de
  cuvinte de citit din 5.823.300 (**34,6 %**) — fraza cu suprafața, cea cu coordonatele și cele de înființare, cu contextul lor.

## 6. `proverbe --plin`
- `proverbe --arhiva rowikiquote-20261201-… --iesire <dosar> --plin`: aceeași citire, cu desfacerea plină pe fiecare bucată;
  rândurile primesc `"goluri"`, manifestul `goluri` și `proverbe_cu_goluri`. Fără `--plin`, ieșirea e la octet cea de până acum.
- **MĂSURAT** (`rowikiquote-20261201-pages-articles-multistream.xml.bz2`, 1.295.907 o., SHA-256 `569a0f38…`): **1.894 de proverbe,
  0 schimbate, 0 `[…]`**. Pricina, numărată în wikitext: cele 2.248 de rânduri `*` ale paginilor de proverbe nu au **niciun**
  șablon. Deci **toate verdictele citite la proverbe rămân**; nimic de recitit.

## 7. `proba_w2` — proba de 40 de felii din textul W2
```sh
proba_w2 --parquet train-00000-of-00002.parquet --parquet train-00001-of-00002.parquet --samanta <S> --iesire <dosar gol> \
         [--felii 40] [--cuvinte 40000] [--fara afara.tsv] [--octeti-invatati N [--crlf]] [--brut]
```
- Citește cele două parquet publice cu cititorul nostru, le trece prin **aceeași curățare ca `wikipedia_ro`** (cea portată și
  dovedită la octet în runda a treia) și păstrează doar textele de `antrenare` — ce a văzut Kronos; taie în felii de texte
  întregi, fiecare de cel puțin 40.000 de cuvinte, și trage `k` felii cu `random.Random(S).sample(range(felii), k)` (aceleași
  numere ca în Python: test + verificat în sesiune). `--fara`: id-urile de lăsat afară (de ex. `AFARA-automat`).
  Scrie `felia-NNNN.jsonl` (`id`, `title`, `text`), `felii.tsv` (toate feliile) și `manifest.json` (sursele cu sumele,
  numărătorile curățării, sămânța, ordinea tragerii, suma fiecărei felii). Testele: `tests/proba_w2.rs` (4).
- **MĂSURAT** (sămânța de probă 20261225; sămânța adevărată o alege Laboratorul și o scrie în `citire.md`; 59 s, 0,9 GB RAM):
  442.389 de rânduri → 158.105 prea scurte, 4.138 stricate, 41 dubluri, 2.748 la validare, **277.357 la antrenare**
  (755.408.411 o.); **2.632 de felii** (108,5 M de cuvinte); cele 40 trase: 3.645 de texte, **1.636.430 de cuvinte**.
- **De știut:** amestecul W2 a luat doar **începutul** antrenării `wikipedia_ro` (LANT-DATE §1, veriga 5). Fără numărul de
  octeți, proba e din toată antrenarea curățată (o parte din ea Kronos poate să n-o fi văzut). Cu `--octeti-invatati N`
  (N = octeții `wikipedia_ro` din `info.json` al amestecului, `--crlf` dacă fișierul a fost scris pe Windows) feliile vin doar
  din ce a văzut. Numărătorile curățării de mai sus ar trebui să fie aceleași cu ale lui `date/ws/curat/wikipedia_ro/info.json`
  al lui Kronos — de verificat de el (nu sunt în hub).

## 8. `proba_w2 --octeti-invatati N` — doar textul pe care l-a învățat Kronos (nota centrului 25 dec 07:12)
N = **522.949.142** (Kronos S237: `info.json` → `surse.wikipedia_ro.octeti`; `octeti_doriti` = 522.949.285; `crlf` 0).
- **Ce s-a schimbat:** N trebuie să cadă **exact** pe sfârșitul unui text, altfel programul refuză (cod 1, nimic scris) și
  spune dacă ar cădea exact în celălalt fel de rânduri (`\n` / `\r\n`). `--octeti-doriti D` verifică și cu funcția
  amestecului (`amestec::inceputul(antrenarea, D)`, dovedită în runda a patra), care trebuie să dea exact N octeți și aceeași
  sumă. Manifestul primește `invatat` (texte, octeți, SHA-256 al bucății, primul / ultimul id, granița următoare).
  `--scrie-invatat F` scrie bucata însăși (cei N octeți, în forma din `antrenare.txt`). Teste: `tests/proba_w2.rs` 8 (4 noi:
  tăietura pe lungimi, N exact cu bucata la octet egală cu `curatare::curata`, `--crlf`, 7 refuzuri).
- **MĂSURAT** pe cele două parquet publice (SHA-256 `3caae45c…`, `c8ee8de1…`), cu curățarea noastră (70 s):
  - N cade **exact** pe granița unui text **fără** `--crlf` (cu `--crlf`: refuzat, cel mai aproape 522.946.887);
    `inceputul(antrenarea, 522.949.285)` dă **exact** 522.949.142 (textul următor se termină la 522.949.668).
  - Bucata învățată: **200.326 de texte** (din 277.357 de antrenare; id 1 … 1.848.374), **74.834.884 de cuvinte**,
    SHA-256 **`d37b44eee83d7c5ec7bd17cfa845967a7a6f87b30e12e486aa67641b6b09ce35`** (aceeași cu `sha256sum` pe fișierul scris).
  - Feliile: **1.815** (din 2.632); cu sămânța de probă 20261225, cele 40 trase: 3.693 de texte, 1.673.694 de cuvinte.
- **Ce se poate verifica acum la Kronos (S238):** SHA-256 al octeților 2.241.211.236 … 2.764.160.378 din `antrenare.txt` al
  amestecului. **Dacă e `d37b44ee…`**, copia publică + curățarea noastră dau la octet textul văzut, iar Laboratorul citește
  chiar ce a învățat Kronos. Dacă nu, diferența e în curățare sau în copie (de căutat cu primul id care diferă).
- **Martor pentru S238** (tiparele T1–T7 din sarcina lui Kronos, scrise literal, Python `re` pe fiecare rând, pe bucata
  refăcută; `invatat_w2_20231101.json`): T1 221.204 potriviri (30,05 % din texte), T2 80.040 (18,22 %), T3 20.033 (7,61 %),
  T4 44 (0,02 %), T5 64.179 (25,29 %), T6 22.230 (6,15 %), T7 10.387 (2,87 %); cel puțin un tipar: **114.013 texte (56,91 %)**.
  Pe aceeași bucată, S238 trebuie să dea aceleași cifre (dacă T6 e citit la fel: l-am luat exact cum e scris).

## 9. `fraze_noi` v2 — lista „valoare pusă” (nota centrului 25 dec 19:41)
```sh
fraze_noi --nou articole_plin_v4.jsonl --vechi <felie> [--vechi …] [--ids lista.tsv] --iesire <dosar gol> \
          [--valori-max-cuvinte 10] > sumar.json          # 0 = ca la v1 (totul la citit)
```
- **Regula** (scrisă în `PREDICTIE.md` înaintea rulărilor; `src/fraze.rs`, `doar_valori`): o bucată de fraze schimbate
  (între două fraze comune, cu fraze și vechi, și noi) **nu se mai dă la citit** dacă toate semnele vechi (cuvintele și
  semnele de punctuație; albul nu contează) se regăsesc în ordine în textul nou, afară de `[…]` și de un semn fără litere
  aflat chiar în locul unui șir adăugat (virgula rămasă de la golul tăcut: semnul `inlocuit`); fiecare frază nouă păstrează
  cel puțin un cuvânt vechi; fiecare șir adăugat are cel mult 10 cuvinte. Altfel bucata merge la citit, ca la v1. Rândurile
  de tabel noi, unde înainte nu era tabel, merg la citit ca până acum.
- **Lista** `<felie>.valori.tsv`: `id`, titlu, fel (`pusa` / `gol_marcat` = s-a adăugat doar `[…]` / `gol_scos`), semne
  (`in_gol` a luat locul unui `[…]`; `dublat` repetă cuvintele de lângă el; `marcaj` are `{{ }} [[ ]] | = < > ''`;
  `fara_litere`; `inlocuit`), 5 cuvinte înainte, valoarea, 5 cuvinte după. Se verifică ieftin, și cu un program
  (de ex. `awk -F'\t' '$4 ~ /dublat|marcaj/'`). Bucățile în care s-a schimbat doar albul nu intră nici în listă.
- **Sumarul** are în plus: `fraze_doar_valori`, `fraze_doar_alb`, `texte_doar_in_lista` (0 cuvinte de citit, doar listă),
  `valori_in_lista` cu `lista_semne`, `cuvinte_lista`, `procent_lista_din_schimbate`, **`cuvinte_de_citit_pe_fel`**
  (context / fraze noi de text / rânduri de tabel noi / schimbate / scoase) și **`procent_fraze_vechi_regasite_intocmai`**.
- Teste: `tests/fraze.rs` 12 (5 noi `v2_*` pe texte inventate + programul, cu `--valori-max-cuvinte 0` = v1).
- **MĂSURAT** (aici, pe intrări refăcute de mine; ~20 s / ~65 s; „schimbate” = textele care nu sunt la octet / după curățare aceleași):

| intrarea | texte schimbate | v1 de citit | **v2 de citit** | lista (cuvinte cu tot cu context) | fraze vechi regăsite întocmai |
|---|---|---|---|---|---|
| (B) articolele din afara W2: `desface` → `desface --plin` v4 (109.840) | 100.130 | 38,63 % | **18,60 %** | 341.408 intrări, 11,35 % | 89,71 % |
| (A) 190 de felii din partea învățată a W2 (sămânța 20261225) → v4 | 19.086 | 43,18 % | **35,05 %** | 36.257 intrări, 4,41 % | 84,30 % |
| (C) ca (B), dar „vechi” = `--plin` v1 (`148eda6f6`) | 4.778 | 40,17 % | **31,15 %** | 10,10 % | 77,63 % |

  - (B): din cele 5,82 M cuvinte rămase de citit, **5,15 M (88,6 %) sunt rânduri de tabel noi**; frazele schimbate scad de la
    4,29 M la 0,15 M, contextul de la 2,31 M la 0,33 M. 85.466 de texte (85 %) au doar listă, nimic de citit. Lista:
    183.743 de valori puse (mediana 2 cuvinte, 90 % au cel mult 3), 157.665 de goluri acum marcate `[…]`; semnate `dublat` 369,
    `marcaj` 228, `fara_litere` 1.891, `inlocuit` 55.
  - (A): ce rămâne vine din revizii (2023 → 2026) și din felul copiei publice: fraze noi de text 0,93 M, rânduri de tabel
    0,92 M, schimbate 0,47 M, scoase 0,28 M, context 0,42 M. Ținta de 25 % **nu** se atinge aici cu regula asta.
- **De unde vin 104,2 % / 106,6 % ale Laboratorului — nu din desfacere:** `desface` de azi și cel de la `c76ae37` (cu care
  s-au făcut pe TUF textele vechi ale Wikipediei noi) dau **la octet același fișier** (`2815edc2…`, MĂSURAT aici). Pe intrarea
  (B), la fel făcută, v1 dă 38,6 %, nu 106,6 %; la Laborator s-au scos 200.271 de fraze vechi din 19.507 texte (aici: 2.751
  din 100.130). Deci **forma textului din feliile `--vechi`** nu e cea a desfacerii (probabil; n-am feliile). Se vede din
  `procent_fraze_vechi_regasite_intocmai`: aici 78–90 %; dacă pe feliile lor iese mult mai puțin, a doua rulare se face cu
  `--vechi ~/laborator-sim/wiki-nou/articole.jsonl --ids plin-schimbate-wiki-nou.tsv` (aceleași texte, după id).
