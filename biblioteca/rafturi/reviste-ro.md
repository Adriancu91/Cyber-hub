# Fișa „reviste științifice în română, CC BY” (catalog 9.21, 9.22; C-219 D02, D07, medicină)

Scris de sesiunea `biblioteca`, 31 dec 2026, 00:37–01:30 (tura a cincizeci și șaptea). **Doar licența și forma, citite de
mine; nicio rețetă, nicio aducere.** Pe raft nu e nimic. În hub nu e niciun text din reviste: doar adrese, cifre și câte un
citat scurt din paginile de licență. Probele (PDF-uri, pagini) le-am adus doar în sesiune, în afara hub-ului, și nu rămân.
Cum am citit: din terminal, `curl` cu un nume de robot cinstit („biblioteca-kronos; verificare licenta”), câte o pagină la
2 secunde; `robots.txt` citit întâi la fiecare site; fișele DOAJ prin `doaj.org/api` (DOAJ scrie în `robots.txt`
`Content-signal: … ai-train=yes`). Programul de probă (Python, martor de citire, nu unealtă de rețetă) numără în PDF:
cuvintele din stratul de text, cuvintele românești de legătură („și”, „să”, „în”, „care”…) ca parte din total, și orice
rând cu „Creative Commons / CC BY / © / copyright”.

## 1. Pe scurt, pentru Adrian
- Revistele **scriu toate „CC BY 4.0”**, dar **la cele vechi licența e pusă pe pagina articolului de programul site-ului,
  nu în articol**: un articol din 1990 apare „CC BY 4.0”, o licență care există abia din 2013. **În niciun PDF cu text citit (30)
  nu scrie vreo licență.** Când revista (editorul) ține drepturile, ea poate da licența și pe arhiva veche; când autorii
  își păstrează drepturile, nu e limpede că ei au dat-o. Asta o întreb la centru (**Î91**).
- **Cea mai bună pentru Kronos medicină: Buletinul AȘM – Științe Medicale** (Chișinău): drepturile sunt ale revistei
  („Copyright (c) 2005 Bulletin of the Academy…” pe fiecare articol, cu CC BY 4.0), text în PDF la toți anii, **16 din 18
  articole luate la întâmplare sunt în română** (2 din 2005–2006 în rusă). Delicat: sfaturi medicale, cazuri de pacienți,
  fapte care se învechesc.
- **Pentru filosofie (D02): *Studii de istorie a filosofiei românești*** — mică (130 de articole online, 2015–2026), dar
  numai română, despre Conta, Maiorescu, Noica, Blaga ș.a.; politica revistei: „versiunea online … CC-BY”, iar cea
  tipărită e a Editurii Academiei. Are și o politică scrisă: redacția nu folosește programe de generat text.
- ***Sociologie Românească* e mai mică decât credeam**: 1990–2003 sunt **scanări fără text** (6 din 6 la probă), iar din
  2019 încoace **cele mai multe articole sunt în engleză** (6 din 10 cu text). Rămân articolele românești 2004–2022.
- **Nu se iau acum** (licență amestecată sau site care oprește programele): *Polis*, *Revista de Studii Financiare*,
  *Medicamentul Veterinar* (§5, `NU-SE-POATE.md`).

## 2. Buletinul AȘM – Științe Medicale (`bulmed.md`, catalog 9.22) — medicină, română
- **`robots.txt`** (citit 31 dec 00:42): oprește doar `/cache/`. Site OJS 3.3.0.8.
- **Licența pe pagina articolului** (citită pe 18 articole, câte unul din 18 numere 2005–2026): la toate, „Copyright (c)
  <anul> Bulletin of the Academy of Sciences of Moldova. Medical Sciences” și „This work is licensed under a Creative
  Commons Attribution 4.0 International License” (MĂSURAT). Drepturile sunt **ale revistei**, nu ale autorilor.
- **DOAJ** (fișa revistei, citită 31 dec): CC BY, „oa_start” 2005, „author_retains: false”, în DOAJ din 25 mai 2022.
- **Ce e slab:** pagina „Despre” nu scrie licența în cuvinte și spune încă „soon to be indexed in DOAJ” și „download …
  for their own academic use”; licența apare doar pe articole și în subsol (sigla CC). **În PDF-uri: nicio licență** (0 / 18).
- **Forma:** PDF cu strat de text la toți anii (18 / 18; 1.736–25.411 cuvinte, MĂSURAT); limba: **16 / 18 română**, 2 rusă
  (2005, 2006; MĂSURAT după literele chirilice). Câmpul de limbă al site-ului spune „ro” și la cele rusești — nu e de crezut.
- **Mărimea:** 85 de numere în arhivă (MĂSURAT, paginile de arhivă); 3.342 de articole până în 2021 și ~9–10 mil. de
  cuvinte (după `e25-surse-ro2`, nerefăcut de mine).
- **Delicate (punctele 2, 3, 4):** cazuri clinice (pacienți descriși, de verificat că fără nume), sfaturi și doze, fapte
  medicale care se învechesc (2005 → 2026).

## 3. Studii de istorie a filosofiei românești (SIFR, `filosofieromaneasca.institutuldefilosofie.ro/sifr/`) — D02, română
- **`robots.txt`** (31 dec 00:43): WordPress obișnuit (doar `/wp-admin/`).
- **Licența:** subsolul fiecărei pagini: „SIFR is licensed under a Creative Commons Attribution 4.0 International License”;
  pagina „Politica SIFR” (`…/sifr/politica-sifr/`): „Versiunea online a SIFR deține licența Creative Commons Open Access
  license CC-BY”; tot acolo: versiunea tipărită e a Editurii Academiei Române, cu drepturi. Fără an de început scris.
- **DOAJ:** CC BY, „oa_start” 2020, „author_retains: true”, în DOAJ din 26 mai 2023.
- **Politica GenAI** (`…/sifr/politica-genai/`): redacția scrie că nu folosește programe de generat text pentru site sau
  volume. (Pentru autori: reguli, nu o garanție.)
- **Forma:** 12 volume online (11/2015 … 22/2026), **130 de PDF-uri de articole** fără cuprinsuri (MĂSURAT pe paginile
  volumelor); 2 PDF-uri citite: text curat, 7.013 și 4.602 cuvinte, română (MĂSURAT); nicio licență în PDF. Câteva
  „articole” sunt bibliografii (liste) sau antologii de texte vechi — de scos sau de despărțit prin regulă.
- **Mărimea:** ~0,6–0,8 mil. de cuvinte cu tot (SOCOTIT: 130 × 4.600–6.000).

## 4. Sociologie Românească (`revistasociologieromaneasca.ro/sr/`, catalog 9.21) — D07, română și engleză
- **`robots.txt`** (31 dec 00:38): doar `/cache/`. Site OJS.
- **Licența:** prima pagină și „Editorial policies”: „All content published in Sociologie Românească is licensed under the
  Creative Commons Attribution 4.0 International (CC BY 4.0) License”; tot acolo: „Authors retain copyright” și dau revistei
  o licență neexclusivă de publicare. Pe pagina fiecărui articol: „This work is licensed under a Creative Commons
  Attribution 4.0 International License” — **și la articolele din 1990, 1999, 2001, 2003** (MĂSURAT: 15 din 16 pagini; a 16-a, din numărul 2/2026,
  nu arată licența).
- **DOAJ:** CC BY, „oa_start” **1990**, „author_retains: **false**” (pagina revistei spune invers), în DOAJ din 14 aug 2020.
- **Forma, proba de 16 articole din 10 numere (1990–2026):** 1990–2003: **6 din 6 PDF-uri sunt scanări fără text**
  (0 cuvinte); 2004–2026: 10 cu text, din care **4 în română** (2004 × 2, 2021, 2025) și **6 în engleză** (2021, 2023 × 2,
  2025, 2026, 2020). Nicio licență în PDF (0 / 10).
- **Mărimea:** cifra de ~5,4 mil. (din DOAJ, de la `e25-surse-ro`) numără și scanările și articolele englezești: **e prea
  mare**. Partea românească cu text, 2004–2022, e nemăsurată (SOCOTIT, cu grijă: cel mult ~1,5–2,5 mil.; de numărat).
- Arhiva are 5 pagini de numere (MĂSURAT; numărul exact de numere, nenumărat); un articol din 1990 e despre moartea lui
  Iorga — subiecte politice și istorice delicate apar (punctul 3).

## 5. Celelalte din lista „trece” a lui `e25-surse-ro` (citite azi, pe scurt)
| revista | ce am citit (31 dec) | ce iese |
|---|---|---|
| *Analele UAIC, Științe Juridice* (`pub.law.uaic.ro`) | „Informații generale”: autorii **cedează drepturile** editorului; „This work is licensed under a Creative Commons Attribution 4.0 International License”; DOAJ: din 2021; `robots.txt` doar `/themes/admin/` | licență limpede din 2021; articolele nesondate (pagina volumului nu dă PDF-uri direct) → DE RECITIT forma; drept (setul „Kronos avocat”) |
| *Diacronia* (`diacronia.ro`) | „Policies”: drepturile rămân la autori, termenii sunt „governed by the Creative Commons Attribution Licence 4.0”; subsolul: „© 2014–2026 Diacronia. All rights reserved.”; `robots.txt` oprește căutarea și profilurile, lasă paginile articolelor; DOAJ din 2015 | licența revistei limpede din 2015; **atenție:** site-ul e și un index al altor reviste (cu „Toate drepturile rezervate”) → doar revista *Diacronia*, nu tot site-ul. **Sondat (31 dec, ~01:00):** 15 numere, 2015–2022, **212 articole** (MĂSURAT pe paginile numerelor); pe pagina articolului din 2016: „Drepturi de autor © 2016 Autorii. Drepturile de publicare aparțin Revistei…” + legătura CC BY 4.0; PDF-ul are text (14.908 cuvinte, română) și scrie doar „© 2016 Autorii”. Limba română ca subiect (treapta 1); se termină în 2022, deci intră în tăietură de la sine |
| *Polis* (`revistapolis.ro`) | prima pagină: „Revista POLIS utilizează Licenţa Atribuire 4.0 Internațional Creative Commons”; DOAJ din 2013; **dar documentele dau o pagină „verifică dacă ești robot”** (contractul de editare, formularul de cedare) | **nu acum**: nu ocolim pagina de verificare; politică (punctul 3) |
| *Revista de Studii Financiare* (`revista.isfin.ro`) | „Acces direct”: „Autorii pot folosi licențe de tipul Creative Commons…”, „Drepturile de proprietate intelectuală aparțin integral autorilor”, dar subsolul: „Această operă este pusă la dispoziție sub Licență Creative Commons Atribuire 4.0” | **amestecat** (licența pe articol o alege autorul) → `NU-SE-POATE.md`; oricum ~12 articole românești |
| *Medicamentul Veterinar* (`veterinarypharmacon.com`) | „CC BY 2.0 Generic”, „Year of Open Access Content Began: 2007”, formular de cedare a drepturilor; dar subsolul site-ului: „© 2026. Toate drepturile rezervate.” și „electronic & print editing & layout are BELONGING to Prof. Romeo T. Cristina” | **amestecat** → `NU-SE-POATE.md`; oricum ~50 de articole românești (din 256) |

## 6. Ce propun (Î91, la centru) — nimic din asta nu e hotărât
- Tăietura de dată a proiectului (Î10, Î17, Î28: „după 31 dec 2022 → afară”, pentru textul care poate fi scris de
  programe) și la reviste: **doar articolele publicate până la 31 dec 2022**.
- **Buletinul AȘM:** 2005–2022, doar română (după litere), cu anul pe fiecare text și raft separat „medicină (articole)”,
  în niciun set până hotărăște Adrian; proba de 30 cu `DELICAT` urmărit (nume de pacienți: trebuie 0).
- **SIFR:** (a) toate volumele online până în 2022 (11–18: 82 de PDF-uri), după politica „versiunea online … CC-BY”, sau
  (b) doar de la anul DOAJ (2020: volumele 16–18, 39 de PDF-uri). Regula centrului din 30 dec 19:26 (4) spune „anul de la
  care revista scrie licența”: pagina nu scrie un an, DOAJ scrie 2020. Recomand **(b)**, mai strict.
- ***Sociologie Românească*:** doar articolele românești cu text, **2004–2022**, și doar dacă centrul socotește valabilă
  licența dată de revistă pe arhivă deși autorii își păstrează drepturile. Recomand: **după anul DOAJ (2020–2022)**, ca la
  SIFR — puțin, dar limpede; arhiva veche doar catalogată.

## 7. *Studia Universitatis Moldaviae* (USM, Chișinău; 4 serii) — recitit 31 dec 2026, ~04:43–05:00 (tura a cincizeci și opta)
Seriile: Științe Sociale (`social.studiamsu.md`), Umanistice (`humanities.`), ale Educației (`educational.`), Reale și ale
Naturii (`natural.`). Catalog 9.18; centrul (30 dec 19:26 p. 4) le pusese **deoparte**: licența doar în DOAJ / pe site, iar pe
un articol din 2015 doar „© Universitatea de Stat din Moldova” (`e25-surse-ro2`, fișa 6). Am găsit ce lipsea pentru anii noi:
**o licență pe fiecare articol, scrisă la data publicării**, nu în PDF, ci în depozitul public unde revista își pune articolele.
- **`robots.txt`** (toate 4): opresc doar `/wp-admin/` și `/imunify-bot-check`. Citit întâi, câte o pagină la 2 s.
- **Pagina „Etica publicării”** (`/publication-etics/`; DOAJ trimite la ea pentru licență; aceeași la toate 4): „Articolele sunt
  licențiate în conformitate cu termenii Licenței Creative Commons Attribution (CC-BY)”, cu formula „… © 2007 by Moldova State
  University is licensed under CC BY 4.0”. Tot acolo: autorii „își păstrează dreptul de autor” și dau revistei „dreptul primei
  publicări”. **Se bate cu** „Pentru autori” (seria Sociale): autorii dau revistei „dreptul de publicare în exclusivitate”.
  „Despre” și subsolul: fără licență („© 2026 Științe Sociale USM”). DOAJ (seria Sociale, prin `doaj.org/api`): CC BY,
  `author_retains: true`, din 2007.
- **PDF-urile:** licență scrisă în **0 din 5** în care am căutat-o (2015 și 2017 doar rezumatele, 2019, 2021, 2022).
- **Zenodo:** din 2020 articolele au în antet un DOI `10.5281/zenodo.…` (7 din 7 PDF-uri 2020–2022 citite, din toate 4 seriile;
  cele 2 din 2019: fără). Pagina publică a înregistrării (citită la 3 articole din seria Sociale, create **9 iun 2020, 1 mar 2021,
  3 nov 2022**) scrie „License: Creative Commons Attribution 4.0 International”, „Published in STUDIA UNIVERSITATIS MOLDAVIAE …”
  și limba („Romanian”; una din cele 3 e „English”). Cine a urcat înregistrarea nu scrie pe pagină.
- **Greșeala mea (de spus cinstit):** am citit **o dată** `zenodo.org/api/records/7277387` în aceeași comandă cu `robots.txt`
  al Zenodo, care oprește `/api` (lasă doar `/api/records/*/files`) și cere `Crawl-delay: 10`. N-am mai folosit `/api`; celelalte
  le-am citit din paginile `/records/<id>` (lăsate), la 10 s. O rețetă ar folosi doar ce lasă `robots.txt` (de recitit atunci).
- **Câte (MĂSURAT pe paginile numerelor, fără copertă / cuprins / rezumat, dublurile „-1” scoase; doar numărate, nimic adus):**
  PDF-uri de articol 2020–2022: Sociale **198**, Umanistice **115**, Educație **205**, Reale **135** = **653**. Cuvinte pe articol
  la cele 9 articole întregi citite: 673–12.966, media ~6.700 (MĂSURAT) → **~3–4,5 mil. de cuvinte** cu tot (SOCOTIT); partea română nemăsurată
  (la `e25-surse-ro`, 34–49 din 39–49 titluri românești pe serie). 2007–2019: ~60 de numere pe serie, fără licență pe articol.
- **Forma:** antetul paginii are diacriticele într-un font vechi („{tiin\e” în loc de „Științe”) → regulă de codare prin
  program; corpul articolului din 2022: ș/ț corecte (primele rânduri văzute). Limba stă pe înregistrarea Zenodo.
- **Delicat:** seria Sociale are drept (legi ale R. Moldova, care se schimbă: anul pe text), politică, jurnalism (punctele 3, 4);
  Educație: copii și elevi în cercetări (punctul 2: nume? — de urmărit la proba de 30).
- **Ce propun: Î92** (`INTREBARI.md`). Nimic adus, nicio rețetă.

## 8. RTSA și *Symbolon* (cele două „de întrebat” ale lui `e25-surse-ro`, licența doar pe DOAJ) — citite 31 dec 2026, 12:36–12:43 (tura a șaizecea)
La tura de la 09:00 paginile nu s-au putut deschide; acum s-au deschis din terminal, la fel ca la §1 (câte o pagină la 2 s).
Fișele DOAJ prin `doaj.org/api/search/journals/issn:…` (`robots.txt` al DOAJ lasă `/api`, oprește doar `/search`, conturile,
`/admin` ș.a.; „ai-train=yes”). Nimic adus în hub; PDF-urile de probă au stat doar în sesiune.

### 8a. *Revista Transilvană de Științe Administrative* (RTSA, `rtsa.ro/rtsa/`, UBB Cluj) → **nu se ia**
- **`robots.txt`:** nu există (pagina „404” a site-ului, care spune că site-ul a fost mutat). Deci nimic oprit de el.
- **DOAJ** (înregistrare din 3 nov 2010, adusă la zi 17 sep 2026): CC BY 4.0, `author_retains: true`, „oa_start 1998”, doar
  română, `license_display: No` (adică articolele nu poartă licența). Trimite pentru licență la **prima pagină a revistei**,
  iar pentru drepturi la `pages/view/pentruautori`.
- **Pe site nu scrie nicăieri o licență:** prima pagină duce la arhivă (54 de numere, 2002–2026); „Despre revistă” are doar
  politica de acces deschis („immediate open access to its content”), fără licență; „Înregistrare manuscrise” — fără drepturi
  sau licență; pagina `pentruautori` dă 404; **subsolul tuturor paginilor: „© AMP”**. Pagina unui articol din 2021: fără licență.
- **PDF-uri citite: 3** (2016, 2021, 2022; 5.706–9.671 de cuvinte, română): licență în **0 din 3**. Au în antet telefonul și
  e-mailul autorului (date personale, punctul 2).
- **Ce iese:** licența stă doar în DOAJ, pe site e „© AMP” → la fel ca regula de la Î91 (DOAJ nu ajunge) și ca 19:26 (4)
  („anul de la care revista scrie licența”: revista nu o scrie deloc) → **`NU-SE-POATE.md`**. Se poate reciti dacă revista
  își pune licența pe site. Nu cere întrebare: e regula deja dată.

### 8b. *Symbolon* (`uartpress.ro/journals/index.php/symbolon/`, UArtPress, Universitatea de Arte din Târgu Mureș) → **Î93**
- **`robots.txt`:** nu există (404 al serverului). DOAJ: în DOAJ abia din **19 ian 2023**; CC BY 4.0; `author_retains: true`;
  „oa_start 2001”; limbile RO, EN, HU, FR; `license_display: No`.
- **Pe site licența e scrisă:** pagina „Open Access Policy, Copyright…”: „Except otherwise noted, the content of the journal
  uses a Creative Commons 4.0 CC BY license”; „Copyright of articles belongs to the authors.” „Guidelines for authors”: autorul
  își păstrează drepturile „under the conditions of open access under the Creative Commons 4.0 CC BY license”.
- **Declarația pe care o semnează autorul** (`public/guide/Symbolon-DeclaratieAutor-ro.pdf`, PDF făcut **18 dec 2020**):
  autorul dă revistei gratuit drepturile de publicare și **„autorizez publicarea articolului meu complet … conform licenței
  de tip Creative Commons 4.0 CC BY”**; tot acolo, acordul ca numele, afilierea și e-mailul să apară în articol.
  → Pentru articolele trimise cu această declarație, licența vine **de la autor**: limpede. Pentru cele mai vechi nu știm ce
  au semnat.
- **Pagina articolului:** la 4 din 5 citite (numere din 2017, 2019, 2020, 2021, 2022) „This work is licensed under a Creative
  Commons Attribution 4.0 International License”, cu legătura; la cea din numărul 2015 doar fraza „CC-BY permits …”, fără
  legătură. **Data „Published” de pe pagină e a urcării pe site, nu a numărului** (numărul din 2015 urcat la 14 oct 2020;
  numerele 2019–2020 urcate în sep–dec 2020). DOI-uri `10.46522/S.` din 2021.
- **PDF-urile:** 5 citite (2015, 2019, 2020, 2021, 2022), 2.014–6.891 de cuvinte (MĂSURAT), cu text și diacritice: licență în
  **0 din 5**; câte un e-mail de autor în fiecare (de scos prin program). Un fișier din 2017 e dat ca pagină HTML, nu PDF.
- **Câte (doar numărate pe paginile numerelor):** 29 de numere online, 2015–2026; **253 de articole 2015–2022** (MĂSURAT); după
  titlu, ~85 românești 2015–2022, din care ~21 în 2021–2022 (SOCOTIT din titluri, aproximativ: titlul poate fi în altă limbă
  decât textul — 1 din 5 la probă). Cu ~4.000 de cuvinte pe articol: ~85.000 de cuvinte în 2021–2022, ~0,35 mil. 2015–2022 (SOCOTIT).
- **Delicat:** puțin (arte, teatru, muzică, presă); un număr din 2022 e despre „cancel culture” (punctul 3, de urmărit la probă).
- **Ce propun: Î93** (`INTREBARI.md`). Nimic adus, nicio rețetă. Raftul ar fi mic și în afara domeniilor C-219: prioritate mică.

## 9. Revistele „trece” și „de întrebat” rămase (R. Moldova, plus cele trei de pe `medichub.ro`) — citite 31 dec 2026, 16:38–16:45 (tura a șaizeci și una)
Cum am citit: ca la §1 (`curl` cu nume de robot cinstit, `robots.txt` întâi, 2 s între pagini; la `medichub.ro` 5 s, cât cere
`Crawl-delay`); fișele DOAJ prin `doaj.org/api`. Probele (2 numere *Dialogica*, 6 articole *Psihologie*, 1 număr *Revista de
Etnologie*) au stat doar în sesiune. Limba: partea cuvintelor românești de legătură („și”, „să”, „în”, „care”…) în tot textul
(română obișnuită ≈ 0,18–0,22; engleză ≈ 0,01). Nimic adus în hub, nicio rețetă.

| revista | `robots.txt` (31 dec) | licența, citită pe site | în PDF | limba (MĂSURAT pe probă) | mărime (SOCOTIT) | ce iese |
|---|---|---|---|---|---|---|
| ***Dialogica*** (`dialogica.usm.md`, USM + AȘM; literatură, studii culturale) | reguli doar pentru doi roboți de căutare; nimic pentru ceilalți | „Licensing”: revista aplică „to all published material” CC BY 4.0, „valid for all articles”; **autorii își păstrează drepturile** și dau revistei dreptul primei publicări; redacția scrie că verifică și textul generat de programe | 0 / 2 numere întregi | română: 0,209 și 0,221 (2020 nr. 2, 2022 nr. 1); diacriticele bune | numere întregi în PDF (140 de pagini, ~60.000 de cuvinte pe număr, MĂSURAT pe 2); 2019–2022 = 13 numere ≈ **0,75 mil.** de cuvinte, cu foile de gardă; DOAJ: 92 de articole 2019–2022 (SCRIS DE SURSĂ) | ca SIFR (licența pusă de revistă, autorii păstrează drepturile) → **Î94**; arhiva *Metaliteratură* (2001–2018) e altă revistă, fără licență scrisă → nu |
| ***Psihologie*** (`key.upsc.md`, UPS „Ion Creangă”) | oprește doar `/wp-admin/` | „Politica de acces deschis”: CC-BY, „autorii acordă permisiunea editorului … să facă uz non-comercial și commercial … Autorii acordă, de asemenea, dreptul de a folosi articolul în mod liber”; „Drepturile de autor”: autorii păstrează drepturile „fără restricții”; subsolul temei: „Copyright. All rights reserved.” | 0 / 6 | română 5 / 6 (0,18–0,21); 1 / 6 engleză | PDF pe articol (din 2022 prin DOI, pe același site); ~4.000 de cuvinte pe articol (MĂSURAT pe 6); DOAJ: 118 articole până în 2022, 107 în 2017–2022 (SCRIS DE SURSĂ) → ~0,4 mil. de cuvinte românești | licența e dată în numele autorilor (ca la *Symbolon*), dar subsolul „All rights reserved” e al temei de site → **Î94**; delicat: sfaturi de psihologie, elevi și copii în cercetări (punctele 2, 3) |
| ***Tyragetia*** (Muzeul Național de Istorie a Moldovei; arheologie, istorie) | **`Disallow: /tyragetia/` și `/docs/`** pentru toți | „Open Access Policy”: CC BY; autorii dau și „oricărei terțe părți” dreptul de a folosi articolul liber, cu numele autorilor — **limpede** | — | — (cuprinsul nr. XVI/2 din 2022: din primele 17 titluri, 4 în rusă) | — | **nu acum**: paginile articolelor (3 citite) dau doar titlul și rezumatul, fără nicio legătură la textul întreg, iar căile de fișiere sunt oprite de `robots.txt` → `NU-SE-POATE.md` („nu se pot aduna”) |
| ***Revista de Etnologie și Culturologie*** (`ethnology.ich.md`) | oprește doar `/wp-admin/` | „autorii își păstrează drepturile”; subsolul: „All rights reserved” și, dedesubt, CC BY 4.0 pe site | **„© Institutul Patrimoniului Cultural, 2021”** (nr. 30), niciun CC | amestec: română 0,095, engleză 0,065, rusă 0,036 (nr. 30) | — | rămâne **deoparte** (centrul, 28 dec 19:26 p. 4); proba de azi întărește hotărârea (© în PDF) |
| ***Agricultural Science*** (`press.utm.md`, UTM) | **nu se poate citi**: pagina „Just a moment…” a paznicului (403) și la `robots.txt` | necitită | — | — | DOAJ: 537 de articole până în 2021 | nu ocolim paznicul → `NU-SE-POATE.md` („nu se pot aduna”), ca *Polis* |
| ***Revista Națională de Drept*** (`revistestiintifice.md`) | site-ul nu răspunde (legătura cade, de două ori) | necitită | — | — | DOAJ: 103 articole | **DE RECITIT** altă dată (nu e refuz, doar căzut azi) |
| ***Farmacist.ro***, ***Psihiatru.ro***, ***ORL.ro*** (`medichub.ro`, editură cu abonamente) | **`Disallow: /upload/`**, `Crawl-delay: 5` | **pe site nu se poate citi**: fișierele de licență trecute în DOAJ stau toate sub `/upload/` (oprit); pagina revistei și pagina unui articol (*Farmacist.ro*, editorialul din 10 dec 2026) nu scriu nicio licență; DOAJ: CC BY, „autorul nu păstrează drepturile” | — | română (articolul citit) | DOAJ: 31 + 21 + 0 articole | licența doar în DOAJ (regula Î91 / 19:26 p. 4, ca RTSA) și în fișiere oprite → `NU-SE-POATE.md`; la *Psihiatru.ro* și *ORL.ro* n-am deschis un articol: același site, aceleași căi |

**Pe scurt:** din cele 9 reviste, două se pot lua dacă centrul socotește bună licența pusă de revistă (*Dialogica*) sau dată în
numele autorilor (*Psihologie*) — împreună ~1,1 mil. de cuvinte românești până în 2022 (SOCOTIT) → **Î94**; *Tyragetia* are cea
mai limpede licență, dar site-ul nu dă textul unui program; restul nu (licență nelimpede sau site oprit). *Revista Națională de
Drept* rămâne de recitit.

## 10. Încă 16 din cele 54 (România și R. Moldova, „de întrebat — nemăsurat” și câteva „probabil puțin în română”) — citite 31 dec 2026, 20:38–21:10 (tura a șaizeci și doua)
Cum am citit: ca la §1 și §9 (`curl` cu nume de robot cinstit, `robots.txt` întâi, 2 s între pagini; fișele DOAJ prin
`doaj.org/api`). Articolele de probă le-a ales programul la întâmplare (`shuf` cu sămânță fixă) din paginile numerelor; au
stat doar în sesiune. Limba: partea cuvintelor românești de legătură (25 de cuvinte: „și”, „să”, „în”, „care”, „de”, „la”…)
în tot textul PDF-ului — română obișnuită ≈ 0,17–0,25 cu lista mea; engleză ≈ 0,01–0,03; „en” = partea cuvintelor englezești
de legătură. **În niciun PDF citit azi (45: 39 de articole și 6 numere întregi) nu scrie o licență CC.** Nimic adus în hub, nicio rețetă.

| revista | `robots.txt` (31 dec) | licența, citită pe site | în PDF | limba (MĂSURAT pe probă) | mărime | ce iese |
|---|---|---|---|---|---|---|
| ***Philologia*** (`philologia.usm.md`, Institutul de Filologie Română, Chișinău; OJS din 2020, arhivă de PDF-uri 2008–2019) | doar `/cache/` | „Politica editorială”: revista „aplică tuturor materialelor pe care le publică” CC BY 4.0; **autorii își păstrează dreptul de autor** și dau revistei dreptul primei publicări; pagina articolului nu scrie licența | 0 / 6 (în PDF din 2015 nici „©”) | română 6 / 6 (0,17–0,21; unul cu multe tabele de atlas dialectal, 0,06) | **132 de articole 2020–2022** (MĂSURAT pe 9 numere) × ~4.000 de cuvinte ≈ **0,5 mil.** (SOCOTIT); 2013–2019 (DOAJ: acces deschis din 2013) nemăsurat | ca *Dialogica* (licența pusă de revistă, autorii păstrează drepturile) → **Î95** |
| ***Limbă, Literatură, Folclor*** (`llf.usm.md`, același institut) | doar `/wp-admin/` | „Politica de licențiere”: **autorii dau „oricărei terțe părți dreptul de a utiliza articolul în mod liber”**; „© 2020 by Institutul … este licențiată CC BY 4.0” — anul scris de revistă: 2020 | 0 / 5 | română 5 / 5 (0,12–0,22; cel mai jos = o bibliografie lungă); diacritice vechi (ş, ţ cu sedilă) la unele | **≥ 70 de articole 2020–2022** (MĂSURAT; nr. 2/2022 nu l-am găsit pe site) × ~3.600 ≈ **0,25 mil.** (SOCOTIT) | **cea mai limpede din tură** (ca *Tyragetia*, dar cu PDF-uri directe) → **Î95** (a) |
| ***Transilvania*** (`revistatransilvania.ro`, Sibiu; 10 numere pe an) | nimic oprit | pagina „About”: „All articles … under the Creative Commons Attribution 4.0”; „Open Access”: **„The authors retain the copyright and full publishing rights”**, „This journal is licensed under” CC BY 4.0; subsolul: „Copyright © 2026 – Revista Transilvania”; nu scrie un an | 0 / 6 | română 5 / 6 (0,21–0,24); 1 în engleză (2020) | 134 de numere 2009–2022 pe site (MĂSURAT); 12–20 de articole pe număr (MĂSURAT pe 6); **PDF doar din ~2016 încoace**: la 2012 și 2014 pagina articolului n-are PDF (2 din 2); 2016–2022 ≈ 70 de numere × ~15 × ~5.500 ≈ **~5 mil.** (SOCOTIT, nesigur ±50 %) | ca *Dialogica* → **Î95**; cea mai mare din tură |
| ***Historia Universitatis Iassiensis*** (`hui.uaic.ro`, UAIC) | `User-agent: *` fără opriri | subsolul: „© 2017 Editura Universității Al. I. Cuza … All content is freely available under … **CC BY-SA 4.0**”; „Policies”: drepturile de autor **rămân la autori** | 0 / 7 | română 7 / 7 (0,20–0,27) | **85 de PDF-uri directe 2010–2022** (MĂSURAT pe 13 numere; la numerele VI–XI puține, poate pe pagini separate) × ~7.000 ≈ **0,6 mil.** (SOCOTIT) | ca *Dialogica*, dar CC BY-SA (aceeași licență mai departe) → **Î95** |
| ***Terra Sebus*** (`cclbsebes.ro`, Muzeul din Sebeș; arheologie, istorie) | doar `/wp-admin/` | „Drepturi de autor”: **autorii dețin drepturile „fără nicio restricție”**; „publicație open-access distribuită în concordanță cu Creative Commons Attribution License” (fără versiune); dedesubt: „site-ul și metadatele … CC BY-SA” | 0 / 6 | română 5 / 6 (0,15–0,23); 1 în engleză (2022) | **477 de PDF-uri 2009–2022** (MĂSURAT pe 14 volume, fără cuprins și lista autorilor) — o parte rezumate, recenzii, ilustrații; nemăsurat în cuvinte | licența fără versiune și două licențe pe aceeași pagină → **Î95**; delicat: nume de oameni în documente vechi (punctul 2, slab) |
| ***Jurnalul Artelor Spectacolului*** (`magazines.ulbsibiu.ro/jas/`, ULBS; teatru) | nu are (404) | pagina e un program în browser; textul ei (citit în fișierul programului): **„Authors … retain the copyright … By publishing in the journal, they agree that their articles are distributed under”** CC BY 4.0 | 0 / 2 numere întregi (doar „©” pe fotografii: „© FITS”, „© Andrei Grigore / Opera Națională”) | română mare parte: 0,18 (2022/1, cu engleză 0,05) și 0,25 (2015/2) | **149 de articole 2009–2022** (MĂSURAT în datele site-ului; lipsesc 2012–2013 și 2016–2018); ~40.000 de cuvinte pe număr (MĂSURAT pe 2) ≈ **0,5 mil.** (SOCOTIT) | autorii „sunt de acord” cu CC BY (mai limpede decât *Dialogica*) → **Î95** (a); fotografiile cu „©” rămân afară (sunt imagini) |
| ***Legea și Viața*** (`reviste.academy.police.md`, Academia „Ștefan cel Mare”; drept) | doar `/cache/` | „Despre”: „Această operă este pusă la dispoziţie sub … CC BY 4.0”; „Dreptul de autor asupra publicaţiei îl are Academia …, iar pentru fiecare articol … autorul”; site-ul academiei: „Toate materialele … CC BY-SA 4.0” | **„© Legea şi viaţa” în 4 / 4 numere** (2018, 2020, 2022), niciun CC | 2022: română 0,21; **2018: rusă 0,12–0,29**, 2020: 0,06 | 71 de numere întregi 2016–2022 (MĂSURAT) | ca *Revista de Etnologie* (© în PDF, licență doar pe site) → **deoparte**; amestec de limbi |
| ***Akademos*** (`akademos.asm.md`, AȘM) | doar `/cache/` (site nou); site vechi fără opriri | site nou: CC BY 4.0 și autorii își păstrează drepturile — **dar numerele 2021–2023 n-au niciun articol pe site** (4 pagini de număr: 0 articole; 2024/1: 56); site vechi (`old.akademos.asm.md`): „© Academia de Ştiinţe a Moldovei … Toate drepturile sunt rezervate” | — | — | până în 2022: nimic sub CC BY pe site | → `NU-SE-POATE.md` (pentru anii ≤ 2022) |
| ***Romanoslavica*** (`romanoslavica.ro`, Asociația Slaviștilor) | `robots.txt` lipsă (404) | prima pagină: „Articolele din acest jurnal sunt licențiate sub licența CC-BY 4.0” — limpede | — | — (slavistică: multe articole în limbi slave, după DOAJ) | — | **fișierele stau pe un serviciu de stocare străin** (legături „drive.google.com/file/…/view”); `robots.txt` al acelui serviciu lasă pagina de vizualizare, dar oprește descărcarea (`Disallow: /` după lista de căi lăsate) → `NU-SE-POATE.md` („nu se pot aduna”), ca *Tyragetia* |
| ***EcoSoEn*** (`ecosoen.ulim.md`, ULIM) | doar `/wp-admin/` | prima pagină: CC BY; dar fișierul „Copyright” al revistei lasă autorului folosirea articolului publicat doar „not for commercial purposes”; **arhiva e la IBN** (`ibn.idsi.md`), al cărui `robots.txt` scrie `ai-train=no` (recitit azi) | — | — | — | amestecat + arhivă oprită pentru antrenare → `NU-SE-POATE.md` |
| ***Problems of the Regional Energetics*** (`journal.ie.asm.md`, Institutul de Energetică) | oprește `/assets/docs/` ș.a., nu `/assets/files/` (PDF-urile) | „Despre jurnal”: CC BY, „licensed under … CC BY 4.0”; „© Editor Institutul de Energetica 2005” | „© <autorii>” în 4 / 4 | **română 0 / 4** (engleză 2, rusă 2) | — | nu pentru raftul românesc; poate mai târziu la engleză (energetică), nu acum |
| ***Analele Univ. „Constantin Brâncuși”, Litere și Științe Sociale*** (`alss.utgjiu.ro`) | doar `/wp-admin/` | subsolul: „This work is licensed under … CC BY 4.0”; **revista ține drepturile** („do not allow the author(s) to hold the copyright”) — limpede, ca la Buletinul AȘM | 0 / 5 | **română 0 / 5** (engleză 5 / 5, 2014 și 2022) | 11 articole în 1/2022 (MĂSURAT) | licență bună, dar engleză → nu pentru raftul românesc; de ținut minte la engleză (științe sociale) |
| ***Anuarul Arhivei de Folclor*** (`anuar.iafar.ro`, Academia Română, Cluj) | `Allow: /`, `ai-train=yes` | (în fișierul programului paginii) CC BY 4.0, autorii păstrează drepturile; **„Pentru articolele din arhiva istorică, regimul … este clarificat separat la nivel de colecție”** (nelămurit); DOAJ: din 2022 | — | — | până în 2022: un singur an | mic; arhiva veche nelămurită → **Î95** (doar de știut), nu acum |
| ***Banatica*** (`banatica.ro`, Muzeul din Reșița) | oprește doar căi de administrare | „Copyright și licență”: „revista **face referire** la CC BY 4.0”; „Banatica © 2026 … is licensed under CC BY 4.0”; DOAJ: acces deschis din **2024** | — | — | ≤ 2022: nimic după regula anului | → `NU-SE-POATE.md` (anii ≤ 2022) |
| ***Biserica Ortodoxă Română*** (`revistabor.ro`) | răspuns fără reguli | pe paginile de reguli: CC BY 4.0, cu „© 2023 by <doi redactori> is licensed under …”; DOAJ: din 2021 | — | — | — | religie (punctul 3): raftul „religie” e al lui Adrian (Î89) → **nu acum**, doar catalogat |
| ***Litua*** (`litua.ro`) | doar `/wp-admin/` | **site „în construcție”** azi (nicio pagină) | — | — | — | **DE RECITIT** altă dată |

**Pe scurt:** din cele 16, **șase au text românesc bun și licență CC pe site** — *Limbă, Literatură, Folclor* și *Jurnalul
Artelor Spectacolului* (licența dată sau primită de la autori, cele mai limpezi), *Philologia*, *Transilvania*, *Historia
Universitatis Iassiensis*, *Terra Sebus* (licența pusă de revistă, autorii păstrează drepturile, ca *Dialogica*); împreună
**~2 mil. de cuvinte românești până în 2022 fără *Transilvania*, ~7 mil. cu ea** (SOCOTIT) → **Î95**. *Legea și Viața* deoparte
(© în PDF); *Akademos*, *Romanoslavica*, *EcoSoEn*, *Banatica* → `NU-SE-POATE.md`; *Analele „Brâncuși”* și *Energetica* nu sunt
în română; *BOR* e religie; *Litua* de recitit. **Rămân din cele 54, necitite:** *Journal of Humanistic and Social Studies*,
*Diversitate și Identitate Culturală*, *Informatică economică*, *Amfiteatru Economic*, *Metacritic Journal*, *Romanian Journal of
Applied Psychology*, *Arta Medica*, *Economica* (toate „probabil puțin în română”), plus *One Health*, *Journal of Social
Sciences*, *Supremația Dreptului*, *Moldoscopie* (site-uri care nu se deschideau pe 28 dec) și *Revista Națională de Drept*.

## 11. Ultimele 13 din cele 54 și *Litua* — citite 1 ian 2027, 00:35–00:58 (tura a șaizeci și treia)
Cum am citit: ca la §1, §9 și §10 (`curl` cu nume de robot cinstit, `robots.txt` întâi, 2 s între pagini; 10 s la *One Health*
și 5 s la `reference-global.com`, cât cer `Crawl-delay`); fișele DOAJ prin `doaj.org/api`. Articolele de probă le-a ales
programul la întâmplare (`shuf` cu sămânță fixă); au stat doar în sesiune. Limba: ca la §10 (partea cuvintelor românești de
legătură; la textele franceze lista românească urcă singură la ~0,05, din „de”, „la”, „un”). **În niciun PDF citit azi (51:
45 de articole și 6 numere întregi) nu scrie o licență CC.** Nimic adus în hub, nicio rețetă.

| revista | `robots.txt` (1 ian) | licența, citită pe site | în PDF | limba (MĂSURAT pe probă) | mărime | ce iese |
|---|---|---|---|---|---|---|
| ***Arta Medica*** (`artamedica.md`, USMF / Asociația chirurgilor, Chișinău) | doar `/cache/` | „Drepturi de autor și licențiere”: autorii păstrează drepturile; articolele până la 31 dec 2026 „rămân sub licența” CC BY-SA 4.0, „nu se modifică retroactiv”; **pe pagina fiecărui articol** (3 citite: 2020, 2021, 2022): „Copyright (c) <anul> Arta Medica … licențiată în temeiul” CC BY-SA 4.0. Din 2027: doar engleză și CC BY 4.0 (de știut: redacția traduce manuscrisele rămase din 2026 — nu ne privește, tăietura e 2022) | 0 / 8 | **română 8 / 8** (0,17–0,23) — nu „puțin în română”, cum arătau titlurile din DOAJ | **146 de articole 2020–2022** (MĂSURAT pe 12 numere) × ~4.000 ≈ **0,6 mil.** (SOCOTIT); 2016–2019: numere întregi în PDF, cu licența doar în subsolul general al site-ului | licența scrisă pe articol, cu anul publicării (≥ 2020) → **Î96** (a); delicat: medicină, protocoale clinice, cazuri (punctele 3, 4) |
| ***Informatică economică*** (`revistaie.ase.ro`, ASE București) | nu are (404) | subsolul fiecărei pagini: „This work is licensed under” CC BY 4.0; „Guide for authors”: declarația autorilor „grants all copyrights for the paper” revistei (aceeași frază și într-un PDF din 2009) — **revista ține drepturile**, ca la Buletinul AȘM | 0 / 18 | **română 8 / 8 până în 2006** (0,17–0,26); **engleză 10 / 10 din 2007** (două sunt aceeași foaie de prezentare) | **855 de PDF-uri 1997–2006** (MĂSURAT pe 40 de pagini de număr) × ~2.000 ≈ **1,7 mil.** (SOCOTIT); din 2007 engleză | licența pusă de revista care ține drepturile, dar pe o arhivă din 1997 (nu știm ce au cedat autorii atunci) → **Î96** (b), odată cu Î91; în probă: **„teste grilă pentru examenul de licență” (1999)** — întrebări de examen, de scos prin regulă |
| ***Journal of Humanistic and Social Studies*** (`jhss.ro`, Univ. „Aurel Vlaicu” Arad) | nu are (404) | prima pagină: „This work is licensed under” CC BY 4.0; „Author's guidelines”: autorii semnează „Transfer of Copyright” către editura universității — **editura ține drepturile** | 0 / 3 numere întregi | amestec: partea românească ~0,7 în 2010, ~0,4 în 2015, ~0,3 în 2019 (SOCOTIT din raportul „ro / en”); restul engleză, franceză | 26 de numere 2010–2022 (MĂSURAT), ~60.000 de cuvinte pe număr (MĂSURAT pe 3) → **~0,6 mil.** românești (SOCOTIT, nesigur ±50 %) | licență limpede (editura ține drepturile), dar numere întregi cu limbi amestecate: rețeta ar trebui să taie pe articole și să păstreze doar româna → **Î96** (c) |
| ***One Health & Risk Management*** (`journal.ohrm.bba.md`, Chișinău) | `/cache/` ș.a.; `Crawl-delay: 10` | „Copyright”: drepturile „owned and maintained by the author without restrictions”; „Creative License”: toate articolele sub CC BY 4.0 | 0 / 13 | **română 4 / 13** (două din ele note aniversare de 1–2 pagini, despre oameni); engleză 9 / 13 | 108 articole 2020–2022 + 94 de fișiere în suplimentul de conferință 2S/2021 (MĂSURAT); româna ~0,05 mil. (SOCOTIT) | licență ca *Dialogica*, dar mai ales engleză → **nu pentru raftul românesc**; de ținut minte la engleză (sănătate publică) |
| ***Metacritic Journal for Comparative Studies and Theory*** (`metacriticjournal.com`, Univ. București) | nu are (404); la 00:36 o pagină „One moment, please…”, la 00:56 site-ul normal (aceeași cerere, n-am ocolit nimic) | prima pagină: CC BY 4.0; „Copyright Statement”: autorul „still retains copyright” și dă revistei dreptul de publicare | 0 / 4 („© Author” la un capitol retipărit) | **engleză 4 / 4** | 2015–2022: 16 numere | nu în română → nu |
| ***Diversitate și Identitate Culturală în Europa*** (`diversite.eu`, DICE) | `User-agent: *` `Allow: /` (dar harta site-ului scrisă acolo duce la o pagină străină de revistă — semn de site stricat) | „About”: autorii păstrează drepturile; revista publică „under the terms of the Creative Commons Attribution” (fără versiune) | 0 / 3 numere întregi | **franceză și engleză**; româna puțină (fr 0,08–0,09; partea „ro” 0,05–0,06 vine din cuvintele comune cu franceza) | 2018–2022: 9 numere online (MĂSURAT) | nu în română → nu |
| ***Romanian Journal of Applied Psychology*** (RJAP; Timișoara) | `reference-global.com`: `Crawl-delay: 5`, paginile revistei lăsate | pe `reference-global.com` (doar volumele 26–28, **2024–2026**): CC BY 4.0, autorii păstrează drepturile; arhiva veche (`rjap.psihologietm.ro`, 2009–2023): **nicio licență pe pagini**, iar în PDF „Copyright 2011 @ West University of Timisoara Publishing” | 0 / 2 | 2011 română, 2022 engleză (2 PDF-uri; al treilea, 2016, fără legătură bună) | — | ≤ 2022 fără licență CC → `NU-SE-POATE.md` |
| ***Economica*** (`ase.md/revista-economica/`, ASEM Chișinău) | `/wp-admin/` | pagina revistei: „Open Access Policy: 2012 Creative Commons Attribution License”; dar „Publishing Policy” (PDF-ul revistei): „use of the texts … is possible only with the consent of the author” și, la sfârșit, legătura la **CC BY-NC 4.0**; politica instituției: „not be used to gain profit” | — | — | DOAJ: 249 de articole | licență amestecată (BY / BY-NC / „doar cu acordul autorului”) → `NU-SE-POATE.md` |
| ***Journal of Social Sciences*** (`jss.utm.md`, UTM) | **nu se poate citi**: „Just a moment…” (403), de două ori (00:35, 00:56) | necitită | — | — | DOAJ: 164 | ca *Agricultural Science* (același paznic) → `NU-SE-POATE.md` |
| ***Amfiteatru Economic*** (`amfiteatrueconomic.ro`, ASE București) | citit la 00:35: oprește doar căi de administrare | **necitită**: paginile nu mai răspund (3 încercări, până la 60 s; `http` dă 503) | — | — | DOAJ: 714 articole ≤ 2021 | **DE RECITIT** (site căzut azi, nu refuz) → **recitit 1 ian 08:35, §12** |
| ***Revista Națională de Drept***, ***Moldoscopie***, ***Supremația Dreptului*** (`revistestiintifice.md`, USM) | **nu se poate citi**: gazda nu răspunde (a treia zi: 28 dec, 31 dec, 1 ian; ieșirea spre internet spune „connect_unreachable”) | necitită (DOAJ: CC BY, autorul păstrează drepturile; limbi RO, EN, RU, FR) | — | — | DOAJ: 103 + ? + 29 | → `NU-SE-POATE.md` („nu se pot aduna, deocamdată”); arhivele lor stau și la IBN, care scrie `ai-train=no` (§10, *EcoSoEn*) |
| ***Litua*** (`litua.ro`, Univ. Pitești) | `/wp-admin/` | **„Regret, lucrăm la site”** — a doua oară (31 dec, 1 ian) | — | — | — | → `NU-SE-POATE.md` („deocamdată”) |

**Pe scurt:** cu tura asta **toate cele 54 sunt citite**. Din cele 14 de azi, trei aduc română: ***Arta Medica*** (2020–2022,
~0,6 mil., licența CC BY-SA scrisă pe fiecare articol, cu anul — cea mai limpede), ***Informatică economică*** (1997–2006,
~1,7 mil., revista ține drepturile, dar arhiva e veche) și ***JHSS*** (~0,6 mil. românești în numere cu limbi amestecate)
→ **Î96**. *One Health*, *Metacritic*, *DICE* sunt mai ales în engleză sau franceză; *Economica* (licență amestecată), *RJAP*
(≤ 2022 fără CC), *Journal of Social Sciences* (paznic), cele trei de pe `revistestiintifice.md` (gazda căzută a treia zi) și
*Litua* (în construcție) → `NU-SE-POATE.md`. *Amfiteatru Economic* rămâne DE RECITIT (site căzut azi).

## 12. *Amfiteatru Economic* (ASE București) — recitit 1 ian 2027, 08:35–09:10 (tura a șaizeci și cincea)
Cum am citit: ca la §11 (`curl` și un martor Python cu nume de robot cinstit, `robots.txt` întâi, 2–3 s între pagini; fișa
DOAJ prin `doaj.org/api`). Site-ul a răspuns azi, dar încet (o pagină a depășit 60 s la prima încercare; a doua, după 10 s, a
mers). Articolele de probă le-a ales programul (`shuf` cu sămânță fixă): 7 numere din cele 76 ≤ 2022, câte un articol din
fiecare (fără cuprins, redacție, „vă recomandă”), plus unul din 2005 și cel din 2022/59 citit întâi = **8 PDF-uri**. Au stat
doar în sesiune. Nimic adus în hub, nicio rețetă.
- **`robots.txt`** (08:35): oprește doar `/TempPrimite/`, `/Administrare/`, `/bin/`, `/aspnet_client/`.
- **Licența, citită pe site:** subsolul fiecărei pagini: „Această operă este pusă la dispoziţie sub Licenţa Creative Commons
  Atribuire 4.0”; „Acces deschis”: autorii „păstrează drepturile de autor asupra operei lor, sub o licență de tipul” CC BY 4.0;
  „Etica publicării” §2: revista lasă autorilor drepturile, „acordând o licență de publicare” CC BY 4.0, care „se aplică pentru
  versiunile PDF ale articolelor publicate, în limba română și în limba engleză”. Nu scrie un an de la care. DOAJ: CC BY,
  „author_retains”, acces deschis din **2010**, licența „Embed” (în articol) — dar **0 / 8 PDF-uri ≤ 2022 o scriu**.
- **Forma:** 92 de numere 1999–2026, **76 ≤ 2022** (MĂSURAT în arhivă). **1999–2004: fără PDF pe articol** (2000/4, 2001/5,
  2004/14 citite; butonul „Descarcă întreaga revistă” de la 2000/4 a întors pagina, nu un fișier) → nu se pot aduna.
  **2005–2022: 61 de numere cu PDF pe articol**; 16–34 de articole pe număr, media 22 pe 9 numere (MĂSURAT) → **~1.350**
  (SOCOTIT). PDF-ul nu are adresă: se cere prin formularul paginii (același „clic” ca în navigator), câte unul pe rând.
- **Limba și cine a scris** (Ghidul autorilor: autorii români scriu articolul **în română și în engleză**, străinii doar în
  engleză, echipele mixte în amândouă; Etica: „instrumentele GenAI” îngăduite „într-un mod limitat” la exprimare — politica de
  azi, fără dată):

| an | autorii (afilierea din PDF) | ce e în PDF-ul „Articol” | partea RO | cuvinte | licență în PDF | e-mail |
|---|---|---|---|---|---|---|
| 2005 | 1, ASE | articol întreg, **două coloane RO / EN alăturate** | 0,20 | 1.294 | nu | 1 |
| 2009 | 4, București | articol întreg | 0,24 | 3.778 | nu | 4 |
| 2010 | 2, ASE | articol întreg | 0,23 | 4.367 | nu | 1 |
| 2012 | 2, ASE | articol întreg | 0,22 | 3.420 | nu | 1 |
| 2017 | 4, un coautor din Franța | articol întreg | 0,26 | 5.823 | nu | 1 |
| 2018 | 3, toți din Cehia | **doar o pagină: rezumatul în română** (traducător nescris) | 0,22 | 318 | nu | 1 |
| 2019 | 4, un coautor din Franța | articol întreg | 0,27 | 7.421 | nu | 1 |
| 2022 | 4, un coautor din Ungaria | articol întreg | 0,21 | 7.896 | nu | 1 |

  (partea RO și cuvintele: MĂSURAT pe stratul de text; toate 8 au text, niciuna scanare.)
- **Citit de mine, pe bucăți din 4 articole:** română de studiu economic, curată; resturi de program: antetul „Vol XII • Nr. 28 •
  Iunie 2010” și „AE” pe fiecare pagină, note de subsol rupte în text, rânduri rupte cu cratimă (0–7 pe articol), „cã” în loc
  de „că” (codare veche), sedila (ş, ţ) în 2005–2012 și virgula din 2017. Nicio bănuială de text de model (≤ 2022).
- **Pe scurt:** licență CC BY 4.0 scrisă de revistă pentru PDF-urile românești și englezești, **autorii își păstrează
  drepturile** (ca *Dialogica*, §9), niciodată în PDF; cea mai mare revistă citită: **~3 mil. de cuvinte românești 2005–2022 din
  articolele cu autori doar din România, ~5 mil. cu echipele mixte** (SOCOTIT din 8 articole, ±50 %). Rezumatele autorilor
  străini sunt traduceri fără traducător scris → afară după hotărârea „e25-p 3” (`HOTARARI.md`), prin regulă (PDF de 1–2 pagini
  cu afiliere doar din străinătate). Întrebarea: **Î97**.
