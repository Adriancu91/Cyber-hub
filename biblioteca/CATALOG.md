# Catalogul bibliotecii (pasul B1, prima trecere: treptele 1–5 din `HARTA.md`)

Scris de sesiunea `biblioteca`, 24 dec 2026. Un rând pe sursă. **Licența e citită de mine în pagina sursei, azi**
(adresa e în coloană); mărimile sunt SCRISE DE SURSĂ (octeții arhivei din lista serverului) sau MĂSURATE (pe o probă
adusă aici, în afara hub-ului, cu suma verificată). Starea: `de verificat` → `rețetă gata` → `adus pe TUF` →
`trecut de Kronos`. Felurile de text: (a) explicație, (b) întrebare cu răspuns, (c) pas cu pas, (d) discuție.
Ce s-a respins e în `NU-SE-POATE.md`; întrebările pentru centru în `INTREBARI.md`; răspunsurile în `HOTARARI.md`.
Treptele 9–12: la sfârșit (tura a doua, 24 dec seara).

## Recitirea din 24 dec, 17:35–17:55 (tura a doua, cerută de centru la 17:19)
Fiecare pagină de mai jos am deschis-o eu în această tură (descărcată și citită textul ei, nu din căutare). **„DE
RECITIT”** = luat din memorie, dintr-o căutare sau din citirea altui agent; nu intră în nicio rețetă până nu e citit.
| surse | pagina deschisă (24 dec) | ce scrie | rezultat |
|---|---|---|---|
| toate Wikimedia (1.1–1.4, 2.1–2.5, 3.1–3.4, 3.6, 4.1, 4.2, 4.5, 5.2, 5.4, 6.2, 7.1) | `dumps.wikimedia.org/legal.html`, `dumps.wikimedia.org/` | text CC BY-SA 4.0 + GFDL; Wikiștiri CC BY 2.5 (înainte de 25 sep 2005: domeniu public); Wikidata CC0; „fair use” pentru unele texte; politica User-Agent, cel mult 3 conexiuni pe adresă | ✓ confirmat |
| mărimile arhivelor din 1 dec | `dumps.wikimedia.org/<proiect>/20261201/dumpstatus.json` (12 proiecte) | octeții și sumele SHA-1 | ✓ toate cele trecute în tabele sunt aceleași |
| 1.5 Tatoeba | `tatoeba.org/en/terms_of_use` | licența implicită a propozițiilor: CC BY 2.0 FR, cu numele autorului | ✓ licența; **recitit 25 dec ~04:48** (`tatoeba.org/en/downloads`): „A part of our sentences are also available under CC0 1.0” — partea CC0 e un fișier aparte, pe toate limbile; `robots.txt`: `Crawl-delay: 8`, fișierele de descărcat (`downloads.tatoeba.org`) neoprite. Mărimea în română (MĂSURAT, fișierul `ron_sentences_detailed` din 19 dec 2026, 877.008 o., adus doar ca să-l număr, în afara hub-ului): **42.547 de propoziții, 282.654 de cuvinte**, din care 29.478 (186.061 de cuvinte) puse până la 31 dec 2022. De știut: multe sunt traduceri făcute de oameni din alte limbi (fișierul `sentences_base` spune care sunt originale); fișierul are și numele utilizatorilor — nu intră nicăieri |
| 1.6 UD | `universaldependencies.org/treebanks/ro_rrt/`, `…/ro_nonstandard/`, `…/ro_art/` | „License: CC BY-SA 4.0” la toate trei | ✓ licența (și în `README.md` din fiecare depozit, citit 25 dec ~04:47: „License: CC BY-SA 4.0”); **mărimea (SCRIS DE SURSĂ, `stats.xml` din depozite, 25 dec):** RRT 9.524 de propoziții / 218.464 de cuvinte; Nonstandard 26.225 / 572.436; ArT 50 / 573 |
| 1.7 Gutenberg | `gutenberg.org/policy/license.html`, `…/policy/robot_access.html`, `robots.txt` | aproape toate cărțile sunt în domeniul public în SUA; site doar pentru oameni, aducerea automată doar prin oglindă sau `wget -w 2` după pagina lor | ✓ |
| 2.6 MASSIVE | `huggingface.co/datasets/AmazonScience/massive` (README) | `license: cc-by-4.0` | ✓ |
| 3.5 ARC | `huggingface.co/datasets/allenai/ai2_arc` (README) | `license: cc-by-sa-4.0` | ✓ |
| 4.4 GSM8K | `huggingface.co/datasets/openai/gsm8k` (README) | `license: mit` | ✓ |
| 4.3, 6.1 OpenStax | fișierul `LICENSE` din `openstax/osbooks-prealgebra-bundle` (azi, la `77a933c`, la `751be97`) și din depozitele de biologie, chimie, fizică, anatomie | azi CC BY-NC-SA 4.0 peste tot; `77a933c` = CC BY 4.0 | ✓ depozitele; **DE RECITIT**: `help.openstax.org` (pagina se încarcă doar cu JavaScript, n-am putut-o citi), pagina și prefața fiecărei cărți (cerința centrului, Î7) |
| 5.1 forall x | `forallx.openlogicproject.org` | CC BY 4.0; părțile din „Lorain County Remix” și „A Modal Logic Primer” sunt „used with permission” | ✓ (cele două părți se scot) |
| 8.1 MDN | `mdn/content`, fișierul `LICENSE.md` | textul CC BY-SA 2.5; exemplele de cod de după 20 aug 2010 CC0, **cele de dinainte MIT** (cu numele autorului) | ✓ + îndreptare (MIT pentru exemplele vechi) |
| 8.2 Rust Book | `rust-lang/book`, fișierul `COPYRIGHT` | „Apache-2.0 sau MIT, la alegere” | ✓ lămurit |
| 2.2 discuțiile articolelor | `wikitech…/Legacy_content_dumps_sunset`, `dumps.wikimedia.org/rowiki/20261201/`, cererea fișierului însuși (404 cu explicația) | forma veche nu se mai publică după ianuarie 2027; meta-current se poate lua doar în zilele 1–6 ale lunii | ✓ confirmat (Î8) |
| tot ce scrie „după `examene`” în `NU-SE-POATE.md` | — | — | **DE RECITIT** (sunt respinse, deci nu intră în nicio rețetă oricum) |

## Regulile comune ale surselor Wikimedia (citite azi)
- **Licența** (`https://dumps.wikimedia.org/legal.html`): textul e sub **CC BY-SA 4.0 + GFDL**; excepții: **Wikiștiri**
  = **CC BY 2.5** (ce e de dinainte de 25 sep 2005: domeniu public); Wikidata = CC0. Atenție, scris acolo: unele texte
  sunt incluse prin „fair use” (folosire îngăduită doar în contextul lor) — de aceea la Wikicitat iau doar proverbele.
  Ce cere: numele sursei („contribuitorii Wikipedia / Wikisource … în română”, cu adresa) și aceeași licență mai departe.
- **Regulile site-ului** (`https://dumps.wikimedia.org/`, citite azi): se cere un **User-Agent** după politica Wikimedia,
  **cel mult 3 conexiuni** pe adresă, viteză limitată. `robots.txt` lipsește pe acest server (404). Rețeta pentru TUF
  trebuie să pună User-Agent-ul proiectului și o singură conexiune.
- **Arhivele „pages-articles”** au doar articolele și paginile proiectului, **nu și paginile de discuție** (MĂSURAT pe 4
  arhive mici: niciuna nu are spațiul de nume 1). Discuțiile articolelor sunt doar în „pages-meta-current”, care
  **nu se mai publică după ianuarie 2027**; în locul lui vin „MediaWiki Content File Exports” (pagina
  `wikitech.wikimedia.org/wiki/Legacy_content_dumps_sunset`, recitită 24 dec). **Fereastra „zilele 1–6” e adevărată,
  confirmată azi la 17:52:** cererea fișierului `rowiki-20261201-pages-meta-current.xml.bz2` primește „404”, cu textul
  serverului: fișierele meta-current și meta-history „nu sunt disponibile din ziua 7 a fiecărei luni până la sfârșitul
  lunii (UTC)”. Pagina copiei îl arată „done”, dar nu se poate lua. (Am scris greșit, la 17:40, că se poate lua acum;
  îndreptat în aceeași tură, vezi `INTREBARI.md` Î8.)
- **Unelte:** toate se citesc cu `pachet_kronos` (`bz2`, `xml_wiki`, `wikitext`); fără program nou pentru aducere.

## Treapta 1 — Limba română

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | forma | text de model / traducere automată? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 1.1 | **Wikisource RO**, copia `rowikisource-20261201` | cărți vechi: basme, povești, fabule, poezie, proză (Creangă, Ispirescu, Eminescu…) | a | ro | CC BY-SA 4.0 + GFDL (legal.html); operele, mai ales domeniu public | arhiva 52.228.608 o. (SCRIS DE SURSĂ); copia din W2 (dec 2023) avea 0,13 GB curățat | XML bz2 | nu (scrise de oameni; transcrieri de voluntari) | **adus pe TUF** (M-64, sumele la octet): raftul „literatură veche RO” 8.902 texte / 15,5 mil. cuvinte, proba 30 / 30; **PREDARE → kronos** 25 dec 20:40 (fișa `rafturi/wikisource-ro.md` §8); Î19, Î47 |
| 1.2 | **Wikționar RO**, `rowiktionary-20261201` | dicționar: definiții, flexiuni, sinonime, etimologii | a | ro (+ intrări pentru alte limbi, explicate în română) | CC BY-SA 4.0 + GFDL (legal.html) | arhiva 27.097.289 o. (SCRIS DE SURSĂ) | XML bz2; multe șabloane | de verificat: unele intrări pot fi puse de roboți din alte dicționare (→ `INTREBARI.md` Î4) | **NU SE IA** (proba Î4, 24 dec: 14 / 30 identice cu dicționarul cu drepturi) → `NU-SE-POATE.md`; fișa `rafturi/wikimedia-ro-mic.md` §4 |
| 1.3 | **Wikicitat RO**, `rowikiquote-20261201`, **doar paginile de proverbe** | „Proverbe românești” și proverbe din alte limbi | a | ro | CC BY-SA 4.0 + GFDL; **citatele din autori moderni sunt „fair use” → nu se iau** | arhiva 1.216.100 o.; 653 de articole, 1.568.002 caractere de wikitext (MĂSURAT, SHA-1 `48f220b2…` = cel publicat) | XML bz2 | proverbele străine sunt traduse — de cine, nu scrie (Î3) | proverbe românești: proba 28 / 30, **rețetă gata** (deja pe TUF); proverbele altor popoare: 23 / 30 → **afară** (Î3); fișa §3 |
| 1.4 | **Wikimanuale RO**, `rowikibooks-20261201` | cărți-manual: „Română” (63 de pagini), „Engleză” (57), „Analiză matematică” (34), „Șah” (19), LaTeX, manuale juridice despre custodie | a, c | ro | CC BY-SA 4.0 + GFDL | arhiva 2.082.981 o.; 841 de articole, 4,81 M caractere de wikitext (MĂSURAT, SHA-1 `fd4ba921…`) | XML bz2 | nu se vede; de citit proba | proba 9 / 30 curate, nu e gata; rețeta `retete/wikimedia-ro-mic/`; Î17, Î18; fișa §6 |
| 1.5 | **Tatoeba**, propozițiile române (export săptămânal) | propoziții scurte de zi cu zi, întrebări | a, d | ro | **CC BY 2.0 FR**, cu numele autorului fiecărei propoziții; o parte CC0 (`tatoeba.org/en/terms_of_use`, `/downloads`) | 42.547 de propoziții, 1,65 MB (MĂSURAT de `examene`, export 19 dec) | fișiere TSV pe limbă | posibil: propoziții traduse de oameni din alte limbi; traducerea automată — nescris (de văzut la probă) | adus de `examene` (`conversatie-2`); aici doar catalogat |
| 1.6 | **Universal Dependencies**: RRT, Nonstandard, ArT | propoziții adnotate gramatical (lemă, parte de vorbire, legături) | a | ro (Nonstandard: texte vechi 1648–1743 și balade; ArT: aromână) | **CC BY-SA 4.0** (`universaldependencies.org/treebanks/ro_rrt`, `…/ro_nonstandard`, `…/ro_art`) | RRT 9.524 propoziții / 218.464 cuvinte; Nonstandard 26.225 / 572.436; ArT 50 / 573 (SCRIS DE SURSĂ) | fișiere CoNLL-U (depozit git) | adnotarea e omenească (lemele RRT puse de program); textul vechi al Noului Testament (1648) a trecut prin OCR | de verificat; mic, de folosit mai ales pentru gramatică |
| 1.7 | **Project Gutenberg**, cărțile în română | romane și povești vechi | a | ro | textul fără antetul Gutenberg e liber în SUA (`gutenberg.org/policy/license.html`); în România trebuie verificat autor cu autor (70 de ani de la moarte) | 5 cărți (catalogul, MĂSURAT de `examene`), 3 sigur și în Wikisource | text / html | nu | **ultimul**: aproape nimic nou; aducerea doar prin `robot/harvest` cu pauză (`/policy/robot_access`) |

## Treapta 2 — Conversația și viața de zi cu zi

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | forma | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 2.1 | **Discuțiile Wikipediei RO**: Oracolul + Cafeneaua | întrebări de cultură generală (Oracol) și discuții (Cafenea, mai ales despre Wikipedia) | b, d | ro | CC BY-SA 4.0 + GFDL | 9.230 de fire, 5,80 M simboluri; 6.870 cu răspuns lung (MĂSURAT de Laborator, 24 dec) | deja scoase pe TUF | nu | **adus pe TUF**, citit întreg de cititori; B5 (`rafturi/discutii.md` §1): rămâne scoaterea Laboratorului, cu lista EC-1 a lui `examene` scoasă înainte de orice set; `INTERN` → raftul „discuții despre Wikipedia” (Î23) |
| 2.2 | **Paginile de discuție ale articolelor** Wikipediei RO (spațiul 1, „Discuție:…”) | oameni care discută conținutul unui articol: surse, greșeli, neclarități — pe toate subiectele | d | ro | CC BY-SA 4.0 + GFDL | arhiva `pages-meta-current` 1.038.715.508 o. față de 796.568.860 la `pages-articles` (SCRIS DE SURSĂ): diferența, ~242 MB comprimat, cuprinde discuțiile **și** paginile utilizatorilor (SOCOTIT; partea discuțiilor nemăsurată) | XML bz2; se poate lua doar în zilele 1–6 ale lunii (UTC; confirmat 24 dec), ultima copie: ianuarie 2027 | nu | de verificat — **cea mai mare sursă de discuție în română pe care o văd**; atinge date despre oameni → `INTREBARI.md` Î2 |
| 2.3 | **Wikivoyage RO**, `rowikivoyage-20261201` | ghiduri de călătorie: cum ajungi, ce vezi, sfaturi | a, c | ro | CC BY-SA 4.0 + GFDL | arhiva 1.112.485 o.; 939 de articole, 2,16 M caractere de wikitext (MĂSURAT, SHA-1 `e952d262…`) | XML bz2 | nu se vede | proba 13 / 30 cu text adevărat; după regulă 352 de articole, 1,54 MB; rețeta `retete/wikimedia-ro-mic/`; fișa §7 |
| 2.4 | **Wikivoyage EN**, `enwikivoyage-20261201` | aceleași, în engleză, mult mai multe | a, c | en | CC BY-SA 4.0 + GFDL | arhiva 133.409.953 o. (SCRIS DE SURSĂ) | XML bz2 | nu | de verificat |
| 2.5 | **Wikibooks EN**, `enwikibooks-20261201` | Cookbook (rețete), manuale „cum se face”, Wikijunior (cărți pentru copii) | a, c | en | CC BY-SA 4.0 + GFDL | arhiva 204.304.863 o. (SCRIS DE SURSĂ); Cookbook-ul curat: 1.193 de rețete, 1,02 MB (MĂSURAT de `examene`, copia 2022) | XML bz2 | nu se vede | Cookbook: rețetă gata la `examene`; restul de verificat |
| 2.6 | **MASSIVE 1.1 ro-RO** | cereri reale către un asistent vocal, **fără răspunsuri** | — | ro | CC BY 4.0 (citit de `examene`) | 16.493 de cereri, 0,63 MB (MĂSURAT de `examene`) | JSONL | localizate de oameni | doar catalogat (nu e conversație; `examene` îl ține pentru examene) |

## Treapta 3 — Lumea, pe scurt

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | forma | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 3.1 | **Wikipedia RO**, copia `rowiki-20261201` | enciclopedia: geografie, istorie, natură, corp, societate, arte, oameni | a | ro | CC BY-SA 4.0 + GFDL | 551.002 articole, 1,12 GB de text desfăcut (MĂSURAT de Laborator) | deja pe TUF (`articole.jsonl`) | puțin: unele articole sunt create de roboți din tabele (sate, asteroizi, specii) — de văzut la B2 | **adus pe TUF**; pasul B2 (pe domenii) |
| 3.2 | **Simple English Wikipedia**, `simplewiki-20261201` | enciclopedia scrisă în engleză simplă (cuvinte și fraze ușoare) | a | en | CC BY-SA 4.0 + GFDL | arhiva 362.253.974 o. (SCRIS DE SURSĂ) | XML bz2 | nu | de verificat — cea mai potrivită „lume pe scurt” în engleză pentru un model mic |
| 3.3 | **Wikiștiri RO**, `rowikinews-20261201` | știri scrise de voluntari, cu data lor | a | ro | **CC BY 2.5** (legal.html); de dinainte de 25 sep 2005: domeniu public | arhiva 1.880.016 o.; 1.710 articole, 3,12 M caractere de wikitext (MĂSURAT, SHA-1 `75970d6e…`) | XML bz2 | nu | 755 din 1.474 de știri datate preluate de pe alt site (Î16); rețeta `retete/wikimedia-ro-mic/`; fișa §5 |
| 3.4 | **Wikivoyage RO / EN** (2.3, 2.4) | geografia de călătorie | a | ro, en | ca mai sus | ca mai sus | — | — | vezi 2.3, 2.4 |
| 3.5 | **ARC train + validation** | întrebări de știință școlară cu răspuns | b | en | CC BY-SA 4.0 (citit de `examene`) | 4.156 de întrebări, 0,7 MB (MĂSURAT de `examene`) | parquet | nu | rețetă gata la `examene`; doar catalogat (partea de **test** e examen) |
| 3.6 | **Wikidata** | fapte în tabel (cine, unde, când) | — | toate | CC0 (legal.html) | foarte mare (nemăsurat) | JSON | — | **doar catalogat**: din tabele ar ieși text doar cu șabloane scrise de noi — întrebarea deschisă la Adrian |

## Treapta 4 — Numere și matematică

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | forma | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 4.1 | **Wikipedia RO**, articolele de matematică | definiții, teoreme, exemple | a | ro | CC BY-SA 4.0 + GFDL | parte din 3.1 (de măsurat la B2) | pe TUF | — | prin B2 |
| 4.2 | **Wikimanuale RO**, „Analiză matematică” | curs | a, c | ro | CC BY-SA 4.0 + GFDL | 34 de pagini (MĂSURAT, în 1.4) | în 1.4 | — | prin 1.4 |
| 4.3 | **Manualele OpenStax de matematică, în versiunile CC BY** (Prealgebra, Elementary / Intermediate Algebra, College Algebra, Precalculus, Algebra and Trigonometry, Calculus 1–3, Introductory Statistics, Business Statistics, Contemporary Mathematics) | manuale de liceu și de început de facultate: explicații, exemple rezolvate, exerciții | a, c | en | **amestecată**: azi **CC BY-NC-SA 4.0** (`help.openstax.org/…/Licensing-information-of-OpenStax-textbooks`, și fișierul `LICENSE` din depozite); dar **până la 12 mar 2026 depozitele erau CC BY 4.0** (MĂSURAT în istoricul `openstax/osbooks-prealgebra-bundle`: commit `751be97` „updating license to CC BY NC SA”; revizia dinainte, `77a933c` din 2 oct 2025, are `LICENSE` = CC BY 4.0) | 12 titluri de matematică (SCRIS DE SURSĂ, `openstax.org/new-subjects/math-books`); octeții nemăsurați | depozite git, CNXML | nu (scrise de autori, recenzate) | **de verificat cu centrul** (`INTREBARI.md` Î7): doar reviziile CC BY, fixate pe commit |
| 4.4 | **GSM8K train** | probleme de aritmetică rezolvate pas cu pas | c | en | MIT (citit de `examene`) | 7.407 probleme, 3,7 MB (MĂSURAT de `examene`) | parquet | nu | rețetă gata la `examene`; doar catalogat (testul = examen) |
| 4.5 | **Wikibooks EN**, cărțile de matematică (în 2.5) | manuale de aritmetică, algebră, geometrie | a, c | en | CC BY-SA 4.0 + GFDL | parte din 2.5 | în 2.5 | — | prin 2.5 |

## Treapta 5 — Raționament și planificare

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | forma | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 5.1 | **forall x: Calgary** (Open Logic Project) | manual de logică: propoziții, demonstrații, exerciții | a, c | en | **CC BY 4.0** (`forallx.openlogicproject.org`, `github.com/rzach/forallx-yyc`); unele părți „folosite cu permisiune” (Lorain County Remix, A Modal Logic Primer) — de scos sau de întrebat | o carte (nemăsurat) | LaTeX în git | nu | de verificat |
| 5.2 | **Wikibooks EN Cookbook** (în 2.5) | rețete: ținta, ingredientele, pașii în ordine | c | en | CC BY-SA | 1.193 de rețete, 1,02 MB (MĂSURAT de `examene`) | — | nu | rețetă gata la `examene` |
| 5.3 | **ARC, GSM8K** (3.5, 4.4) | întrebări de raționament școlar | b, c | en | ca mai sus | ca mai sus | — | — | la `examene` |
| 5.4 | **Wikipedia RO**, articolele de logică și argumentare | logică, sofisme, metoda științifică | a | ro | CC BY-SA 4.0 + GFDL | parte din 3.1 | pe TUF | — | prin B2 |
| 5.5 | **forall x** (P.D. Magnus), v1.40 (29 dec 2017) | manual de logică: traducere în simboluri, tabele de adevăr, demonstrații, exerciții cu soluții | a, c | en | **CC BY 4.0** (`fecundity.com/logic/`, și prefața sursei; citite 25 dec) | 11 fișiere LaTeX, 364.741 o. → **44.517 cuvinte** (MĂSURAT) | LaTeX în `OpenLogicProject/forallx`; `fecundity.com/robots.txt` fără oprire pentru noi | nu | proba 11/30 → **29/30** (R8 tabelul macrourilor, demonstrațiile afară; `rafturi/rationament-fapte.md` §2b); **rețetă gata** `retete/logica-en/RETETA-FORALLX.md` (39.799 de cuvinte) |
| 5.6 | **forall x: Calgary** (Open Logic Project) — rândul 5.1, recitit | ca 5.1 | a, c | en | CC BY 4.0 pe site | nemăsurat | **`robots.txt`: „User-agent: GPTBot / Disallow: /”** (citit 25 dec) | nu | **Î34**; nimic adus |
| 5.7 | **Project Gutenberg EN, cărți vechi de logică, gândire, probleme și organizarea muncii** (36 de cărți: Mill, Carveth Read, Minto, Bosanquet, De Morgan, Venn, Dewey *How We Think*, Carroll, Dudeney, Bacon, Platon/Jowett, Schopenhauer/Saunders, Taylor, Scott, culegeri de ghicitori) | logică, rezolvarea problemelor, probleme cu dezlegări, organizarea muncii | a, c | en | domeniu public (licența din fișiere, §1.C, §1.E.2: se scot trimiterile la site); regula celor 70 de ani pentru toți oamenii cărții (anii din catalogul lor) | 39 de fișiere, **21.782.352 o.** → **2.633.478 de cuvinte** (MĂSURAT) | text simplu, din oglinda `gutenberg.pglaf.org` (robot_access citit 25 dec; `robots.txt` lipsă) | nu | **rețetă gata** `retete/gutenberg-en/RETETA-RATIUNE.md`; probele 28/30 (lungi) și 27/30 (scurte); **Î36** |
| 5.7b | **Project Gutenberg EN, cele două cărți de logică ale lui George Boole, din sursa LaTeX a voluntarilor** (*The Mathematical Analysis of Logic*, 1847; *An Investigation of the Laws of Thought*, 1854) | logică simbolică, probabilitate | a, c | en | domeniu public (licența din fișiere, §1.C, §1.E.2, citită 25 dec; Boole 1815–1864) | 2 fișiere, **1.160.864 o.** → **148.128 de cuvinte** (MĂSURAT) | LaTeX, din oglinda `gutenberg.pglaf.org` (robot_access recitit 25 dec; `robots.txt` lipsă) | nu | **rețetă gata** `retete/gutenberg-en/RETETA-BOOLE-TEX.md`; probele 30/30 (lungi) și 30/30 (scurte); **Î37**. Afară: 69512 (formulele sunt imagini) |
| 5.7c | **Project Gutenberg EN, W. W. Rouse Ball, *Mathematical Recreations and Essays*** (ed. a 4-a, 1905), din sursa LaTeX a voluntarilor | jocuri și probleme de matematică, cifruri, istoria matematicii | a, c | en | domeniu public (licența din fișier, §1.C, §1.E.2, citită 25 dec; Rouse Ball 1850–1925, catalogul recitit 25 dec) | 1 fișier, **1.041.801 o.** → **117.022 de cuvinte** (MĂSURAT) | LaTeX, din oglinda `gutenberg.pglaf.org` | nu | **rețetă gata** `retete/gutenberg-en/RETETA-ROUSE-BALL-TEX.md`; probele 30/30 (lungi) și 29/30 (scurte); **Î38** |
| 3.x vitale | **Wikipedia RO, „Articole vitale”** (lista comunității, id 10630) | cele ~1.000 de articole de bază | a | ro | CC BY-SA 4.0 + GFDL | **989 de titluri**, toate în copia 20261201 (MĂSURAT) | program peste arhiva de pe TUF (`unelte/alege_titluri`) | nu | **rețetă gata** (raftul `t3-vitale`, `rafturi/rationament-fapte.md` §1) |
| 3.x simple | **Simple English Wikipedia** | articole în engleză cu cuvinte puține | a | en | CC BY-SA 4.0 + GFDL | `pages-articles-multistream` 391.867.777 o. (SCRIS DE SURSĂ, 20261201) | arhiva `dumps.wikimedia.org/simplewiki/` | de verificat (regulile Î10, Î13) | doar catalogat (aducere nouă) |

**Golul la treptele 4–5, în română:** n-am găsit probleme rezolvate pas cu pas, manuale sau culegeri cu licență liberă.
Manualele școlare de pe `manuale.edu.ro` sunt ale editurilor (vezi `NU-SE-POATE.md`). Ce e în română la aceste trepte
vine doar din Wikipedia și din cele 34 de pagini de Wikimanuale.

## Treptele 6–8 — prima privire (se adâncesc la B6 și B7)

| # | sursa | ce e | fel | limba | licența (citită) | mărimea | starea |
|---|---|---|---|---|---|---|---|
| 6.1 | **Manualele OpenStax de științe**, versiunile CC BY (Biology 2e, Concepts of Biology, Chemistry 2e, Chemistry: Atoms First 2e, University Physics 1–3, Anatomy and Physiology 2e) | manuale de liceu / început de facultate | a, c | en | ca la 4.3: azi CC BY-NC-SA 4.0 (fișierul `LICENSE` din `openstax/osbooks-biology-bundle`, `…-chemistry-bundle`, `…-university-physics-bundle`, `…-anatomy-physiology`, citit azi); înainte CC BY 4.0 — de verificat depozit cu depozit | nemăsurat | Î7 |
| 6.2 | **Wikiversity EN**, `enwikiversity-20261201` | cursuri și lecții scrise de voluntari | a, c | en | CC BY-SA 4.0 + GFDL | arhiva 116.806.867 o. (SCRIS DE SURSĂ); Wikiversity în română nu există pe server | de verificat (calitate inegală — proba) |
| 7.1 | **Wikisource EN**, `enwikisource-20261201` | cărți vechi în engleză, documente istorice | a | en | CC BY-SA 4.0 + GFDL; operele, mai ales domeniu public | arhiva 3.453.940.263 o. (SCRIS DE SURSĂ) — **peste 5 GB desfăcut**: aprobarea centrului (punctul 7) | de verificat |
| 8.1 | **MDN** (documentația web: HTML, CSS, JavaScript), depozitul `mdn/content` | documentație cu exemple | a, c | en | textul **CC BY-SA 2.5**; exemplele de cod puse după 20 aug 2010 **CC0**, cele de dinainte **MIT** (`LICENSE.md` din depozit, recitit 24 dec) | nemăsurat | de verificat; se ia din git, nu de pe site |
| 8.2 | **„The Rust Programming Language”**, depozitul `rust-lang/book` | carte de programare cu exemple | a, c | en | **Apache-2.0 sau MIT, la alegere** (fișierul `COPYRIGHT` din depozit, citit 24 dec) | nemăsurat | **rețetă gata** (24 dec 23:58, după Î31): copia git de la sfârșitul lui 2022, proba 30/30 — `retete/programare-en/RETETA-RUST.md` |

## Ordinea în care le-aș aduce (treptele 1–5) și de ce
1. **Wikipedia RO pe domenii (3.1)** și **discuțiile (2.1)** — sunt deja pe TUF: nu se descarcă nimic, doar se taie și se
   verifică (B2, B5).
2. **Pachetul „Wikimedia RO mic”: 1.1 + 1.2 + 1.3 + 1.4 + 2.3 + 3.3** — șase arhive, **~85,6 MB comprimat** (SOCOTIT din
   octeții de mai sus), aceeași licență, aceleași unelte (`pachet_kronos`), o singură rețetă. Ajută exact unde Kronos e
   slab (limba curată, povești, proverbe, dicționar). Licența limpede; aducerea ușoară.
3. **Paginile de discuție ale articolelor (2.2)** — câștigul cel mai mare pentru conversația în română, dar cere: regulile
   de date personale (ca `DISCUTII.md`; aprobat cu condiții, `HOTARARI.md` Î2). Ultima copie în forma veche e cea din
   ianuarie 2027, care se poate lua **doar în 1–6 ianuarie** (confirmat azi, Î8). Rețeta trebuie gata înainte de 1 ianuarie.
4. **Simple English Wikipedia (3.2)**, apoi **Wikivoyage EN (2.4)** și **Wikibooks EN (2.5)** — engleză curată și simplă;
   ~700 MB comprimat împreună (SOCOTIT); întâi după ce româna e pusă pe rafturi.
5. **UD (1.6)** — mic, util doar pentru gramatică; **Gutenberg (1.7)** — aproape nimic nou.
6. **Tatoeba, MASSIVE, ARC** — deja la `examene`; nu se aduc a doua oară.
7. **Treptele 4–5:** întâi ce vine fără nicio aducere (Wikipedia pe domenii, Wikimanuale, GSM8K / ARC / Cookbook de la
   `examene`); apoi **forall x** (o carte, CC BY 4.0 limpede); **OpenStax** doar după răspunsul la Î7.

## Treptele 9–12 (tura a doua, 24 dec 17:40–18:10; fiecare pagină de licență deschisă de mine azi, adresa în coloană)

**Golul mare, spus de la început:** la treptele 9–12 n-am găsit **în română** nicio carte-manual sau culegere cu licență
liberă (drept, economie, medicină, inginerie). În română vin doar: Wikipedia pe domenii (B2), textele vechi din Wikisource
(B3), legile (B4, site-ul nu răspunde) și actele UE traduse oficial (9.2, Î9). Restul e în engleză.

### Treapta 9 — Societate, drept și bani
| # | sursa | ce e | fel | limba | licența (citită 24 dec) | mărimea | forma, regulile site-ului | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 9.1 | **Legislația României**, `legislatie.just.ro` | legi, coduri, hotărâri | a | ro | textele oficiale nu au drept de autor (art. 9 lit. b, Legea 8/1996 republicată 2018 — citit 24 dec într-o copie neoficială, pagina oficială 520; numerele **DE RECITIT** pe pagina oficială) | peste 150.000 de acte, din 1989 (SCRIS DE SURSĂ, N-Lex) | **`robots.txt`: `ai-train=no`** + `Disallow: /` pentru roboții de antrenare (citit 24 dec 19:3x); paginile cu acte 520 | nu | **NU SE ADUNĂ** (`NU-SE-POATE.md`; B4 în `rafturi/legi.md`; Î20). Ce rămâne: legile din Wikisource (~0,9 MB RO + 1,6 MB RM, `rafturi/legi.md` §4) |
| 9.2 | **EUR-Lex, actele UE în română** (tratate, regulamente, directive, hotărâri ale Curții) | drept european | a | ro (și toate limbile UE) | „Unless otherwise specified, you can re-use the legal documents published in EUR-Lex for commercial or non-commercial purposes” — politica Comisiei, Decizia 2011/833/UE; excepții scrise în document (de ex. standardele contabile internaționale) (`eur-lex.europa.eu/content/legal-notice/legal-notice.html`) | nemăsurat (foarte mare) | `robots.txt`: `Crawl-delay: 10`, interzise căile `/legal-content/RO/TXT/DOC/` ș.a.; forma de aducere în masă — **DE RECITIT** | **textul românesc e o traducere** (oficială, a UE); dacă la traducere s-au folosit programe de traducere automată, pagina nu spune → **Î9** | de verificat |
| 9.3 | **DGT-Acquis** (DG Traducere + Centrul Comun de Cercetare al UE) | actele din Jurnalul Oficial, seriile L, LM, C, CA, CE, **mai 2004 – dec. 2011**, aliniate pe paragrafe, în 23 de limbi | a | ro + en | cesiune gratuită „for all kinds of use” după Decizia Comisiei din 12 dec. 2011 (JO L 330/39); cere adresa sursei, data ultimei actualizări și mențiunea că datele sunt ale Comisiei; programul e EUPL — **citită 26 dec** (`joint-research-centre.ec.europa.eu/language-technology-resources/dgt-acquis_en`) | `data.ro.txt.zip` **96.284.001 octeți** (MĂSURAT, antetul serverului) + `data.a1.txt.zip` 1 MB; ~60 mil. cuvinte (SOCOTIT) | paragrafe pe rânduri; `robots.txt` 403 → **Î55 (1 a): adus pentru probă (27 dec)**; sumele în `manifeste/legi-ue-dgt.json` | traducători de om, toate actele înainte de 2012 (tăietura Î9); **proba 6: 29 / 30, 0 `MASINA`** | **rețetă gata** (`retete/legi-ue/` v1: seria L, 15.436 de acte, 22,3 mil. cuvinte MĂSURAT); „gata” cerut → Î57 (`rafturi/legi.md` §11) |
| 9.4 | **Wikipedia RO**: drept, economie, filosofie, psihologie, politică | explicații | a | ro | ca la 3.1 | parte din 3.1 | pe TUF | — | prin B2; politica și religia = punctul 3 (SEMN `DELICAT`) |
| 9.5 | **Wikisource RO**: filosofie și eseistică românească veche | texte în domeniul public | a | ro | ca la 1.1; fiecare autor mort de peste 70 de ani (`HOTARARI.md` Î1) | parte din 1.1 | — | nu | prin B3 |
| 9.6 | **Project Gutenberg EN**: filosofie, economie, istorie clasică | cărți vechi (și traduceri vechi) | a | en | ca la 1.7; în România se verifică autorul **și traducătorul** (70 de ani) | nemăsurat | ca la 1.7 (oglindă sau `wget -w 2`) | nu | de verificat |
| 9.7 | **Wikipedia EN, „Reference desk”** (arhivele: Humanities, Language, Miscellaneous; Science, Mathematics, Computing la treptele 6, 4, 8) | **întrebări puse de oameni, răspunse de voluntari**, pe toate subiectele, de peste 20 de ani | **b, d** | en | CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`); pagina `en.wikipedia.org/wiki/Wikipedia:Reference_desk` (citită azi) scrie că **sfaturile medicale și juridice sunt interzise** acolo | arhiva întreagă `enwiki-20261201-pages-articles` = 26.008.885.529 o. (SCRIS DE SURSĂ, recombinată); arhivele biroului sunt o parte mică (nemăsurată) | spațiul „Wikipedia:” (pagini ale proiectului, incluse în „pages-articles”, scrie pe server); se pot lua doar paginile lor din arhiva „multistream”, după index, fără toată arhiva (de încercat) | nu | **răspunsul meu la Î6** (alt Q&A liber, fără condiția Stack Exchange); semnături și nume → aceleași condiții ca Î2 → **Î10** |
| 9.8 | **OpenStax**: Principles of Economics, Introduction to Business, Principles of Management / Accounting, Psychology 2e, Introduction to Sociology | manuale | a, c | en | ca la 4.3 (azi NC) — **DE RECITIT** depozit cu depozit | nemăsurat | — | nu | doar catalogat (Î7, hotărăște Adrian) |
| 9.9 | **JRC-Acquis 3.0** (Centrul Comun de Cercetare) | acquis-ul UE 1958–2006 (CELEX), aliniat pe fraze; românește prelucrat de Academia Română | a | ro + 21 de limbi | **amestecată** (aceeași pagină: „for all kinds of use” după Decizia din 2011, dar și „further non-commercial dissemination” și „to research partners for non-commercial use”) — citită 26 dec (`…/language-technology-resources/jrc-acquis_en`) | ro: 6.573 de texte, 9,19 mil. cuvinte + „ro-19211”: 19.211 texte, 30,8 mil. (SCRIS DE SURSĂ) | arhive pe limbă, același server ca 9.3 | traduceri de om; unele „provizorii”; textele lăsate în engleză scoase de program, nevăzute de om | **nu** (Î55 (2), 27 dec) → `NU-SE-POATE.md` |

### Treapta 10 — Meserii și tehnică
| # | sursa | ce e | fel | limba | licența (citită 24 dec) | mărimea | forma, regulile site-ului | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 10.1 | **MedlinePlus** (Biblioteca Națională de Medicină a SUA) — **doar părțile în domeniul public** | rezumatele paginilor de boli și sănătate, analizele medicale, paginile de genetică, rețetele sănătoase | a | en (+ es) | domeniu public: rezumatele „health topic”, analizele, genetica, rețetele, tutorialele; cere mențiunea „Source: MedlinePlus, National Library of Medicine”. **Cu drepturi (nu se iau):** enciclopedia A.D.A.M., fișele de medicamente ASHP, plantele și suplimentele, imaginile (`medlineplus.gov/about/using/usingcontent/`) | nemăsurat | site-ul oferă fișiere XML zilnice (`medlineplus.gov/xml.html`), **dar `robots.txt` scrie `Disallow: /xml/`** → **Î11** | nu (scrise de oameni ai bibliotecii) | de verificat; medicină = punctul 3 |
| 10.2 | **Manualele FAA** (aviația SUA: zbor, greutate și centraj, elicoptere, risc; mecanicul de aviație) | manuale tehnice lungi, cu desene | a, c | en | lucrări ale guvernului SUA: fără drept de autor **doar în SUA** (17 U.S.C. §105 și raportul Camerei, citite 25 dec pe `govinfo.gov`); în cărți nicio frază despre drepturi; două cărți făcute „with the assistance of” firme private (citit în prefețe, 25 dec) → **Î42** | 22 de fișiere, 1.599.961.632 o.; dinainte de 2023: 16 fișiere, 1.028.738.994 o. (MĂSURAT, antetele HTTP); ~0,7–1,6 mil. cuvinte (SOCOTIT) | PDF; `robots.txt` (citit 25 dec) nu oprește nimic; avertismentul „U.S. Government-authorized use only” pe toate paginile (Î42 b) | nu (proba 3: 0/30) | **probat: 15 → 19 → 27/30** (`rafturi/manuale.md` §7, martorul `retete/faa-en/`); **Î42**; cărțile de mecanic (AMT) doar în ediția 2023 |
| 10.3 | **Wikibooks EN**: inginerie, electronică, auto, medicină, gătit | manuale „cum se face” | a, c | en | ca la 2.5 | parte din 2.5 | — | nu | prin 2.5 |
| 10.4 | **Wikipedia RO**: medicină, inginerie, agricultură, transport | explicații | a | ro | ca la 3.1 | parte din 3.1 | pe TUF | — | prin B2 (medicina: punctele 3 și 4) |
| 10.5 | **OpenStax**: Anatomy and Physiology 2e, Microbiology, Nutrition, Chemistry, University Physics | manuale | a, c | en | ca la 6.1 (azi NC) | nemăsurat | — | nu | doar catalogat (Î7) |
| 10.6 | **PubMed Central, „Open Access Subset”**, doar articolele **CC BY / CC0** | articole de medicină și biologie | a | en | „License terms vary”: licența se citește la fiecare articol; aducerea automată **doar** prin PMC Cloud Service, OAI-PMH, E-Utilities sau BioC API — orice altă aducere în masă e interzisă (`pmc.ncbi.nlm.nih.gov/tools/openftlist/`) | foarte mare (nemăsurat) | XML; doar prin serviciile numite | articolele noi pot avea text scris cu ajutorul unui model → **Î12** | de verificat (treapta 12 mai mult decât 10) |

### Treapta 11 — Cultură și creație
| # | sursa | ce e | fel | limba | licența (citită 24 dec) | mărimea | starea |
|---|---|---|---|---|---|---|---|
| 11.1 | **Wikisource RO** (1.1): literatură, poezie, teatru, folclor | texte în domeniul public | a | ro | ca la 1.1 | parte din 1.1 | prin B3; ortografia veche rămâne cum e (Î1) |
| 11.2 | **Project Gutenberg EN** (1.7, 9.6): literatura universală veche | romane, poezie, teatru | a | en | ca la 1.7; verificat autorul și traducătorul (70 de ani) | 62.013 de cărți în engleză; **36.096 trec regula celor 70 de ani și sunt puse pe site până la 31 dec 2022** (MĂSURAT în `pg_catalog.csv`, 25 dec; `retete/gutenberg-en/NUMARATOARE-EN.md`); **pe rafturi (25 dec, `rafturi/gutenberg-en.md`):** treapta 6 1.246, treapta 7 183, treapta 11 22.593 cărți (MĂSURAT); ~1,6 miliarde de cuvinte pe cele trei trepte (SOCOTIT din 33 de cărți curățate) | de verificat: traducătorii netrecuți în catalog și „posted with permission”, carte cu carte |
| 11.3 | **Wikisource EN** (7.1) | cărți vechi, documente istorice | a | en | ca la 7.1 | 3.453.940.263 o. comprimat (SCRIS DE SURSĂ) — peste 5 GB desfăcut: punctul 7 | de verificat |
| 11.4 | **UD Nonstandard** (1.6): texte românești vechi (1648–1743) și balade | propoziții adnotate | a | ro | CC BY-SA 4.0 (recitit azi) | ca la 1.6 | de verificat |
| 11.5 | **Wikimanuale RO „Șah”** (1.4) și **Wikibooks EN „Chess”** (2.5) | jocuri, explicații | a, c | ro, en | ca la 1.4, 2.5 | 19 pagini RO (MĂSURAT în prima tură) | prin 1.4, 2.5 |
| 11.6 | **Wikisource RO** (1.1): **Biblia de la București (1688)**, raft separat „religie, limbă veche” (Î19 b) | text religios în română veche | a | ro | paginile ca la 1.1; opera domeniu public; **transcrierea e a ediției din 1988 (Î51)** | 86 de texte, 846.082 de cuvinte (MĂSURAT, 26 dec) | împărțit și curățat, proba 30 / 30; rețeta `retete/religie-veche/` (fără descărcare); **nu „gata”** până la Î51 (`rafturi/religie-veche.md`) |

### Treapta 12 — Vârful
| # | sursa | ce e | fel | limba | licența (citită 24 dec) | mărimea | forma, regulile site-ului | model / traducere? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 12.1 | **Wikipedia EN**, `enwiki-20261201` | enciclopedia întreagă | a | en | CC BY-SA 4.0 + GFDL | 26.008.885.529 o. comprimat (SCRIS DE SURSĂ) | XML bz2; aceleași reguli ca la Wikimedia | puțin (articole de roboți) | de verificat; **peste 5 GB** → aprobarea centrului (punctul 7), după ce româna e pe rafturi |
| 12.2 | **arXiv**, doar lucrările **CC BY 4.0 / CC BY-SA 4.0 / CC0** | lucrări de cercetare: matematică, fizică, informatică | a, c | en | licența e **a fiecărei versiuni** și „irevocabilă”; există și licențe NC / ND și licența proprie arXiv (care nu lasă reutilizarea) — acelea nu se iau (`info.arxiv.org/help/license/index.html`); aducerea în masă: AWS sau Kaggle, cu condițiile API și ale licențelor; pentru proiecte comerciale nu se cere acord scris (`info.arxiv.org/help/bulk_data/index.html`) | foarte mare (nemăsurat) | sursele LaTeX sau PDF | lucrările din ultimii ani pot avea text scris cu ajutorul unui model → **Î12** | de verificat |
| 12.3 | **PubMed Central** (10.6) | — | — | — | — | — | — | Î12 | vezi 10.6 |
| 12.4 | **Python PEP-urile** (propunerile de schimbare ale limbajului Python) | documente de proiectare: motivul, varianta aleasă, obiecțiile și răspunsurile | a, **d** | en | PEP 1 (`peps.python.org/pep-0001/`, citit azi) cere ca fiecare PEP să fie pus „în domeniul public sau sub CC0-1.0-Universal”; **regula rețetei: se ia doar PEP-ul al cărui paragraf „Copyright” scrie asta** | 750 de PEP-uri, 603 făcute înainte de 2023 (MĂSURAT, `peps.python.org/api/peps.json`, 24 dec); ~1,6 mil. cuvinte (SOCOTIT din proba de 30) | paginile `peps.python.org` (fără `robots.txt`) sau depozitul `python/peps` (necitit aici) | nu | **proba de 30: 28 cu „public domain” / CC0, 2 fără licență** (afară); B5, `rafturi/discutii.md` D3 |

### Ce am căutat la Î6 (alte arhive de întrebări și răspunsuri, fără condiția Stack Exchange)
- **Găsit:** arhivele „Reference desk” ale Wikipediei EN (9.7) — întrebări de oameni, răspunsuri de oameni, pe toate
  domeniile (treptele 2, 4, 6, 8), aceeași licență ca Wikipedia, fără nicio condiție împotriva antrenării pe pagina de
  licență a arhivelor. Datele despre oameni (semnături) cer aceleași condiții ca discuțiile (Î10).
- **În română** rămân Oracolul Wikipediei (2.1, deja pe TUF) și discuțiile articolelor (2.2).
- **Nu merg:** propunerile Rust (RFC) — licența „e încă în curs de stabilire” (`NU-SE-POATE.md`); ProofWiki, Stack
  Exchange (deja respinse).

## Ordinea pentru treptele 6–12 și ce se citește cuvânt cu cuvânt (`CITITOR.md`)
1. **Tot ce vine din arhive deja pe TUF** (Wikipedia RO pe domenii, B2): citit întreg de cititori după ce cititorii termină
   firele și Wikipedia nouă; felii **întâi pe rafturile mici** (medicină, drept), apoi pe cele mari.
2. **Wikisource RO** (B3) — citit întreg (e literatură: fiecare text e lung, dar curat; sar cititorii doar peste
   tabelele de cuprins, scoase prin program înainte).
3. **Legile** (B4) și **actele UE în română** (9.2, 9.3), după Î9 — citite doar pe probă (sunt foarte multe și foarte
   asemănătoare între ele; probă de 30 pe fiecare fel de act).
4. **Reference desk EN** (9.7), după Î10 — citit întreg (firele sunt scurte și au cele mai multe date despre oameni).
5. **Simple English Wikipedia, Wikivoyage EN, Wikibooks EN** (3.2, 2.4, 2.5) — pe probă la început (30 pe carte sau pe
   raft), întreg doar raftul care intră într-un set.
6. **PEP-urile** (12.4), **MDN**, **Rust Book** (8.1, 8.2) — mici, citite întreg.
7. **MedlinePlus** (10.1), după Î11 — citit întreg (e medicină: fiecare sfat greșit sau vechi trebuie prins).
8. **Wikipedia EN, Wikisource EN, arXiv, PubMed Central** (12.1, 11.3, 12.2, 10.6) — ultimele: peste 5 GB, licență pe
   articol (arXiv, PMC) și Î12; citite doar pe probă.

## Pasul B5 — discuțiile mai departe (24 dec, 20:35–22:00; pe larg în `rafturi/discutii.md`)
Fiecare pagină de licență de mai jos am deschis-o eu în această tură; „DE RECITIT” = n-am putut citi pagina sursei.
| # | sursa | ce e | fel | limba | licența (pagina citită) | mărimea | forma | text de mașină? | starea |
|---|---|---|---|---|---|---|---|---|---|
| 9.7 | **Reference desk EN** (rândul de mai sus, măsurat acum) | ca mai sus | b, d | en | ca mai sus; `en.wikipedia.org/robots.txt` oprește programele pe `/w/` și `/api/` → doar din arhivă | **41.413 pagini de arhivă, 36.180 până în 2022** (MĂSURAT pe indicii arhivei EN 20261201); ~590 MB marcaj, ~430 MB text (SOCOTIT, probă de 10 pagini) | bucățile bz2 ale paginilor, după index | nu (≤ 2022) | proba 14 / 30 curate → reguli noi + **Î24** |
| 2.7 | **Discuțiile articolelor Wikipediei EN** | discuții de conținut, toate domeniile | d | en | CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`) | `pages-meta-current` 46.946.004.737 o. − `pages-articles` 26.008.885.529 o. ≈ 20,9 GB comprimat (SCRIS DE SURSĂ / SOCOTIT) | XML bz2, doar zilele 1–6; ultima dată ianuarie 2027 | nu | **Î25** (peste 5 GB) |
| 2.8 | **Taskmaster-1 / -2 / -3** (Google) | dialoguri pentru o sarcină: 13.215 + 17.289 + 23.757 (SCRIS DE SURSĂ) | d | en | CC BY 4.0 (fișele lor pe Hugging Face, `google-research-datasets/taskmaster1…3`, „Licensing Information”); depozitul GitHub **DE RECITIT**; **recitit 25 dec în depozitul lor** (`github.com/google-research-datasets/Taskmaster`, `README`-urile: „Creative Commons Attribution 4.0 License”) | TM-1 scris: 7.708 dialoguri, antrenare 6.168 / 1.156.312 cuvinte (MĂSURAT) | JSON | dialogurile vorbite: transcriere de om sau de program — **DE RECITIT** | **TM-1 scris: Î40 (1) strict → 4.295 de dialoguri / 769.903 de cuvinte, probe 26 + 29 / 60, rețeta `retete/dialog-en/RETETA-TM1.md` (25 dec 20:50); **adus pe TUF** (Laboratorul, 25 dec 22:45, sumele la octet); Î48 DA → raft gata, `PREDARE → kronos` 26 dec (`rafturi/discutii.md` §8d)**; TM-1 vorbit și TM-2 afară (transcriere de program, proba 15/30); TM-3: Î41 (1) + regulile TM-1 + M5b → 1.325 / 3.563 dialoguri pe 3 fișiere (MĂSURAT), ~8.800 / ~1,74 mil. cuvinte pe 20 (SOCOTIT), probe 25 + 24 + 28 / 90, **rețeta `retete/dialog-en/RETETA-TM3.md` (26 dec, 313 MB) → Î49** (`rafturi/discutii.md` §8e) |
| 2.9 | **QuAC** (2018) | 13.594 de dialoguri întrebare–răspuns despre secțiuni din Wikipedia | b, d | en | CC BY-SA 4.0 (`quac.ai`) | train 68.114.819 o., val 8.929.167 o. (SCRIS DE SURSĂ) | JSON | nu | **Î26** (biografii; răspunsuri copiate din Wikipedia) |
| 2.10 | **MultiWOZ** | ~10.000 de dialoguri de turism între doi oameni | d | en | **recitit 25 dec ~04:46** în depozitul autorilor (`github.com/budzianowski/multiwoz`): fișierul `LICENSE` = MIT (licență de program pusă pe tot depozitul, cu datele; Î31: da, cu textul licenței lângă sursă); `README`: „human-human written conversations” (Wizard-of-Oz, 2018); versiunile 2.1 și 2.2 au îndreptări ale etichetelor, nu ale textului | **10.438 de dialoguri, 1.885.782 de cuvinte** (MĂSURAT, 2.0); după MW0–MW6: 7.473, **1.362.213 cuvinte** | `MultiWOZ_2.0.zip` 13.990.982 o. (MĂSURAT, SHA-256 în rețetă) | nu (scris de oameni; de întrebat `examene` dacă e examen — e folosit des ca probă de notare) | **rețetă gata (25 dec): `retete/dialog-en/RETETA-WOZ.md`**, unealta `dialog_woz`, probe 23 → 29 → 29/30; validare + test afară (MW0); **Î39** |
| 9.8 | **ParlaMint-GB** (CLARIN.SI, ParlaMint 5.0) | dezbaterile Parlamentului britanic | d | en | CC BY 4.0 (`hdl.handle.net/11356/2004`) | 520,04 MB (SCRIS DE SURSĂ) | TEI XML în `.tgz` | varianta „tradusă automat” a altor țări: **niciodată** | **Î27**; ParlaMint-RO lipsește din 5.0 |
| 2.11 | **Teatrul din Wikisource RO** (B3: 28 de piese) | dialog scris de oameni, în română, domeniu public | d | ro | ca Wikisource RO (B3) | în arhiva de pe TUF | — | nu | deja pe raftul B3; de socotit și la conversație (Adrian) |

## Pasul B6 — manualele libere: științe, business, medicină, mecanică (24 dec, 21:36–23:00; pe larg în `rafturi/manuale.md`)
Fiecare pagină de licență am deschis-o în această tură (de mine din terminal sau prin cititor; scris la fiecare în fișă).
| # | sursa | treapta | limba | licența (citită 24 dec) | mărimea | starea |
|---|---|---|---|---|---|---|
| 6.3 | **Light and Matter** (B. Crowell), 10 cărți de fizică | 6, 10 | en | CC BY-SA 3.0 (pagina de drepturi a cărții, rev. 2020), fără fotografiile altora; arhiva surselor CC BY-SA 4.0 | surse 230.187.504 o., SHA-1 `4abc1211…` (S) | de propus pentru TUF (punctul 7) |
| 10.7 | **Lessons In Industrial Instrumentation** (T. Kuphaldt) 3.01 | 10 | en | CC BY 4.0 (`ibiblio.org/kuphaldt/socratic/sinst/`) | surse 306.863.538 o., din 4 ian 2019 (M) | de propus pentru TUF (punctul 7) |
| 10.8 | **ModEL** (T. Kuphaldt), 196 de module de electrotehnică | 6, 10 | en | CC BY 4.0 (`ibiblio.org/kuphaldt/socratic/model/`) | 3.617.945.600 o. (M); ~1,5 mil. cuvinte (≈) | după Î28 doar 15 module ≤ 2022, 31.429 de cuvinte (M); proba a doua 26/30 (29 în context); rețeta `retete/manuale-en/RETETA-M3.md` |
| 10.9 | **Mechanics Map** (J. Moore) | 6, 10 | en | CC BY-SA 4.0 pe copia Pressbooks; „Share-alike” fără versiune pe site-ul nou | nemăsurat | `robots.txt`: site-ul nou (`mechanicsmap.psu.edu`) nu are (404, citit 25 dec ~04:46 — nicio oprire); copia Pressbooks nu s-a deschis (403 de la paznicul lor) → DE RECITIT doar aceea |
| 10.10 | **Open RN**, 14 cărți de asistență medicală (2021–2025) | 10 | en | CC BY 4.0, cu excepții pe pagină | nemăsurat | **Î29**; `robots.txt` DE RECITIT (25 dec ~04:46: `wtcs.pressbooks.pub` a dat 403 de la paznicul lor; nu l-am ocolit) |
| — | **Open Textbook Library** (catalogul a 2.061 de manuale, cu licența fiecăruia) | harta | en | catalogul: CC BY 4.0 (`license.xml`) | 207 pagini de listă (M); `Crawl-delay: 120` | listă de făcut de Laborator (PREDARE) |
**Respinse la B6** (`NU-SE-POATE.md`): BCcampus (`ai-train=no`), trei manuale NC, Presa Universitară Clujeană („In
Copyright”). **Manualele digitale ale Republicii Moldova** (`eduresurse.gov.md`): pagina nu s-a deschis → DE RECITIT.
**În română: niciun manual liber găsit** pentru treptele 6, 9, 10.

## Pasul B7 — programare (24 dec, 22:48–22:51; fiecare pagină deschisă de mine din terminal în această tură)
Treapta 8. Azi Kronos are doar cod Python (The Stack) și cerințe → cod (MBPP, Exercism) — **nicio documentație, nicio
carte, nimic în română** (`ACOPERIRE.md`). Căutam text scris de oameni **despre** programare: explicații, cărți, ghiduri.
| # | sursa | ce e | limba | licența (citită 24 dec, unde) | data / ediția | regulile site-ului | starea |
|---|---|---|---|---|---|---|---|
| 8.2 | **The Rust Programming Language** (`rust-lang/book`) | carte cu exemple | en | Apache-2.0 sau MIT, la alegere (`COPYRIGHT`, raw din depozit) | schimbată mereu → **copia git de la 31 dec 2022** (aceeași tăietură ca Î10/Î12/Î28) | din git, nu de pe site | **rețetă gata** (24 dec 23:58, după Î31): copia git de la sfârșitul lui 2022, proba 30/30 — `retete/programare-en/RETETA-RUST.md` |
| 8.3 | **The Rust Reference**, **Rust by Example**, **The Rustonomicon** (`rust-lang/reference`, `…/rust-by-example`, `…/nomicon`) | referința limbajului, exemple explicate, partea „unsafe” | en | MIT (+ Apache-2.0 la Rust by Example, scris în README); `LICENSE-MIT` citit la Reference și Nomicon | copia git de la 31 dec 2022; la Rust by Example doar textul englez (traducerile `po/` afară) | din git | **rețetă gata** (24 dec 23:58, după Î31): copia git de la sfârșitul lui 2022, proba 30/30 — `retete/programare-en/RETETA-RUST.md` |
| 8.4 | **Documentația Go** (`go.dev`: Effective Go, specificația, ghidurile, blogul) | ghiduri și articole | en | „Except as noted” **CC BY 4.0**, codul BSD (`go.dev/copyright`) | site viu → depozitul `golang/website`, commitul `7a2ed92` (28 dec 2022) | `robots.txt`: `Allow: /`, fără semnal AI | **rețetă gata** (24 dec 23:55): „as noted” = mărcile și imaginile (citit 24 dec în regulile site-urilor de documentație ale firmei); 385 de fișiere, 427.099 de cuvinte, proba 27/30 — `retete/programare-en/RETETA.md`, `rafturi/programare.md` |
| 8.1 | **MDN** (`mdn/content`) | documentația web | en | text CC BY-SA 2.5, exemple CC0 / MIT (citit la B1) | copia git de la 31 dec 2022 | din git (site-ul: `robots.txt` oprește doar `/api/`, `/media`) | de verificat (mare, nemăsurat) |
| 8.5 | **Structure and Interpretation of Computer Programs**, ed. 2 (Abelson, Sussman, Sussman) | carte de programare clasică | en | **CC BY-SA 4.0**, scris pe pagina cărții de la MIT Press (`mitp-content-server.mit.edu/…/sicp.zip/index.html`) | 1996 | `robots.txt` lipsă (404); paginile au `noindex,follow` — doar pentru motoarele de căutare (**Î32**, centrul 25 dec 00:15) | **rețetă gata** (24 dec 23:55): 30 de pagini, 177.929 de cuvinte, proba 27/30 — `retete/programare-en/RETETA.md` |
| 8.6 | **Algorithms** (Jeff Erickson) | manual de algoritmi, 472 de pagini | en | **cartea CC BY 4.0**; restul notelor de curs **NC-SA** → afară (`jeffe.cs.illinois.edu/teaching/algorithms/`) | ed. 1, iunie 2019 | `robots.txt` lipsă (pagina de eroare) | doar PDF → trebuie scos text din PDF (fără program încă) |
| 8.7 | **Open Data Structures** (Pat Morin) | structuri de date, cu surse LaTeX pe GitHub | en | „Creative Commons Attribution License” (`opendatastructures.org`); **versiunea citită 25 dec ~04:47 în `COPYING` din depozitul autorului (`patmorin/ods`): CC BY 2.5 Canada**, pentru `latex/` și `java/ods/` (cere să se spună că textul e din Open Data Structures); dosarele `java/test/` au cod al altora (afară) | ed. 0.1 (anii 2010) | `robots.txt` lipsă | catalogat; data ultimei schimbări în `latex/` necitită (pagina de istoric a dat 403) — de citit înainte de rețetă (tăietura Î28) |
| 8.8 | **Documentația Python** (copia 3.11.1, 6 dec 2022, `www.python.org/ftp/python/doc/3.11.1/`) | referința limbajului și a bibliotecii, ghiduri | en | **PSF License v2** pentru pagini, PSF v2 sau **0BSD** pentru exemple (citit 25 dec în `license.html` / `copyright.html` din copie) | 478 de pagini, 38,8 MB HTML → **1.276.241 de cuvinte** (MĂSURAT) | `www.python.org/robots.txt` oprește doar `/~guido/orlijn/`, `/webstats/` (citit 25 dec); `docs.python.org` oprește versiunile până la 3.10 | **rețetă gata** (25 dec 01:00): proba 30/30 — `retete/programare-en/RETETA-PY-PG.md`; **Î33** (numele din „What's New”) |
| 8.9 | **Documentația PostgreSQL** (copia 15.1, 7 nov 2022, din arhiva sursei) | manualul bazei de date | en | **PostgreSQL License** („software and its documentation”; citit 25 dec în `COPYRIGHT`, `legalnotice.html` și `postgresql.org/about/licence/`) | 1.142 de pagini, 14,8 MB HTML → **811.829 de cuvinte** (MĂSURAT); ~10 % din cuvinte stau în tabele, scoase | `ftp.postgresql.org/robots.txt` lipsă (404); `www.postgresql.org/robots.txt` oprește `/docs/devel/`, listele, căutarea | **rețetă gata** (25 dec 01:00): proba 29/30 — `retete/programare-en/RETETA-PY-PG.md` |
| 8.10 | **ArchWiki** | ghiduri Linux scrise de voluntari | en | **doar GFDL 1.3** (subsolul paginilor) | wiki viu | `robots.txt`: oprește doar paginile tehnice | **Î31** (GFDL singură) |
| 8.11 | **Rosetta Code** | aceeași problemă rezolvată în sute de limbaje | en | DE RECITIT (pagina de drepturi a cerut o verificare „nu ești robot”; n-am trecut-o) | — | — | DE RECITIT |
**Respinse la B7** (`NU-SE-POATE.md`): **cppreference** (`robots.txt`: `Content-Signal: ai-train=no`), notele de curs ale
lui Erickson (NC-SA). **În română:** n-am găsit nicio carte sau documentație de programare liberă; rămân articolele de
informatică din Wikipedia RO (raftul „programare” din B2) și cărțile de programare din Wikimanuale (rețeta
`wikimedia-ro-mic`). **Ordinea în care le-aș aduce:** (1) SICP și Rust Book + Reference + Rust by Example + Nomicon
(mici, din git, copia 31 dec 2022) după Î31; (2) Go (CC BY 4.0, fără întrebare) după ce citesc în depozit ce e „as noted”;
(3) MDN (mare; întâi măsurat); (4) Python și PostgreSQL după Î31; (5) Erickson când avem un cititor de PDF; ArchWiki doar
catalogat. Toate se citesc întregi (sunt mici și dense; codul din ele se verifică și prin compilare, nu doar la ochi).

## Textul lui Adrian (27 dec 2026; nota centrului 02:11 — nu e o sursă publică)
| # | sursa | ce e | limba | „licența” | mărimea | regulile | starea |
|---|---|---|---|---|---|---|---|
| A.1 | **textul lui Adrian** (raftul `adrian`) | dialog, principiu cu exemplu, judecată pas cu pas, povestire cu tâlc (`FORMAT-TEXT-ADRIAN.md`) | ro | al lui; doar pe calculatoarele lui, niciodată în hub | încă nu există | `retete/text-adrian/RETETA.md` | **rețetă propusă** (Î56) |
| A.2 | **textul prietenilor și testerilor** (raftul `prieteni`) | la fel | ro | voia fiecăruia, trecută de Adrian (`voie.tsv` pe TUF); coduri, nu nume | încă nu există | aceeași rețetă | **rețetă propusă** (Î56) |
