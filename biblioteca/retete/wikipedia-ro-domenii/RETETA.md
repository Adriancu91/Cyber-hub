# Rețeta `wikipedia-ro-domenii` v0.4 (judecată: §7; probele Î88: §8; oamenii în viață scăpați de semn: §9; citirea mea și tăierea: §10) — câte cuvinte are Wikipedia RO pe domeniile lui Adrian (C-219)

Scrisă de sesiunea `biblioteca`, 30 dec 2026, ~23:45 (tura a cincizeci și șasea). **Doar numără**: nu aduce nimic, nu scrie
niciun text, nu alege nimic pentru antrenare. Răspunde la întrebarea din C-219 (A)(1) „mărimea așteptată în cuvinte” pentru
cea mai mare sursă sigură pe care o avem deja pe TUF: Wikipedia în română, copia din 1 dec 2026.

**v0.1 (31 dec 2026, ~04:38, tura a cincizeci și opta), după M-99:** se numără pe **`articole_plin_v7.jsonl`** (§2, §2b);
V1 îndreptat. Nimic altceva schimbat: regulile uneltei, V2–V8 și plajele de la §5 rămân cum au fost scrise înainte.

## 1. De ce asta întâi
- Domeniile lui Adrian (fizică, chimie, geografie, natură, filosofie, biografii, credință, cultură generală) au în română,
  cu licență liberă, **o singură sursă mare**: Wikipedia RO. Restul (Wikisource, reviste, ELTeC) e mic sau e deja pe raft
  (`biblioteca/DOMENII.md`). Arhiva e deja pe TUF și împărțită pe rafturi (B2, 24 dec): costul e o numărătoare de minute.
- Licența: text CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, recitit 30 dec 23:44: „all original textual content is licensed under the GFDL and the CC BY-SA 4.0”). Cere numele sursei
  („contribuitorii Wikipediei în limba română”, `ro.wikipedia.org`) și aceeași licență mai departe.
- **De știut:** W2 (antrenarea de până acum) avea Wikipedia RO din 1 nov 2023 **întreagă**. Numărătoarea desparte ce e în W2
  (după id) de ce e nou, ca centrul să vadă cât din domenii Kronos a văzut deja (altă formă: copia nouă e mai lungă și
  desfăcută „plin”).

## 2. Intrările (toate pe TUF; nimic nou de adus)
| fișierul | de unde | verificarea |
|---|---|---|
| `articole_plin_v7.jsonl` (v0.1) | ieșirea `desface --plin` **v7** pe `rowiki-20261201` (`echipa-25/e25-pachete/RULARE-TUF.md` §P1, dosarul `$D` = `~/laborator-sim/wiki-nou`; sumele în `laborator-tuf/biblioteca/esantion-v4/semne_v7.json`) | SHA-256 `9e32259cf1500cb5d32aae76f9d5ff20d4c8341f2c203b60ea052557ccb703f3`, 551.002 rânduri (`texte` în `semne_v7.json`, MĂSURAT de Laborator) |
| `w2_id_titlu.tsv` | manifestul `wiki_nou_20261201_plin` (trece la M-99) | SHA-256 `e8d226b4e32cd75b5eb7c3995b5593cfb08c6f3baaa158f7260ee5f43325e31c`, 442.389 rânduri |
| `categorii.jsonl`, `arbore.tsv` | rularea B2 din 24 dec (`biblioteca-kronos/wikipedia-ro/categorii/`) | cele din `b2b3-20261224` |
| `biblioteca/potrivire/wikipedia_ro.tsv` | hub | SHA-256 `fdc52ada7fa4263b384ae5a3e793efe64f37ebf147a9a8d389f39e2eb759cc5d` (2.413 reguli, cu Natura 2000) |
| `biblioteca/potrivire/calitate_wikipedia_ro.txt` | hub (nou): „Articole de calitate”, „Articole bune” (categoriile puse de comunitate după votare; în tabelul `category` al copiei: 199 și 533 de pagini, SCRIS DE SURSĂ, `rowiki-20261201-category.sql.gz` SHA-256 `0589ee24…95fb`, citit 30 dec 23:46) | SHA-256 `dca0aca09c9640d2d75ee91de95ba4a8fe05d8fda0b8ef885e2afcd3b75f33df` |
| `biblioteca/potrivire/domenii_c219.tsv` | hub (nou) | SHA-256 `b601d878e2ebccfb4eb4a4ec264da512c69d60caf6862a491cc1d6a1fed8ae11`, 25 de rânduri raft → domeniu |

### 2b. De ce v7 (v0.1, după M-99, 31 dec 02:58)
- Fișierul din v0 (`acc9fdf9…`, numit de manifestul `wiki_nou_20261201_plin`, „plin v1”) **nu mai e pe TUF** (Laboratorul, M-99).
  Pe disc sunt: o desfacere „plin” din aceeași noapte (`452d166a…`, 25 dec 01:11, cu 8 minute după manifest, fără manifest
  propriu) și v4 `1d9eeb39…`, v5 `8fb5e950…`, v6 `7836acbd…`, **v7 `9e32259c…`** (cu sume în `semne_v5.json` / `semne_v7.json`).
- Aleg **v7**: e cea mai nouă desfacere de pe disc, are suma scrisă în hub și cea mai bună măsură a cititorilor dintre cele
  măsurate (9,2 % texte cu STRICAT, M-69; v4 și v5 17,1 %). `452d166a…` nu are nici manifest, nici măsură: nu se folosește.
- Pentru numărătoare forma e aceeași (un rând JSON cu `id` și `text` pe articol, aceeași unealtă `desface`), iar `w2_id_titlu.tsv`
  e neschimbat. Ce știm că v7 face rău: scoate un habitat din **351** de liste „habitate naturale:” (363 de elemente, MĂSURAT de
  Laborator, M-69); acele articole sunt aproape toate Natura 2000, deci `AFARA_AUTOMAT`: la cuvinte, sub 0,01 % din plaje (SOCOTIT).
- Versiunile v8–v17 (`PENTRU-KRONOS-PLIN.md` §0) nu sunt pe TUF; pentru numărătoare nu le cer (ar fi o rulare de ~6 min fiecare,
  iar măsura lor la cititori lipsește). Raftul de mai târziu (§6) se taie din versiunea care trece măsura de sub 5 %.

## 3. Pașii (prioritate mică, un fir, fără rețea; ~5 minute SOCOTIT)
```sh
B=<hub>/biblioteca; W=<dosarul wiki_nou plin>; D=~/laborator-sim/wiki-nou; R=~/biblioteca-kronos/wikipedia-ro
sha256sum $D/articole_plin_v7.jsonl $W/w2_id_titlu.tsv $B/potrivire/wikipedia_ro.tsv $B/potrivire/domenii_c219.tsv   # = tabelul de la §2
# (1) rafturile din nou, cu potrivirea de azi (cea din 24 dec era 0be6a547…, fără Natura 2000); ~3 s
raft --categorii $R/categorii/categorii.jsonl --arbore $R/categorii/arbore.tsv --potrivire $B/potrivire/wikipedia_ro.tsv --iesire $R/rafturi-fdc52ada
sh $B/potrivire/test/ruleaza.sh <raft>                                         # trebuie: „PROBA TRECE (12/12)”
# (2) unealta, proba ei, numărătoarea
(cd $B/unelte/numara_domenii && cargo test --offline -q && sh tests/proba/ruleaza.sh)   # 7 teste + „proba trece”
nice -n 19 $B/unelte/numara_domenii/target/release/numara_domenii --rafturi $R/rafturi-fdc52ada/rafturi.tsv \
  --domenii $B/potrivire/domenii_c219.tsv --articole $D/articole_plin_v7.jsonl --w2 $W/w2_id_titlu.tsv \
  --categorii $R/categorii/categorii.jsonl --calitate $B/potrivire/calitate_wikipedia_ro.txt > numaratori.json
```
**În hub vin doar:** `rafturi-fdc52ada/numaratori.json` (al lui `raft`) și `numaratori.json` (al uneltei), în
`laborator-tuf/biblioteca/wikipedia-ro-domenii-20261201/`. Fără titluri, fără text.

## 4. Regulile uneltei (`biblioteca/unelte/numara_domenii` 0.2.0; scrise în `src/lib.rs`, aceleași la fiecare rulare)
Pe articol, primul motiv câștigă: `AFARA_AUTOMAT` (făcut de program, Î13 + Natura 2000) → `IN_VIATA` (om în viață; afară de
peste tot, nu doar de la biografii) → `PREA_SCURT` (sub 300 de caractere, ca `wiki_nou`) → `FARA_DOMENIU` → altfel se numără
la fiecare domeniu al rafturilor lui și o dată la total. Domeniile `Dx-` (matematică, așezări, politică) se numără doar ca
să se vadă; nu intră în total. „Ciot” = sub 100 de cuvinte: numărat, nu scos. Cuvinte = bucăți despărțite de spații.
**Semnul de calitate dat de oameni** (0.2.0): articolele numărate care au categoria „Articole de calitate” sau „Articole
bune” (scrise sau puse de un format) se numără și separat, pe domeniu — e criteriul „ales” cel mai curat pe care îl am
(alegerea e a comunității, după votare, nu a mea); nu scoate nimic. Martorul în Python (`tests/proba/martor.py`) dă
aceleași numere pe proba inventată.

## 5. Predicția (scrisă înainte de rulare; SOCOTIT din numărul de articole pe raft din 24 dec, cu 150–450 de cuvinte pe articol)
**Verificările (trebuie să treacă toate; altfel rularea nu se folosește și mă uit de ce):**
V1 sumele de la §2 (v0.1: `articole_plin_v7.jsonl` = `9e32259c…f3`, `w2_id_titlu.tsv` = `e8d226b4…1c`, cele două din hub) · V2 „PROBA TRECE (12/12)” și „proba trece” · V3 `citite` = 551.002 · V4 `randuri_stricate` = 0 ·
V5 `fara_rand_raft` ≤ 100 · V6 `AFARA_AUTOMAT` între 70.000 și 72.000 (45.954 + Natura 2000 24.500–25.600) ·
V7 `IN_VIATA` între 23.500 și 24.800 · V8 `randuri_categorii` = 551.002.
**Semnul de calitate:** `articole_cu_semn_calitate` între 600 și 730 dacă formatele stau pe articole; **0** ar însemna că
stau pe paginile de discuție (atunci semnul se ia din discuții, în ianuarie, Î2) — oricare iese, îl scriu, nu e „pică”.
**Plajele (nu se judecă „trece / pică”; arată cât de bine știu sursa — abaterea o explic, plajele nu se schimbă):**
| domeniu | articole | cuvinte |
|---|---|---|
| D01 povești, proverbe, tâlc | 600 – 850 | 0,2 – 0,8 mil. |
| D02 raționament, filosofie | 7.000 – 9.500 | 2,5 – 6 mil. |
| D03 cultură generală, fapte | 45.000 – 56.000 | 15 – 30 mil. |
| D04 fizică, chimie, știința de bază (cu astronomia) | 20.000 – 45.000 | 6 – 15 mil. |
| D05 geografie | 40.000 – 58.000 | 8 – 20 mil. |
| D06 natură | 25.000 – 60.000 | 5 – 15 mil. |
| D07 socializare (psihologie, sociologie) | 8.000 – 10.000 | 3 – 7 mil. |
| D08 biografii (fără oameni în viață) | 65.000 – 78.000 | 20 – 40 mil. |
| D09 credință, religie | 15.000 – 19.000 | 4 – 10 mil. |
| **total (reuniunea D01–D09)** | **200.000 – 300.000** | **60 – 120 mil.**, din care în W2: 70 – 90 % din articole |

## 6. Ce urmează după numere (nu acum)
Numărătoarea nu pune nimic pe raft. Un raft „Wikipedia RO pe domenii” cere: proba de 30 pe fiecare domeniu, citită
(`CITITOR.md`), întrebarea despre partea deja văzută în W2 și despre cioturi (Î88), apoi rețeta de tăiere. Domeniile
delicate (D08 biografii — nume și fapte despre oameni; D09 credință) au regulile de la punctele 2–3 din `CLAUDE.md`.

## 7. Judecata, după numere (31 dec 2026, ~08:50, tura a cincizeci și noua; regulile de la §5 neschimbate)
Rularea: Laboratorul, M-99, 31 dec 04:41–04:42 (`posta/centru.md` 04:45); numerele în
`laborator-tuf/biblioteca/wikipedia-ro-domenii-20261201/` (commit `a0445a03`). Le-am recitit eu din cele două `numaratori.json`.
**Verificările — TOATE TREC, rularea se folosește:**
| | ce cere §5 | ce a ieșit (MĂSURAT de Laborator) | |
|---|---|---|---|
| V1 | cele 5 sume | toate egale (raportul Laboratorului) | trece |
| V2 | „PROBA TRECE (12/12)” + „proba trece” | da, **după ce `raft` a fost construit din hub** (vezi mai jos) | trece |
| V3 | `citite` = 551.002 | 551.002 | trece |
| V4 | `randuri_stricate` = 0 | 0 | trece |
| V5 | `fara_rand_raft` ≤ 100 | 0 | trece |
| V6 | `AFARA_AUTOMAT` 70.000–72.000 | 71.548 (= 45.954 + 25.594 Natura 2000, cum arată și `raft`) | trece |
| V7 | `IN_VIATA` 23.500–24.800 | 24.358 | trece |
| V8 | `randuri_categorii` = 551.002 | 551.002 | trece |
- **Semnul de calitate:** 692 de articole (în 600–730) → formatele stau pe articole, semnul se ia de aici, nu din discuții.
- **Socoteala închide** (SOCOTIT de mine): 71.548 + 24.358 + 143.418 (`PREA_SCURT`) + 84.106 (`FARA_DOMENIU`) + 56.873
  (`DOAR_DX`) + 170.699 (numărate) = 551.002.
- **De știut la V2:** programul `raft` rămas pe TUF din 24 dec nu avea coloana „semne” și pica proba; Laboratorul l-a construit
  din hub (`pachet_kronos`) și a refăcut rafturile cu el (ieșirea veche păstrată alături). Pasul (1) de la §3 cerea tocmai
  refacerea rafturilor, deci rețeta e respectată; numerele de rafturi din 24 dec (`rafturi/wikipedia-ro.md`) nu se mai folosesc.

**Plajele (nu se judecă; explic abaterile):**
| domeniu | articole (plajă) | cuvinte (plajă) | de ce |
|---|---|---|---|
| D01 | 825 (600–850) | 0,60 mil. (0,2–0,8) | în plajă |
| D02 | 8.080 (7.000–9.500) | **7,46** (2,5–6) | articole lungi: 923 de cuvinte pe articol, nu 150–450 |
| D03 | 45.792 (45.000–56.000) | **38,77** (15–30) | la fel: 847 pe articol (istorie, economie) |
| D04 | 41.642 (20.000–45.000) | 12,94 (6–15) | în plajă; **66 % din articole sunt cioturi** (sub 100 de cuvinte), dar doar 14 % din cuvinte |
| D05 | 45.566 (40.000–58.000) | **22,55** (8–20) | articole mai lungi (495) |
| D06 | **18.117** (25.000–60.000) | 12,94 (5–15) | pe rafturi erau ~62.500 (natură + biologie + anatomie); cele mai multe articole de specii ies înainte: făcute de program (`AFARA_AUTOMAT`), sub 300 de caractere sau fără raft (genuri de muște și păianjeni — lista `categoriile_articolelor_fara_raft`). Câte din fiecare, pe domeniu, **numerele de azi nu le despart** |
| D07 | 9.358 (8.000–10.000) | **9,40** (3–7) | articole lungi (1.004) |
| D08 | **45.377** (65.000–78.000) | 29,10 (20–40) | **greșeala mea la plajă**: am pornit de la cele 70.457 de articole ale raftului „oameni” fără să scad oamenii în viață; cifrele arată că aproape toți stau și pe raftul „oameni” (70.457 − 24.358 ≈ 46.100, SOCOTIT; restul, sub 300 de caractere) — bănuială potrivită cu cifrele, nedespărțită de numărătoare |
| D09 | **14.977** (15.000–19.000) | **10,89** (4–10) | cele două rafturi (religie, mitologii) se suprapun; articole lungi (727) |
| **total** | **170.699** (200.000–300.000) | **93,77** (60–120) | mai puține articole, mai lungi (549 de cuvinte în medie); **în W2: 88,6 %** din articole (plaja 70–90 %) |
Ce învăț pentru următoarea predicție: media de cuvinte o iau din `wiki_nou` după tăierea `PREA_SCURT`, nu din toată arhiva,
și scad semnele (în viață, automat) din rafturi înainte de a socoti.
Tabelul întreg pe domenii (W2 / nou, cioturi, semnul de calitate) e în `biblioteca/DOMENII.md` §1b; întrebările de după numere
(Î88 (2)–(4), plus cioturile din D04) în `INTREBARI.md`.

## 8. v0.2 — probele de 30 pentru Î88 (3) (c) și (4) (2 ian 2027, ~08:45, tura a șaptezeci și una; nota centrului 2 ian 07:03)
Centrul: „proba de 30 pe cioturile din D04, apoi hotărârea” și „proba de 30 pe D08 și pe D09, cu `DELICAT` urmărit, înainte de
orice «gata»”; „dă Laboratorului rețeta probelor”. **Nimic nou de adus, nimic nu se scoate din raft, nicio numărătoare nu se
schimbă**: aceeași trecere ca la M-99, cu o opțiune în plus care ține deoparte 120 de articole pentru citit (30 × 4 grupuri: cioturile D04, D08, D09 și
reuniunea D01–D09, proba de 30 a raftului întreg cerută de regula „proba de 30 înainte de «gata»”).

### 8a. Unealta: `numara_domenii` 0.3.0 (regula 7 în `src/lib.rs`)
- Cu `--proba-saminta S --proba-n N --proba-grup G …` ține, în fiecare grup, cele **N** articole numărate la regula 5 cu
  **rangul cel mai mic**; rangul = SHA-256 al șirului „`S`⇥`id`”. Grupul `TOTAL` = orice articol al reuniunii D01–D09. Alegerea nu depinde de ordinea din fișier, nu e „după gust”
  și oricine o reface din sămânță și din id-uri. Grupul `D04-…:ciot` = doar articolele D04 sub 100 de cuvinte (ciotul de la §4).
- Scrie în `--proba-iesire`: **`proba_ids.tsv`** (grup, nr, id, cuvinte, în W2, semn de calitate, SHA-256 al textului — **fără
  titlu, fără text**; vine în hub) și **`proba.jsonl`** (aceleași rânduri **cu textul v7**, pentru cititor; **rămâne pe TUF**).
- Teste: 12 (printre ele SHA-256 pe valorile de probă FIPS 180-4, alegerea la fel înainte și înapoi, cioturile, articolele
  scoase ocolite, grupul `TOTAL`, JSON scris și recitit) + `tests/proba/ruleaza.sh` („proba trece”: numerele neschimbate cu proba pornită, iar
  `proba_ids.tsv` = ce dă martorul în Python `tests/proba/martor_proba.py`, scris separat, cu `hashlib`).

### 8b. Pașii (prioritate mică, un fir, fără rețea; ~6 minute, cât M-99 — SOCOTIT; **o singură sarcină grea odată**, regimul blând)
```sh
B=<hub>/biblioteca; W=<dosarul wiki_nou plin>; D=~/laborator-sim/wiki-nou; R=~/biblioteca-kronos/wikipedia-ro
sha256sum $D/articole_plin_v7.jsonl $W/w2_id_titlu.tsv $B/potrivire/wikipedia_ro.tsv $B/potrivire/domenii_c219.tsv \
  $R/rafturi-fdc52ada/rafturi.tsv          # primele patru = §2; rafturi.tsv = cel al rulării M-99 (suma o scrii în raport)
(cd $B/unelte/numara_domenii && cargo build --release --offline -q && cargo test --release --offline -q && sh tests/proba/ruleaza.sh)
mkdir -p $R/proba-20270102
nice -n 19 $B/unelte/numara_domenii/target/release/numara_domenii --rafturi $R/rafturi-fdc52ada/rafturi.tsv \
  --domenii $B/potrivire/domenii_c219.tsv --articole $D/articole_plin_v7.jsonl --w2 $W/w2_id_titlu.tsv \
  --categorii $R/categorii/categorii.jsonl --calitate $B/potrivire/calitate_wikipedia_ro.txt \
  --proba-saminta 20270102 --proba-n 30 --proba-grup D04-fizica-chimie-stiinta-de-baza:ciot \
  --proba-grup D08-biografii --proba-grup D09-credinta-religie --proba-grup TOTAL --proba-iesire $R/proba-20270102 > $R/proba-20270102/numaratori.json
```
**În hub vin doar:** `proba_ids.tsv` și `numaratori.json`, în `laborator-tuf/biblioteca/wikipedia-ro-domenii-20261201/proba-20270102/`,
plus sumele lui `proba.jsonl` și `rafturi.tsv` în raport. `proba.jsonl` are textul: **nu intră în hub**.

### 8c. Verificările (scrise înainte de rulare; trebuie să treacă toate, altfel proba nu se citește și mă uit de ce)
- **P1** sumele de la §2 (aceleași patru ca la M-99).
- **P2** 12 teste verzi și „proba trece”.
- **P3** `numaratori.json` e **la octet** cel de la M-99 (`laborator-tuf/…/wikipedia-ro-domenii-20261201/numaratori.json`, SHA-256
  `3919c241…760f`) **în afară de un singur rând**, `"versiune": "0.3.0"` (`diff` arată doar rândul acela). Altfel rularea nu e
  aceeași cu cea judecată la §7.
- **P4** capul lui `proba_ids.tsv`: `D04-…:ciot: 30 alese din 27453`, `D08-biografii: 30 alese din 45377`,
  `D09-credinta-religie: 30 alese din 14977`, `TOTAL: 30 alese din 170699` (cifrele M-99: cioturile D04, D08, D09, reuniunea).
- **P5** 120 de rânduri de date; în grupul `:ciot` toate au `cuvinte` < 100; niciun id de două ori în același grup.
- **P6** `proba.jsonl` are 120 de rânduri și SHA-256 al fiecărui `text` = coloana `sha256_text` (o linie de `python3 -I` ajunge).

### 8d. Citirea (după `CITITOR.md`, regulile pentru articole; două citiri despărțite)
1. **Citirea mea (biblioteca):** după id-urile din `proba_ids.tsv` (cel mult 120; un id în două grupuri se citește o dată), iau **aceleași pagini din copia publică `rowiki-20261201`**
   (`dumps.wikimedia.org`, arhiva „multistream”: indexul de 15,5 MB SCRIS DE SURSĂ și doar fluxurile bz2 care le conțin, cu
   cereri de interval; în afara hub-ului, șterse la sfârșit) și le citesc întregi, cuvânt cu cuvânt. Citesc wikitextul, nu
   ieșirea v7: judec **ce a scris omul** (`OAMENI`, `DELICAT`, `MASINA`, `GOL`, `RUPT`, `URAT`); resturile desfacerii nu le văd.
2. **Citirea Laboratorului (control):** un cititor al Laboratorului citește `proba.jsonl` (textul v7, cel care ar intra pe raft) cu
   `CITITOR.md`; verdictele rămân pe TUF, în hub doar numărătoarea pe coduri și id-urile cu `GAURA` / `MARCAJ` (fără text). Dacă
   Laboratorul n-are cititor liber, citirea mea rămâne singură și scriu asta.
3. Potrivirea dintre cele două citiri se numără pe „scos / nescos” (regula controlului la articole): sub 9 din 10 → scriu centrului.

### 8e. Regulile de judecată (scrise înainte de citire; nu se schimbă după ce văd textele)
| grup | „trece” | ce propun după | bănuiala mea de acum (predicție) |
|---|---|---|---|
| D04 cioturi | ≥ 27 / 30 nescoase (PĂSTREZ sau SEMN) | Î88 (3) **(a)**: cioturile rămân în D04, etichetate | ≥ 15 / 30 despre corpuri cerești (asteroizi, stele, galaxii) pe același tipar; ≥ 27 / 30 nescoase |
| | 21–26 / 30 | întreb centrul cu motivele (cele mai dese coduri) | |
| | ≤ 20 / 30 | **(b)**: cioturile D04 afară (rămân 14.189 de articole, 11,1 mil. de cuvinte, §7) | |
| D08 biografii | ≥ 27 / 30 nescoase **și** 0 oameni în viață scăpați de semnul `SEMN-in-viata` | „gata” se poate cere centrului (punctul 8) | ≥ 28 / 30; 0–1 om în viață scăpat |
| D09 credință | ≥ 27 / 30 nescoase; `DELICAT` doar numărat (fără prag) | „gata” se poate cere centrului; `DELICAT` îl duce centrul | ≥ 28 / 30; `DELICAT` la cele mai multe |
| TOTAL (D01–D09) | ≥ 27 / 30 nescoase | cu D04 / D08 / D09 trecute: „gata” pentru raft se poate cere centrului | ≥ 27 / 30 |
Un om în viață scăpat în D08 = articol fără semnul `SEMN-in-viata` (pus după categoria „… în viață”) despre cineva născut după 1926, fără an al morții în text:
dacă iese ≥ 1, scriu centrului înainte de orice altceva (se îndreaptă semnul, nu proba).

## 9. v0.3 — după probele M-110: **oameni în viață scăpați de semn în D08** (2 ian 2027, ~13:20, tura a șaptezeci și doua)
Citirea de control a Laboratorului (`laborator-tuf/biblioteca/wikipedia-ro-domenii-20261201/proba-20270102/CITIRE-LABORATOR.md`)
a găsit 6 oameni în viață fără `SEMN-in-viata` în D08. **Regula §8e zice: scriu centrului înainte de orice altceva; se îndreaptă
semnul, nu proba.** Citirea mea întreagă a celor 105 articole (§8d.1) **nu e făcută încă**; am făcut întâi verificarea asta.
### 9a. Ce am văzut eu în copia publică `rowiki-20261201` (wikitextul celor 105 articole, aduse cu cereri de interval; în afara hub-ului)
- **Confirm toți 6** (MĂSURAT, citit în primul paragraf și în categorii): 149547, 1374026, 459620, 3330406, 338496, 1220281 —
  născuți în 1943–2005, „este …” la prezent, **nicio categorie „Decese …”, nicio categorie „… în viață”** (de aceea semnul, pus
  după categoria „… în viață”, nu i-a prins). Unul (1220281) n-are nicio categorie; anul e doar în paranteza „(n. … 1979 …)”.
- În afara lor, în D08, toți ceilalți 24 au categoria „Decese …” sau sunt morți de secole; Marcel Horobeț (n. 1944) are
  „d. 21 martie 2026” și „Decese în București”: mort, corect nescos.
- **6 / 30 = 20 %** din proba D08 → pe cele 45.377 de biografii D08 pot fi **~9.000** (SOCOTIT; plaja largă, 3.500–17.500, la 30 de
  articole). Numărul adevărat îl dă regula de mai jos pe TUF.
### 9b. Regula nouă 2b (`numara_domenii` **0.4.0**, oprită implicit: `--in-viata-nasteri`, cere `--categorii`)
Pe articolele care ar ajunge la regula 5: **nicio categorie „Decese …”**, iar anul nașterii — din „Nașteri în AAAA” sau, fără ea,
din paranteza „(n. …)” a primului paragraf — e **1926 sau după**, iar paranteza n-are „d.” / „†” → `IN_VIATA` (afară de peste tot),
numărat și separat (`in_viata_nascut`, pe domeniu). **Pe cele 105 articole ale probei (MĂSURAT, aceeași regulă în Rust și scrisă
separat în Python): prinde exact cei 6, niciun alt articol** (D04 cioturi, D09, TOTAL: 0). 13 teste + „proba trece” (fără opțiune,
numerele sunt la octet cele de la 0.3.0, doar rândul „versiune”; cu ea, pe fișierele inventate, un singur articol scos).
De știut: un om mort fără „Decese” și fără „d.” în paranteză iese și el (pierdere mică, pe partea sigură); un om în viață fără an
de naștere scris nu e prins — de aceea cer și proba de 30 de după (9c).
### 9c. Pașii pentru Laborator (după „da”-ul centrului; ~10 s, cât M-110; fără rețea)
```sh
# aceleași variabile și sume ca la §8b; hub-ul la commitul cu numara_domenii 0.4.0
(cd $B/unelte/numara_domenii && cargo build --release --offline -q && cargo test --release --offline -q && sh tests/proba/ruleaza.sh)
mkdir -p $R/viata-20270102
nice -n 19 $B/unelte/numara_domenii/target/release/numara_domenii --rafturi $R/rafturi-fdc52ada/rafturi.tsv \
  --domenii $B/potrivire/domenii_c219.tsv --articole $D/articole_plin_v7.jsonl --w2 $W/w2_id_titlu.tsv \
  --categorii $R/categorii/categorii.jsonl --calitate $B/potrivire/calitate_wikipedia_ro.txt --in-viata-nasteri \
  --proba-saminta 20270103 --proba-n 30 --proba-grup D08-biografii --proba-iesire $R/viata-20270102 > $R/viata-20270102/numaratori.json
```
**Verificări:** V1 sumele §2 · V2 13 teste + „proba trece” · V3 în `numaratori.json`, `in_viata_nascut.total` > 0 și, pe fiecare
domeniu, articole(0.4.0) + `in_viata_nascut` = articole(M-99) · V4 proba nouă de 30 pe D08 (după regula 2b) e citită de cititorul
Laboratorului doar pentru „om în viață”: **trebuie 0**; dacă iese ≥ 1, îmi scrieți id-ul și felul (nu textul). **În hub vin doar**
`numaratori.json` și `proba_ids.tsv`. Abia după V4 fac citirea mea (§8d.1) pe proba D08 nouă și pe D04 / D09 / TOTAL (cele vechi).
### 9d. Citirea mea a cioturilor D04 (30 / 30, întregi; 2 ian ~13:30)
Citite în copia publică (wikitextul și desfacerea `--plin` a aceleiași pagini, ca să văd și ce ajunge pe raft). **30 / 30
nescoase** (0 `OAMENI`, 0 `URAT`, 0 `GOL`, 0 `RUPT`); `GAURA` 4 (galaxiile NGC: `[…]` în locul unei date puse de un format) —
la fel ca Laboratorul (30 / 30, `GAURA` 4): potrivire 30 / 30 pe „scos / nescos”. **Judecata §8e: ≥ 27 / 30 → Î88 (3) (a)**,
cioturile rămân în D04, etichetate. Predicția mea (≥ 15 / 30 corpuri cerești pe tipar) **s-a adeverit: 25 / 30** (20 de asteroizi,
4 galaxii, 1 cometă); restul: un chimist mort (1904–1984), Monel, filamentul, guanina, stearina — scurte, dar întregi.
**De știut (părere cerută, Î103 (2)):** 16 asteroizi au **aceleași trei fraze** umplute cu cifre din baza de date a Minor Planet
Center (prima frază de două ori), 4 au o frază, 4 galaxii au o frază de tipar; ultima revizie e a unui cont de robot la 22 din 24.
După `CITITOR.md` nu sunt `MASINA` (nu sunt fraze fără sens), dar sunt text așezat de un program, pe care regula Î13
(`AFARA_AUTOMAT`) nu l-a prins.

## 10. v0.4 — citirea mea D08 / D09 / TOTAL și **tăierea** (2 ian 2027, ~16:20, tura a șaptezeci și treia; nota centrului 16:03)
### 10a. Citirea mea (§8d.1) — după regula 2b și proba D08 nouă (Laboratorul, M-113: 5.426 scoși, proba D08 nouă: 0 în viață)
Aceleași pagini din copia publică `rowiki-20261201` (indexul multistream + doar cele 108 fluxuri bz2 care le conțin, cu cereri de
interval; **109 id-uri, toate găsite**; în afara hub-ului, șterse la sfârșit). **Wikitextul citit întreg, cuvânt cu cuvânt,** de
cititorii sesiunii mele (6 cititori, câte 10–30 de articole, după `CITITOR.md`, regulile pentru articole, cu foaia scrisă înainte;
fiecare articol citit o dată). Judecat ce a scris omul (marcajul wiki nu e motiv de scos; `GAURA` / `MARCAJ` nu se văd în wikitext).
| grup | citite | nescoase | SCOT | SEMN | om în viață scăpat | judecata §8e |
|---|---|---|---|---|---|---|
| D08 (proba nouă, sămânța `20270103`, după 2b) | 30 | **29 / 30** | RUPT 1 (341790: paragraf început din mijloc, amestecat cu alt articol) | GRESIT 7, DELICAT 4, ALTUL 4 (14 PĂSTREZ) | **0** (ca Laboratorul) | **trece** (≥ 27 și 0) |
| D09 (proba `20270102`) | 30 | **30 / 30** | — | GRESIT 7, DELICAT 5, ALTUL 2, VECHI 1 (15 PĂSTREZ) | 0 din 6 articole despre oameni | **trece**; `DELICAT` 5 îl duce centrul |
| TOTAL D01–D09 (proba `20270102`) | 30 | **29 / 30** | GOL 1 (3241668: schelet de secțiuni goale) | GRESIT 4, VECHI 3, ALTUL 2, DELICAT 1 (19 PĂSTREZ) | 2 (149547, 1374026) — **aceiași doi pe care regula 2b îi scoate acum** | **trece** |
- **Potrivirea cu citirea Laboratorului** (§8d.3, pe „scos / nescos”): D09 **29 / 30** (el: GOL 1; eu: 0), TOTAL cel puțin **27 / 30**
  (el: MARCAJ 196321 — marcajul nu se vede în wikitext — și MASINA 1; eu: GOL 3241668). Peste 9 din 10: nu e nimic de scris centrului.
- `GRESIT` e doar semn (o contrazicere arătată în același text: doi ani, o vârstă care nu iese); niciunul nu scoate. `DELICAT` la D08
  / D09: persecuții, Holocaust, extremism, secte, sexualitate și sinucidere într-o biografie — toate scrise cuviincios, cu surse.
  `ALTUL`: secțiuni goale (cioturi cu titluri fără text), laude fără surse, o frază tradusă stângaci, bucăți în franceză netraduse.
- **Predicțiile mele de la §8e:** D08 ≥ 28 / 30 și 0–1 om în viață → 29 / 30 și 0 (după 2b); D09 ≥ 28 / 30, `DELICAT` la cele mai
  multe → 30 / 30, dar `DELICAT` doar la 5 (cititorii l-au pus doar la violență, persecuții, extremism, nu la orice biserică); TOTAL ≥ 27 → 29.
- Cu D04 cioturi (§9d, 30 / 30), **toate cele patru grupuri trec**: după §8e, „gata” pentru raft se poate cere centrului → **Î105**.

### 10b. Tăierea: unealta `taie_domenii` 0.1.0 (Rust `no_std + alloc`, fără dependențe din afară; regulile R1–R4 în `src/lib.rs`)
Scrie **exact articolele numărate la total** de `numara_domenii` 0.4.0 cu regula 2b (același cod al regulilor 1–5 și 2b, din
`numara_domenii`), fiecare **o singură dată**, cu lista domeniilor D01–D09 ale lui; **textul v7 neschimbat**. Două fișiere:
`articole.jsonl` (fără semnul de gol) și `cu_goluri.jsonl` (cu `[…]`: SEMN · `GAURA` pus de program, lista „de citit după”, după
`CITITOR.md` 25 dec 02:36 — nu se pierde, nu se amestecă). Un rând: `id`, `title`, `domenii`, `cuvinte`, `ciot`, `in_w2`, `calitate`,
`goluri`, `text`. `manifest.json` (vine în hub): pe fiecare fișier și pe domeniu, articole, cuvinte, cioturi, în W2, semnul de calitate.
Teste: 2 (rândul JSON; toată trecerea pe fișierele inventate ale lui `numara_domenii`: golul, 2b, `Dx`, semnele, JSON recitit).
Ce **nu** face: nu scoate cele 1–2 din 30 pe care le-ar scoate un cititor (RUPT / GOL; ~3–7 %, SOCOTIT din probe) — pentru asta
citirea întreagă de pe TUF (`CITITOR.md`) rămâne calea; nu taie „cioturile de tipar” (Î103 (2) (b): doar numărate).

### 10c. Pașii pe TUF (Laboratorul; prioritate mică, un fir, fără rețea; ~1–2 minute citire + scrierea ~0,6 GB, SOCOTIT din M-113)
```sh
# aceleași variabile și sume ca la §8b / §9c
(cd $B/unelte/taie_domenii && cargo build --release --offline -q && cargo test --release --offline -q)
T=~/biblioteca-kronos/wikipedia-ro/domenii-20270102; mkdir -p $T
nice -n 19 $B/unelte/taie_domenii/target/release/taie_domenii --rafturi $R/rafturi-fdc52ada/rafturi.tsv \
  --domenii $B/potrivire/domenii_c219.tsv --articole $D/articole_plin_v7.jsonl --w2 $W/w2_id_titlu.tsv \
  --categorii $R/categorii/categorii.jsonl --calitate $B/potrivire/calitate_wikipedia_ro.txt --iesire $T
sha256sum $T/articole.jsonl $T/cu_goluri.jsonl; wc -l $T/*.jsonl
```
**Verificările (scrise înainte; toate trebuie să treacă):**
- **W1** sumele intrărilor = §2 / M-113; **W2** 2 teste verzi;
- **W3** `citite` 551.002, `randuri_stricate` 0, `fara_rand_raft` 0, `in_viata_nascut` + articolele `total` = **170.699**;
- **W4** `total` = `total_reuniune` din `viata-20270102/numaratori.json`: **165.278 de articole, 91.046.819 cuvinte**, 49.721 de
  cioturi, 146.316 în W2, 351 cu semnul de calitate (toate cinci la fel);
- **W5** pe fiecare domeniu D01–D09: `articole.jsonl` + `cu_goluri.jsonl` = `articole` / `cuvinte` ale domeniului în același fișier
  (D08: 40.029 / 26.416.821);
- **W6** `wc -l` = `articole` din manifest, pe fiecare fișier; fiecare rând e JSON (`python3 -I`, o linie);
- **W7** proba mea: cele 90 de id-uri citite de mine (§10a), minus cei 2 scoși de 2b, sunt toate în unul din cele două fișiere;
  cei 2 (149547, 1374026) în niciunul.
**Predicția (scrisă înainte):** `cu_goluri.jsonl` are **20–35 %** din articole (în probele M-110, 28 din 105 aveau `[…]`; SOCOTIT),
dar mai puțin din cuvinte (golurile sunt mai dese în articolele cu formate și tabele); `articole.jsonl` **≈ 60–75 mil. de cuvinte**.
**În hub vin doar:** `manifest.json` și sumele, în `laborator-tuf/biblioteca/wikipedia-ro-domenii-20261201/domenii-20270102/`.
Atribuirea, lângă date: Wikipedia în română, autorii ei, CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`), aceeași licență mai departe.
