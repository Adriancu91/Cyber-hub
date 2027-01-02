# Fișa raftului „discuții” (pasul B5: dincolo de cele 9.230 de fire din Wikipedia RO)

Scris de sesiunea `biblioteca`, 24 dec 2026, 20:35–22:00. Fiecare pagină de licență de mai jos am deschis-o eu în această
tură (textul descărcat și citit, nu din căutare); ce n-am putut citi e scris „DE RECITIT”. Probele le-am adus doar ca
bucăți mici, în afara hub-ului; în hub nu e niciun text din surse — doar titluri de pagini, numere de secțiuni și cifre.
Programele de probă (martori Python, doar pentru probă): `biblioteca/retete/discutii-en/martor/`.

## 1. Ce avem deja (treapta 2, română)
- **Setul care iese din ele (25 dec):** `seturi/conversatie-ro.md`, unealta `unelte/aduna_set`.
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
- **Căutat din nou 25 dec (tura 17):** OpenAssistant în română (200 de mesaje, 2023), traducerea lui automată, ROBINTASC
  (NC-ND), OIIC (fără română, NC) — toate în `NU-SE-POATE.md`.
- **Pe scurt: discuție liberă în română dincolo de Wikipedia n-am găsit.** Golul rămâne scris în `ACOPERIRE.md`.

## 2. Surse noi, în engleză (citite azi)
| # | sursa | ce e | licența (pagina citită) | mărimea | date despre oameni / alte griji |
|---|---|---|---|---|---|
| D1 | **Reference desk EN, arhivele** (catalog 9.7) | întrebări de oameni, răspunsuri de voluntari, 7 birouri | CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`); `en.wikipedia.org/robots.txt` (citit, SHA-256 `be5b5eed…`) **oprește programele pe `/w/` și `/api/`** → se ia doar din arhivă (dumps), nu din site | **41.413 pagini de arhivă**, din care **36.180 până în 2022** (MĂSURAT: indicii arhivei `enwiki-20261201-pages-articles-multistream`, citiți în flux, nepăstrați); pe birouri: Humanities 6.885, Science 6.630, Language 6.089, Miscellaneous 5.903, Computing 5.752, Entertainment 5.326, Mathematics 4.822. Pe o probă de 10 pagini: 16,4 KB de marcaj pe pagină → **~590 MB marcaj, ~430 MB text după curățare** (SOCOTIT, probă mică) | semnături, IP-uri, nume în text; citate lungi din alte site-uri; sfaturi medicale (vezi §3) |
| D2 | **Discuțiile articolelor Wikipediei EN** (spațiul 1) | discuții despre conținut, pe toate subiectele, și cele de științe, matematică, inginerie | ca D1 | `pages-meta-current` = 46.946.004.737 o. față de 26.008.885.529 la `pages-articles` (SCRIS DE SURSĂ, `dumpstatus.json` 20261201) → diferența, **~20,9 GB comprimat**, are discuțiile și paginile utilizatorilor (SOCOTIT) | peste 5 GB → **Î25**; forma veche se oprește după ianuarie 2027 |
| D3 | **Python PEP-urile** (catalog 12.4) | propuneri de proiectare cu motivul, obiecțiile și ideile respinse | fiecare PEP are paragraful lui „Copyright”; PEP 1 cere „domeniul public sau CC0-1.0” (`peps.python.org/pep-0001/`, citit); `peps.python.org/robots.txt` nu există (404); lista `peps.python.org/api/peps.json` | **750 de PEP-uri, 603 făcute înainte de 2023** (MĂSURAT din listă); proba de 30: ~2.700 de cuvinte pe PEP → **~1,6 mil. cuvinte** în cele 603 (SOCOTIT) | **proba de 30: 28 au „public domain” / CC0, 2 n-au niciun paragraf de licență** (211, 217) → afară |
| D4 | **Taskmaster-1, -2, -3** (Google) | dialoguri pentru o sarcină (comenzi, bilete, rezervări): T-1 13.215 (scrise de un om pentru ambele părți + vorbite între doi oameni), T-2 17.289 (vorbite între doi oameni), T-3 23.757 (scrise de un om) — SCRIS DE SURSĂ | „Creative Commons Attribution 4.0” (fișa setului pe Hugging Face, a organizației lor: `huggingface.co/datasets/google-research-datasets/taskmaster1`, `…2`, `…3`, README, „Licensing Information”). Depozitul lor de pe GitHub **nu l-am putut citi** (sesiunea nu are voie pe alte depozite) → **DE RECITIT** | nemăsurat | oameni plătiți să scrie; **la T-1, partea vorbită a fost transcrisă de un al doilea grup de oameni** și apoi verificată de greșeli (lucrarea lor, `arxiv.org/abs/1909.05358`, §3.2, citită); la T-2 aceeași metodă e doar presupusă → DE RECITIT; părțile de test afară — **§8 (25 dec):** licența citită, TM-1 scris măsurat și probat; **date despre oameni → Î40** |
| D5 | **QuAC** (2018) | 13.594 de dialoguri, 98.407 întrebări: un om întreabă, altul răspunde cu bucăți din Wikipedia | „distributed under the CC BY-SA 4.0 license” (`quac.ai`, citit) | train 68.114.819 o., val 8.929.167 o. (SCRIS DE SURSĂ, antetele fișierelor, 2018) | răspunsurile sunt **text copiat din Wikipedia EN** (se suprapun cu ea); **cele mai multe secțiuni sunt despre oameni** (biografii) → punctul 2, **Î26** |
| D6 | **MultiWOZ** | ~10.000 de dialoguri de turism între doi oameni | **MIT** (fișierul `LICENSE` al depozitului autorilor, citit 25 dec) | 10.438 de dialoguri, 1.885.782 de cuvinte (MĂSURAT, 2.0) | **§7**: probat, unealta `dialog_woz`, rețeta W1 (**Î39**) |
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
4. **Taskmaster (D4)**: TM-1 scris după Î40 (§8); TM-1 vorbit și TM-2 afară (transcriere de program, proba 15/30); TM-3 după Î41 (§8b).
5. **MultiWOZ (D6)**: rețeta W1 gata (§7, Î39). **QuAC (D5)**, după Î26. **ParlaMint-GB (D7)** și **discuțiile EN (D2)**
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

## 7. MultiWOZ 2.0 (D6) — rețeta W1 (25 dec 2026, 05:36–05:49)
**Licența:** `LICENSE` din depozitul autorilor (`github.com/budzianowski/multiwoz`, citit azi; SHA-256 `d84d5c02…`) =
MIT, „Copyright (c) 2019 Paweł Budzianowski”; `README`: „human-human written conversations” (Wizard-of-Oz, 2018) și
„released … under the MIT License”. Ca la Î31: licență de program pusă limpede pe tot depozitul, cu datele → da, cu
textul licenței ținut lângă sursă. **Cine a scris:** doi oameni, prin tastatură (un „turist” și un „funcționar” care
caută în baza de date a orașului Cambridge); nicio rostire făcută de program sau tradusă.
**Ce versiune:** 2.0 (`data/MultiWOZ_2.0.zip`, 13.990.982 o., SHA-256 `6b7c0195…c8506`, MĂSURAT): e textul cum l-au
tastat oamenii. 2.1 (Amazon) a îndreptat de mână **146 de rostiri din 143.048** (132 de dialoguri; MĂSURAT): doar
nume de locuri scrise greșit („Bishop Stortford” → „Bishops Stortford”, „theater” → „theatre”). 2.2 schimbă doar
etichetele. Iau 2.0: textul rămâne al omului care l-a scris.
**Mărimea (MĂSURAT, 2.0):** 10.438 de dialoguri, 143.048 de rostiri, 1.885.782 de cuvinte; din ele 8.438 de antrenare
(1.490.615 cuvinte), 1.000 de validare, 1.000 de test (listele autorilor, la fel în 2.0 și 2.1).
**Date despre oameni:** niciunul real. Numele, telefoanele (6.471 de potriviri, toate ale unor localuri, muzee, gări,
spitalul și poliția din Cambridge, sau numere de taxi inventate de joc), codurile poștale (3.788) și codurile de
rezervare (7.304, inventate de program) sunt ale bazei de date a jocului. „My name is” apare doar ca „its name is
<hotel>” (am citit 25 de potriviri). Dialogurile cu poliția (245) și spitalul (287) sunt joc de rol („I was robbed”,
„I've been injured”): funcționarul dă doar adresa și telefonul instituției, niciun sfat → **Î39 (b)**.

**Regulile (scrise înainte de program; martorul `retete/dialog-en/martor/woz_martor.py`, unealta `unelte/dialog_woz`):**
| regula | ce face | dialoguri | cuvinte (MĂSURAT) |
|---|---|---|---|
| MW0 | validare + test ale autorilor → afară (examenul lumii pe acest set; nu intră nici în probe) | 2.000 | 395.167 |
| MW1 | doar textul rostirilor; fără etichete și fără textul sarcinii (`goal.message`, scris după șablon) | — | — |
| MW2 | spațiile albe (762 de rostiri cu tab, 1.102 cu rând nou) → un spațiu | — | — |
| MW3 | peste 30 % din cuvintele utilizatorului = bucăți de 6 cuvinte copiate din textul sarcinii | 267 | 26.732 |
| MW4 | se oprește fără încheiere (ultima rostire fără „bye / welcome / anything else…”, iar utilizatorul nu și-a luat rămas bun) | 681 | 99.078 |
| MW6 | un rând lipit din tabelul bazei de date (capul de coloane `leaveAt … arriveBy`, `book (optional)`) | 11 | 1.809 |
| MW5 | dialog identic cu unul păstrat înainte | 6 | 783 |
| **rămân** | | **7.473** | **1.362.213** (103.872 de rostiri) |
Din antrenare rămâne **91,4 %** din cuvinte (SOCOTIT). Nicio îndreptare de mână (0 cuvinte). Găsit pe drum: 676 de
sarcini (dialogurile `WOZ…`) sunt un șir, nu o listă — prima variantă a martorului le citea greșit (78 de dialoguri
copiate din șablon scăpau); îndreptat înainte de probele de mai jos.

**Probele (citite de mine, cuvânt cu cuvânt; în hub doar numele dialogurilor):**
- **Proba 1, înainte de reguli** (sămânța 20261225, 30 din antrenare, 5.499 de cuvinte): **23 curate**, 6 trunchiate
  (se opresc la o întrebare a funcționarului: PMUL3269, PMUL1119, PMUL3629, PMUL1725, PMUL1512, PMUL3915),
  1 copiat din șablon + un tab (SNG02331); 0 altă limbă, 0 generat sau tradus, 0 dubluri. Două au greșeli ale omului
  care a jucat funcționarul (același cod de rezervare dat de două ori; sâmbătă / duminică) — rămân, sunt ale lui.
  → regulile MW4 (încheierea; pe proba asta prinde exact cele 6, fără niciun fals) și MW3.
- **Proba 2, după MW0–MW5** (sămânța 20261226): **29 / 30 curate**; 1 cu un răspuns fără legătură al funcționarului
  (MUL0530: dă telefonul poliției când i se mulțumește), lăsat. (Cu martorul îndreptat, 2 din cele 30 — WOZ20340,
  WOZ20577 — ies acum la MW3.)
- **Proba 3, pe ieșirea finală a martorului** (sămânța 20261227): **29 / 30 curate**; 1 cu un rând de tabel lipit
  (SNG01258) → regula **MW6** (11 dialoguri în tot). Peste pragul de 9 din 10.
**Unealta:** `unelte/dialog_woz` (Rust `no_std + alloc`, fără dependențe; 3 teste pe dialoguri inventate) scoate
**la octet** ce scoate martorul pe toate cele 10.438 (`tests/compara.sh`): `dialoguri.jsonl` 10.117.704 o., SHA-256
`5810689c7e9f3e3a0290471f6e7973314133218d0e292e9ad2780083fda20e43`; ~2 s. Rețeta: `retete/dialog-en/RETETA-WOZ.md`.
**Raftul:** „dialog scris la comandă (en)” (Î26: cu QuAC; doză mică). **Nu e „gata”** până nu răspunde centrul (Î39).

## 8. Taskmaster-1, dialogurile scrise (D4) — probat, oprit la date despre oameni (25 dec 2026, 05:46–05:50)
**Licența:** `README`-urile depozitului `github.com/google-research-datasets/Taskmaster` (citite azi; fișier `LICENSE`
nu există, 404): TM-1, TM-2, TM-3 „made available under the Creative Commons Attribution 4.0 License” (Google LLC, cu
numele autorilor). Atribuirea: numele lor și trimiterea la licență.
**Cine a scris (după `README`, citit):** TM-1 are 7.708 dialoguri **scrise de un singur om pentru ambele părți**
(„self-dialogs”) și 5.507 vorbite (WOz). La cele vorbite, rostirile utilizatorului sunt „transcribed from the spoken
recordings”, iar pagina **nu spune dacă transcrierea a făcut-o un om sau un program** — doar că a fost verificată
apoi de oameni, care au putut și înlocui fraze. Lucrarea lor (citită într-o tură de ieri, rândul D4) spune că la TM-1
transcrierea au făcut-o oameni. **Proba de 30 pe TM-1 vorbit** (sămânța 20261225, 5.507 dialoguri, 1.008.146 cuvinte,
MĂSURAT; citită): **15 / 30 curate**; restul cu semne `(deleted)`, replici amestecate sau rupte, un dialog de o replică,
2 cu nume întreg și telefon spuse de om, și **greșeli de auz tipice unui program** („I need a tuna” pentru *tune-up*,
„lotte” pentru *latte*, nume de localuri stâlcite) — un om care transcrie n-ar fi scris așa. Deci transcrierea pare
de program, apoi îndreptată → **TM-1 vorbit și TM-2 afară** (Î26; `NU-SE-POATE.md`). TM-3 (23.757,
scrise de un om) are și dialoguri „parțial completate” date de organizatori → măsurat în §8b (Î41).
**Mărimea TM-1 scris (MĂSURAT; `self-dialogs.json` 65.748.638 o., SHA-256 `1e590ed0…698dd858d`):** 7.708 dialoguri;
împărțirea autorilor: antrenare 6.168 (1.156.312 cuvinte), dev 770, test 770 (afară, ca MW0); 15 seturi de
instrucțiuni (pizza, cafea, mașina la service, taxi, film, restaurant); 0 dubluri.
**Proba de 30 (sămânța 20261225, antrenare, 6.078 de cuvinte, citită):** **27 curate**; 1 cu adresa de acasă a unei
persoane numite (o stradă și un număr, „X lives at …”); 1 cu rolurile încurcate de cel care a scris (clientul spune
replica agentului); 1 cu o adresă cu cod poștal (pare a unui local). Engleza e firească, cu greșeli de om (o parte
scrise de vorbitori nenativi), fără semne de program.
**Ce am găsit apoi pe toată antrenarea (MĂSURAT cu expresii scrise de mine):** **1.405 din 6.168 de dialoguri (23 %,
293.301 cuvinte)** au un număr de telefon (637), o adresă de stradă (817), o adresă de e-mail (21) sau un număr de card
(12). Multe sunt vădit inventate („444-444-4444”, „1111222233334444”), dar altele arată ca adevărate (nume și prenume cu
telefon, un card de 16 cifre fără tipar), iar oamenii care au scris au fost rugați să joace propria viață. Nu pot
deosebi → **Î40 (punctul 2)**: nicio rețetă până la răspuns. Ce ar rămâne (SOCOTIT): fără contact, nume și adrese
**4.561 de dialoguri, ~820.000 de cuvinte**; fără contact și nume, cu adresele doar când nu sunt „de acasă”
**5.232, ~947.000**.

### 8b. Taskmaster-3 (filme, scris de un om; 25 dec, 05:50–05:51) — măsurat pe 3 din cele 20 de fișiere
Fișierele `TM-3-2020/data/data_00.json … data_19.json` (~15,8 MB fiecare, cu etichete; adus doar 00, 01, 19, în afara
hub-ului). Pe ele (MĂSURAT): 3.563 de dialoguri, 753.585 de cuvinte (~212 pe dialog), 43 de scenarii; pe toate 20
(SOCOTIT): ~23.750 de dialoguri (sursa scrie 23.757), ~5,0 milioane de cuvinte. **Grija:** multe scenarii nu sunt
scrise liber: „Auto template …”, „… with fake KB table”, „… predefined values”, „static variables” — omul primește
replicile agentului gata scrise (sau completate de un program din tabelul unei baze de date inventate) și scrie doar
replicile clientului; 1.319 dialoguri din 3.563 au cel puțin o rostire de 4+ cuvinte copiată întocmai din instrucțiuni.
**Regula propusă (Î41):** afară scenariile cu „template / predefined / fake KB / static variables” în nume și
dialogurile cu o rostire copiată din instrucțiuni → pe eșantion rămân **1.470 de dialoguri (41 %), 293.674 de cuvinte
(39 %)**; pe toate 20 (SOCOTIT) ~2,0 milioane de cuvinte. Telefoane, e-mailuri, carduri: 77 de dialoguri din 3.563.
Proba de 30 (sămânța 20261225) e trasă; am citit 4 — firești, dar două din scenarii „predefinite” — o citesc întreagă
după răspuns, pe ce rămâne.

### 8c. Taskmaster-1 scris: regulile TM0–TM8, unealta, două probe (tura a douăzecea, 25 dec 2026, 20:44–20:50)
**Hotărârea:** Î40 (1), „strict”, mers pe recomandare (`HOTARARI.md`, 16:58). **Am recitit azi** `TM-1-2019/README.md`
din depozitul autorilor (prin `raw.githubusercontent.com`; 8.046 o., SHA-256 `05e1bc05…6002446`): „made available under
the Creative Commons Attribution 4.0 License”, cu numele celor 7 autori (Google LLC). Fișierele aduse din nou, în afara
hub-ului (MĂSURAT): `self-dialogs.json` 65.748.638 o. (`1e590ed0…698dd858d`, la fel ca azi-dimineață), `train.csv`
259.056 o. (6.168 id-uri), `dev.csv` / `test.csv` câte 770, `ontology.json` 1.426 o.
**Regulile (scrise înainte de program, în capul `unelte/dialog_tm1/src/lib.rs`):** TM0 în afara listei de antrenare a
autorilor (dev, test) → afară; TM1 doar textul, spațiile albe → unul; TM2 sub două rostiri sau un vorbitor → afară;
**TM3 nume spus** (eticheta autorilor `name.customer` / `name.reservation`, ori „my name”, „name is”, „under the name”,
„first / last / full name”, „name for / on”) → afară; **TM5 card** (13+ cifre legate) / **TM4 telefon** (7+) → afară;
**TM6 e-mail** → afară; **TM7 adresă de stradă** (număr de 1–6 cifre + în 4 cuvinte „street / ave / road / blvd /
drive …”, ori „lives at”, „my address”) → afară, **și când e a unui local** (strict); TM8 dubluri → afară.
**Unealta:** `unelte/dialog_tm1` (Rust, `no_std + alloc`, fără dependențe; 4 teste pe rostiri inventate) și martorul
`retete/dialog-en/martor/tm1_martor.py`: **la octet aceeași ieșire din prima rulare** (`7c05e8da…ae7dd`).
| regula | dialoguri (MĂSURAT) |
|---|---|
| total / TM0 (dev + test) | 7.708 / 1.540 |
| TM3 nume spus (875 după eticheta autorilor, 168 doar după frază) | 1.043 |
| TM7 adresă de stradă / TM4 telefon / TM5 card / TM6 e-mail | 669 / 141 / 11 / 7 |
| TM2 / TM8 | 0 / 2 |
| **rămân** | **4.295 de dialoguri, 93.757 de rostiri, 769.903 de cuvinte** (socotit dimineață: ~4.561 / ~820.000) |
Am citit câte 6–15 potriviri la întâmplare din TM3 și TM7: frazele prind mai ales nume adevărate („The last name is …”),
dar și câteva fără nume („The theater name is …”, „name one”); adresele sunt mai ales ale localurilor. Pierderea e
știută și primită (strict).
**Proba 1 (sămânța 20261225, 30 de dialoguri, citite întregi): 26 / 30 curate** — 2 cu greșeli de om care se bat cap în
cap (rezervare „pentru 2” când clientul a spus 1; o masă „fără scaun de copil” confirmată apoi „cu”), 1 **DELICAT**
(„știu că ești intolerant la lactoză” — sănătatea omului din joc de rol, care poate fi a celui care a scris), 1 **NUME**
(un prenume spus de agent, „You got it James”, fără nicio frază prinsă de TM3). **Sub prag (27).** Cum regula nu se
putea îndrepta pentru niciunul (sunt greșeli de om sau un prenume fără tipar), am tras **proba 2 (sămânța 20261226): 29 /
30 curate** (1 cu „o oră de așteptare” și apoi „gata în 25 de minute”). **Împreună: 55 / 60 = 91,7 %.** Engleza e firească,
cu greșeli de om (mulți vorbitori nenativi: „cupon”, „enjine”); 0 bănuieli de text de program; prenumele asistenților
(„Diane”, „Bill”, „Joey”) și ale șoferilor sunt nume de joc, nu date despre cineva.
**Ce cer:** **Î48** (aprobare, punctul 8) — raftul `dialog-en` „Taskmaster-1 scris” gata, cu cele două probe (26 + 29 / 60)?
Recomand **da**, dar hotărârea e a centrului: prima probă singură e sub prag. Rețeta (sub 1 GB, licența citită):
`retete/dialog-en/RETETA-TM1.md` → `PREDARE → centru`.

### 8d. Taskmaster-1 scris: GATA (Î48 a; tura a douăzeci și una, 26 dec 2026, 00:45)
**Sumele Laboratorului** (`laborator-tuf/biblioteca/dialog-en/taskmaster-1/sume.txt`, 25 dec 22:45, hub `45c775d81`):
cele 5 fișiere ale sursei și cele 3 ale ieșirii (`dialoguri.jsonl` `7c05e8da…ae7dd`, `numaratori.json` `2fdb5c08…7ad7`,
`oprite.tsv` `5db5abcb…d56607`) **la octet cu `retete/dialog-en/RETETA-TM1.md`**; `numaratori.json` de pe TUF e la fel
cu cel din rețetă (4.295 de dialoguri, 93.757 de rostiri, 769.903 de cuvinte); `cmp` cu martorul Python „la fel”; 4
teste verzi (comparat de mine, 26 dec 00:42). **Î48: DA (a)** (nota centrului 25 dec 22:01) → raftul e gata.
**PREDARE → kronos (prin centru):** raftul `dialog-en` „Taskmaster-1 scris” — `raft/dialoguri.jsonl` pe TUF
(`<biblioteca-kronos>/dialog-en/taskmaster-1/`), **engleză**, CC BY 4.0 (numele celor 7 autori și licența în `README.md`,
ținut lângă date — cerința licenței, se duce mai departe cu orice copie); dialoguri scrise de oameni în joc de rol
(client–asistent, pe 6 feluri de sarcini). Probe 26 + 29 / 60 (91,7 %). De știut la filtru: e text de dialog la comandă
(nu conversație liberă), cu doză mică într-un set; întâietatea rămâne româna.

### 8e. Taskmaster-3: regulile M1–M10, unealta, trei probe (tura a douăzeci și una, 26 dec 2026, 00:40–00:56)
**Hotărârea:** Î41 (1), mers pe recomandare (`HOTARARI.md`, 25 dec 16:58). **Am recitit azi** `TM-3-2020/README.md`
(8.441 o., `e80b5ecc…a928`): CC BY 4.0, cei 3 autori (Google LLC); metoda „self-dialog” (un singur om scrie ambele
roluri); scenariile „Auto template” au dialogul pe jumătate dat gata; o mică bază de date inventată în unele.
Pe aceleași 3 fișiere din 20 (`data_00`, `_01`, `_19`, aduse din nou în afara hub-ului, sumele în rețetă).
**Regulile (scrise înainte de program, în capul `unelte/dialog_tm1/src/tm3.rs` și în martor):** M1 doar textul;
`\r` / `\n` / `\t` rămase ca text → spațiu (*după proba 1*); spațiile albe → unul; rostirea care e doar `TRUE` (rest al
formularului, mereu ultima; *după proba 2*) cade; M2 sub două rostiri / un vorbitor → afară; **M3 (Î41) scenariul cu
„template / predefined / fake kb / static variable”** → afară; **M4 (Î41) o rostire de 4+ cuvinte aflată întocmai în
instrucțiuni** → afară; M5 nume spus (frazele de la TM-1); **M5b vârsta unui om în ani** („years old”, „5-year-old”;
*după proba 1*, regulă nouă despre oameni → Î49); M6 card / M7 telefon / M8 e-mail / M9 adresă de stradă (ca la TM-1);
M10 dubluri.
**Unealta:** `unelte/dialog_tm1` **0.2.0** — modulul `tm3` și programul `dialog_tm3` (Rust, `no_std + alloc`, fără
dependențe; 2 teste noi pe dialoguri inventate, cele 4 ale TM-1 neschimbate) și martorul
`retete/dialog-en/martor/tm3_martor.py`: **la octet aceeași ieșire** (`b7e214db…caeff`).
| regula | dialoguri pe 3 fișiere (MĂSURAT) |
|---|---|
| total | 3.563 |
| M3 scenariu dat gata / M4 rostire copiată din instrucțiuni | 2.015 (56,6 %) / 80 |
| M5 nume / M5b vârstă / M9 adresă / M7 telefon / M8 e-mail / M6 card | 76 / 16 / 30 / 13 / 5 / 2 |
| M2 / M10 | 0 / 1 |
| rostiri căzute: goale / doar `TRUE` | 31 / 39 |
| **rămân** | **1.325 de dialoguri (37,2 %), 26.812 rostiri, 260.892 de cuvinte**; pe toate 20 SOCOTIT ~8.800 / ~1,74 mil. |
**Trei probe, câte 30 de dialoguri citite întregi** (fiecare din ce n-am citit înainte):
| proba (sămânța) | regulile de atunci | curate | ce nu e curat |
|---|---|---|---|
| 1 (20261225) | M1 fără `\r`, fără M5b, fără `TRUE` | **25 / 30** | 2 cu resturi `\r`; 2 vârste de copii („they are 10, 12, 15”, „between 5 and 10 years old”); 1 greșit (agentul confirmă 3 bilete nespuse) |
| 2 (20261226) | + `\r`, + M5b | **24 / 30** | 2 cu resturi (rostirea `TRUE`); 2 greșite (ora sau locul confirmate altfel decât s-a cerut); 1 vârste de copii în paranteză, fără „years old”; 1 **DELICAT** (o boală spusă despre soție) |
| 3 (20261227) | toate (M1–M10, cum sunt în rețetă) | **28 / 30** | 2 **NUME** (un prenume spus fără niciun tipar: „me and JJ”, „Dialing Mary now”) |
**Pe regulile de acum (SOCOTIT din cele 90 citite):** 27 / 29 + 26 / 30 + 28 / 30 = **81 / 89 = 91,0 %**. Ce rămâne nu se
poate prinde cu o regulă scrisă fără să ghicim (greșeli de om în detalii, prenume fără tipar, o vârstă fără „ani”) — la
fel ca la TM-1 (55 / 60). Engleza e firească, cu greșeli de tastare ale omului („reccomend”, „thhe”); 0 bănuieli de text
de program; numele de actori și regizori sunt oameni publici; un cuvânt urât într-un dialog; o pomenire a raselor, fără ură.
**Ce cer:** **Î49** (aprobare, punctele 2 și 8) — (1) regula nouă M5b (afară vârsta unui om spusă în ani: 16 / 3.563); (2)
raftul `dialog-en` „Taskmaster-3” gata, cu cele trei probe (28 / 30 pe regulile finale; 91 % SOCOTIT pe toate 90)?
Recomand **da** la amândouă. Rețeta (313 MB, licența citită): `retete/dialog-en/RETETA-TM3.md` → `PREDARE → centru`.

## 9. Golurile din setul „conversație în română” v0 (tura a douăzecea, 25 dec 2026, 20:37–20:47)
**De ce:** proba de 30 a Laboratorului pe `set.jsonl` (M-64, 18:56) a dat 23 / 30 curate (prag 27); **5 din cele 7 au
`SEMN · GAURA`** („bucăți lipsă din text”). Nota centrului (19:41): de unde vin golurile — sita sau sursa — și o regulă
care le scoate.

**Răspunsul: nici sita, nici sursa — desfacerea veche.** Pe pași:
- `sita_intern` și `aduna_set` doar aleg (id-uri pe liste, verdicte, doză); singura schimbare de text e îndreptarea
  cuvânt cu cuvânt din jurnal. Nu pot face goluri.
- Wikitext-ul paginilor e întreg. Firele au fost scoase pe 24 dec cu `discutii` (`e25-pachete/DISCUTII.md`), care
  desface fiecare replică cu **`wikitext::desface`, desfacerea veche**: șabloanele, `<math>`, codul din `<source>` /
  `<syntaxhighlight>` și legăturile externe fără etichetă **dispar fără urmă** (aceeași pricină ca la Wikipedia, 62 % din
  articole, nota centrului 25 dec 00:56). Desfacerea plină (`--plin`) a apărut abia după, iar `discutii` nu o folosește.
- **Cititorii au citit firele pe 24 dec, înainte de codul `GAURA`** (`CITITOR.md`, 25 dec 00:15). Un fir cu gol era
  atunci PĂSTREZ; proba de azi, cu foaia nouă, îl vede `GAURA`. De aceea verdictul vechi nu ajută aici.

**Măsurat (MĂSURAT aici, în afara hub-ului):** cele 5 fluxuri de probă ale lui `discutii` (`e25-pachete/proba/
aduce_discutii.sh`, sumele la fel; 86 de fire, 556 de texte, 28.415 cuvinte) scoase de trei ori, cu o copie a lui
`pachet_kronos` (de la `a4300d0d8`) în care am schimbat **doar** desfacerea din `discutii`: (1) veche — **la octet cu
ieșirea neschimbată** (`cd916452…`), (2) plină cu formulele ca `[…]`, (3) plină cu formulele ca LaTeX și codul păstrat
(`--formule latex --cod pastrat`). Copia nu intră în hub; programul e al lui `e25-pachete`.
| comparația veche ↔ plină (3) | fire | la sută |
|---|---|---|
| fire cu cel puțin un text schimbat (= ceva pierdut la desfacerea veche) | **17 / 86** | **19,8 % din fire, 45,3 % din cuvinte** |
| din ele, cu golul umplut de desfacerea plină (cod, formule, valori) | 6 | — |
| din ele, cu `[…]` rămas și în plină | 11 (23 de `[…]`) | — |
Pe ce se pierde, din cele 17 (citite toate față de wikitext): **numele unui format scris de om** (`{{f|redenumește}}`,
„marcat cu `{{nc}}`”) 6 fire — cel mai des, mai ales în Cafenea; **cod** 3 (C++, JavaScript, CSS); **formule** 3 (nabla,
entalpia, o adunare scrisă cu `\overline`); valori de șablon (`formatnum`, `mdash`) 2; steag, legătură interlingvistică,
legătură prin șablon 3. Proporția bate cu proba Laboratorului: 5 / 30 = 17 %.
**Euristica nu merge:** regula `LACUNE` a sitei (`e25-note`, §5: ≥ 3 urme și ≥ 5 la mie) prinde **0 din 17**; cu o singură
urmă ar semna 15 fire, din care doar 9 cu gol adevărat și ar scăpa 8 (codul și formulele pierdute nu lasă urme în text).
**Nici comparația nu prinde tot:** legăturile externe fără etichetă (`[http://…]`, 8 în cele 5 pagini) dispar și în
desfacerea plină („Vezi, totuși:  și .”) — rămân de prins de cititor.

**Regula (scrisă înainte de rularea pe TUF): `GAURA_DESFACERE`.** Un fir iese din set dacă **oricare** din textele lui
(întrebarea, un răspuns) diferă la octet între desfacerea veche (cea citită) și desfacerea plină a aceleiași arhive, cu
aceleași opțiuni. Tot ce adaugă desfacerea plină era ceva ce lipsea din textul citit; nimic nu se ghicește din text.
Unealta: `unelte/aduna_set` **0.3.0** — programul nou `gauri_fire` (lista de id-uri + numere) și opțiunea `aduna_set
--gauri` (regula 1b, după `EXAMEN`, înaintea verdictului). Teste: 11 verzi + proba de la capăt la capăt lărgită („proba
trece”); pe cele 5 fluxuri: 17 fire, iar comparația ieșirii vechi cu ea însăși: 0.

**Predicția pentru TUF (scrisă acum, înaintea rulării):** pe cele 9.230 de fire, `gauri_fire` pune pe listă **12–28 %**
din fire și **30–55 %** din cuvinte; partea A a lui v0 (863 de texte / 143.603 cuvinte) pierde **15–30 % din texte**;
**toate cele 5 fire `GAURA` din proba de 30 sunt pe listă**. **Regula de judecată:** dacă lista are sub 5 % din fire sau
lipsește din ea măcar unul din cele 5 → explicația mea e greșită sau incompletă: nu se predă nimic, scriu centrului.
Apoi **proba nouă de 30, sămânța 20261227**, pe setul fără găuri; trebuie ≥ 27 / 30. (Din proba veche, fără cele 5 GAURA,
rămân 23 / 25 curate = 92 %: pragul se poate atinge, dar la limită — NUME și DELICAT rămân.)

**Ce cere (prin centru):**
- **PREDARE → e25-pachete:** în `discutii`, opțiunea `--desfacere plin` (cu `--formule latex` și `--cod pastrat` ale lui
  `desface`), oprită implicit (ieșirea de azi rămâne la octet): în `discutii.rs`, textul replicii trece prin `wikitext::desface`
  într-un singur loc (`curata_cu`; celălalt apel e doar pentru recunoașterea notelor de mutare), care devine
  `plin::desface_plin_opt` — așa am măsurat. Pe lângă: `{{f|X}}` / `{{tl|X}}` →
  `{{X}}` (cum le arată pagina), `{{ill2|A|…}}` → `A`, `[http://… ]` fără etichetă → adresa. Fără ele, firele cu nume de
  formate rămân cu `[…]` și nu se pot întoarce la citit.
- **PREDARE → centru (fără descărcare):** după ce `e25-pachete` dă opțiunea, Laboratorul rulează `discutii --desfacere
  plin` pe aceeași arhivă (`rowiki-20261201`, deja pe TUF), apoi `gauri_fire` și pasul 4 cu `--gauri`
  (`retete/conversatie-ro/RETETA.md` §„v0.1”), apoi proba de 30 cu sămânța 20261227.
- **Pentru v1:** firele de pe listă **fără `[…]` în forma plină** (în probă 6 din 17) se pot întoarce la citit în forma
  plină și adăuga; cele cu `[…]` așteaptă reparațiile de mai sus.

## 9b. Opțiunea `discutii --desfacere plin` încercată (tura a douăzeci și una, 26 dec 2026, 00:38–00:50)
`e25-pachete` a dat opțiunea (`RULARE-TUF.md` §O3, `DISCUTII.md` §9, `plin v6`, hub `e2bfe2263`). Am construit-o **neschimbată**
(în afara hub-ului) și am rulat-o pe aceleași 5 fluxuri de probă (aduse din nou cu `proba/aduce_discutii.sh`, cele 5 sume
la fel). MĂSURAT:
- fără opțiune: `fire.jsonl` **la octet cu desfacerea veche din §9** (`cd916452…`); cu `--desfacere plin --formule latex
  --cod pastrat`: 86 de fire, 470 de replici (aceleași), manifestul scrie `plin v6`; câmpurile în afară de texte (id,
  pagină, an) la fel pe toate cele 86; titlurile la fel pe toate cele 86;
- `gauri_fire` pe cele două: **17 / 86 fire (19,77 %), 45,25 % din cuvinte, 26 de texte schimbate, 0 cu alt număr de
  replici, 11 fire cu 23 de `[…]` rămase** — **exact** cifrele din §9 (atunci cu copia mea); lista de 17 id-uri la fel.
  Deci unealta și opțiunea se potrivesc, iar regula scrisă înainte se poate rula cum e.
- Pe toată arhiva, `e25-pachete` a MĂSURAT **2.131 / 9.230 fire cu alt text (23,1 %)**: în predicția mea de 12–28 %.
  Cuvintele și pierderea părții A le dă abia rularea pe TUF.
**Unealta: `aduna_set` 0.3.1** — `gauri_fire` numără acum și firele cu **alt titlu** (`fire_cu_alt_titlu`,
`fire_doar_cu_alt_titlu`), **fără să le pună pe listă**: titlul nu era în regula scrisă înainte; dacă pe TUF iese peste
0, hotărăște centrul. Proba cap-coadă are un al cincilea fir inventat pentru asta; 11 teste + „proba trece”; pe fluxuri 0 / 0.
**Ce n-a venit (pentru v1, nu pentru v0.1):** `{{f|X}}` / `{{tl|X}}` → `{{X}}`, `{{ill2|A|…}}` → `A`, `[http://…]` fără
etichetă → adresa (cererea din §9). Pe fluxuri rămân aceleași 23 de `[…]` în 11 fire. Pentru v0.1 nu contează (firele cu
gaură ies oricum); pentru întoarcerea lor la citit în v1, cererea rămâne la `e25-pachete`, prin centru.
**PREDARE → centru (fără descărcare):** `retete/conversatie-ro/RETETA.md` §„v0.1”, acum cu comanda din §O3, sumele și
verificările.

### 8f. Taskmaster-3: GATA (Î49 a; tura a douăzeci și doua, 26 dec 2026, 04:44)
**Hotărârea centrului (26 dec 01:04): Î49 DA la amândouă (a)** — regula M5b și raftul „gata” după numărătorile
Laboratorului. **Laboratorul (M-68, 01:51), MĂSURAT:** toate cele 21 de mărimi = rețeta (313.402.141 o.), cele 4 sume
măsurate = rețeta, toate 21 de sume scrise (`laborator-tuf/biblioteca/dialog-en/taskmaster-3/sume.txt`); pasul a =
rețeta (`proba3` `b7e214db…`); pasul b: **23.757** de dialoguri (sursa scrie 23.789: −0,13 %), rămân **8.845**, **1.703.515**
cuvinte, M3 56,5 % — în marginile rețetei (eu SOCOTISEM ~8.800 / ~1,74 mil.); `cmp` cu martorul: la fel.
**PREDARE → kronos:** raftul `dialog-en` „Taskmaster-3” — `dialoguri.jsonl` pe TUF (`d6f8bd71…0ee0`), 8.845 de dialoguri,
1.703.515 cuvinte, engleză, scrise de oameni (un om scrie ambele roluri), CC BY 4.0 (README-ul cu autorii lângă date).
Engleza nu intră în niciun set implicit; doza o hotărăște Adrian.

## 9c. Oprirea v0.1 la pasul b: golurile din legăturile externe fără etichetă (tura a douăzeci și doua, 26 dec 2026, 04:34–04:44)
**De ce:** Laboratorul (M-68, 01:51) a oprit v0.1 după regula mea din §9: din cele 5 fire `GAURA` ale probei vechi, doar
2 erau pe listă. Celelalte 3 au textul la octet același în desfacerea veche și în cea plină; golul lor e o **legătură
externă scoasă** din frază (de felul „Conform , …”, „pe situl lor: .”). Explicația din §9 era deci **incompletă**: o
scrisesem chiar acolo („legăturile externe fără etichetă dispar și în desfacerea plină… rămân de prins de cititor”), dar
regula `GAURA_DESFACERE` prinde doar ce desfacerea plină pune la loc.
**Ce am măsurat (MĂSURAT, în afara hub-ului):** cele 5 fluxuri vechi (86 de fire) și **6 fluxuri noi**, alese cu sămânța
20261226 din indexul arhivei `rowiki-20261201` (275 de fluxuri cu pagini Oracol / Cafenea; 795 KB, o cerere la 2 s;
sumele lor pe TUF nu trebuie, sunt doar probă) — 184 de fire. Împreună **270 de fire**. Martorul (Python, citește
wikitextul secțiunilor, aceleași id-uri pagină#secțiune, 270 / 270 găsite):
| | 5 fluxuri vechi | 6 fluxuri noi |
|---|---|---|
| fire pe lista `gauri_fire` (plin v7 de azi) | 17 / 86 | 44 / 184 |
| fire cu legături `[adresă]` fără etichetă (în afara `<ref>`) | 4 (8 legături) | 12 |
| din ele, prinse de `gauri_fire` | **0** | **2** |
| fire cu legătura `[[mw:…]]` scoasă cu tot cu text (nu e o limbă) | 1 (neprins) | 0 neprinse |
**De unde vin (citit în codul `pachet_kronos`, fără să-l schimb):** `wikitext::fara_externe` (regula 6, „`[url]` → nimic”)
e folosită și de desfacerea plină; iar `e_limba` ia orice prefix de 2–3 litere mici drept limbă, așa că `[[mw:…|text]]`
(MediaWiki), `wmf:`, `voy:` dispar ca legăturile spre alte Wikipedii. Legăturile `[[it:X]]` scrise în frază fără `:` dispar
și pe pagină (MediaWiki le mută în margine): acelea sunt golul autorului, nu al nostru.
**Varianta (ii) a Laboratorului — o regulă pe text („, ,”, „: .”, două spații): NU merge.** Am scris-o, am înghețat-o pe
cele 5 fluxuri vechi (4 / 4 prinse, 0 greșite) și am scris predicția înainte (≥ 80 % din firele cu legături goale, ≤ 3 %
fire semnate fără gol). **Pe cele 6 fluxuri noi a prins 4 / 12: predicția a picat.** Lărgită (orice spațiu înaintea
semnului de punctuație, „()”), prinde 8 / 12, dar semnează și 16 fire fără gol (oamenii scriu „cuvânt .”, „aici ,”) și
ar scoate **25 % din cuvinte**. O regulă pe text ghicește; o las deoparte.
**Varianta (i) — încercată pe o copie (în afara hub-ului; programul rămâne al lui `e25-pachete`):** două schimbări, doar
în desfacerea plină: (1) `[url]` fără etichetă → adresa (cum cerusem pentru v1 în §9); (2) `mw`, `wmf`, `voy` nu mai sunt
luate drept limbi. Desfacerea veche rămâne la octet. `gauri_fire` 0.3.1 neschimbat pe vechi ↔ plin-copie:
**22 / 86 și 54 / 184 fire** (exact cât am socotit înainte: 17 + 5, 44 + 10); **toate cele 16 fire cu legături goale și
firul `mw:` sunt pe listă; niciun fir nou în afara lor**; vechea listă e cuprinsă întreagă în cea nouă. E o regulă fără
ghicit: firul iese pentru că desfacerea plină scrie ceva ce lipsea din textul citit — aceeași regulă `GAURA_DESFACERE`.
**Predicția pentru TUF (scrisă acum, înaintea rulării cu desfacerea nouă):** pe 9.230 de fire, `fire_cu_gaura` urcă de la
2.130 la **2.400–2.900** (26–31 %; SOCOTIT: pe probă +5,6 % din fire); **toate cele 5 fire `GAURA` ale probei vechi pe
listă**. Regula de judecată rămâne cea din §9 (un fir `GAURA` lipsă → oprire, scris centrului); peste 3.200 → oprire
(ar însemna că schimbarea atinge și altceva).
**Pe lângă (date despre oameni, pentru v1 / `anonimizeaza`):** în cele 270 de fire, 1 adresă de e-mail și 11 adrese IP
scrise simplu în text (adresări către utilizatori anonimi); `ANONIM.md` spune că IP-urile ies — de verificat la v1 că iese
și e-mailul. Câte din ele sunt în setul v0 nu știu (cititorii le-ar fi semnat `NUME`): de numărat de Laborator la v1.
→ **Î50** (`INTREBARI.md`): cererea către `e25-pachete`, prin centru.

## 9d. v1, datele despre oameni: ce face `anonimizeaza` cu e-mailurile, IP-urile și telefoanele (tura a douăzeci și treia, 26 dec 2026)
**Cum am măsurat:** o arhivă **inventată** de mine (o pagină `Wikipedia:Oracol`, 5 fire; adrese din spațiile rezervate
pentru documentație: `…@exemplu.ro`, `192.0.2.15`), trecută prin `anonimizeaza` și prin `discutii --desfacere plin`
(`pachet_kronos` din hub, azi). Scriptul a rămas în afara hub-ului (doar Python standard); nicio dată adevărată.
**Ce iese (MĂSURAT): toate 5 fire trec, la amândouă programele, cu e-mailul, IP-ul și telefonul în text:**
- e-mailul scris în întrebare rămâne („scrieți-mi la …@…”);
- IP-ul din semnătură (`Special:Contribuții/…`) iese, ca semnătură; **dar IP-ul scris de altcineva rămâne**: „@192.0.2.15 …”
  la începutul răspunsului și „Cum a spus 192.0.2.15 mai sus” în frază (`anonim` caută doar nume din legături, iar un IP
  nu e în lista lui);
- telefonul („0722 …”) rămâne.
**De ce:** regula care aruncă firul pentru e-mail / telefon / adresă (`discutii::date_personale`, `DISCUTII.md` §8 regula 4)
merge **doar cu `--spatiu 1`** (discuțiile articolelor, `Optiuni::articole`). Firele de la Oracol și Cafenea (spațiul 4,
din care e setul „conversație în română”) nu trec pe la ea. La noi, regula 4 a sitei (`sita_intern`) se uita **doar la
firele `INTERN`** (partea B); partea A (verdictul `PASTREZ` al cititorilor) depindea numai de ochii cititorilor — și
proba din §9c a găsit pe 270 de fire 1 e-mail și 11 IP-uri scrise simplu.
**Ce am făcut la noi:** `aduna_set` 0.4.0, opțiunea **`--oameni`**: și textele din partea A trec prin regula 4 a sitei
(e-mail, IPv4, 9+ cifre la rând) → `OAMENI`, afară. **Oprită implicit**: fără ea ieșirea e la octet cea a lui 0.3.1
(proba `tests/proba/ruleaza.sh` trece neschimbată; cu `--oameni`, setul probei e același, fiindcă textele inventate n-au
asemenea date). Un test nou (12 în total) cu e-mail, IP în frază, telefon și un text curat.
**Ce cer:** Î52 — (1) `--oameni` în rețeta v0.1 la pasul e (și la v1); (2) către `e25-pachete`, prin centru: regula 4
și pentru spațiul 4, sau măcar IPv4 scos ca un nume, în `anonimizeaza`.

## 9e. `plin v10` verificat pe probă; regula `--oameni` 0.5.0 (tura a douăzeci și patra, 26 dec 2026, 12:36–)
**`plin v10` (`e25-pachete`, Î50 (i)) pe aceleași 11 fluxuri (MĂSURAT; cele 6 noi re-alese azi cu sămânța 20261226 din
cele 270 de fluxuri Oracol / Cafenea fără cele 5 vechi, `random.Random(20261226).sample`: 794.647 de octeți, cât în §9c, deci
aceleași):** desfacerea veche la octet (`cd916452…` pe cele 5 vechi); manifestul scrie `plin v10`; `gauri_fire` 0.3.1:
**22 / 86 și 54 / 184 fire** — exact cât dăduse copia mea din §9c; 0 id-uri doar într-o parte, 0 fire cu alt număr de
replici, 0 cu alt titlu. Toate cele 17 fire în care plinul pune la loc o adresă web lipsă din textul vechi sunt pe listă
(4 + 13). Pe probă, `{{f|X}}`, `{{ill2|…}}` și `[NUME]` (noi în v10) n-au adăugat niciun fir. Predicția din §9c pentru
TUF (2.400–2.900; oprire peste 3.200; toate cele 5 `GAURA` pe listă) rămâne cum e.
**De ce o regulă nouă la `--oameni`:** v10 pune la loc adresele web, iar „9+ cifre la rând” (regula 4 a sitei, folosită de
`--oameni` 0.4.0) prinde cifrele din ele. Pe cele 270 de fire desfăcute cu v10 (1.692 de texte), martorul Python a găsit
29 de texte cu 9+ cifre, cele mai multe **nu** despre oameni: numere din adrese web (23 de șiruri), ISBN-uri, coordonate,
un șir de ani („1920-1950/1960”), un număr de modificare. Și a găsit ce regula veche nu vede: **conturile temporare** ale
enciclopediei (`~2026-…`, care au luat locul IP-urilor la cei nelogați; 2 texte) și o adresă spre contribuțiile unui
utilizator. **`aduna_set` 0.5.0:** `fel_oameni` (regula 3b, tot doar cu `--oameni`, oprită implicit; fără ea ieșirea e la
octet ca 0.3.1 — `tests/proba/ruleaza.sh` trece): `EMAIL`; `IP` (IPv4 oriunde, și lipit de `@`, `(`, `/`; IPv6);
`CONT_TEMPORAR`; `TELEFON` (9–13 cifre care încep cu `0`+cifră sau `+`, nu în adrese web, nu după „ISBN”);
`PAGINA_UTILIZATOR` (adresă web spre `Utilizator:` / `User:` / `Special:Contribuții/`, cu `%XX` desfăcut). Codul de
ieșire e `OAMENI_<FEL>`. Unealta nouă `oameni_fire` numără pe un `fire.jsonl` (doar id, al câtelea text, felul; niciun
text). 13 teste (unul nou, cu 12 cazuri „e om” și 11 „nu e om”, toate inventate).
**Proba de proiectare (cele 270 de fire; regula s-a făcut pe ele, deci nu dovedește nimic):** 15 texte semnate (în 10
fire), citite toate de mine: 14 chiar despre oameni (2 e-mailuri, unul cu telefon; 10 IP-uri de cei nelogați;
2 conturi temporare; o adresă de contribuții), 1 greșit (IP-ul unui server dintr-un mesaj de eroare al bazei de date).
Regula veche ar fi scos ~29 + 12 texte, cele mai multe degeaba. Scăpat: un nume de utilizator scris simplu („Către X”) —
acela e al cititorilor (`NUME`) și al `anonimizeaza`, nu al unei reguli pe forme.
**Predicția pentru proba de încercare (scrisă înainte de rulare; 6 fluxuri noi, sămânța 20261228, fără cele 11 de mai
sus; 955.623 de octeți aduși, nerulați):** (1) din textele semnate de `fel_oameni`, **cel puțin 9 din 10 chiar despre
oameni** (citite de mine; dacă sunt sub 10 semnate: cel mult 1 greșit); (2) căutând larg cu martorul (orice `@` cu
punct după, orice IPv4, `~20`, orice 9+ cifre, orice adresă web cu `Utilizator` / `User` / `Contribu`), **cel mult 1 text
cu date despre un om scăpat** de regulă; (3) textele semnate **sub 2 %** din toate. O abatere → regula nu intră în rețetă;
scriu centrului.
**Proba de încercare (MĂSURAT, 26 dec): predicția a PICAT la punctul (2).** 204 fire, 1.184 de texte: 4 semnate (0,34 %),
**toate 4 chiar despre oameni** (3 IP-uri, o adresă spre pagina unui utilizator) — (1) și (3) trec. Dar martorul larg a
găsit **2 texte scăpate**: o adresă spre un panou de la Commons cu numele unui utilizator în **ancoră** (`…&oldid=…#User:<nume>`),
și o adresă spre pozele de pe un site de fotografii ale unui om (contul lui în adresă). Restul celor 34 de locuri găsite
de martor nu erau oameni (numere de poze, de versiuni, scoruri, date de arhivă).
**Ce am schimbat (0.5.1) și ce NU:** ancora `#User:` / `#Utilizator:` intră în regulă. Conturile de pe alte site-uri, după
forma adresei (`flickr.com/photos/<nume>`, `facebook.com/<nume>` …), le-am **încercat și lăsat deoparte**: pe cele două
probe văzute ar fi semnat 16 texte, din care **14 greșit** (conturile de presă ale unor partide, ale unui grup european,
paginile unor proiecte Wiki Loves, un buton „share”). Ele rămân ale cititorilor (`NUME`). Testul nou are cazul de
ancoră și unul de „nu e om” pentru un cont de pe alt site.
**Predicția pentru a treia probă (scrisă înainte; 6 fluxuri noi, sămânța 20261229, fără cele 17 de până acum):** aceleași
trei puncte ca mai sus, cu (2) socotit **fără** conturile de pe alte site-uri (le număr separat, ca știute): (1) ≥ 9 / 10
semnate chiar despre oameni (sub 10: cel mult 1 greșit); (2) cel mult 1 text scăpat; (3) sub 2 % semnate.
**A treia probă (MĂSURAT, 26 dec): predicția TRECE.** 6 fluxuri (722.665 de octeți), 167 de fire, 1.011 texte: **4 semnate
(0,40 %), toate 4 chiar despre oameni** (2 cu e-mail — unul cu telefon și fax —, 2 IP-uri: o adresare și o semnătură
rămasă „--IP (discuție)”); martorul larg: 5 locuri nesemnate, **1 text scăpat** (o adresă spre jurnalul conturilor noi
cu numele unui om în `page=`), restul nu sunt oameni (un ISBN, o versiune de navigator, un număr de hartă, adresa
condițiilor unui site); 0 conturi de pe alte site-uri. Pe toate cele 23 de fluxuri (641 de fire, 3.887 de texte):
**23 de texte semnate, 22 chiar despre oameni** (MĂSURAT). Ce scapă regula pe forme (numele scrise simplu, conturile de
pe alte site-uri, numele din adrese de jurnal) rămâne al cititorilor și al `anonimizeaza`: regula e o plasă în plus,
nu în loc.
**Pentru `e25-pachete` (prin centru; blocajul lor din starea de azi):** cele „80 de adrese spre utilizatori scrise ca
text simplu” din discuții sunt prinse la noi de `PAGINA_UTILIZATOR` (regula se uită la orice cuvânt-adresă, cu sau fără
paranteze), deci în setul de conversație ies cu `--oameni` oricum ar hotărî ei desfacerea; pentru Kronos (pachetul
direct din discuții) hotărârea rămâne a lor.

## 7b. MultiWOZ 2.0: „gata” (tura a treizeci și una, 27 dec 2026, Î59 (1))
- **Î59 (1): da** (centrul, 27 dec 14:17). Laboratorul a confirmat deja totul la octet (zip, `LICENSE`, cele 3 fișiere,
  `numaratori.json`, `dialoguri.jsonl`, `oprite.tsv`; `posta/centru.md`, tabelul aducerilor din 25 dec).
- **PREDARE → kronos: MultiWOZ 2.0, dialoguri scrise de oameni (en), treapta 2:** `dialoguri.jsonl` pe TUF (SHA-256
  `5810689c…20e43`), **7.473 de dialoguri, 1.362.213 cuvinte** (MĂSURAT), proba 29 / 30 (§7). Licența MIT, cu textul
  `LICENSE` lângă date (Î31). **De știut pentru filtrul lui Kronos:** MultiWOZ e folosit des ca probă de notare în lume;
  partea de validare și de test a autorilor e deja scoasă (MW0, 2.000 de dialoguri) — rămâne doar partea de antrenare.

## 10. Discuțiile articolelor Wikipediei RO, rularea v2 pe TUF — sumele (tura a patruzecea, 28 dec 2026, ~20:55; raftul rămâne deoparte, Î71)
`laborator-tuf/biblioteca/discutii-articole-v2-20261228/SUME.md` (28 dec 19:26–19:30): arhiva `7ff220ab…83b4` (cea din M-76),
`fire.jsonl` 18.008.445 o. `35af1d67…becb`. **5.436 de fire, 2.423.835 de cuvinte; până în 2022: 4.586 de fire, 2.128.152**
(MĂSURAT pe TUF) — ~55 % din predicția mea (~3,9 mil. până în 2022, SOCOTIT din felii × 43). Nume rămase cu semnul NUME: 103,
în 63 de fire; trecerea numelor globale la `--spatiu 1` încă lipsește (Î71).
**Ce văd în numărători (fără text):** `fire_aruncate_telefon` = **3.191**, față de 96 pentru e-mail și 21 pentru adresă. Regula
„telefon” e „9 cifre la rând” (§4 punctul 4 de mai sus). Bănuiala mea (NEVERIFICATĂ, n-am textul): în discuțiile Wikipediei
prinde mai ales numere care nu sunt telefoane — legăturile spre versiuni vechi (`oldid=` / `diff=` au 9–10 cifre), ISBN-uri,
coduri. Dacă e așa, regula aruncă mai mult decât fac toate celelalte la un loc. **Propunere pentru reluarea Î71** (nu schimb
nimic acum; regula e a uneltei `pachet_kronos`): Laboratorul numără pe TUF, doar ca numere, câte din cele 3.191 de fire au cele
9 cifre într-o legătură `oldid=` / `diff=` / `curid=` sau după „ISBN”; abia apoi se hotărăște o regulă mai strânsă, scrisă
înainte, cu proba de 30.

## 11. Rubricile de întrebări în română (nota centrului 2 ian 17:35; tura a șaptezeci și patra, 17:37–18:00)
Cererea lui Adrian (17:34): întrebări și răspunsuri scrise de oameni, din rubrici de ajutor / întrebări cu licență liberă limpede.
Fiecare licență de mai jos am citit-o azi în pagina ei (sau am recitit-o); nimic din texte nu e în hub.
| # | sursa | licența (pagina citită azi) | regulile site-ului | mărimea | hotărârea mea |
|---|---|---|---|---|---|
| a | **`Wikipedia:Oracol`** + arhivele 2008–2026 (oameni întreabă, voluntari răspund) | subsolul paginii: CC BY-SA 4.0 (legătura `creativecommons.org/licenses/by-sa/4.0/deed.ro`); `dumps.wikimedia.org/legal.html` (recitit): GFDL + CC BY-SA | `ro.wikipedia.org/robots.txt` (SHA-256 `e8189440…6926`): `/w/`, `/api/` opriți → doar din arhivă; `/wiki/` a răspuns „Too many requests” după câteva pagini → m-am oprit | **MĂSURAT** (15 bucăți bz2 ale arhivei din 1 ian 2027, §7b al rețetei perechilor): 2008–2022 = 619 fire, 612 perechi, ~54.000 de cuvinte în perechi; după regulile 0.3.2: **115 perechi, ~11.700 de cuvinte** (+ 30 `delicat`). Firele întregi 2008–2026: 660 (Laborator, 24 dec) | **raftul `perechi-ro` / întrebări**; proba mea 22, 21, 20 / 30 → **nu e „gata”**, Î106 |
| b | **`Wikipedia:Cafenea`** + arhivele; `Wikipedia:Unde întreb` (2003–2007); `Wikipedia:Întrebări privind drepturile de autor` | ca (a) | ca (a) | Cafeneaua: 8.570 de fire, ~3,0 mil. de cuvinte în firele cu răspuns lung (MĂSURAT, Laborator 24 dec), **aproape toate despre Wikipedia** (`INTERN`); „Unde întreb”: ~160 de secțiuni, ~30.000 de cuvinte (SOCOTIT din paginile citite); drepturile de autor: 6 secțiuni | Cafeneaua intră în rularea §7d doar prin F11 (ce nu e despre Wikipedia); „Unde întreb” și drepturile: tot despre editare → nu |
| c | **Discuțiile articolelor** (spațiul 1) | ca (a) | ca (a) | v2 pe TUF (28 dec): 5.436 de fire, 2,42 mil. de cuvinte (2,13 mil. ≤ 2022) | **nu e gata:** numele globale lipsesc la `--spatiu 1` (63 de fire `NUME`), regula „telefon” a aruncat 3.191 de fire, iar **`pagini_aruncate_oameni_in_viata` = 0** în `numaratori.json` — condiția (3) a lui Î2 n-a lucrat; de rulat din nou cu lista 2b (`viata-20270102`), după noaptea 3 |
| d | **„Your Europe”** (europa.eu/youreurope), în română | avizul legat din subsolul paginii, `european-union.europa.eu/legal-notice_ro`: CC BY 4.0 „dacă nu se indică altfel”, cu sursa și modificările spuse | `europa.eu/robots.txt` (SHA-256 `bede8dd1…eb31`): `/youreurope/` permis (doar `…ACC/`, `…DEV/` opriți), `Crawl-delay: 10` | ~206 pagini pentru cetățeni în cuprins; 2 pagini citite: 196 și 1.394 de cuvinte → ~0,15–0,3 mil. (SOCOTIT) | **doar catalogat, deoparte:** nu sunt întrebări și răspunsuri; româna e traducerea Comisiei din engleză, fără să scrie cum e făcută (nu pot exclude traducerea automată — punctul 8); paginile poartă „Ultima verificare: 2026”, după tăietura 31 dec 2022 |
| e | **Baza de ajutor Mozilla** (support.mozilla.org/ro) | `mozilla.org/en-US/foundation/licensing/website-content/`: CC BY-SA 3.0 „or any later version” | `support.mozilla.org/robots.txt` (SHA-256 `7821da87…30b7`): `/ro/forums`, `/ro/users`, `/ro/search`, `/ro/kb/*/discuss` opriți; **paginile dau programelor o „Client Challenge”** (JavaScript) → nu se ocolește | necitită | **`NU-SE-POATE.md`:** pagina lor „mt-review-process” (la zi 11 dec 2026) spune că articolele se traduc acum automat în cele mai multe limbi și se aprobă singure după 7 zile; eticheta „AI” apare doar la cele aprobate singure, **nu și la cele aprobate de un om** → textul tradus automat nu se poate despărți |
| f | alte rubrici de întrebări în română | — | — | — | n-am găsit cu licență liberă scrisă (căutare pe web azi); forumurile de firmă și site-urile fără licență rămân afară |

**Pe scurt, pentru Adrian (prin centru):** în română, singura rubrică de întrebări cu licență limpede e **Oracolul Wikipediei** — mic
(~600 de întrebări până în 2022, ~115 perechi bune după reguli). Nu e „cantitatea mare” pe care o caută Adrian; în engleză ar fi
Reference desk (§2–§3e, ~430 MB text, aceleași probleme de curățare). Proba mea pe Oracol și regulile: `retete/perechi-ro/RETETA.md` §7.
