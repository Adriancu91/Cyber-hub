# Fișa raftului „discuții” (pasul B5: dincolo de cele 9.230 de fire din Wikipedia RO)

Scris de sesiunea `biblioteca`, 24 dec 2026, 20:35–22:00. Fiecare pagină de licență de mai jos am deschis-o eu în această
tură (textul descărcat și citit, nu din căutare); ce n-am putut citi e scris „DE RECITIT”. Probele le-am adus doar ca
bucăți mici, în afara hub-ului; în hub nu e niciun text din surse — doar titluri de pagini, numere de secțiuni și cifre.
Programele de probă (martori Python, doar pentru probă): `biblioteca/retete/discutii-en/martor/`.

## 1. Ce avem deja (treapta 2, română)
- **Oracolul + Cafeneaua** (catalog 2.1): pe TUF, două scoateri. (a) a Laboratorului: 9.230 de fire, citite toate de
  cititori (`laborator-tuf/biblioteca/citire.md`: la firele lungi PĂSTREZ 12 %, SCOT 24 %, SEMN 64 %, aproape tot
  `INTERN`); (b) a lui `examene` (`examene/conversatie-2/`): 358 + 5.308 fire **după ce a scos tot ce atinge examenul EC-1**.
  **Propunerea mea pentru alegere:** rămânem pe scoaterea (a), fiindcă pe ea s-au scris verdictele cititorilor, dar
  **lista de scos a lui `examene` (`SUPRAPUNERE_EC1.json`) se aplică și ei**, înainte de orice set — examenele nu intră
  niciodată. Raftul „discuții despre Wikipedia” (Î23, hotărât 20:40) se face din cele cu `INTERN`.
- **Discuțiile articolelor RO** (2.2): rețeta e gata (`retete/discutii-articole/`), aducerea în 1–6 ianuarie 2027 (Î2).
- **Teatrul din Wikisource RO** (deja pe TUF, B3: 28 de piese, Caragiale și alții): e **dialog scris de oameni, în
  română, în domeniul public** — felul (d) pentru treapta 2, pe care nu-l socotisem. Se ia din raftul B3, cu regula celor
  70 de ani; în setul de conversație doar dacă vrea Adrian (e limbă de scenă, veche de peste un secol).
- **ParlaMint-RO** (dezbaterile Parlamentului): **nu există în ParlaMint 5.0** — am citit lista fișierelor din depozitul
  CLARIN.SI (`hdl.handle.net/11356/2004`, 29 de corpusuri, fără RO), ca `examene` la 3.0–4.1. Rămâne gol.
- **Pe scurt: discuție liberă în română dincolo de Wikipedia n-am găsit.** Golul rămâne scris în `ACOPERIRE.md`.

## 2. Surse noi, în engleză (citite azi)
| # | sursa | ce e | licența (pagina citită) | mărimea | date despre oameni / alte griji |
|---|---|---|---|---|---|
| D1 | **Reference desk EN, arhivele** (catalog 9.7) | întrebări de oameni, răspunsuri de voluntari, 7 birouri | CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`); `en.wikipedia.org/robots.txt` (citit, SHA-256 `be5b5eed…`) **oprește programele pe `/w/` și `/api/`** → se ia doar din arhivă (dumps), nu din site | **41.413 pagini de arhivă**, din care **36.180 până în 2022** (MĂSURAT: indicii arhivei `enwiki-20261201-pages-articles-multistream`, citiți în flux, nepăstrați); pe birouri: Humanities 6.885, Science 6.630, Language 6.089, Miscellaneous 5.903, Computing 5.752, Entertainment 5.326, Mathematics 4.822. Pe o probă de 10 pagini: 16,4 KB de marcaj pe pagină → **~590 MB marcaj, ~430 MB text după curățare** (SOCOTIT, probă mică) | semnături, IP-uri, nume în text; citate lungi din alte site-uri; sfaturi medicale (vezi §3) |
| D2 | **Discuțiile articolelor Wikipediei EN** (spațiul 1) | discuții despre conținut, pe toate subiectele, și cele de științe, matematică, inginerie | ca D1 | `pages-meta-current` = 46.946.004.737 o. față de 26.008.885.529 la `pages-articles` (SCRIS DE SURSĂ, `dumpstatus.json` 20261201) → diferența, **~20,9 GB comprimat**, are discuțiile și paginile utilizatorilor (SOCOTIT) | peste 5 GB → **Î25**; forma veche se oprește după ianuarie 2027 |
| D3 | **Python PEP-urile** (catalog 12.4) | propuneri de proiectare cu motivul, obiecțiile și ideile respinse | fiecare PEP are paragraful lui „Copyright”; PEP 1 cere „domeniul public sau CC0-1.0” (`peps.python.org/pep-0001/`, citit); `peps.python.org/robots.txt` nu există (404); lista `peps.python.org/api/peps.json` | **750 de PEP-uri, 603 făcute înainte de 2023** (MĂSURAT din listă); proba de 30: ~2.700 de cuvinte pe PEP → **~1,6 mil. cuvinte** în cele 603 (SOCOTIT) | **proba de 30: 28 au „public domain” / CC0, 2 n-au niciun paragraf de licență** (211, 217) → afară |
| D4 | **Taskmaster-1, -2, -3** (Google) | dialoguri pentru o sarcină (comenzi, bilete, rezervări): T-1 13.215 (scrise de un om pentru ambele părți + vorbite între doi oameni), T-2 17.289 (vorbite între doi oameni), T-3 23.757 (scrise de un om) — SCRIS DE SURSĂ | „Creative Commons Attribution 4.0” (fișa setului pe Hugging Face, a organizației lor: `huggingface.co/datasets/google-research-datasets/taskmaster1`, `…2`, `…3`, README, „Licensing Information”). Depozitul lor de pe GitHub **nu l-am putut citi** (sesiunea nu are voie pe alte depozite) → **DE RECITIT** | nemăsurat | oameni plătiți să scrie; **la T-1, partea vorbită a fost transcrisă de un al doilea grup de oameni** și apoi verificată de greșeli (lucrarea lor, `arxiv.org/abs/1909.05358`, §3.2, citită); la T-2 aceeași metodă e doar presupusă → DE RECITIT; părțile de test afară |
| D5 | **QuAC** (2018) | 13.594 de dialoguri, 98.407 întrebări: un om întreabă, altul răspunde cu bucăți din Wikipedia | „distributed under the CC BY-SA 4.0 license” (`quac.ai`, citit) | train 68.114.819 o., val 8.929.167 o. (SCRIS DE SURSĂ, antetele fișierelor, 2018) | răspunsurile sunt **text copiat din Wikipedia EN** (se suprapun cu ea); **cele mai multe secțiuni sunt despre oameni** (biografii) → punctul 2, **Î26** |
| D6 | **MultiWOZ** | ~10.000 de dialoguri de turism între doi oameni | **DE RECITIT**: pagina proiectului e pe GitHub (necitibil aici); copia de pe Hugging Face (`pfb30/multi_woz_v22`) e a altcuiva și scrie Apache-2.0 | nemăsurat | nu intră în nicio rețetă până nu citesc pagina lor |
| D7 | **ParlaMint-GB** (dezbaterile Parlamentului britanic) | discursuri reale, transcrise de stenografi | CC BY 4.0 (`hdl.handle.net/11356/2004`, citit); varianta „tradusă automat în engleză” a celorlalte țări **nu se ia** | 520,04 MB arhiva (SCRIS DE SURSĂ) | politică (punctul 3); oamenii sunt parlamentari (oameni publici) → doar catalogat, **Î27** |

## 3. Proba de 30 pe Reference desk (citită de mine, cuvânt cu cuvânt)
**Cum:** sămânța 20261224; 10 pagini de arhivă alese la întâmplare dintre cele 36.180 de până în 2022, aduse din arhiva
`enwiki-20261201` doar ca bucățile lor bz2 (după index, ~4 MB fiecare, în afara hub-ului); împărțite pe fire după
titlurile `== … ==` (33 de fire); 30 alese la întâmplare; trecute prin curățarea-martor (semnături, mărci de timp,
șabloane, legături → text, etichete HTML); 19.343 de cuvinte. **În hub doar titlul paginii și secțiunea (Î15 c):**
Science/2006 August 12 §1, 2, 3, 4, 6, 7, 8; Science/2017 February 16 §1, 2, 3, 4; Language/2007 March 23 §1, 2, 3, 4,
5, 6; Language/2009 July 13 §1, 2, 3, 4, 5; Language/2013 October 2 §1; Language/2021 August 27 §1, 2;
Humanities/2010 December 17 §1, 2, 3; Entertainment/2020 September 17 §1; Entertainment/2021 August 1 §1.

**Numărătoarea (după curățarea-martor; un fir = un loc):**
| curate | curate, doar cu un nume de utilizator în text (`NUME`) | cu resturi | SCOT | altă limbă | bănuială de text generat / tradus | dubluri |
|---|---|---|---|---|---|---|
| **10** | **4** | **11** | **3** | 0 | 0 | 0 |
- **Curate: 14 din 30 după anonimizare (47 %) → departe de 9 din 10: raftul NU e gata.** Conversația e foarte bună
  (răbdare, surse, „nu știu, dar…”, mulțumiri, contraziceri cuviincioase); necazul e curățarea.
- **Resturi (11):** semne lăsate de semnături (`←`, `+`, „Anonymous” cu data, rămășițe de „aka ()”);
  legături tăiate pe jumătate (`[http://… this`); un desen ASCII de 30 de rânduri; un fir lipit de altul; un fir care
  începe cu o legătură scoasă („This is bonkers.” — fără ce arăta); **3 fire cu citate lungi din alte site-uri sau
  cărți** (un articol de presă copiat din memoria unui motor de căutare, un paragraf dintr-o carte din 2010, o listă de
  filme scoasă de pe un site cu drepturi) — **licență amestecată**: textul acela nu e al Wikipediei → **Î24**.
- **SCOT (3):** un fir care trimite la un site de droguri și o „substanță de cercetare” (sfat care poate face rău);
  un fir despre două persoane particulare găsite pe internet, cu numele lor (`OAMENI`); un fir despre medicamentele cu
  opioide ale soțului cuiva, cu boala lui (`OAMENI` + sfat medical).
- **De știut:** 7 din 30 pomenesc în text pe alți voluntari pe nume — semnăturile le scoate
  programul, dar numele din frază nu → programul `NUME` al lui `e25-pachete` trebuie să ia numele din semnăturile
  aceleiași pagini și să le caute în text. 3 fire `DELICAT` (un atac terorist ipotetic, un cuvânt de jignire discutat
  ca vorbă, o glumă cu un avion prăbușit).
**Regulile noi (de scris în rețetă, înainte de proba a doua):** (1) semnăturile scoase cu tot cu ce urmează până la
capătul rândului (și `←`, `+`, „Anonymous, <dată>”); (2) rândul de un singur cuvânt care e numele din semnătură → scos;
(3) legăturile rupte → scoase; (4) blocurile de rânduri care încep cu spațiu (desene, cod) → scoase din firele care nu
sunt la Computing; (5) **un fir cu un citat de peste 50 de cuvinte între ghilimele sau după „says:” / „writes:” → afară
din tot raftul** (nu putem ști al cui e), după Î24; (6) un fir al cărui prim rând se sprijină pe o legătură scoasă →
afară (`RUPT`); (7) firele de la birourile Science / Humanities cu cuvinte de medicamente, doze, „my doctor” → afară
(medicina are setul ei, Î11); (8) condițiile Î2 / Î10 (doi vorbitori, un răspuns de peste 20 de cuvinte, ≤ 2022).
**Predicția pentru proba a doua (scrisă acum):** cu regulile 1–8, cel puțin 24 din 30 curate; dacă iese sub 27, mai
îndrept o dată, apoi întreb centrul.

## 3b. Proba a doua pe Reference desk (24 dec, 22:36–22:42; după Î24)
**Ce s-a schimbat după Î24 (centrul, 22:07):** regula 5 nu mai scoate tot firul: **citatul lung (peste 50 de cuvinte sau
peste două propoziții, în `blockquote` / șabloanele de citat / între ghilimele / după „says:”) se scoate din fir**, cu
rândul care îl anunță; **firul iese doar dacă rămâne fără înțeles** (sub 60 de cuvinte sau citatul mai lung decât restul).
Citatele scurte rămân. **Cum:** sămânța 20261225; 10 pagini zilnice noi dintre cele 36.154 de până în 2022 (MĂSURAT, fără
paginile probei întâi), aduse ca bucăți bz2 din `enwiki-20261201`, în afara hub-ului; 68 de fire; martorul
`retete/discutii-en/martor/curata_proba2.py` (regulile 1–8, cu 5 nou); 30 de fire alese la întâmplare dintre cele 47 care
au trecut regulile; 11.312 cuvinte, citite toate. **Paginile (Î15 c):** Mathematics/2017 March 2; Computing/2008 November
26; Entertainment/2013 April 21; Computing/2010 December 29; Mathematics/2014 August 19; Entertainment/2010 December 11;
Miscellaneous/2008 August 19; Language/2015 October 31; Language/2013 March 15; Science/2006 June 9.

**Regulile au oprit (MĂSURAT, din 68):** 16 fără al doilea vorbitor sau fără răspuns de 20 de cuvinte (R8), 10 „rupte” (R6),
1 medical (R7). **Î24:** un singur citat lung scos (dintr-un dicționar), **0 fire pierdute din cauza lui**.

| curate (2 cu numele înlocuit de program prin `<NUME>`) | curate, dar `INTERN` (despre Wikipedia, raftul Î23) | cu resturi | SCOT (scăpate de reguli) | altă limbă | bănuială de text generat / tradus | dubluri |
|---|---|---|---|---|---|---|
| **9** | **1** | **18** | **2** | 0 | 0 | 0 |
- **9 / 30 curate: predicția (cel puțin 24) a căzut.** Vina e a martorului, nu a firelor: regulile 1–3 erau scrise prea
  îngust. Resturile: „Preceding unsigned comment added by” lăsat de șablonul de semnătură (4), semne la capăt de rând
  după semnătura scoasă (`←`, `—`, `--`, `¦`, `(`; 8), semnături scrise de mână („--Anonymous, 05:37 UTC, …”; 2),
  `&mdash;` codat de două ori (1), virgule și puncte rămase în gol după un nume sau o legătură scoasă (3), **un text de
  matematică stricat** (`a < b` luat drept etichetă HTML și tăiat; 1), un rând „says this:” rămas fără citat (1); unele fire au mai multe feluri de rest.
- **SCOT:** un fir cu glume sexuale (adulți) și un fir de medicină (fiziologia tiroidei: explicație, nu sfat, dar
  medicina are setul ei). Încă unul (o insultă de vandal) era printre cele oprite de R6.
- **De știut:** un fir e al unui elev sub 18 ani care își spune necazul (fără nume, fără loc) — l-am lăsat, dar e de
  felul punctului 2; un fir e despre Wikipedia însăși (`INTERN`, Î23).

**Îndreptările F1–F9, scrise după proba a doua (o singură dată, cum am spus la §3):** F1 „Preceding unsigned comment
added by” și restul rândului afară; F2 semnele de la capăt de rând (`←`, `→`, `—`, `--`, `¦`, `+`, `(`) afară după o
semnătură scoasă; F3 semnăturile de mână „-- <nume>, <oră> UTC” afară; F4 se scot **doar etichetele HTML cunoscute**
(`<` din formule rămâne); F5 virgula sau punctul rămase în gol se lipesc **doar acolo unde programul a scos ceva**
(textul omului nu se atinge: „I hate you !” rămâne cu spațiul lui); F6 rândul terminat în „:” dinaintea unui citat scos
afară; F7 (R7b) firele de la Science / Humanities / Miscellaneous cu cuvinte de boli și diagnostice **mutate pe raftul
medicinei** (catalogat, neintrat, Î11 / Î29), nu aruncate; F8 (R9) firele cu cuvinte sexuale sau jigniri afară; F9
titlurile curățate de marcaj; și R6 se uită la toată întrebarea, nu doar la primul ei rând (oprea greșit 6 fire).
**Verificarea pe aceleași 30 (nu ține loc de probă):** 3 ies prin regulile noi (1 R9, 2 R7b), 24 curate, 2 cu resturi
(un rest de căsuță de căutare, o propoziție rămasă fără legătura ei), 1 `INTERN`.
**Predicția pentru proba a treia (scrisă la 22:45, înainte de rulare; alte 10 pagini, sămânța 20261226):** cel puțin
26 / 30 curate (cu `NUME` socotit curat, ca la §3). Sub 27 → nu mai îndrept singur: întreb centrul.

## 3c. Proba a treia pe Reference desk (24 dec, 22:43–22:48; martorul cu F1–F9)
**Cum:** sămânța 20261226; alte 10 pagini zilnice (fără cele 19 ale probelor întâi și a doua): Humanities/2010 September
20; Miscellaneous/2009 June 1; Entertainment/2018 May 1; Language/2014 June 7; Language/2021 October 11;
Miscellaneous/2017 July 14; Computing/2008 August 4; Humanities/2011 November 2; Science/2009 February 13;
Entertainment/2016 September 8. 74 de fire; regulile au oprit 10 (3 R8, 3 R7b mutate la medicină, 2 R9, 1 R6, 1 R7);
**Î24: un citat lung scos, 0 fire pierdute**; 30 de fire alese la întâmplare din cele 64 rămase, 13.476 de cuvinte, citite
de mine (la cele 5 fire de peste ~600 de cuvinte: primele ~3.600 de semne și ultimele 600).
| curate | din ele `DELICAT` (politică, religie, violență istorică, o glumă cu stereotipuri) | din ele: cel care întreabă spune că e copil | cu resturi | SCOT (scăpate de reguli) | greșite | altă limbă / generat / tradus / dubluri |
|---|---|---|---|---|---|---|
| **18** | 4 | 1 | **9** | **2** | **1** | 0 / 0 / 0 / 0 |
- **18 / 30: predicția (cel puțin 26) a căzut din nou.** Cum am scris la §3b, **nu mai îndrept singur: întreb centrul (Î30).**
- **Resturile (9; un fir poate avea mai multe):** o semnătură scrisă de mână care **cuprinde o adresă IP** („{The poster
  formerly known as <IP>}”; 2 fire) — dată personală rămasă; semnul nostru `[link]` lăsat în locul unei legături (3);
  propoziții rămase cu un gol unde era legătura (2); semnături de mână „– <nume>” (2); „Bold text” lăsat de bara de
  unelte a editorului (1); un subtitlu `=== … ===` (1); un rând „See …:” rămas fără ce arăta (1). **Toate se pot prinde
  prin program** (F10 adresele IP și semnătura aceea; F11 `[link]` afară; F12 subtitlurile de nivel 3 ca titlu; F13
  „Bold text” / „Italic text” afară) — cu ele socotesc ~25–26 / 30.
- **Ce nu prinde niciun program (3):** cineva care întreabă ce arc „ar ucide un om îmbrăcat gros” (SCOT, violență); cineva
  care își scrie numele întreg și orașul în întrebare (SCOT, date despre om); un răspuns făcut înadins greșit, ca glumă
  (GREȘIT). Acestea le pot prinde doar cititorii, cuvânt cu cuvânt.
- **Ce e bun:** conversația rămâne foarte bună (explicații răbdătoare, surse, contraziceri cuviincioase); 0 text generat,
  0 tradus, 0 dubluri. Firele rămase au în medie ~450 de cuvinte (SOCOTIT din probă).

## 3d. După Î30 (centrul, 23:13): F10–F15 în program; proba a patra abia după cititori
**Hotărârea (Î30):** programul + cititorii, apoi o probă nouă de 30; dacă nici așa nu trece de 9 din 10, raftul rămâne în
așteptare (pragul nu coboară). **Ce am făcut acum (25 dec, 00:50–01:05):** am adus din nou cele 10 pagini ale probei a
treia (după nume, martorul `retete/discutii-en/martor/refdesk_aduce_titluri.py`; aceleași 74 de fire, aceleași 10 oprite,
64 trec — MĂSURAT, la fel ca la §3c) și am scris îndreptările în martorul `curata_proba4.py` (peste `curata_proba3.py`):
- **F10** semnătura de mână cu o adresă IP între acolade iese; **orice adresă IP rămasă → firul afară** (R10, ca la sită);
- **F11** semnul nostru `[link]` iese; **F12** subtitlurile `=== … ===` rămân doar ca text de titlu;
- **F13** textele-model ale barei editorului („Bold text”, „Italic text”, „Link title”, „Headline text”) ies;
- **F14** semnătura de mână la capăt de rând („… text. – Nume”) iese dacă înainte sunt cel puțin 4 cuvinte; numele prins
  așa se înlocuiește în tot firul cu `<NUME>`; liniuța rămasă după punct iese. Pe cele 64 de fire: 3 semnături prinse,
  **toate adevărate** (văzute de mine); de urmărit la proba a patra dacă nu prinde și altceva;
- **F15** notele de conflict de editare („(EC)”, „(ECx2)”, „(EC with <nume> …)”) ies întregi — au nume de utilizator
  (4 pe cele 64 de fire; una scăpase în proba a treia, citită acum).
**Verificarea pe aceleași 30 (prin program; nu ține loc de probă):** toate resturile de felul F10–F13 și semnăturile de
mână din §3c au dispărut (0 adrese IP, 0 `[link]`, 0 subtitluri, 0 semnături „– Nume”); niciun fir n-a ieșit din pricina
lui R10. **Rămân pentru cititori:** 2 rânduri care anunță ceva ce nu mai e („More info about …:”, „says (scroll down …):”
fără citatul scos) și o trimitere la o imagine („see picture here”) — plus cele 3 de la §3c pe care nu le prinde niciun
program (SCOT 2, GREȘIT 1). Socotit: **~25 / 30 după program** (SOCOTIT, ca la Î30); restul ține de cititori.
**Ce urmează (în ordine):** (1) aducerea paginilor pe TUF — rețeta `retete/discutii-en/RETETA-REFDESK.md` (~0,9 GB,
aprobarea e a lui Adrian); (2) programul de curățare în Rust (regulile R1–R9, F1–F15, cu `NUME`), cu martorul Python
alături; (3) cititorii, întreg (cum scrie la §4); (4) **proba a patra**, pe 10 pagini noi (sămânța 20261228), după cititori.

## 3e. Programul de curățare în Rust: `unelte/curata_refdesk/` (25 dec, 01:36–01:50)
**Ce e:** pasul (2) de la §3d. Rust, biblioteca `no_std + alloc`, fără dependențe; programul cu `std` doar citește și scrie
fișiere. Face **exact** ce face martorul `curata_proba3.py` + `curata_proba4.py`: regulile R1–R9, F1–F15, R10 și `NUME`
(numele din semnăturile paginii înlocuite cu `<NUME>` în tot firul; F14 pentru semnăturile de mână). Ca să nu rescriu
regulile de mână (și să greșesc), am scris un **motor mic de expresii regulate** (`src/re.rs`), cu înțelesul celor din
Python: aceeași ordine de încercare, clasele `\w \d \s` după aceleași tabele Unicode, și `html.unescape` după lista
de entități HTML5 (tabelele în `src/tabele.rs`, generate din Python de `gen/tabele.py` — doar date). Nimic din textul
oamenilor nu e rescris: se scoate doar marcaj, semnături, nume, citate lungi.
**Comparația cu martorul, fir cu fir** (`tests/compara.sh`; același text, aceleași motive, aceleași numărători — MĂSURAT):
- cele 29 de pagini ale probelor 1–3: **174 de fire, 174 la fel, 0 diferite**;
- 60 de pagini noi, alese la întâmplare doar pentru comparație (sămânța 20261230, fără cele 29; martorul
  `retete/discutii-en/martor/refdesk_alege_paritate.py`; **necitite, nu sunt o probă**): **263 de fire, 263 la fel, 0 diferite**.
  **Proba a patra (§3d) le lasă deoparte și pe acestea**, ca să fie pagini pe care nu le-a văzut niciun program de-al meu.
**Testele:** 10 (`cargo test`): 3 de comparație cu Python generate de `gen/teste_re.py` (26 de înlocuiri, 5 potriviri
întregi, 3 șiruri cu entități), 4 pe fire mici inventate, plus proba de la capăt la capăt `tests/proba/ruleaza.sh`
(2 pagini inventate de mine pentru test, cu rezultatul scos de martor).
**Viteza (MĂSURAT aici):** 89 de pagini în 1,35 s (martorul Python: ~2,5 s doar pe 29) → toate cele 36.172 de pagini în
**~9 minute** pe un procesor ca al sesiunii (SOCOTIT).
**Ce trece, pe cele 60 de pagini alese la întâmplare (MĂSURAT; doar numere):** 263 de fire → **213 trec** (81 %),
91.760 de cuvinte; oprite: 24 fără răspuns lung, 6 cu un singur vorbitor, 7 rupte, 7 medicale, 4 mutate la medicină,
7 adulți/jigniri, 4 cu o adresă IP rămasă. **Socotit pe toată arhiva până în 2022: ~128.000 de fire, ~55 de milioane
de cuvinte** (SOCOTIT din 60 de pagini; cifra adevărată o dă rularea pe TUF).
**De știut despre R10 (o adresă IP rămasă → firul afară):** din cele 4 fire oprite așa pe cele 60 de pagini, 2 aveau
adresa unui om (semnături de mână), 2 doar numere tehnice (adresele unor servere publice de nume, într-o explicație
despre rețele, și un număr de versiune de program, de forma `2.0.0.20`). Regula rămâne aspră cum e (date despre oameni,
punctul 2); dacă se vor pierde prea multe fire de la Computing, o îndreptare ar fi de întrebat centrul.

## 4. Ordinea în care le-aș aduce și ce se citește întreg
1. **Lista `EC-1` peste scoaterea Laboratorului (2.1)** — nimic de adus.
2. **PEP-urile (D3)**, după ce `e25-pachete` are cititor pentru `.rst` (sunt mici: le pot citi și cititorii întregi).
   Licența e limpede la 28 din 30; regula „fără paragraf → afară” e scrisă.
3. **Reference desk (D1)**, după Î24 și proba a doua — vine din arhiva `pages-articles` EN (26 GB): **nu o aduce
   nimeni întreagă**; propun ca Laboratorul să ia doar bucățile bz2 ale celor 41.413 pagini, după lista de mai sus
   (~4 MB pe bucată, multe pagini într-o bucată; mărimea exactă o măsor la rețetă). Citit întreg de cititori.
4. **Taskmaster (D4)**, după ce recitesc pagina lor (licența și cum s-au transcris dialogurile vorbite).
5. **QuAC (D5)**, după Î26. **MultiWOZ (D6)** după ce citesc pagina lor. **ParlaMint-GB (D7)** și **discuțiile EN (D2)**
   doar dacă hotărăște centrul (Î27, Î25).

## 5. Ce n-am găsit / ce rămâne gol
- Română: nicio arhivă liberă de întrebări-răspunsuri sau de dialog în afara proiectelor Wikimedia și a teatrului vechi.
- Engleză, pe domenii (programare, matematică, fizică, inginerie): Stack Exchange rămâne afară (Î6), ProofWiki afară
  (`ai-train=no`); ce rămâne sunt birourile Mathematics / Science / Computing din D1 și PEP-urile.

## 6. Sita `INTERN` (hotărârea Î23, 20:40) — programul `biblioteca/unelte/sita_intern/`
Rust (biblioteca `no_std + alloc`, fără dependențe; programul de rulat cu `std` doar pentru fișiere), 5 teste + proba
de la capăt la capăt (`tests/proba/ruleaza.sh`, fire inventate de mine). Nu schimbă niciun text; scrie doar
„trece” / „oprit” și de ce. Intrarea: `fire.jsonl` scos de `discutii` (`e25-pachete`) și, dacă există, fișierele
`verdicte` ale cititorilor. Regulile, în ordine (primul motiv găsit câștigă):
1. `JARGON` — mai mult de 5 % din cuvintele firului sunt legături, nume de pagini cu prefix (`Format:`, `Special:`,
   `WP:`, `Utilizator:` …), resturi de marcaj (`[[`, `{{`, `|`) sau nume de unelte ale site-ului (listă fixă în cod);
2. `UN_VORBITOR` — niciun răspuns al altcuiva decât cel care a întrebat;
3. `FARA_RASPUNS_LUNG` — niciun răspuns al altcuiva de peste 20 de cuvinte;
4. `OAMENI_PROGRAM` — o adresă de e-mail, o adresă IP sau 9 cifre la rând (telefon);
5. `SCOT_CITITOR` / `NUME_CITITOR` — cititorii l-au scos, sau i-au pus `NUME` (trece abia după anonimizare și recitire).
**Ieșirea:** `sita.tsv` (id, motiv, cuvinte, cuvinte-jargon, `INTERN`) și `numaratori.json` (doar numere, pe toate
firele și pe cele `INTERN`) — în hub vine doar `numaratori.json`.
**Predicția (scrisă înainte de rulare):** din firele cu `SEMN · INTERN` (1.406 la firele lungi și 1.382 la rest, după
`citire.md`), trec sita **între 35 % și 65 %**; motivul cel mai des la cele oprite: `JARGON`. Regula de judecată: sub
20 % trecute → sita e prea aspră, o îndrept; peste 80 % → prea slabă (la proba mea de 30, ~9 din 25 erau doar jargon),
o îndrept. În ambele cazuri, proba de 30 citită de mine pe cele trecute: cel puțin 27 din 30 să fie schimburi bune.
