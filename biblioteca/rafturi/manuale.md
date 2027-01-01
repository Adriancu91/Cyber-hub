# Fișa „manuale libere” (pasul B6: științe, business și management, medicină, mecanică și inginerie)

Scris de sesiunea `biblioteca`, 24 dec 2026, 21:36–23:00. Pagina pentru Adrian e §1; restul e pentru centru.
**M1 *Light and Matter* și M2 *Lessons In Industrial Instrumentation* sunt „gata” din 28 dec 2026** (§10: 37 + 1 texte,
243.190 + 618.971 = 862.161 de cuvinte, MĂSURAT pe TUF), raftul „manuale EN”.
Fiecare pagină de licență de mai jos am deschis-o în această tură — fie eu direct din terminal („citit de mine”), fie prin
unealta de citire a paginilor („citit prin cititor”: o pagină adusă întreagă și rezumată, cu citatul scurt al licenței).
Ce n-am putut citi deloc e scris **DE RECITIT** și nu intră în nicio rețetă. În hub nu e niciun text din surse: doar
nume de cărți, de module, cifre. Probele sunt doar în afara hub-ului.

## 1. Pe scurt, pentru Adrian
- **În română n-am găsit niciun manual liber** pentru științe, economie, medicină sau inginerie. Am mai verificat azi
  editura universitară din Cluj (cărțile se descarcă gratuit, dar scrie „In Copyright” — cu drepturi rezervate) și
  manualele digitale ale Republicii Moldova (recitite 1 ian 2027, `eduresurse.gov.md`: pagina „Despre” spune CC BY-SA,
  dar „Termeni și condiții” opresc modificarea și folosirea comercială fără acordul autorilor → licență amestecată,
  `NU-SE-POATE.md`). Golul rămâne.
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

## 7. Manualele FAA (catalog 10.2) — licența citită, măsurare, trei probe (25 dec, 06:35–06:42)
**Pe scurt, pentru Adrian:** manualele de zbor și de întreținere ale autorității americane de aviație (FAA) sunt bune
la citit (proba a treia: 27 din 30 curate), scrise de oameni, multe dinainte de 2023, și ar umple puțin golul
„mecanică, tehnică”. **Dar licența nu e limpede pentru noi:** în SUA lucrările guvernului american n-au drept de autor,
însă chiar raportul Congresului de lângă lege spune că asta **nu se aplică în alte țări** — în România cartea poate fi
ocrotită. Am întrebat centrul (**Î42**); până la răspuns nu scriu nicio rețetă.

**Licența și regulile site-ului (citite de mine, 25 dec):**
- legea: 17 U.S.C. §105(a) — „Copyright protection under this title is not available for any work of the United States
  Government”, dar guvernul poate primi drepturi „transferred to it by assignment” (pagina oficială `uscode.house.gov`
  a dat „Page Not Found”; citit pe `govinfo.gov/content/pkg/USCODE-2020-title17/html/USCODE-2020-title17-chap1-sec105.htm`,
  ediția 2020, și pe copia `law.cornell.edu/uscode/text/17/105`). **Nota raportului Camerei** (H. Rept. 94-1476, în
  aceeași pagină govinfo): interdicția „is not intended to have any effect on protection of these works abroad”.
- în cărți: **nicio frază despre drepturi.** Prefețele spun cine le-a făcut: AFH 3C „produced by the Federal Aviation
  Administration”; **Weight & Balance 1B „with the assistance of Safety Research Corporation of America” și „Larry
  Jackson … for content and photographs used in Chapter 3”**; **Plane Sense 19A „with the assistance of The Wicks
  Group, PLLC”**; fotografiile „courtesy of” firme (Cessna, Cirrus…) — desenele nu le luăm oricum.
- site-ul: `faa.gov/robots.txt` (citit) nu oprește `/regulations_policies/` și nici `/sites/faa.gov/files/`; fără
  `ai-train`. Pagina „Web Policies” nu are nimic despre drepturi; „Disclaimer Statement” (citit) e avertismentul obișnuit
  al sistemelor guvernului SUA: „provided for U.S. Government-authorized use only. Unauthorized or improper use … is
  prohibited” — pentru o pagină care oferă cărțile oricui la descărcare, nu e limpede ce înseamnă pentru un program (Î42 b).

**Ce e pe site (MĂSURAT: antetele HTTP, 25 dec; lista întreagă `retete/faa-en/fisiere.tsv`):** 22 de fișiere PDF ale
cărților întregi, **1.599.961.632 o.**; dintre ele, cu fișierul schimbat ultima dată înainte de 2023: 16 fișiere,
**1.028.738.994 o.** (Weight & Balance 1B 2016, Risk Management 2A 2022, Airplane Flying 3C 2021, Weight-Shift, Aviation
Instructor's, Instrument Flying 15B, Instrument Procedures 16B, Parachute Rigger, Plane Sense 19A 2008, Rotorcraft 2000,
Helicopter Flying, Powered Parachute, Seaplane 2004 în 4 părți). După 2022: **Pilot's Handbook 25C (2023) și cele trei
manuale de mecanic de aviație (AMT General, Airframe, Powerplant, 2023)** — tocmai cele mai „mecanice” —, Glider 13B
(2025), Aviation Weather 28B (2026). Data din antet e a fișierului, nu a ediției: ediția am citit-o doar la cele 6 aduse.
Cele mai multe octete sunt desene și fotografii.

**Proba (în afara hub-ului):** 6 fișiere aduse, 88,3 MB (WB 1B, RMH 2A, PS 19A, Rotorcraft 2000, Seaplane partea 1,
AFH 3C capitolul 2; SHA-256 în `fisiere.tsv`). Text scos cu `pdftotext` (unealtă din afară, doar pentru măsurare),
apoi împărțit în paragrafe de martorul `retete/faa-en/martor/proba_faa.py` (Python, regulile de mai jos).
| proba | regulile | curate | cu resturi | altă limbă | bănuială generat / tradus automat | dubluri | greșite / învechite |
|---|---|---|---|---|---|---|---|
| 1 (v1: F1–F6) | antete, cuprins, legende, paragrafe scurte | **15/30** | 15 (titluri lipite, legende lipite, litere căzute din font — „fl ght”, „effic ency” —, paragrafe rupte între pagini, glosar lipit) | 0 | 0 | 0 | 0 văzute |
| 2 (v2) | + FA2–FA10 | **19/30** (numărate: 10 încep la mijloc de frază — regula de titlu tăia primul rând al paragrafului) | 11 | 0 | 0 | 0 | — |
| 3 (v4) | + titlul doar dacă e scris „Ca Un Titlu”, legenda continuată, lipirea la ultimul paragraf neterminat | **27/30** | 3 (un tabel de date, „En ironment” cu litera căzută, o listă „1. …” lipită după ce s-a scos titlul ei) | 0 | 0 | 0 | 0 greșite; **învechire posibilă** la Rotorcraft 2000 / Plane Sense 2008 (formulare, adrese, reguli) — punctul 4, Î42 c |
Locurile citite (cartea:pagina), proba 3: RMH:37 RMH:51 RFH:162 RFH:78 RMH:60 RFH:69 RMH:25 RMH:58 AFH2:12 RFH:26
WB:66 RFH:183 RMH:24 RFH:94 RFH:185 RFH:45 PS:9 RMH:56 PS:43 RFH:74 RFH:194 RFH:122 RMH:67 PS:11 PS:54 RFH:136 RFH:101
AFH2:10 RMH:39 RMH:52. După proba 3 am adăugat **FA11** (paragraf cu peste 25 % cuvinte cu cifre = rest de tabel; scoate
8 paragrafe din WB, între ele tabelul din probă); proba nu am repetat-o. Persoanele din exemplele cărților („Tricia”,
„Judi”) sunt inventate de autori; accidentele povestite nu au nume.

**Regulile martorului (FA):** FA0 paragraf sub 20 de cuvinte sau fără semn de sfârșit → afară · FA1 rânduri care se
repetă pe ≥ 20 % din pagini (antete, subsoluri), numere de pagină, semne de listă singure · FA2 cuprins, glosar, index ·
FA3 titluri (rând scurt, fără semn de sfârșit, scris cu majuscule la ≥ 60 % din cuvinte) · FA4 rânduri de desen (sub
50 % litere mici) · FA5 legenda „Figure x-y.” până la rândul gol, cu continuarea ei · FA6 definiția de pe margine
(„Termen—…”) paragraf aparte · FA7 bucata care începe cu literă mică se lipește de ultimul paragraf neterminat (pagina
aceeași sau următoarea), altfel e ciot și iese · FA8 cuvintele rupte la capăt de rând · FA9 trimiterile „[Figure x-y]” ·
FA10 litera căzută din font, doar când nici una din bucăți nu e cuvânt în carte · FA11 rest de tabel.

**Cât rămâne (MĂSURAT pe cele 6):** 222.246 de cuvinte scoase de `pdftotext` → **139.394 de cuvinte în 1.453 de
paragrafe** (63 %; WB 38 %, RFH 67 %, RMH 73 %, PS 64 %, SEA 30 %, AFH cap. 2 94 %). Pe toate cele 16 cărți dinainte de
2023: **~0,7–1,6 milioane de cuvinte (SOCOTIT foarte aproximativ**, din cuvintele pe MB ale probei; desenele schimbă
mult raportul). **Îndreptări de mână:** 0 (nu s-a scos încă nimic pentru bibliotecă); greșelile văzute („Avisory”,
„FAAapproved”) intră sub 1 %.

**Ce ar cere o rețetă (după Î42):** un cititor PDF al nostru (Rust, `no_std`: desfacerea fluxurilor comprimate, textul
din pagină, tabelele de litere ale fonturilor) — o unealtă mare, nouă; până atunci nici rețeta, nici aducerea.

## 8. M2 — *Lessons In Industrial Instrumentation* (Kuphaldt, 2.32, 2019): textul scos și trei probe (tura a treizeci și una, 27 dec 2026)
Î59 (3): da — arhiva adusă în sesiune doar pentru unealtă și probă (copia bibliotecii e a Laboratorului, M-48). Adusă azi
de la `ibiblio.org` (`robots.txt` recitit: `Crawl-delay: 2`, o cerere): 306.863.538 o., SHA-256 `1c8d163d…ad2c` — **la fel
cu manifestul Laboratorului** (MĂSURAT). Un singur fișier de text, `liii_2v32.latex` (5.357.391 o., 4 ian 2019; SHA-256
`2d02302a87e3eb85b995f44e081e1efbfc6f86e2ca57f3105d16bef2acc61d38`); restul sunt desene (2.833 `.eps`, 763 `.jpg`).
Licența CC BY 4.0 (citită 24 dec în pagina cărții). Scrisă de un om, cu 4 ani înainte de 2023.
- **Proba 1 (`latex_text` așa cum e; sămânța 20261233): 27 / 30.** Rele: un citat lung dintr-un ziar (2008) — nu e al
  autorului, deci nu e sub licența cărții (Î24); textul licenței CC din anexă; un rest `5pt` din marcaj. Am văzut în carte
  și capitolul „Contributors” (nume de oameni care au ajutat, punctul 2) și „Flip-book animations” (cadre de desen).
- **Regulile noi M2-a…d** (`retete/manuale-en/m2_taie.awk`, înainte de `latex_text`; scot doar, nu rescriu nimic):
  (a) capitolele „Flip-book animations” și, de la „Contributors” până la sfârșit, numele ajutoarelor și licența;
  (b) cele 5 blocuri citate `{\narrower … \baselineskip5pt … \par}` — 3 sunt vorbele altora (un ziar, un manual cu drepturi),
  2 întrebări scurte ale autorului, pierdute odată cu ele (strict); (c) cele 35 de secțiuni `References` (liste de cărți);
  (d) rândurile `\lstset` (rămânea „language=pseudocode”). Tăiate: 5.567 de rânduri; **631.107 → 618.971 de cuvinte (−1,9 %)**.
- **Proba 2** (M2-a, M2-b; sămânța 20261234): 28 / 30 (o listă de cărți, `language=pseudocode`) → de aici (c) și (d).
- **Proba 3 (M2-a…d; sămânța 20261235): 30 / 30 curate** (MĂSURAT, citite de mine). 0 altă limbă, 0 generat / tradus
  automat, 0 dubluri, 0 greșite; formulele rămân în LaTeX (R4, ca la M3). Îndreptări de mână: 0. De știut: 36 de paragrafe
  lungi apar de două ori în carte (autorul își repetă explicațiile în capitole diferite) — rămân, sunt ale lui.
- **Ce iese (MĂSURAT):** un text, **618.971 de cuvinte**; `texte.jsonl` SHA-256 `8007d44b0769237cb1d1ca0f4087b6adf841c02fddcf6dca5ab3c9d69dba30db`,
  `numaratori.json` `8187998ab0b9214a6c180ef4237cc08923bca500c1fde88c004857a423d47edb`. Subiecte delicate: securitatea
  sistemelor industriale (Stuxnet, ca istorie) și centrifugele de gaz (ca mașini rotative) — explicații de manual, fără rețete.
→ **PREDARE → centru:** rularea pe TUF fără descărcare (`retete/manuale-en/RETETA-TEXT.md` §M2); „gata” la sume (punctul 8).

## 9. M1 — *Light and Matter* (Crowell): data textului nu se poate vedea în arhivă (tura a treizeci și una, 27 dec 2026)
Adusă în sesiune (Î59 (3)): 230.187.504 o., SHA-1 `4abc1211…4304` — **la fel cu sursa și cu manifestul** (MĂSURAT).
`LICENSE` din arhivă (citit azi): CC BY-SA 3.0, **fără fotografiile și desenele altor autori** (lista „photo credits”).
**Problema:** istoria `.git` are un singur commit, „fresh setup of git repository”, 25 ian 2023, iar fișierele au data
4 iun 2025 (împachetarea); toate cele 1.865 de fișiere `.tex` sunt „după 2022” după dată. Deci arhiva nu arată ce text e
dinainte de 2023 (regula Î28). Ce știm din alte locuri (fișa §2): autorul scrie că s-a retras în 2021 și nu mai schimbă
cărțile; PDF-urile au revizii din 2020–2021; archive.org are textul cărții „Light and Matter” scos din PDF-ul din
2 ian 2022 (`lm_20220102`). **N-am scos textul încă** → **Î64**.

## 9b. M1 — verificarea Î64 (b), **scrisă înainte de orice comparație** (tura a treizeci și doua, 27 dec 2026, 20:41)
Centrul n-a răspuns încă la Î64. Verificarea doar **măsoară** (nu pune M1 pe niciun raft); arhiva e adusă în sesiune
după Î59 (3), iar martorul e un PDF public mic. Hotărârea rămâne a centrului.
- **Martorul:** `archive.org/details/lm_20220102`, fișierul `lm.pdf`: 85.937.593 o., MD5 `48afb16e7eb4c4c8fd94a44ad5a01cb4`,
  SHA-1 `b4da9ba6a89adf018f6597c2aafe947bb3b9f0f6` — **egale cu metadatele sitului** (MĂSURAT); încărcat pe 2 ian 2022
  (data fișierului în metadate); PDF-ul scrie singur „pdfTeX-1.40.20, 7 mai 2020”, 1.062 de pagini. Textul lui:
  `pdftotext -enc UTF-8` → 2.257.985 o., 399.516 cuvinte, SHA-256 `34f0535460fc3afbd10549ec70cb3f769ecd02329f12f3d330b7cb397c3944d9`.
  `archive.org/robots.txt` (citit azi): oprește doar `/control/` și `/report/`. Arhiva M1 adusă din nou azi: SHA-1 și MD5 egale cu §9.
- **Populația = cartea „Light and Matter” din arhivă** (arhiva are încă 5 cărți: *Conceptual Physics*, *Fields and Circuits*,
  *Mechanics*, *Modern Physics*, *Simple Nature* — PDF-ul e doar al primei, deci verificarea vorbește doar de ea):
  fișierele de capitol chemate de `lm/lm.tex` — `pr`, `n1`, `n3`, `cl`, `vw`, `em`, `op`, `qm` (fără `end1`, `end2`:
  răspunsuri, tabele, mulțumiri pentru poze) —, cu fișierele din `share/` chemate prin `__incl(…)` (căutate după nume;
  cele cu două potriviri sau niciuna se numără și se lasă afară); blocurile de program `<% … %>` scoase; apoi `latex_text`
  cu regulile de azi, fără opțiuni. Intră în tragere paragrafele cu **cel puțin 40 de cuvinte în afara formulelor**.
- **Tragerea:** 30 de paragrafe, sămânța **20261236**, fără înlocuire (unealta nouă `crowell_text proba`).
- **Potrivirea (prin program):** cuvintele cu litere mici, doar litere și cifre (cratima și apostroful lipesc cuvântul),
  formulele `$…$` scoase din paragraf; „acoperirea” = partea din secvențele de 6 cuvinte la rând ale paragrafului care
  se găsesc în textul PDF-ului. **≥ 90 % → găsit. 50–90 % → îl citesc lângă locul din PDF:** dacă diferă doar marcajul
  (formule, figuri pe margine, rupturi de pagină, titluri) → găsit; dacă diferă vorbele autorului → negăsit. **Sub 50 % →
  negăsit.** Martorul negativ: același paragraf cu cuvintele în ordine inversă (trebuie să dea aproape 0 %).
- **Pragul (din Î64 b):** ≥ 29 / 30 găsite → recomand centrului să ia M1 (cartea „Light and Matter”); altfel doar ce trece,
  sau nimic. Celelalte 5 cărți din arhivă rămân afară până la o verificare a lor (n-am martor pentru ele).

## 9c. M1 — rezultatul verificării Î64 (b): **29 / 30 găsite** (tura a treizeci și doua, 27 dec 2026, 20:45)
Rulat exact după §9b (unealta nouă `unelte/crowell_text` 0.1.0, 6 teste; `latex_text` neschimbat). MĂSURAT:
- Desfacerea: 37 de capitole (al 38-lea, `qm/e`, e chemat de `lm.tex` dar nu e în arhivă), 4.864 de blocuri `<% … %>`
  scoase, 646 de `__incl` puse în loc, 1 negăsit, 10 cu două potriviri (lăsate afară). `latex_text`: 327.583 de cuvinte.
- Textul PDF-ului: 394.949 de cuvinte după normalizare, 385.946 de secvențe de 6. În tragere: 2.978 de paragrafe ≥ 40 de cuvinte.
- **Acoperirea celor 30: 20 peste 90 %, 9 între 50 și 90 %, 1 sub 50 % (0 %). Martorul invers: 0,0 % la toate 30.**
- Cele 9 dintre 50 și 90 %, citite de mine lângă PDF: la toate golurile sunt **doar marcaj** — formule scoase din paragraf
  care în PDF au simboluri între cuvinte (7), trimiteri la figuri (`\figref`, 1), un `m4_ifelse` de spațiere (1) →
  **găsite**. Vorbele autorului sunt aceleași.
- Cel cu 0 % (un paragraf despre legea a treia a lui Newton) e într-un bloc `m4_ifelse(__me,1,…)`: textul intră **doar în
  cartea *Mechanics***, nu în „Light and Matter” — deci nu e în PDF fiindcă nu e al acestei cărți, nu fiindcă s-a schimbat.
  După regula scrisă (sub 50 % → negăsit) îl număr **negăsit**.
- **Total: 29 / 30 găsite = pragul (b) atins.** Un text scris de om, în PDF din 7 mai 2020 (încărcat pe 2 ian 2022).
- **Ce am învățat pentru scoaterea textului:** sursele au **267 de condiții m4** (`m4_ifelse(__lm…)` 56, `__me` 88, `__sn` 62,
  `__problems` 39, altele 22) care aleg ce intră în fiecare din cele 6 cărți; trebuie desfăcute cu valorile cărții „Light and
  Matter”, altfel intră text al altor cărți. Și 596 de `\figref{…}` rămân ca nume de figură („coin-no-p”). Ambele → regulile
  C1, C2 de mai jos, înainte de proba de 30 a raftului.
→ Î64: recomand acum **(b) trecut → M1 („Light and Matter”) se ia**; celelalte 5 cărți din arhivă rămân afară.

## 9d. M1 — scoaterea textului: regulile C1–C3, **scrise înainte de proba de 30 a raftului** (27 dec 2026, ~20:48)
Pregătire (Î59 (3): arhiva în sesiune doar pentru unealtă și probă); „gata” rămâne după Î64 și „da”-ul centrului.
- **C1 — m4 cu valorile cărții** (`crowell_text carte`, 0.2.0, 8 teste): definițiile din `lm.m4` + `lmseries.m4` ale arhivei
  (`__lm_series` = 1, `__me` = `__sn` = `__mod` = `__problems` = … = 0, `__pe` = PE); `m4_ifelse` / `m4_eval` alese după ele
  (314 condiții), `__incl` și `m4_include` desfăcute în ordinea lui m4; comentariile `//%` ies; apoi blocurile `<% … %>`.
  Rulat (MĂSURAT): 37 de capitole, 653 de texte comune puse în loc, 1 negăsit, 10 cu două potriviri (toate probleme de
  la sfârșit de capitol, lăsate afară).
- **C2 — macrourile cărții** (R8 din `latex_text`, tabelul `retete/manuale-en/m1_macrouri.tsv`, scris de mână după
  `lmcommon.sty` / `lmmath.sty`): trimiterile la figuri ies ca `\ref`; unitățile (`\munit` → m …) și `\zu` / `\myunit`
  (text drept) își pun textul; semnele de așezare fără text ies.
- **C3 — mediile:** formulele afișate (`equation*`, `align*`, `multline*`, `gather*` …) rămân întregi, în LaTeX (R4c);
  ies întregi listele de lecturi (`reading`: cărțile altora) și glosarele de la sfârșit de capitol (`vocab`, `notation`,
  `othernotation`: tabele de termeni). Rest: regulile de azi ale lui `latex_text`.
- **Ce iese (MĂSURAT):** 37 de texte (capitole), **313.404 cuvinte**; 4.459 de macrouri desfăcute, 5.610 formule păstrate.
- **Proba 1:** 30 de paragrafe cu cel puțin 20 de cuvinte în afara formulelor, sămânța **20261237** (`crowell_text proba`,
  cu acoperirea față de PDF-ul din 2020 alături), citite de mine: curate / cu resturi / altă limbă / bănuială de text
  generat sau tradus automat / dubluri / greșite sau învechite. Pragul obișnuit: ≥ 27 / 30 curate.
- **Proba 1 (MĂSURAT, citite de mine): 21 / 30 curate — NU trece.** 9 cu resturi: 4 titluri de exemplu lipite de prima
  frază („…Snell's law A submarine…”), 4 rame goale de trimiteri („In figure in on page ,”, „flute, , is”, „problem on p. .”),
  1 `\cdotm` (macroul de unitate lipit de litera următoare); un `\$` (bani) ajuns „$” printre formule. 0 altă limbă,
  0 generat / tradus, 0 dubluri, 0 greșite (un rând din lista de „idei greșite” a autorului e greșit doar scos din listă).
- **Regulile noi, scrise înainte de proba 2** (sămânța **20261238**, aceeași tragere): **C4** titlul `\begin{eg}{…}` devine
  paragraf de sine; **C5** ramele trimiterilor ies (paranteza care rămâne goală fără trimitere, `, \figref{…},`,
  `on p.~\pageref{…}`) — doar scot, nu adaug cuvinte; **C2b** `\unitdot` → `\cdot ` cu spațiu.
- **Proba 2 (MĂSURAT, citite de mine): 26 / 30 curate — NU trece (pragul 27).** 4 cu resturi: 3 „figure” rămas fără
  număr („panel of figure ,”, „shown in figure, so”, „Figure shows a way”), 1 `$\index{…}neutral$` (indicele pus de
  autor într-o formulă). Celelalte categorii: 0. Titlurile de exemplu (C4) și ramele (C5) n-au mai apărut.
- **Regulile noi, scrise înainte de proba 3** (sămânța **20261239**): **C7** `\index{…}` iese peste tot (nu se tipărește
  niciodată); **C6** orice trimitere rămasă după C5 (`\figref`, `\ref`, `\pageref`) devine un semn, iar **paragraful cu
  semnul iese întreg** (ca R5: trimite la un număr care nu există în surse; nu adaug și nu schimb cuvinte).
  Cât costă (MĂSURAT): **719 paragrafe, 70.910 cuvinte (22,6 %)**; rămân **243.190 de cuvinte** în 37 de capitole.
- **Proba 3 (MĂSURAT, citite de mine): 29 / 30 curate — trece.** 1 cu resturi: titlul opțional al unei casete
  („[Newton's second law]”) rămas lângă formulă, cu un `\hspace{45mm}` în formula păstrată. De știut, numărate curate:
  2 locuri „years.(a)” (literele subîntrebărilor lipite de punct, fără spațiu). 0 altă limbă, 0 generat / tradus automat,
  0 dubluri, 0 greșite (o problemă cu o greșeală de algebră pusă intenționat de autor: „găsește greșeala”).
  Subiecte delicate: un exercițiu despre radiații și cancer (întrebare de fizică), unul despre topirea ghețarilor (ipoteză
  de calcul) — explicații de manual, fără sfaturi. Date despre oameni: doar oameni de știință, cu numele lor istorice.
- **Ce iese (MĂSURAT; aceeași sumă la două rulări):** 37 de texte, **243.190 de cuvinte**; `texte.jsonl` SHA-256
  `3340f3cc1f4dd4d26b969f19ee0daf4547cffd3a8815fccda16f62e0567254e4`, `numaratori.json`
  `95e720cb34b65f15394c946f93dc05d3c8adb57155cefd4482e00c80579ff6cd`. Paragrafe de ≥ 20 de cuvinte repetate întocmai: 17
  din 2.963 (0,6 %; autorul își repetă explicațiile, ca la M2) — rămân. Îndreptări de mână: 0.
- **Ce pierdem cu C6: 70.910 de cuvinte (22,6 %)** — paragrafe bune la care doar numărul figurii lipsește. Le-am putea
  păstra cu o regulă care pune în locul trimiterii un cuvânt fix (de ex. „figure [ref]”) — asta adaugă cuvinte, deci e
  punctul 5 → **Î65**. Până la răspuns rămâne varianta care doar scoate.
→ Rețeta de rulare pe TUF, fără descărcare: `retete/manuale-en/RETETA-TEXT.md` §M1. „Gata” doar după Î64 și Î65.
- **Celelalte cărți din arhivă, măsurat doar cât aduc (27 dec, 20:57):** *Simple Nature* cu aceleași reguli (`crowell_text
  carte --carte sn --definitii lm.m4,sn/sn.m4`, 15 capitole): 248.501 cuvinte după C6, dar **doar ~111.000 (44 %) în
  paragrafe noi față de „Light and Matter”** (restul e textul comun din `share/`; MĂSURAT cu un martor Python în afara
  hub-ului). *Mechanics*, *Fields and Circuits*, *Modern Physics* sunt felii din aceleași texte, *Conceptual Physics* e mai
  mică. Martori ar exista (archive.org are PDF-urile, încărcate pe 2–3 ian 2022: `simple_nature`, `me_20220102`,
  `fac_20220102`, `mod_20220102`, `cp_20220102`), dar câștigul e mic; nu le fac acum.

## 10. M1 și M2: sumele Laboratorului și „gata” (tura a treizeci și șasea, 28 dec 2026, 12:37)
Laboratorul a rulat `retete/manuale-en/RETETA-TEXT.md` pe TUF, fără descărcare (M-76, 28 dec 09:17; raportul
`laborator-tuf/biblioteca/manuale-en-text-20261228/SUME.md`). Judecata e cea scrisă înainte, în rețetă („altă sumă → oprire”);
am refăcut eu fiecare punct din fișierele urcate:
1. **Testele:** `crowell_text` 11 verzi, `latex_text` 27 verzi (scris de Laborator). ✓
2. **M1, cele 7 sume:** arhiva `4abc1211…`, `carte.log` `b13035f4…` (37 capitole, 1 absent, 653 incluse, 314 condiții m4 —
   aceleași numere ca în rețetă), capitolele la un loc `dd513722…`, `raft4/texte.jsonl` `5acd6f07…`, `raft/texte.jsonl`
   `3340f3cc…`, tabelul de macrouri și `raft/numaratori.json`: toate ca în rețetă (scris de Laborator, pe începutul sumei).
   `m1.numaratori.json` urcat în hub are SHA-256 `95e720cb…f6cd` **întreagă, la fel cu rețeta** (MĂSURAT de mine). ✓
3. **M2, cele 5 sume:** arhiva `1c8d163d…`, `liii_2v32.latex` `2d02302a…`, `m2.latex` `ff1c0c2b…` (awk: 5 blocuri citate,
   35 secțiuni de bibliografie, 16 `lstset`, 5.567 de rânduri tăiate — aceleași numere), `raft/texte.jsonl` `8007d44b…`.
   `m2.numaratori.json` din hub are SHA-256 `8187998a…7edb` **întreagă, la fel cu rețeta** (MĂSURAT de mine). ✓
4. **Numărătorile:** M1 **37 de texte, 243.190 de cuvinte** (C6 a scos 719 paragrafe, 70.910 cuvinte); M2 **un text,
   618.971 de cuvinte** (0 necitite, 3 paragrafe neterminate R3, 2.406 medii scoase, 7.020 formule păstrate). La fel cu
   fișa (§8, §9d). ✓
- **Proba citită:** proba 3 din §9d (M1, 29 / 30) și din §8 (M2, 30 / 30) au fost făcute pe ieșirea acelorași programe, iar
  sumele arată că pe TUF ies aceiași octeți. Îndreptări de mână: 0. Fapte depășite: manuale de fizică și instrumentație,
  2019–2021; nimic medical sau juridic.
- **„Gata”** după hotărârile centrului: Î65 (a) pentru M1 (28 dec 07:32), Î67 (a) pentru M2 (28 dec 09:33). Raftul:
  **„manuale EN”** (treapta 6: fizica lui Crowell; treapta 10: instrumentația lui Kuphaldt). Nu e „aprobat” pentru antrenare: trece întâi prin
  filtrul lui Kronos față de examene.
→ **PREDARE → kronos:** pe TUF `<biblioteca-kronos>/manuale-en/m1/raft/texte.jsonl` (`3340f3cc…54e4`) și
`<biblioteca-kronos>/manuale-en/m2/raft/texte.jsonl` (`8007d44b…30db`); atribuirea în `ATRIBUIRI.md` (M1 cere aceeași
licență mai departe: CC BY-SA 3.0).
