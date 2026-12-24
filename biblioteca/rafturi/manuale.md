# Fișa „manuale libere” (pasul B6: științe, business și management, medicină, mecanică și inginerie)

Scris de sesiunea `biblioteca`, 24 dec 2026, 21:36–23:00. Pagina pentru Adrian e §1; restul e pentru centru.
Fiecare pagină de licență de mai jos am deschis-o în această tură — fie eu direct din terminal („citit de mine”), fie prin
unealta de citire a paginilor („citit prin cititor”: o pagină adusă întreagă și rezumată, cu citatul scurt al licenței).
Ce n-am putut citi deloc e scris **DE RECITIT** și nu intră în nicio rețetă. În hub nu e niciun text din surse: doar
nume de cărți, de module, cifre. Probele sunt doar în afara hub-ului.

## 1. Pe scurt, pentru Adrian
- **În română n-am găsit niciun manual liber** pentru științe, economie, medicină sau inginerie. Am mai verificat azi
  editura universitară din Cluj (cărțile se descarcă gratuit, dar scrie „In Copyright” — cu drepturi rezervate) și
  manualele digitale ale Republicii Moldova (pagina lor nu s-a deschis: DE RECITIT). Golul rămâne.
- **În engleză am găsit cinci surse bune, scrise de profesori, cu licență liberă:** fizica lui Benjamin Crowell
  („Light and Matter”), două cursuri de electrotehnică și automatizări ale lui Tony Kuphaldt, mecanica lui Jacob Moore
  și cărțile de asistență medicală „Open RN”. Cele mai curate pentru noi sunt **Crowell** și **cartea de instrumentație
  a lui Kuphaldt**: licență limpede, scrise înainte de 2023, cu sursele (LaTeX) publice, sub 310 MB fiecare.
- **Business și management: aproape nimic liber.** Aproape toate manualele libere de economie, contabilitate și
  management din engleză au licența „fără folosire comercială” (NC), care nu ne trebuie. Singura carte bună găsită
  („Project Management”, CC BY 4.0) stă pe un site care scrie limpede „nu pentru antrenarea AI” — o respectăm.
- **Un site cu multe cărți libere (BCcampus, Canada) oprește antrenarea AI** în `robots.txt`, deși cărțile sunt
  CC BY 4.0: geologie, biologie, managementul proiectelor. Le-am trecut la „nu se poate”, ca la Stack Exchange.
- Două întrebări noi pentru centru: **Î28** (cărți pe care același autor le-a tot actualizat după 2023) și **Î29**
  (manualele de asistență medicală: sfaturi medicale și doze).

## 2. Sursele găsite (engleză), pe rafturi
| # | sursa | raftul / treapta | licența (pagina deschisă azi) | mărimea | scris înainte de 2023? | regulile site-ului | starea |
|---|---|---|---|---|---|---|---|
| M1 | **Light and Matter** (Benjamin Crowell): 10 cărți de fizică — mecanică, câmpuri și circuite, fizică modernă, relativitate, fizică conceptuală, culegere de probleme, calcul | științe (fizică), mecanică; treptele 6 și 10 | pagina de drepturi a cărții „Light and Matter” (rev. 7 mai 2020): CC BY-SA 3.0, **fără fotografiile și desenele altor autori** (lista „photo credits”) — citit de mine în primii 12 KB ai `archive.org/download/lm_20220102/lm_djvu.txt`; site-ul: „CC-BY-SA” (citit prin cititor, `lightandmatter.com`); arhiva surselor pe archive.org: CC BY-SA 4.0 în fișa ei (citit de mine, `archive.org/metadata/light_and_matter_source_code`) | sursele (LaTeX + SVG, cu `.git` înăuntru): **230.187.504 o.**, SHA-1 `4abc121157fe169de4ff569848c411adae664304` (SCRIS DE SURSĂ, fișa arhivei); textul cărții „Light and Matter”, scos de archive.org din PDF: 2.341.378 o. (SCRIS DE SURSĂ) | **da**: autorul scrie în fișa arhivei că s-a retras în 2021 și nu mai schimbă cărțile; reviziile din PDF-uri: 2020–2021 | `archive.org/robots.txt` (citit de mine): oprește doar `/control/`, `/report/` | **de propus pentru TUF** (după centru, punctul 7); de citit licența fiecăreia dintre celelalte 9 cărți pe pagina ei de drepturi |
| M2 | **Lessons In Industrial Instrumentation** (Tony Kuphaldt), versiunea 3.01 | mecanică și inginerie (măsurare, reglaj, automatizări, siguranță); treapta 10 | „Creative Commons Attribution 4.0 International” pentru carte, foi de lucru și fișierele lui — citit de mine, `ibiblio.org/kuphaldt/socratic/sinst/index.html` (Copyright 2006–2022) | sursele cărții `liii.tar.gz`: **306.863.538 o.**, schimbat ultima dată pe 4 ian 2019 (MĂSURAT: antetul HTTP) | **da** (2019) | `ibiblio.org/robots.txt` (citit de mine): `Crawl-delay: 2`, nimic oprit pe `/kuphaldt/` | **de propus pentru TUF** (după centru) |
| M3 | **Modular Electronics Learning (ModEL)** (Tony Kuphaldt): 196 de module — circuite, motoare, relee de protecție, PLC, radio, semiconductori, matematică pentru electricieni | mecanică și inginerie (electrotehnică); treptele 6, 10 | „Creative Commons Attribution 4.0 International Public License”, pentru toate fișierele proiectului — citit de mine, `ibiblio.org/kuphaldt/socratic/model/index.html`; fiecare modul are licența în antet (văzut în proba de 30) | 196 de module în pagină (MĂSURAT); arhiva întreagă `model.tar` **3.617.945.600 o.**, schimbată pe 15 nov 2026 (MĂSURAT: antetul HTTP; cele mai multe sunt desene); proba: 230.655 de cuvinte în 30 de module (MĂSURAT) → **~1,5 mil. cuvinte** în toate (SOCOTIT) | **în cea mai mare parte nu**: în proba de 30, doar **4 module** au „ultima actualizare” înainte de 2023 (MĂSURAT) | ca la M2 | **Î28** |
| M4 | **Mechanics Map** (Jacob Moore și colegii): statică și dinamică, cu exemple rezolvate | mecanică; treptele 6, 10 | copia de pe Pressbooks (Penn State): „CC BY-SA 4.0 … except where otherwise noted” (citit prin cititor, `psu.pb.unizin.org/statics`); site-ul nou: „Creative Commons Share-alike”, fără versiune (citit prin cititor, `mechanicsmap.org`) | nemăsurat | început în 2011; datele paginilor nescrise → DE RECITIT | **`robots.txt` al copiei Pressbooks nu l-am putut citi** (refuzat din cloud) → DE RECITIT | de verificat; **o carte făcută din ea** („Engineering Statics: Open and Interactive”) e NC → `NU-SE-POATE.md` |
| M5 | **Open RN** (Chippewa Valley Technical College): 14 cărți de asistență medicală, 2021–2025 — Nursing Fundamentals, Nursing Skills, Nursing Pharmacology, Nursing Assistant, Management and Professional Concepts, Mental Health and Community Concepts, Health Alterations, Medical Terminology, Nursing Advanced Skills, Health Promotion | medicină; treapta 10 | „Licensed under a Creative Commons Attribution 4.0 International License”; „All Open RN materials have CC-BY 4.0” (citit prin cititor, `ncbi.nlm.nih.gov/books/NBK590025/`); prefața „Nursing Advanced Skills”: CC BY 4.0 „unless otherwise indicated”, cu cel puțin o figură CC BY-NC-ND (citit prin cititor, `wtcs.pressbooks.pub/nursingadvancedskills/front-matter/preface/`); pagina proiectului spune acum că licențele „vary by resource” (citit prin cititor, `wistechopen.org/open-rn-details`) | nemăsurat | edițiile 2021–2022 da (Fundamentals 1, Skills 1, Nursing Assistant, Management 1, Mental Health 1); celelalte 2023–2025 → Î28 | Pressbooks și NCBI: **nu le-am putut citi `robots.txt`** (NCBI cere „verificarea browserului”) → DE RECITIT | **Î29** (medicina: punctele 3 și 4) |
| M6 | **Open Textbook Library** (Univ. Minnesota): catalogul a 2.061 de manuale libere, cu licența fiecăruia | nu e text de antrenare: e **harta** pentru restul pasului B6 | catalogul (descrierile) e dat „CC BY 4.0”, prin fișierul `license.xml` cerut de `robots.txt` (citit de mine) | 2.061 de cărți, 207 pagini de listă (MĂSURAT: `textbooks.json`, prima pagină) | — | `robots.txt` (citit de mine): **`Crawl-delay: 120`** → lista întreagă cere ~7 ore la o cerere pe 2 minute | **PREDARE → centru** (lista făcută de Laborator, încet) |

Mai sunt, deja în catalog: Wikibooks EN (2.5, cărți de inginerie, electronică, medicină), Wikiversity EN (6.2),
OpenStax (Î7, hotărârea lui Adrian), MedlinePlus (Î11, „de luat de om”), PubMed Central și arXiv (Î12, la urmă).

## 3. Ce n-am luat (trecut în `NU-SE-POATE.md`)
- **BCcampus (`opentextbc.ca`)**: „Physical Geology” (Steven Earle), „Concepts of Biology – 1st Canadian Edition”
  (Molnar și Gair, după OpenStax 2013, CC BY 4.0), „Project Management – 2nd Edition” (Adrienne Watt) — toate CC BY 4.0,
  dar `robots.txt` (citit prin cititor) scrie pentru toți roboții `ai-train=no` și oprește ~40 de roboți de AI. Aceeași
  regulă ca la Î6 și Î20: o respectăm și nu ocolim prin copii de pe alte site-uri.
- **NC (fără folosire comercială):** „Introductory Chemistry – 1st Canadian Edition” (Ball și Key; doar adăugirile lui Key
  sunt CC BY, restul NC-SA), „Engineering Statics: Open and Interactive” (Baker și Haynes, NC-SA), „Fundamentals of
  Business” ed. 4 (Virginia Tech, NC-SA, făcută din „Exploring Business”, tot NC-SA).
- **Presa Universitară Clujeană**: cărți gratuite, dar licența din pagină trimite la „In Copyright” (citit de mine,
  `editura.ubbcluj.ro/index.php/puc/catalog/book/2800`).

## 4. Proba de 30 pe ModEL (M3), citită de mine
**Cum:** din cele 196 de module ale paginii am ales 30 la întâmplare (sămânța 20261224); 5 n-aveau fișierul `.latex`
public (404) și le-am înlocuit cu următoarele 5 la întâmplare (sămânța 2). Am adus doar fișierele `.latex` ale celor 30
(2,1 MB, câte unul la 2 secunde, cum cere `robots.txt`), în afara hub-ului. Am scos marcajul LaTeX cu un martor Python
(doar pentru probă) și am citit din fiecare modul câte un paragraf luat la întâmplare, plus capitolele și antetul.
**Modulele (doar numele):** 86_relay, acmotor, antenna, assembly, bjt, breaker, bruteforce, comblogic, dc2ac, filters,
hazards, hfamp, inductor, mm, noise, oscillator, plc_discrete, plc_io, plc_timer, psprotect, python, rfmeasure,
rfreceive, seriesparallel, spice_power, super, switch, synthres, thevenin_norton, trig.

| ce am găsit | câte din 30 |
|---|---|
| curate (explicație sau întrebare scrisă de autor, engleză bună, fără resturi) | **22** |
| paragraf-șablon care se repetă în multe module („ce vor ști să facă elevii”, liste de concepte de definit) | 5 |
| semne de lucru neterminat lăsate de autor (`???`) | 1 |
| citat lung din lucrarea altui autor (capitolul „Historical References” citează lucrări vechi, cu drepturile lor) | 1 |
| altă limbă / bănuială de text generat sau tradus automat / greșit sau învechit | 0 / 0 / 0 |
| **„ultima actualizare” înainte de 1 ian 2023** | **4** (restul 26: între 2023 și noiembrie 2026) |

**22 / 30 nu ajunge** (pragul e 27). Regulile de program pentru rețetă (aceleași la fiecare rulare):
- **R0** fișierele comune (`common_*.latex`: licența, filozofia predării, uneltele, strategiile) **nu se desfac** în text —
  sunt aceleași în toate modulele; licența se păstrează doar în fișa sursei.
- **R1** capitolul „Historical References” **afară** (citate lungi din lucrările altora, nu sub licența lui Kuphaldt);
  la fel „Version history”, „References”, „Tools used”, „Animations”.
- **R2** un paragraf care apare întocmai în 5 sau mai multe module **afară** (în proba: 10 din 3.036 de paragrafe).
- **R3** un paragraf cu `???` (loc neterminat) afară; un modul cu sub 1.000 de cuvinte după R0–R3 afară (are doar
  schelet: 2 din 30 în probă).
- **R4** formulele rămân în LaTeX, nu se înlocuiesc; tabelele și desenele (`.eps`) afară, cu numărătoarea.
- **R1b** (scris după prima rulare a uneltei) secțiunile „Recommendations for instructors” (obiective pentru profesori,
  aceleași peste tot) și secțiunile-șablon nescrise (titlu cu `???`, „(first project)”, „Example: ” gol) afară;
  **R1c** citatele puse de autor în `quote` / `quotation` afară (vorbele altora, de ex. ale unei asociații de standarde);
- **R5** un paragraf terminat în `:` urmat direct de un desen sau un citat scos afară (nu mai spune nimic fără el);
- **R6** listele de locuri goale de completat (`- I:0/1 =` …) afară.

**Unealta: `biblioteca/unelte/latex_text/`** (Rust `no_std + alloc`, fără dependențe; 12 teste pe fragmente inventate,
toate trec). Rulată pe cele 30 de module ale probei (MĂSURAT, în afara hub-ului): 27 de module intră, 3 ies ca prea
scurte; 230.655 → **175.123 de cuvinte** (−24 %); ieșite: 188 de capitole (R1), 42 de secțiuni (R1b), 985 de paragrafe-
șablon (R2), 970 de paragrafe spre desen (R5), 73 de liste goale (R6), 1.510 medii (R4); 2.769 de formule păstrate.
**Verificarea uneltei** (30 de paragrafe luate la întâmplare din ieșire, sămânța 4242, citite de mine): **27 curate**,
2 trimit la fotografii sau figuri care nu mai sunt (se termină în punct, nu în `:` — R5 nu le prinde), 1 anunța un citat
(îndreptat apoi prin R1c). E pe **aceleași** 30 de module, deci nu ține locul probei a doua.
**Predicția pentru proba a doua** (alte 30 de module, după R0–R6): cel puțin 27 / 30 curate. O fac doar după Î28.

## 4b. ModEL după Î28 și proba a doua (24 dec, 22:40–22:47)
**Copia dinainte de 2023:** n-am putut verifica dacă există (Internet Archive a răspuns din nou „prea multe cereri”, 429)
→ rămâne varianta de rezervă a centrului: **doar modulele cu „Last update” până la 31 dec 2022**. Cererea de verificare
a copiei vechi o dau Laboratorului (`PREDARE → centru`, în stare).
**Toate modulele, citite de mine pe antet (MĂSURAT, 24 dec):** pagina are 191 de module (`mod_*.pdf`); 17 n-au fișierul
`.latex` public (404); am adus celelalte **174** (16.381.112 o., câte unul la 2 s, `Crawl-delay: 2` din `robots.txt`),
în afara hub-ului. Toate au antetul CC BY 4.0. **„Last update”:** 2018: 2 · 2019: 1 · 2020: 4 · 2021: 7 · 2022: 1 ·
2023: 2 · 2024: 13 · 2025: 35 · 2026: 109. **Până la 2022: 15 module (8,6 %).** După `latex_text` (R0–R7), 7 dintre ele
intră (8 sunt sub 1.000 de cuvinte, R3): 21_relay, 79_relay, assembly, cybersecurity, linireg, semi, symmetrical —
**31.429 de cuvinte, adică 2,4 % din cele 1.328.764 ale întregului ModEL** (MĂSURAT). Î28 taie deci aproape tot ModEL-ul;
e hotărârea centrului (o regulă care aruncă peste jumătate — punctul 6 — luată deja); o scriu ca să se vadă cât costă.
**Proba a doua:** 30 de paragrafe (de cel puțin 25 de cuvinte) luate la întâmplare (sămânța 20261225) din cele 335 ale
modulelor vechi care **nu** au fost în proba întâi (6 module), citite de mine:
| curate | curate doar în context (luat singur, paragraful se termină în „as follows:” sau începe cu „With this rule…”; în ieșire, codul e chiar dedesubt) | paragraf-șablon („Important concepts related to …”) | cu resturi | altă limbă / text generat sau tradus / greșit |
|---|---|---|---|---|
| **26** | **3** | **1** | 0 | 0 / 0 / 0 |
- **Luate singure 26 / 30; în context 29 / 30.** Predicția (cel puțin 27) **trece doar în context** — o spun cinstit:
  paragrafele luate singure par rupte, dar în textul de pe raft codul și lista sunt la locul lor.
- **O greșeală a uneltei, găsită lângă probă:** în codul din `\texttt{…}` cratima dublă se făcea linie (`--icmp-type` →
  `–icmp-type`): o comandă stricată. **Îndreptat: R4b** — codul din `\texttt` / `\verb` rămâne literă cu literă.
- **R7 nou:** paragraful-șablon „Important concepts related to … include …” iese (e la începutul fiecărui modul, cu alte
  cuvinte de fiecare dată, deci R2 nu-l prindea): 129 de paragrafe în tot ModEL-ul (MĂSURAT).
- `latex_text`: 14 teste (12 + 2 noi), toate trec. Pe toate cele 174 de module: 165 intră, 1.328.764 de cuvinte; doar
  modulele vechi merg pe raft.
- **De știut:** un paragraf poartă data lui („at the time of this writing (2016)”) — fapt datat, nu greșit; și o greșeală
  măruntă a autorului („from every using”), lăsată (o îndreptare de mână, ≤ 1 %, se face pe TUF, lângă date).

## 5. Ce lipsește pe fiecare raft, după B6
| raftul | engleză, liber și limpede | română | golul |
|---|---|---|---|
| fizică | M1 (Crowell), M3 (o parte) | doar Wikipedia | manual de liceu în română |
| chimie, biologie | doar OpenStax (Î7) și Wikibooks | doar Wikipedia | **tot**, dacă Î7 iese „nu” |
| geografie, geologie | (Physical Geology e blocată de `ai-train=no`) | doar Wikipedia | tot |
| business, management, contabilitate | doar OpenStax (Î7) | doar Wikipedia | **tot**: restul e NC |
| medicină | M5 (Î29), MedlinePlus (Î11, de om) | doar Wikipedia | tot în română |
| mecanică, inginerie | M2, M3 (Î28), M4, M1 | doar Wikipedia | tot în română |

## 6. Ordinea în care le-aș aduce și cum se citesc
1. **M2** (2019, CC BY 4.0, 307 MB) și **M1** (≤ 2021, CC BY-SA, 230 MB): licență limpede, scrise înainte de 2023, fără
   date despre oameni. Se aduce doar arhiva surselor; textul se scoate din LaTeX (desenele și fotografiile altora afară).
   **Citite întreg** de cititori (sunt mici: câteva milioane de cuvinte).
2. **M3** după Î28; **M4** după ce Laboratorul citește `robots.txt`.
3. **M5** după Î29 și după `robots.txt`; citită întreagă, ca orice text de medicină.
4. **M6** (lista) oricând, încet; din ea fac la tura următoare a lui B6 lista cărților CC BY / CC BY-SA scrise înainte de 2023.
**Unealta:** cititorul LaTeX → text e scris (`biblioteca/unelte/latex_text/`, §4). Pe M1 și M2 n-a fost încă încercat
(au alte obiceiuri LaTeX: Crowell scrie cu macro-uri proprii); după aducere, o rulare și o probă de 30 pe fiecare.
