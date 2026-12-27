# Fișa raftului „raționament, planificare, cultură generală, fapte” (pasul B8; treptele 3 și 5 din `HARTA.md`)

Scris de sesiunea `biblioteca`, 25 dec 2026, 01:00–01:25 (prima trecere). În hub nu e niciun text din surse: doar adrese,
sume și numărători. Ce am adus la probă a stat doar în afara hub-ului.

## Pe scurt, pentru Adrian
- **Cultura generală în română:** Wikipedia românească are o pagină a ei, „Articole vitale”, cu **cele ~1.000 de articole pe
  care orice enciclopedie ar trebui să le aibă** (oameni, țări, istorie, științe, religii, arte). Le-am găsit pe toate
  **989** în copia de pe TUF. Propun un raft mic, **„t3-vitale”**, ales după lista lor — nu după gustul nostru. Nu cere
  nicio descărcare: e un program al nostru rulat peste arhiva care e deja pe TUF.
- **Logica (raționamentul):** manualul liber *forall x* (P.D. Magnus, CC BY 4.0, ~44.500 de cuvinte) e greu de curățat:
  era plin de simboluri desenate cu comenzi proprii (prima trecere: 11 din 30 curate). Cu tabelul simbolurilor și
  demonstrațiile desenate scoase: **29 din 30** (proba a treia, 25 dec 01:59); rețeta e gata, aștept aprobarea. Celălalt manual, *forall x: Calgary*, are pe
  site o oprire pentru roboții de antrenare AI → întreb centrul (**Î34**).
- **Engleza simplă:** *Simple English Wikipedia* (articole scrise anume cu cuvinte puține) — arhiva are 392 MB; doar
  catalogată (aducere nouă = „da”-ul lui Adrian).

## 1. Raftul „t3-vitale” (Wikipedia RO, articolele vitale) — rețetă de rulat pe TUF
- **Sursa listei:** pagina `Wikipedia:Articole vitale` din aceeași copie `rowiki-20261201` (id 10630, revizia 17853946 din
  12 iul 2026, SHA-1-ul textului dat de arhivă `162l0uwn2nit18tdjqwhs9btcld81h0`). E o listă făcută de oameni (comunitatea),
  după lista „List of articles every Wikipedia should have” de pe Meta. Licența: ca a articolelor (CC BY-SA 4.0 + GFDL).
- **Regula de alegere (scrisă înainte):** în raft intră articolele din spațiul principal care sunt ținta unei legături
  `[[…]]` din pagina aceea (fără alte spații, fără „Vezi și”, care are doar pagini de serviciu); titlul se potrivește întocmai
  cu cel din `rafturi.tsv` (după `raft`, `e25-pachete`). Raftul **nu scoate nimic** din celelalte rafturi: e un set ales,
  ținut în plus.
- **Programul:** `biblioteca/unelte/alege_titluri` (Rust, fără dependențe, 3 teste pe fragmente inventate):
  1. bucata bz2 a paginii din arhiva de pe TUF: octeții **20.924.547 – 21.114.827** din
     `rowiki-20261201-pages-articles-multistream.xml.bz2` (offsetul din indicele arhivei; bucata are **190.281 o.**,
     **SHA-256 `22fc535cad326082409567e5c2841ae2146687705fbffd7a1010c7a7cd05edf3`**, MĂSURAT pe copia mea) → `bzcat`;
  2. `alege_titluri legaturi --xml bucata.xml --id 10630 > vitale.txt` → **989 de titluri**, fișierul are 12.314 o.,
     **SHA-256 `d8ebfcc93a1218218b412c284396cbb3978117d80e6163fb4e44819e7c7344c3`** (MĂSURAT; același rezultat și cu martorul
     meu în Python);
  3. `alege_titluri alege --lista vitale.txt --rafturi rafturi.tsv > t3-vitale.tsv` → numărătorile `lista`, `gasite`,
     `lipsa` și lista celor negăsite (`vitale.txt.lipsa`).
- **Predicția (scrisă înainte de rularea de pe TUF):** toate 989 de titluri există în indicele arhivei (MĂSURAT), dar unele
  sunt redirecționări (de ex. un titlu vechi), iar `rafturi.tsv` n-are redirecționări → **`gasite` între 900 și 989**,
  `lipsa` sub 90. Câte cuvinte: nemăsurat (articolele vitale sunt cele mai lungi; de măsurat pe TUF).
- **De știut (punctele 2 și 3):** lista are secțiuni de biografii (și de lideri politici, militari și „teroriști”), de
  politică, de religie, de dezastre. Articolele rămân cu semnele lor (`SEMN-in-viata` pentru oamenii în viață); la set,
  firele delicate se cântăresc ca peste tot. Nu e o alegere „după ce e mai bun” făcută de noi (punctul 6): lista e a
  comunității Wikipedia și raftul nu aruncă nimic.

## 2. Logica: *forall x* (P.D. Magnus), versiunea 1.4
- **Licența (citită azi):** pagina cărții `fecundity.com/logic/` — „available under a Creative Commons license … (Attribution
  4.0)”; prefața sursei LaTeX (`forallx-frontmatter.tex`) scrie aceeași licență, CC BY 4.0, „© 2005– by P.D. Magnus”.
  Istoria versiunilor (`fecundity.com/logic/version.html`): ultima, **1.40, 29 dec 2017** (dinainte de 2023).
  `fecundity.com/robots.txt` oprește doar `/codex`, `/maintain`, `/secure` și formularele.
- **Forma:** sursa LaTeX pe GitHub (`OpenLogicProject/forallx`; citită aici prin `raw.githubusercontent.com`, 11 fișiere,
  364.741 o.); de luat de Laborator cu id-ul commitului (aici nu pot citi lista commiturilor).
- **Proba 1 (seed 2423, `latex_text`, regulile manualelor R0–R7):** 9 capitole, **44.517 cuvinte** (MĂSURAT). **Curate:
  11 / 30.** Resturile: comenzile proprii ale cărții pentru simboluri (`\eif`, `\eand`, `\enot`, `\script{A}`) rămase în
  formule sau pierdute din text („The `' connective”); etichetele exemplelor rămase în liste („or3”, „monkey1”) și
  trimiterile la ele pierdute („Sentence can be paraphrased”); demonstrațiile desenate (189 de comenzi `fitchprf` și
  rudele lor) rămase ca litere fără sens („abAB aA bB ab,a”); cheile din anexa de soluții.
- **Ce trebuie (în ordine):** un tabel al comenzilor proprii → caractere (ca `glife-sicp.tsv`, văzut de mine în
  `forallx.sty`); demonstrațiile desenate afară, cu paragraful care le anunță (ca R5); trimiterile `\ref` la exemple
  înlocuite cu numărul exemplului. Apoi proba a doua. **Nu intră pe raft până nu trece de 27 / 30.**

### 2b. Proba a doua (25 dec, 01:52–01:59): R8 (macrourile cărții) + demonstrațiile afară + trimiterile rezolvate
**Ce s-a schimbat (scris înainte de rulare):** `latex_text` are regula nouă **R8**: macrourile proprii ale cărții, desfăcute
după tabelul `retete/logica-en/forallx-macrouri.tsv`, scris de mine din `forallx.sty` (31 de rânduri: simbolurile logice →
LaTeX obișnuit cu același semn, literele „script”, exemplele numerotate `\ex` → „N.” cu numărătoarea pe capitol, `\ref` la
un exemplu → numărul lui); **mediul `proof` (demonstrațiile desenate) iese întreg**, ca un desen (R4), cu paragraful
terminat în „:” care îl anunță (R5). **Ales (criteriu scris înainte):** capitolele 1–6 și anexa de notație; **afară**
anexa de soluții (chei scurte de răspuns, fără text) și fișa-rezumat (tabele și reguli de demonstrație) — ~12 % din
octeții sursei (SOCOTIT), sub jumătate. **Proba:** 30 de paragrafe de cel puțin 25 de cuvinte, la întâmplare (sămânța
20261227), din ieșirea programului. **Predicția:** cel puțin 25 / 30 curate; dacă iese sub 27, raftul nu e gata și scriu
ce mai trebuie.
**Rezultatul probei a doua (citită de mine, 30 de paragrafe, 01:56):** **21 / 30 curate** — predicția (cel puțin 25) **a
căzut**. Cele 9 cu resturi: 7 din cauza mea, în R8 — după `\neg`, `\vee`, `\rightarrow` desfăcute, litera următoare se
lipea de numele comenzii (`\veeB`, `\negAc`: alt nume, LaTeX stricat) și două formule puse alături dădeau `$…$$…$` (se
citește ca `$$`); 2 din cauza listelor: textul de după o listă de premise se lipea de ultimul ei rând. Nimic din
textul autorului (o singură greșeală a lui, „paraphrase it as.”, rămâne cum e). Celelalte 21: explicații limpezi,
exerciții, formule în LaTeX corect; trimiterile la exemple („sentence 26”) au numărul bun.
**Îndreptările (prin program, o singură dată):** R8 pune un spațiu între o comandă desfăcută și o literă care urmează și
lipește formulele alăturate într-una; **R9** (nou, opțional): după o listă (`earg`, `ekey`, `itemize` …) textul începe
paragraf nou. Verificarea pe cele 9: toate curate acum (0 comenzi lipite, 0 `$$` în afara celor 11 formule mari).
**Predicția pentru proba a treia (scrisă la 01:57, înainte de rulare; sămânța 20261228, fără cele 30 de mai sus):**
cel puțin 27 / 30 curate. Sub 27 → raftul rămâne „de lucru” și scriu ce lipsește.
**Rezultatul probei a treia (citită de mine, 30 de paragrafe noi, 01:58):** **29 / 30 curate — predicția (cel puțin 27) a
ținut.** Paragrafele: explicații (adevăr, validitate, cuantificatori, modele), exerciții cu liste de propoziții sau de
formule, chei de simbolizare („Ax: $x$ is an alligator.”); formulele în LaTeX corect, exemplele cu numărul lor.
Singurul rest: o definiție scrisă ca formulă mare (`\begin{displaymath}…\end{displaymath}` cu un tabel de cazuri),
pe care `latex_text` o strica (nu știa decât `$…$` și `$$…$$`). **Îndreptat prin R4c** (opțional: mediile de formulă
date rămân întregi, în LaTeX) și textul din `\mbox{…}` rămâne text chiar în formulă; verificat: paragraful acela e
curat, celelalte 29 au rămas literă cu literă la fel; în toată cartea s-au îndreptat așa 40 de paragrafe.
**Ce e predat:** rețeta `retete/logica-en/RETETA-FORALLX.md` (9 fișiere, 345.272 o., commitul fix, sumele SHA-256) →
`PREDARE → centru` (aprobarea aducerii e a lui Adrian; „gata” e a centrului). Raftul: „logică (en)”, treapta 5.

## 3. Ce n-am putut citi sau ce aștept
- ***forall x: Calgary*** (Open Logic Project, CC BY 4.0, pe site): `forallx.openlogicproject.org/robots.txt` și
  `builds.openlogicproject.org/robots.txt` au **„User-agent: GPTBot / Disallow: /”** — opresc robotul de adunare pentru
  antrenare al unei firme de AI. Nu ne privește pe nume, dar arată ce vor ei → **Î34**. Până atunci: nimic adus.
- **Simple English Wikipedia** (`dumps.wikimedia.org/simplewiki/20261201/`): `pages-articles-multistream` **391.867.777 o.**,
  indicele 5.283.145 o. (SCRIS DE SURSĂ, `dumpstatus.json`); licența ca la Wikipedia (CC BY-SA 4.0 + GFDL). Engleză scrisă
  cu cuvinte puține (treptele 3 și 7). Aducerea ar fi nouă → doar catalogată, cu „da”-ul lui Adrian; regula „create
  automat” (Î13) și „după 2022” (Î10, Î12) s-ar aplica și aici.
- **Alte manuale de logică și gândire critică** (Knachel, *Fundamental Methods of Logic*; Van Cleave, *Introduction to
  Logic and Critical Thinking*): doar PDF; nu avem încă un cititor de PDF → rămân în catalog, nedeschise azi.
- **Planificarea** (planuri în pași, liste de verificare): ce avem e Cookbook-ul (la `examene`) și ghidurile din
  documentațiile de programare (B7). Altceva liber și scris de oameni n-am găsit în prima trecere. wikiHow e deja în
  `NU-SE-POATE.md` (fără folosire comercială); pagina lor `wikiHow:Creative-Commons` (citită azi) mai scrie că textul
  utilizatorilor nu mai e dat sub licența Creative Commons — rămâne afară.

## 4. Cărțile vechi de logică, gândire, probleme și organizarea muncii (engleză) — `retete/gutenberg-en/RETETA-RATIUNE.md`
Scris 25 dec, 02:37–03:00. **Pe scurt, pentru Adrian:** 36 de cărți vechi (autori morți înainte de 1956): manuale de
logică (Mill, Carveth Read, Minto, Bosanquet, De Morgan, Venn), *How We Think* al lui Dewey (cum se gândește o
problemă), Lewis Carroll (*The Game of Logic*, *Symbolic Logic*, *A Tangled Tale*), cărțile de probleme ale lui Dudeney
și culegerile de ghicitori, Bacon, dialogurile lui Platon despre argumentare (traducerea Jowett), Schopenhauer despre
cum se poartă o dispută, și **organizarea muncii** (Taylor, *The Principles of Scientific Management*; Scott, despre
eficiența în afaceri). **2,63 milioane de cuvinte** (MĂSURAT), 21,8 MB de adus. Proba a patra (paragrafe lungi): 28 din 30 curate;
proba a șasea (paragrafe scurte): 27 din 30.
- **Licența și regulile site-ului:** în rețetă (§ „Sursa”). Pe scurt: domeniu public; licența lor cere doar să scoatem
  numele site-ului; programele lor se iau doar din oglinzi — am luat din oglinda fundației lor, la 2 secunde una.
- **Ales:** după subiectele puse de bibliotecari în catalog (nu după gustul meu), cu regula celor 70 de ani pentru
  toți oamenii cărții și tăietura „pus pe site până la 31 dec 2022”. **Afară (26, MĂSURAT):** 10 cu un om mort după 1955
  (de ex. Russell și Whitehead, *Principia mathematica*; Gilbreth; Hazlitt; traducerea Edghill a *Categoriilor*;
  culegerile de cuvinte încrucișate), 6 cu anul morții nescris (de ex. Lozo, *Sequential Problem Solving*, n. 1941),
  6 fără niciun an, 1 anonimă, 3 puse după 2022 (Jevons, *The Principles of Science*; Markun; Swinburne — **Î36**).
  4 alese au doar TeX / PDF (Boole, Rouse Ball): două (Boole) sunt în §4d, Rouse Ball în §4e, 69512 iese.
- **Cititorul:** `unelte/gutenberg_text` (Rust, fără dependențe, 5 teste pe fragmente inventate), regulile G0–G15
  scrise în capul programului și mai jos. Toată proba de 39 de cărți trece în ~1 s (MĂSURAT).

### 4a. Regulile (aceleași la fiecare rulare)
G0 codarea (UTF-8 / Latin-1, `\r\n`); G0b ghilimelele vechi ` `` ''` → `"`; G1 doar textul dintre semnele site-ului;
G2 blocurile voluntarilor și ale site-ului afară (nume, adrese, „scanned by”); G3 rândurile lipite în paragrafe
(versurile rămân pe rânduri); G4 tabelele afară; G5 `_înclinat_` → cuvântul; G6 despărțitoarele afară; G7 desenele
afară, notele `[Footnote N: …]` / `[12] …` / `66.] …` rămân fără etichetă, semnele de notă `[12]` scoase, G7e
paragrafele cu transliterări `[Greek: …]` afară, G7f parantezele rupte; G8 cuprinsurile și indicii afară; G9 paragrafele
repetate afară, G9b cărțile care sunt altă ediție a unei cărți dinainte afară (amprente de 5 cuvinte); G10 cărțile sub
2.000 de cuvinte afară; G11 spațiile; G12 paragraful care anunță un tabel sau un desen scos afară; G13 / G13b
paragraful care trimite la un desen afară; G14 semnele de pagină `<p 37>` scoase (cu lipirea cuvântului rupt); G7g notele de pe margine `[Sidenote: …]` devin
paragrafe scurte (titlurile autorului); G8c de la titlul `INDEX` de la sfârșit până la capăt, afară (indicele și
reclamele editurii); G15 paragrafele scurte fără text afară (rând de indice, număr singur, „By G. …”, bucată începută cu
literă mică). Nimic nu se rescrie.

### 4b. Probele (citite de mine; paragrafe de cel puțin 25 de cuvinte; fiecare probă fără paragrafele celor de dinainte)
| proba | regulile | sămânța | curate | resturile |
|---|---|---|---|---|
| 1 | G0–G11, G9b | 20261229 | **26 / 30** | o frază tăiată înaintea unui tabel scos; ghilimele vechi ` `` ''`; o trimitere la un desen; o etichetă `[141]` |
| 2 | + G0b, G7d, G12, G13 | 20261230 | **27 / 30** | trei trimiteri la desene („the simple figure given above”, „this compartment”, „Biliteral Diagram”) |
| 3 | + G13b | 20261231 | **22 / 30** — predicția (≥ 27) a căzut | 2 transliterări `[Greek: …]`, 2 semne de pagină `<p 37>`, un indice, un ` [1]` cu spațiu, o etichetă `66.]`, o paranteză ruptă |
| 4 | + G7c b, G7d', G7e, G7f, G8b, G14 | 20270101 | **28 / 30** — predicția (≥ 27, hotărâtă la 02:51, înainte de tragere) a ținut | un șir de litere dintr-o dezlegare (tabel neprins), un paragraf care anunță o listă de mutări |
| 5 (scurte, < 25 cuv.) | ca la 4 | 20270102 | **23 / 30** | rânduri de indice și de cuprins, un număr singur, „By G. …”, o bucată de după un desen |
| 6 (scurte) | + G7g, G8c, G15 | 20270103 | **27 / 30** (predicția ≥ 27 a ținut) | două reclame ale editurii (cartea lui Scott), o trimitere `*** Idem, pp. 328-9.` |
De ce două probe pentru cele scurte: primele patru luau doar paragrafe de 25+ cuvinte, iar așa nu se vedeau indicii și
cele 1.193 de note `[Sidenote: …]` rămase (le-am găsit numărând marcajul rămas, nu din probă). Paragrafele scurte sunt
~6 % din cuvinte (MĂSURAT).
Numărătoarea pe felurile din `CLAUDE.md` (proba 4): curate 28; cu resturi 2; altă limbă 0 (citatele latine ale lui Bacon
sunt ale lui); bănuială de text generat sau tradus automat 0; dubluri 0; greșite sau învechite: 0 de semnalat (sunt
cărți vechi: psihologia lui Scott din 1911 sau cifrele de muncă ale lui Taylor sunt ale vremii lor — **Î36 (b)**).
Greșelile mărunte de transcriere văzute: „pare Reason” (în loc de „Pure”), o ghilimea lipsă — de îndreptat la 1 %, cu
jurnalul pe TUF; în hub doar numărătoarea.

### 4c. Planificarea — ce am găsit și ce lipsește
- **Organizarea muncii, pași, eficiență:** Taylor și Scott (în rețetă). **Rezolvarea pas cu pas:** Dewey, *How We
  Think* (analiza unui gând în cinci pași, exemple din viața de zi cu zi) și cărțile de probleme cu dezlegări (Dudeney,
  Carroll). Rețetele de bucătărie (Cookbook) rămân la `examene`.
- **Golul rămâne:** planuri de proiect, liste de verificare, luarea deciziilor scrise azi, cu licență liberă — n-am găsit
  încă (din ce știu, nerecitit azi: un manual liber de management de proiect e la BCcampus, care are `ai-train=no` — DE RECITIT). În română: nimic
  nou; în lista titlurilor Wikisource RO (`rowikisource-20261201-all-titles-in-ns0`, 19.217 titluri, MĂSURAT) singurul
  titlu de logică e un curs universitar din 1929–1930 — autorul și cine l-a notat nu le-am citit; de verificat la B3
  (regula celor 70 de ani). API-ul Wikisource nu l-am folosit: `robots.txt` lor oprește `/w/`.

## 4d. Cele două cărți ale lui Boole, din LaTeX — `retete/gutenberg-en/RETETA-BOOLE-TEX.md`
Scris 25 dec, 03:36–04:00. **Pe scurt, pentru Adrian:** cărțile cu care a început logica de azi a calculatoarelor:
George Boole, *The Mathematical Analysis of Logic* (1847) și *An Investigation of the Laws of Thought* (1854). Le-au
transcris voluntarii în LaTeX (sunt pline de formule), de aceea n-au intrat în §4. **148.128 de cuvinte** (MĂSURAT),
1,16 MB de adus. Probele: 27 → 29 → **30 / 30** (paragrafe lungi) și **30 / 30** (scurte).
- **Licența și regulile site-ului:** ca la §4 (în rețetă). Boole a murit în 1864.
- **Afară (MĂSURAT):** *The Calculus of Logic* (69512) — formulele sunt imagini, textul rămâne cu goluri. Rouse Ball
  (26839) are rețeta lui, §4e.
- **Cititorul:** `unelte/latex_text`, cu regula nouă **R10** (`--gutenberg`) și cu tabelele macrourilor scrise de mine din
  capul fiecărui fișier (`retete/logica-en/boole-*.tsv`). Formulele rămân în LaTeX, ca la *forall x*.

### 4d-a. Regulile noi (aceleași la fiecare rulare)
**R10** doar textul dintre `*** START OF` și `*** END OF` (după scoaterea comentariilor TeX — la 36884 primul `START`
e într-un comentariu); rândurile de pagină ale corectorilor (`---File: 001.png---`) afară; paragraful cu transliterare
grecească (`\textgreek{…}`) sau cu un citat grecesc scris cu literele formulelor (`\varsigma`, accente pe litere
grecești) afară, ca G7e; nota voluntarilor (pomenește „Distributed Proofreaders”, „transcriber” sau site-ul) afară;
`\[ … \]` păstrată ca `$$ … $$`. **Îndreptări generale în `latex_text`** (le folosesc toate cărțile): capetele de rând
CR LF (fără ele paragrafele se lipeau); `\chapter[scurt]{lung}` își ia titlul; capitolul „Contents” iese (R1);
`\setcounter{…}{…}` are două argumente; `\\[2pt]` își pierde spațiul; notele de subsol trec prin aceleași reguli ca
textul (formulele mari păstrate, mediile scoase); `\ae`, `\oe`, `\ss` și accentele `\`{a}`, `\'e` … devin litere;
la R8: argument opțional (`o1`, `#0`), macroul de formulă gol nu lasă `$$`, macroul fără text singur pe rând nu face
paragraf nou, mediile AMS (`alignat*`, `gather*` …) sunt formule. 25 de teste pe fragmente inventate.
**Ce a schimbat la rețetele vechi (MĂSURAT, rulate azi din nou):** *forall x* — 39.799 → **39.790** de cuvinte, doar
resturi de marcaj scoase (titlul `[Other symbolic notation]`, cuvintele `OLDeargnum`, `enumi`, `Example` rămase din
`\setcounter`); ModEL (M3) — același număr de cuvinte, un singur loc schimbat („Thevenin” → „Thévenin”).
**Ce n-am îndreptat (rar, scris aici cinstit):** la 36884 cele 2 paranteze scrise `\(` `\)` (autorul le cere drepte)
se pierd; `\Uproman`, `\Cube` sunt ale lui Rouse Ball (G3).

### 4d-b. Probele (citite de mine)
| proba | regulile | sămânța | curate | resturile |
|---|---|---|---|---|
| 1 (lungi) | R10 fără îndreptările de mai jos | 20270104 | **27 / 30** | un citat grecesc în literele formulelor; un `0` din `\setcounter`; un paragraf rupt de `\PageSep{2}` |
| 2 (lungi) | + greaca în formule, `\setcounter`, macroul gol pe rând | 20270105 | **29 / 30** | „phnomena” (`\ae` pierdut) |
| 3 (lungi) | + `\ae`, accentele | 20270106 (+ 1 din 20270107, în locul unei dubluri cu proba 1) | **30 / 30** — predicția (≥ 28, scrisă la 03:52) a ținut | — |
| 4 (scurte, < 25 cuv.) | ca la 3 | 20270108 | **30 / 30** | titluri, formule singure pe rând, fraze scurte |
Numărătoarea pe felurile din `CLAUDE.md` (proba 3): curate 30; cu resturi 0; altă limbă 0 (latina și italiana din
note sunt citatele autorului); bănuială de text generat sau tradus automat 0; dubluri 0; greșite sau învechite: 0 de
semnalat — e logică și probabilitate din 1854; capitolele de la sfârșit despre probabilitatea hotărârilor juraților și
despre „natura științei” sunt ale vremii lor (Î37 b). **De știut:** capitolul XIII al cărții din 1854 analizează
logic argumentele lui Clarke și Spinoza despre existența lui Dumnezeu — subiect delicat (punctul 3), Î37 (a).
**Îndreptările voluntarilor:** în 36884 voluntarii au îndreptat greșelile de tipar ale ediției (`\Typo`, 25 de locuri),
au adus scrierea la una singură (`\Chg`, 9) și au pus semne de punctuație lipsă (`\Add`, 105) — tabelul ia forma
îndreptată de ei (Î37 c). Îndreptări de-ale mele: 0.

## 4e. Rouse Ball, *Mathematical Recreations and Essays* (1905), din LaTeX — `retete/gutenberg-en/RETETA-ROUSE-BALL-TEX.md`
Scris 25 dec, 03:57–04:10. **Pe scurt, pentru Adrian:** o carte clasică de jocuri și probleme de matematică (pătrate
magice, drumul calului pe tablă, cărți de joc, cifruri) și de eseuri (problemele vechi ale geometriei, istoria
examenelor de la Cambridge, spațiul cu patru dimensiuni, timpul, materia). **117.022 de cuvinte** (MĂSURAT), 1,04 MB de
adus. Probele: 24 → 28 → 27 → **30 / 30** (lungi) și **29 / 30** (scurte).
- **Regulile noi în `latex_text`** (le folosesc doar cărțile cu R10; Boole iese la fel, octet cu octet, MĂSURAT):
  condițiile cărții (`\newif\ifPaper` + `\Papertrue` din antet → ramura bună a fiecărui `\ifPaper … \else … \fi`);
  **R4d** — un desen plutitor din mijlocul unui paragraf iese fără să rupă paragraful (ca în TeX); **R4e** — un tabel de
  text așezat într-o formulă mare (`$$\vbox{\begin{tabular}…}$$`, sau cu `\def` înăuntru) iese ca tabel; paragraful care
  trimite la o diagramă („the annexed diagram”, „Diagram”) iese — regula G13 de la G1, **dar doar cu „diagram(s)”**;
  capitolul „Advertisements” iese (R1; reclamele editurii, prinse după rândul tipografului). Generale: `\section[…][…]{…}`
  își ia titlul; forma cu stea a unui macrou din tabel (`\ssection*`). 27 de teste.
- **De știut despre G13 de la G1 (`gutenberg_text`):** la Boole cuvintele lui G13 ar fi scos 10 paragrafe bune („in
  illustration of these remarks”, „the drawing of balls from an urn” — tragerea bilelor, nu un desen). G1 are cărți de
  probabilitate (Venn, *The Logic of Chance*) unde „drawing” e la fel: e posibil ca o parte din cele 939 de paragrafe
  scoase de G13 acolo să fie bune. Nu schimb G1 fără probă: Î38 (b).

### 4e-a. Probele (citite de mine)
| proba | regulile | sămânța | curate | resturile |
|---|---|---|---|---|
| 1 | R10 + tabelul | 20270109 | **24 / 30** | 2 titluri cu `[…][…]` rămase; 3 paragrafe rupte de desene (R4d); un tabel de mutări într-o formulă (R4e) |
| 2 | + `\section[…]`, R4d, R4e (o dublură înlocuită: 20270112) | 20270110 | **28 / 30** | un paragraf care descrie „diagramele din coloana din mijloc”; un tabel `\vbox` în formulă |
| 3 | ca la 2 (o dublură înlocuită: 20270113) | 20270111 | **27 / 30** — predicția (≥ 27, 04:01) a ținut | 2 paragrafe care trimit la „the annexed diagram” / „the diagram”; unul la „the solution given above” (un desen) |
| 4 | + trimiterile la diagrame (două dubluri înlocuite: 20270115) | 20270114 | **30 / 30** — predicția (≥ 27, 04:02) a ținut | — |
| 5 (scurte, < 25 cuv.) | ca la 4 | 20270116 | **29 / 30** | o bucată „As an example of a recreation” rămasă fără restul frazei |
Numărătoarea pe felurile din `CLAUDE.md` (proba 4): curate 30; cu resturi 0; altă limbă 0 (titlurile franceze și latine
ale lucrărilor citate sunt ale autorului); bănuială de text generat sau tradus automat 0; dubluri 0; greșite sau
învechite: de semnalat — **eseul despre astrologie** (îl descrie ca istorie, nu-l susține) și **ipotezele despre materie
și eter** din 1905 (fizica dinainte de relativitate și de cuantică): Î38 (a). Îndreptări de-ale mele: 0.

## 4f. Proba regulii G13 de la G1 (Î38 b; 25 dec, 04:36–04:44)
Cele 39 de fișiere din `RETETA-RATIUNE.md` aduse din nou aici (21.785.322 o. pe disc, toate sumele SHA-256 bune), în
afara hub-ului; `gutenberg_text` rulat neschimbat: **aceleași cifre ca în rețetă** (36 de cărți, 2.633.478 de cuvinte,
38.200 de paragrafe, 939 scoase de G13 — MĂSURAT). Paragrafele scoase de G13 le-am scris într-un fișier de lucru (o copie
a programului, în afara hub-ului). Pe cărți (MĂSURAT): Dudeney 290 + 101, Carroll 108 + 41, Pearson 86 + 79 — cărțile de
jocuri au trei sferturi; restul, câte 1–28 pe carte.
- **Proba 1 (30 din cele 939, sămânța 20270104).** Predicția (04:40, înainte de tragere): 6–14 bune. „Bun” = paragraf întreg,
  care se înțelege fără desen (o trimitere în treacăt la desen nu-l strică). **Rezultat: 13 bune, 17 rele — predicția a
  ținut; pragul scris la Î38 b (peste 3 bune) e trecut.** Bunele: 5 metafore („the picture of the world”, „the picture on
  the wall”, „mental picture”), 2 cu „drawing” = tragerea unei bile (Venn, Read), 1 cu „illustrations” = pildele date
  (Taylor), 1 „in drawing” prins peste o cifră („in 10,000 drawings”: programul sărea cifrele), și 4 probleme de joc spuse
  întreg în cuvinte, cu o trimitere în treacăt la desen. Relele: „shown in the illustration”, „the picture shows how”,
  „Diagram a”, dezlegări pe desen, titluri „Larger Diagram”.
- **De ce nu „doar diagram(s)”, cum propusesem:** pe proba 1 ar fi lăsat înăuntru 4 rele („shown in our illustration”,
  „The picture shows how it is done”). Am scris în locul ei **G13n** (`--g13-strans`, oprită implicit): `drawing` nu mai
  e desen; `illustration` și `picture` sunt desen doar lângă „in / see / by / from / on the …” sau înaintea lui „shows /
  shown / represents …”; cuvintele se despart și la cifre; `diagram`, `sketch` și G13b rămân. Pe proba 1: scoate toate cele
  17 rele, întoarce 8 din cele 13 bune (pierde 5 bune cu trimitere în treacăt — prețul, ca să nu intre desene lipsă). Un test nou, cu 12 cazuri.
- **Cifrele cu G13n (MĂSURAT, aceleași 39 de fișiere):** 36 de cărți, **2.670.218 cuvinte** (+36.740, +1,4 %), 38.404
  paragrafe (+204); G13 scoate 696 (nu 939); restul regulilor la fel (G9 858, G12 575: câteva întoarse cad apoi la ele).
- **Proba 2 (30 din cele 204 paragrafe întoarse, fără cele 30 citite deja; sămânța 20270105).** Predicția (04:43): cel
  puțin 27. **Rezultat: 28 / 30 — a ținut.** Cele 2 rele sunt din cărțile de jocuri: „The illustration requires no
  explanation. It shows…” și „This is the picture of the first prize boy…” (gluma e în desen). Numărătoarea pe felurile din
  `CLAUDE.md`: curate 28; cu resturi 2 (trimiteri la desen); altă limbă 0; text generat sau tradus automat 0; dubluri 0;
  greșite sau învechite 0. Îndreptări de-ale mele: 0.
- **Ce propun (Î38 b):** G13n în locul lui G13 la G1. Paragrafele întoarse sunt 0,5 % din raft, deci probele 4 și 6 (28/30 și
  27/30) rămân valabile. Până răspunde centrul, rețeta rămâne cu G13 (fără `--g13-strans`); amândouă cifrele sunt în rețetă.


## G1 „gata” cu G13n (tura a treizeci și una, 27 dec 2026, Î59 (2), Î38 b)
- **Î59 (2): da, după rularea pe TUF.** Laboratorul a rulat G1 cu `--g13-strans` (M-73, 27 dec 16:20): **33 de cărți,
  2.517.085 de cuvinte** (+36.288 față de G13), `texte.jsonl` `bf0f7397…13c5`, `numaratori.json` `c516fa41…3093`
  (`laborator-tuf/biblioteca/gutenberg-ratiune-g13n/`); fără opțiune, unealta dă la octet ieșirea M-59. Cele 3 culegeri de
  ghicitori rămân deoparte (Î36 d). Plaja mea de aici (36 de cărți, +36.740) se potrivește: diferența e de 3 cărți lăsate deoparte.
- **PREDARE → kronos: raftul „raționament (en, vechi)”**: G1 cu G13n (2.517.085), Boole (2 cărți, 148.128), Rouse Ball
  (117.022), *forall x* 1.40 (39.790; CC BY 4.0, cu numele autorilor) — **2.822.025 de cuvinte** (MĂSURAT pe bucăți, adunat
  de mine). Cu anul morții autorului la fiecare carte veche, niciodată ca „știința de azi” (Î36 b, Î43 b).
