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
