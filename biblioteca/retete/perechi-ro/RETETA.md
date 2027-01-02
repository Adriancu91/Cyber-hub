# Rețeta `perechi-ro` v0.2 — numărătoarea (v0.1) și scrierea perechilor (v0.2, §6) (C-220; Î101, Î102; notele centrului 2 ian 10:01, 13:01, 16:03)

Scrisă de sesiunea `biblioteca`, 2 ian 2027, ~13:10 (tura a șaptezeci și doua). Propunerea pe hârtie: `PROPUNERE.md`.
**v0.1 doar numără** (cerut de centru): nu scrie nicio pereche, niciun text. Raftul rămâne „numărat”, nu „gata”, până citește
Adrian proba de 30 (5 ian). Raftul **nu se adună la „scris de oameni”** (e același text a doua oară, în altă formă).

## 1. Unealta: `biblioteca/unelte/perechi_ro` 0.1.0
Rust `no_std + alloc`, fără dependențe din afară (folosește doar `numara_domenii` al nostru, pentru regulile 1–5 ale raftului
Wikipedia și citirea JSONL). Regulile, scrise în capul lui `src/lib.rs`, aceleași la fiecare rulare:
- **Definiții D1–D6** (cum au fost aprobate): prima frază a primului paragraf; începe cu titlul fără paranteza de la sfârșit;
  după titlu cel mult o paranteză **sau** o apoziție (≤ 12 cuvinte), apoi „este” / „sunt”; 6–60 de cuvinte; fără `[…]`, fără
  „se poate referi la”, fără „Listă de”. Întrebarea „Ce este X?” / „Ce sunt X?” (2 cuvinte de tipar); răspunsul = fraza, neschimbată.
  Doar articolele numărate la total de `numara_domenii` (fără `AFARA_AUTOMAT`, fără `IN_VIATA`, ≥ 300 de caractere, pe D01–D09).
- **Proverbe P1–P4:** doar pagina „Proverbe românești”, doar cu explicație, fără `[…]`; „Ce înseamnă proverbul «P»?” (3 cuvinte
  de tipar; P fără un singur „.” de la sfârșit); răspunsul = explicația, neschimbată.
- **Teatru T1–T7:** rândurile de scenă închid scena; rândul de vorbitor = un nume cu litere mari înaintea lui `:` / `(` sau singur
  pe rând (două așezări găsite în cele 28 de piese: „NUME: replică” și „NUME” pe rând separat); se scot numele, didascaliile
  dintre paranteze și linia de dialog de la început; perechi fără suprapunere, în aceeași scenă, vorbitori diferiți, replici de
  1–80 de cuvinte; piesa cu acoperire sub 80 % iese întreagă. Fără tipar: întrebarea e replica omului.
- **Două lărgiri doar numărate** (nu intră; hotărăște centrul, **Î102**): D2b titlul fără precizarea de după virgulă
  („Mlăceni, Vâlcea” → „Mlăceni”); D3b o paranteză **și** apoi o apoziție.
- **Teste:** 11 (`tests/perechi.rs`, texte inventate de noi) + martorul în Python `tests/martor.py`, scris separat: pe cele trei
  intrări de la §3 dă **aceleași numere, cheie cu cheie (0 diferențe)**. `examples/arata.rs` tipărește perechile doar pentru
  citirea probei în afara hub-ului; nu se rulează pe TUF.

## 2. Pașii pe TUF (Laboratorul; prioritate mică, un fir, fără rețea, ~2 minute SOCOTIT; o singură sarcină grea odată)
```sh
B=<hub>/biblioteca; W=<dosarul wiki_nou plin>; D=~/laborator-sim/wiki-nou; R=~/biblioteca-kronos/wikipedia-ro
S=<dosarul bibliotecii>/wikisource-ro-20261201; P=<ieșirea `proverbe` a Wikicitatului, cea mutată la rândul 5 din LISTA.tsv>
sha256sum $D/articole_plin_v7.jsonl $R/rafturi-fdc52ada/rafturi.tsv $B/potrivire/domenii_c219.tsv $S/raft/curat.jsonl \
  $P/proverbe.jsonl $B/retete/perechi-ro/piese.tsv
(cd $B/unelte/perechi_ro && cargo build --release --offline -q && cargo test --release --offline -q)
mkdir -p ~/biblioteca-kronos/perechi-ro/numarare-20270102
nice -n 19 $B/unelte/perechi_ro/target/release/perechi_ro \
  --articole $D/articole_plin_v7.jsonl --rafturi $R/rafturi-fdc52ada/rafturi.tsv --domenii $B/potrivire/domenii_c219.tsv \
  --proverbe $P/proverbe.jsonl --texte $S/raft/curat.jsonl --piese $B/retete/perechi-ro/piese.tsv \
  > ~/biblioteca-kronos/perechi-ro/numarare-20270102/numaratori.json
python3 -I $B/unelte/perechi_ro/tests/martor.py <aceleași argumente> > /tmp/martor.json   # al doilea cititor al numerelor
```
**În hub vine doar** `numaratori.json` (numere și id-uri de piese), în `laborator-tuf/biblioteca/perechi-ro/numarare-20270102/`,
plus sumele de mai sus și comparația cu martorul: fiecare număr scris de martor trebuie să fie la fel în `numaratori.json`
(comparate cu `json.load`, cheie cu cheie; martorul scrie doar o parte din cheile pieselor).

## 3. Ce am măsurat eu pe copiile publice (MĂSURAT; în afara hub-ului, nepăstrat; nimic adus pe TUF)
| parte | intrarea mea | ce a ieșit |
|---|---|---|
| teatru | `texte_vechi` pe `rowikisource-20261201` (SHA-256 `485baae8…`, aceeași arhivă ca la B3), **fără** `curata_texte` | 28 de piese; **27 intră** (Hamlet: pagina e o listă de traduceri, acoperire 0); **7.639 de perechi**, 1.838 cu „?”; 87.732 + 90.743 = **178.475 de cuvinte** |
| proverbe | `proverbe` pe `rowikiquote-20261201` (SHA-1 `48f220b2…`) | 1.145 pe pagină, **501 perechi** (cum s-a măsurat la raft); 4.640 de cuvinte în întrebări (1.503 de tipar) + 2.544 în răspunsuri |
| definiții | `desface --plin` pe 25 de fluxuri bz2 din `rowiki-20261201`, alese după SHA-256 („20270102b⇥nr”): 941 de articole, 715 ≥ 300 de caractere; **fără filtrul raftului** (`rafturi.tsv` e doar pe TUF) | **208 perechi (29,1 % din 715)**; afară: cu titlul nepotrivit 279 (**D2b ar aduce 141**, aproape toate „Sat, Județ”), `[…]` în frază 142, fără „este / sunt” 71 (D3b: 1), fără frază 10, liste 5; ~24,6 cuvinte pe răspuns |

**Predicția pentru TUF (scrisă înainte):** definiții **25.000–50.000** de perechi (~29 % din ~125.000 de articole fără biografii,
SOCOTIT; **mai puțin decât 60.000–100.000 din propunere**: acolo socoteam pe wikitext, iar după desfacere 20 % din primele
fraze au `[…]` și 20 % au titlul cu virgulă), ~0,6–1,2 mil. de cuvinte în răspunsuri; proverbe **501**; teatru **7.500–7.700**
(textul raftului trece prin `curata_texte`, care schimbă doar litere și semne, nu rânduri; piesele scoase de regula celor 70 de ani
apar cu `"lipsa": true`).

## 4. Proba mea (30 luate după SHA-256 al rândului, sămânța scrisă înainte; citite de mine în copiile publice)
- **Teatru, proba 1** (sămânța `20270102t`): 28 curate · **2 cu resturi**: într-un cântec de cor, rândurile de vorbitor
  „BALTAG — ZULNIA” și „… - SOTIR și CORUL” nu erau prinse și rămâneau în replică; într-o replică, un rând care pare nota
  editorului la o vorbă latinească (*Răzvan și Vidra*; rămâne, e în textul paginii). **Am îndreptat regula T2** (numele poate avea
  `—` `–` și „și” / „cu” între două nume) și am repetat: **proba 2** (`20270102u`): **29 curate · 1 în altă limbă** (replici în
  franceză, scrise așa de autor, *Chirița în provincie*) · 0 cu nume rămase · 0 didascalii rămase · 0 replici amestecate. **29 / 30.**
- **Proverbe** (`20270102p`): **27 potrivite** · 2 cu „explicația” care nu e tâlc (o continuare a proverbului; un loc: „în
  bostănărie”) · **1 proverb vulgar** (conținut pentru adulți, punctul 3) → **Î102 (3)**. **27 / 30 = 90 %**, la limită.
- **Definiții** (`20270102d`, pe proba fără filtrul raftului): **30 / 30 cu text neschimbat și frază de definiție**; de știut: 1
  despre un om în viață (pe TUF iese prin `IN_VIATA`) și deci „Ce este …?” despre un om; 1 „este situat la …” (loc, nu definiție);
  **21 / 30 sunt cioturi de tipar** (arii protejate cehe, orașe slovace, plante): pe TUF multe ies prin `AFARA_AUTOMAT`, restul se
  văd pe domeniu (D05) în numărătoare.
- Proba de 30 pentru Adrian (10 definiții, 10 proverbe, 10 perechi de teatru) o scrie v0.2, după numărătoarea de pe TUF și Î102.

## 5. Atribuirea (ce cere licența, lângă date)
Definițiile: Wikipedia RO, CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`), ca la raft. Proverbele: Wikicitat RO,
CC BY-SA 4.0. Teatrul: Wikisource RO, CC BY-SA 4.0 pentru pagini, operele în domeniul public (regula celor 70 de ani).
Eticheta raftului: „perechi așezate de un program din text scris de oameni (textul neschimbat; întrebarea = replica dinainte
sau un tipar fix)”.

## 6. v0.2 — scrierea perechilor și proba pentru Adrian (2 ian 2027, ~16:12, tura a șaptezeci și treia; nota centrului 16:03)
Raftul rămâne **„numărat”**, nu „gata”, până citește Adrian proba de 30. Textul perechilor rămâne pe TUF; în hub vin doar numere,
id-uri și sume.

### 6a. Unealta: `perechi_ro` **0.2.0** (regulile S1–S4 în capul și la sfârșitul lui `src/lib.rs`)
- **`--scrie DOSAR`**: scrie `definitii.jsonl`, `proverbe.jsonl`, `teatru.jsonl` (doar părțile cerute) și `ATRIBUIRE.txt`. Un rând:
  `id`, `parte`, `sursa` (titlul articolului / pagina / titlul piesei), `domenii` (doar la definiții), `intrebare`, `raspuns`,
  `cuvinte_tipar`, `cu_semn` (doar la teatru). Id-urile (S1): `d:<id articol>`, `p:<rândul din proverbe.jsonl>`, `t:<piesă>:<a câta pereche>`.
  Perechile sunt exact cele numărate (aceleași reguli D1–D6, P1–P4, T1–T7); în `numaratori.json` intră rândurile, octeții și SHA-256 ale fiecărui fișier.
- **Regula 2b pe definiții** (Î103 (1) „da”): `--categorii … --in-viata-nasteri`, la fel ca `numara_domenii` 0.4.0 (același cod al
  regulii); articolele prinse se numără la `in_viata_nascut` și nu dau pereche.
- **Lista de scos a proverbelor** (Î102 (3) (a)): `--proverbe-scoase de-scos.tsv` (a cititorului Laboratorului, pe rândul din
  `proverbe.jsonl` cu SHA-256 `fb6d5833…`; **MĂSURAT de mine: copia mea publică, scoasă cu `proverbe` din `rowikiquote-20261201`, are
  exact această sumă**, deci numerele de rând se potrivesc). Se scot **toate cele 18** (10 `VULGAR`, 1 `URA`, 7 `INDOIALA`: varianta mai
  strictă până hotărăște centrul, **Î104**); `--pastreaza-cod INDOIALA` le-ar lăsa pe cele 7.
- **Proba** (S4): `--proba-saminta S --proba-n 10 --proba-iesire DOSAR` → `proba.md` (de citit: întrebare, răspuns, sursa, „bine / nu”)
  și `proba_ids.tsv` (doar id-uri și SHA-256). Alegerea = cele 10 perechi cu rangul SHA-256(`S⇥id`) cel mai mic, în fiecare parte.
  **Sămânța, scrisă înainte: `20270102-adrian`.**
- Fără opțiunile noi, numerele sunt cele din 0.1.0, la octet (afară de versiune).
- **Teste: 16** (11 vechi + 5 noi în `tests/scrie.rs`, cu texte inventate) + **martorul** `tests/martor.py` (0.2.0: scrie și el perechile,
  cu regula 2b și lista de scos scrise din nou în Python) + `tests/compara_scrise.py` (compară perechile rând cu rând, ca obiecte JSON).

### 6b. Ce am rulat eu pe copiile publice (MĂSURAT; în afara hub-ului, nepăstrat)
| parte | intrarea | 0.2.0 a scris | martorul |
|---|---|---|---|
| proverbe | `proverbe.jsonl` din `rowikiquote-20261201` (SHA-256 `fb6d5833…` = al Laboratorului) + `de-scos.tsv` | **483** (= 501 − 18; `scoase_din_lista` 10 / 7 / 1) | 483, **0 diferite**, numerele la fel |
| teatru | `texte_vechi` pe `rowikisource-20261201` (SHA-256 `485baae8…`), fără `curata_texte` | **7.639** (27 de piese) | 7.639, **0 diferite**, numerele la fel |
| definiții | texte inventate (6 articole, 2 oameni născuți după 1926 fără deces) | 3 perechi, `in_viata_nascut` 2 | la fel, 0 diferite |
Definițiile pe Wikipedia nu le-am rulat acum: drumul lor de numărare e cel din 0.1.0 (proba mea 30 / 30), iar scrierea e aceeași
pentru toate părțile; cifra adevărată o dă rularea de pe TUF (§6c).

**Citirea mea (20 de perechi scrise, sămânța `20270102-proba-mea`, 10 proverbe + 10 teatru):** toate 20 au forma bună (întrebarea și
răspunsul întregi, fără nume de personaje, fără didascalii, fără text schimbat). De știut pentru Adrian: la proverbe 1 e latinesc cu
traducerea lui („Dum spiro spero”) și 1 explicație are o greșeală a omului („functioneză”, lăsată: textul e neschimbat); la teatru
**5 din 10 sunt replici scurte care nu spun nimic fără scenă** („Bravos!” → „Economică...”). MĂSURAT pe cele 7.639: **3.599 (47 %)
au o replică de cel mult 3 cuvinte** (1.182 de un cuvânt). Nu schimb regula acum; dacă Adrian vrea, o regulă T8 („ambele replici de
cel puțin 4 cuvinte”, ~4.040 rămase) se poate întâi doar număra (**Î104 (3)**).

### 6c. Pașii pe TUF (Laboratorul; prioritate mică, un fir, fără rețea; ~2–3 minute SOCOTIT, cât M-113 + scrierea ~60 MB)
```sh
# aceleași variabile ca la §2; în plus:
C=$R/categorii/categorii.jsonl                      # cel din rularea §9c a rețetei wikipedia-ro-domenii (M-113)
L=<hub>/laborator-tuf/biblioteca/perechi-ro/proverbe-vulgare-20270102/de-scos.tsv
O=~/biblioteca-kronos/perechi-ro/perechi-20270102; P2=~/biblioteca-kronos/perechi-ro/proba-adrian-20270102
sha256sum $D/articole_plin_v7.jsonl $R/rafturi-fdc52ada/rafturi.tsv $B/potrivire/domenii_c219.tsv $S/raft/curat.jsonl \
  $P/proverbe.jsonl $B/retete/perechi-ro/piese.tsv $C $L
(cd $B/unelte/perechi_ro && cargo build --release --offline -q && cargo test --release --offline -q)   # 16 teste
A="--articole $D/articole_plin_v7.jsonl --rafturi $R/rafturi-fdc52ada/rafturi.tsv --domenii $B/potrivire/domenii_c219.tsv \
   --categorii $C --in-viata-nasteri --proverbe $P/proverbe.jsonl --proverbe-scoase $L \
   --texte $S/raft/curat.jsonl --piese $B/retete/perechi-ro/piese.tsv"
mkdir -p $O $P2
nice -n 19 $B/unelte/perechi_ro/target/release/perechi_ro $A --scrie $O \
  --proba-saminta 20270102-adrian --proba-n 10 --proba-iesire $P2 > $O/numaratori.json
python3 -I $B/unelte/perechi_ro/tests/martor.py $A --scrie /tmp/martor-perechi > /tmp/martor.json
python3 -I $B/unelte/perechi_ro/tests/compara_scrise.py $O /tmp/martor-perechi
sha256sum $O/*.jsonl
```
**Verificările (scrise înainte de rulare; trebuie să treacă toate):**
- **V1** sumele: cele de la §2 la fel ca în M-113; `proverbe.jsonl` = `fb6d5833…`; `de-scos.tsv` = cel din hub.
- **V2** 16 teste verzi.
- **V3 definiții:** `in_viata_nascut` + `numarate_pe_raft` = **170.699** (M-113) și `numarate_pe_raft` = **165.278**
  (`total_reuniune.articole` din `viata-20270102/numaratori.json`); `total.perechi` ≤ 50.064 și D08 ≤ 2.575. Predicția mea: definiții
  **48.000–50.000** (2b scoate mai ales biografii, iar biografiile dau puține perechi: „a fost” nu intră; SOCOTIT), D08 **1.500–2.500**.
- **V4 proverbe:** `in_lista_de_scos` 18, `scoase_din_lista` {INDOIALA 7, URA 1, VULGAR 10}, `total.perechi` **483**.
- **V5 teatru:** `total.perechi` = **7.586** (la fel ca M-113: scrierea nu schimbă numărarea).
- **V6** la fiecare fișier: `randuri` = `total.perechi` al părții, iar `sha256sum` = suma din `scrise`.
- **V7 martorul:** fiecare număr al martorului e la fel în `numaratori.json` (cheie cu cheie, cu `json.load`; martorul nu scrie
  `scrise` / `proba`) și `compara_scrise.py` spune **„LA FEL”**.
- **V8 proba:** `proba_ids.tsv` are 30 de perechi (10 + 10 + 10); `proba.md` se deschide și are 30 de „bine / nu”.
**În hub vin doar:** `numaratori.json` și `proba_ids.tsv`, în `laborator-tuf/biblioteca/perechi-ro/perechi-20270102/`, plus sumele V1
și rezultatele V1–V8. **`proba.md` (text public, CC BY-SA) nu intră în hub:** merge la Adrian pe telefon, pe legătura privată, dacă
centrul și Laboratorul hotărăsc așa (nota centrului 13:01); răspunsurile lui („bine / nu”, pe id) le aduce centrul.

## 7. v0.3 — întrebări reale din rubricile de întrebări + definiții alese (2 ian 2027, 17:37–18:10, tura a șaptezeci și patra; nota centrului 17:35)
Adrian n-a primit proba v0.2 (DECIZII 2 ian 17:30, 17:34). Cererea lui: întrebări și răspunsuri **scrise de oameni**, din rubrici de
întrebări cu licență liberă; numele scoase sau înlocuite. Licențele și mărimile surselor: `rafturi/discutii.md` §11 (pe scurt: în română
doar **Oracolul** e o rubrică de întrebări adevărată; Cafeneaua e aproape toată despre Wikipedia; „Your Europe” și baza Mozilla nu).

### 7a. Unealta: `perechi_ro` **0.3.2** (regulile în `src/lib.rs`, „întrebări reale” și „definițiile alese”; 22 de teste)
- **`--fire fire.jsonl --perechi-fire perechi.jsonl`** (ieșirea lui `discutii --anonim` din `pachet_kronos`): perechea = primul mesaj al
  firului + **primul răspuns al altui om**, cum le scoate `discutii` (semnături, date, nume de utilizatori deja scoase / înlocuite cu un
  cuvânt neutru — `ANONIM.md`). **Textul nu se schimbă**; doar se alege, după F1–F15 (an ≤ 2022; fără semn de nume; fără e-mail, IP,
  telefon; doar română; cu „?”; întrebarea ≥ 5 cuvinte, răspunsul 20–400; fără simple trimiteri; fără cereri lipite; fără fire despre
  Wikipedia; fără ocări; fără dubluri; fără resturi de editor / găuri `[…]`; fără piraterie). **G1:** în perechea scrisă, deasupra
  întrebării stă titlul firului (tot scris de om), numărat separat (`cuvinte_titlu`). Semnul **`delicat`** (religie, politică, etnii,
  boli și medicamente, violență) nu scoate, dar pune perechea în `intrebari_delicate.jsonl` (punctul 3; hotărăște Adrian).
- **`--definitii-domenii D02,D04,D05,D06,D08`** (cere `--categorii`): A1 doar domeniile cerute; A2 fără cioturi (sub 100 de cuvinte);
  A3 fără cifre în titlu (asteroizii „12345 …”, NGC / IC); A4 fără categoriile din `CATEGORII_AFARA` (asteroizi, galaxii, stele, firme,
  companii, mărci …); A5 întrebarea doar pentru titluri de cel mult 4 cuvinte. Numărate la `nealese`. **De știut:** la D08 (oameni mari)
  regula D3 de la 0.1 („este / sunt”, nu „a fost”) lasă puține biografii — cei morți încep cu „a fost”; n-am schimbat-o (Î106 (3)).
- **`--proba-parti definitii,intrebari`**: proba doar din părțile acestea. Fără opțiunile noi, numerele 0.2 rămân la fel (aceleași căi).
- **Martorul Python** nu are încă F1–F15 / A1–A5 (lipsă spusă; testele Rust au cazuri pentru fiecare regulă).

### 7b. Ce am rulat eu (MĂSURAT, pe copia publică, în afara hub-ului, nepăstrată)
Intrarea: cele 15 bucăți bz2 ale paginilor `Wikipedia:Oracol/Arhivă/2008`…`/2022` din `rowiki-latest-pages-articles-multistream`
(1 ian 2027; 1.959.499 o. aduși după index), puse într-o arhivă de probă (`52feb79e…9dbd`), apoi `discutii --prefix Wikipedia:Oracol
--anonim --desfacere plin --formule latex --cod pastrat` (`pachet_kronos` din hub, neschimbat): **625 de fire, 616 perechi**
(`fire.jsonl` `8b691b09…2654`, `perechi.jsonl` `a5512761…dabfc`). Apoi `perechi_ro` 0.3.2:
| | perechi | cuvinte (întrebare + răspuns) |
|---|---|---|
| citite | 616 | 54.305 |
| **`intrebari.jsonl`** | **115** | 4.477 + 7.217 = **11.694** (+ 370 ale titlurilor) |
| `intrebari_delicate.jsonl` | 30 | 1.755 + 2.527 = 4.282 |
Scoase (primul motiv): SCURT 169, FARA_SEMN 110, INTERN 66, LIMBA 59, TRIMITERE 30, DATE 12, RESTURI 11, CEARTA 6, FARA_AN 4, LIPIT 2,
NUME 1, PIRATERIE 1. **Regula de alegere aruncă 76 % din Oracol** (punctul 6 → Î106).

### 7c. Proba mea (citită cuvânt cu cuvânt; trei probe de câte 30, fiecare pe perechi noi; sămânțele `20270102-biblioteca`, `-2`, `-3`)
| proba | reguli | curate | cu resturi | nume rămas | despre Wikipedia (scăpate) | glumă / nu răspunde | altele |
|---|---|---|---|---|---|---|---|
| 1 | 0.3.0 | **22** | 5 (antetul „Salt la: Navigare”, o întrebare nouă lipită în același rând, titluri englezești de legături, „()” rămase) | 0 | 2 | — (2 „nu răspunde” numărate curate) | 1 trimitere la piraterie |
| 2 | 0.3.1 | **21** | 4 (urma înlocuirii numelui „Dragă interlocutorul”, o dată de semnătură rămasă, 2 găuri `[…]`) | 0 | 3 (`Discuție:`) | 2 (ironie; o glumă cu un „fapt” inventat) | — |
| 3 | 0.3.2 | **20** | 4 („(adus de la cafenea,)”, „D-ule interlocutorul”, o legătură scoasă care lasă gol) | **1** (un prenume lăsat sub întrebare) | 3 | 2 (o parodie pseudo-științifică; o glumă) | — |
Altă limbă 0, text generat / tradus automat 0, dubluri 0 în toate trei. **Sub 27 / 30 de trei ori → nu îndrept mai departe singur**
(regula de la `rafturi/discutii.md` §3c): întreb centrul (**Î106**). Ce am văzut: întrebările sunt bune (cultură generală, limbă,
matematică, fizică, calculatoare, traduceri); stricăciunile vin (a) din urmele anonimizării (cuvântul neutru pus în adresări), (b) din
răspunsurile despre editarea Wikipediei, (c) din glumele voluntarilor. **Proba 3 a găsit un nume lăsat** (un prenume singur pe rând,
sub întrebare): condiția „0 nume” nu e îndeplinită.

### 7d. Pe TUF (Laboratorul) — DOAR după Î106; ~3–4 min SOCOTIT, fără rețea, prioritate mică
```sh
P=<hub>/echipa-25/e25-pachete/pachet_kronos; B=<hub>/biblioteca
A=<arhiva rowiki-latest-pages-articles.xml.bz2 din 24 dec>; S=94929cf0156ff4557458b07cdac36185df4e56d353734d462ff8dd224b5291a2
O=~/biblioteca-kronos/perechi-ro/perechi-v03-20270102; P3=~/biblioteca-kronos/perechi-ro/proba-adrian-v03
(cd $P && cargo build --release --offline -q) && (cd $B/unelte/perechi_ro && cargo build --release --offline -q && cargo test --release --offline -q)  # 22 teste
nice -n 19 $P/target/release/discutii --arhiva $A --sha256-sursa $S --prefix "Wikipedia:Oracol" --prefix "Wikipedia:Cafenea" \
  --anonim --desfacere plin --formule latex --cod pastrat --iesire $O/fire
# aceleași variabile D, R, C ca la §6c, pentru definiții:
nice -n 19 $B/unelte/perechi_ro/target/release/perechi_ro --fire $O/fire/fire.jsonl --perechi-fire $O/fire/perechi.jsonl \
  --articole $D/articole_plin_v7.jsonl --rafturi $R/rafturi-fdc52ada/rafturi.tsv --domenii $B/potrivire/domenii_c219.tsv \
  --categorii $C --in-viata-nasteri --definitii-domenii D02,D04,D05,D06,D08 \
  --scrie $O/perechi --proba-parti definitii,intrebari --proba-saminta 20270103-adrian --proba-n 15 --proba-iesire $P3 > $O/numaratori.json
sha256sum $O/fire/*.jsonl $O/perechi/*.jsonl
```
**Verificările (scrise înainte):** V1 suma arhivei = `94929cf0…`; 22 de teste verzi. V2 `intrebari.pe_tip.oracol.citite` între 600 și 680
(aici 616 pe copia din ian.); `intrebari.total.perechi` al Oracolului + Cafenelei: **predicția mea 150–600** (Oracol ~115; Cafeneaua
e ~93 % despre Wikipedia, iar F11 o taie). V3 `definitii.nealese` are toate cele 5 chei; `definitii.total.perechi` **predicția
15.000–30.000** (din 50.064: A1 taie D01 / D03 / D07 / D09, A3–A4 asteroizii și firmele). V4 `proba.perechi` = 30 (15 + 15).
**În hub:** `numaratori.json` și `proba_ids.tsv` în `laborator-tuf/biblioteca/perechi-ro/perechi-v03-20270102/`. `proba.md` nu intră în hub.
