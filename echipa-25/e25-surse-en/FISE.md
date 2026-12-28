# FIȘE — surse de text în engleză pentru Kronos de 24 de straturi (`e25-surse-en`, comanda C-216)

Scris de sesiunea `e25-surse-en`, 28 dec 2026, de la 18:07. **Nimic adus:** am citit doar pagini, `robots.txt`, fișe de
catalog și mărimi. **MĂSURAT** = numărat de un program (aici: mărimi și sume luate din fișele serverului);
**SCRIS DE SURSĂ** = cifra o dă sursa; **SOCOTIT** = făcut de mine, grosier. Fiecare pagină de mai jos am deschis-o eu
azi, din terminal (adresa e lângă ea); ce n-am putut deschide scrie **DE RECITIT** și nu intră în niciun verdict „trece”.
Verdictul e doar despre licență, reguli de site și mărime: **niciun raft nu e „gata” fără proba de 30 și sumele
Laboratorului** (regulile bibliotecii). Numerele din paranteze (3.2, 12.1 …) sunt rândurile din `biblioteca/CATALOG.md`.

Cuprins: Fișa 2 (Wikimedia în engleză, copii din 2021) · Fișa 5 (Project Gutenberg, ce a rămas) · Fișa 1 (guvernul
federal al SUA) · Fișa 4 (PubMed Central și arXiv) · Fișa 3 (cărți și manuale deschise) · tabelele de la sfârșit.

---

## Fișa 2 — Wikimedia în engleză: copiile din 20 decembrie 2021 (3.2, 2.5 / 4.5, 6.2, 2.4, 7.1, 12.1)

**Ce e.** Arhivele lunare ale celor șase proiecte în engleză, în forma „pages-articles” (articolele și paginile
proiectului, fără discuții și fără istoric). Catalogul bibliotecii are copiile din 1 dec 2026; sarcina cere o copie
**dinainte de 2022**, ca să nu prindem text făcut de modele.

**Unde e copia veche.** Serverul Wikimedia ține doar ultimele luni. Copiile vechi sunt la **Internet Archive**, în
colecția `wikimediadownloads`: câte un „item” pe proiect și pe dată, de exemplu `archive.org/details/simplewiki-20211220`
(urcate de un voluntar al oglinzii, între 28 dec 2021 și 4 ian 2022 — data scrisă în fișa fiecărui item). Wikimedia
însăși o numește oglindă: pagina `dumps.wikimedia.org/mirrors.html` (citită azi) scrie că Internet Archive ține o oglindă
a arhivelor, **neîntreținută din 29 nov 2023** — pentru copia din 2021 nu contează. Am căutat itemii din 2021–2022 prin
căutarea Internet Archive: există câte două copii pe lună (1 și 20) din ian 2021 până în apr–mai 2022, la toate șase.
**Am ales 20 dec 2021**: ultima rulare întreagă din 2021 (cele din ziua de 20 nu au istoricul, deci itemul e mai mic).

**Suma, verificată.** Fiecare item are înăuntru fișierul `dumpstatus.json` scris de serverul Wikimedia la rulare, cu
mărimea și SHA-1 ale fiecărei arhive. Le-am comparat cu mărimea și SHA-1 socotite de Internet Archive pentru fișierul
pe care îl ține: **la fel la toate cele 12 arhive** (și la cele 61 de bucăți „multistream” ale Wikipediei EN) — MĂSURAT.
Adică fișierul de la Internet Archive e cel scos de Wikimedia, nu o prelucrare a altcuiva.

| # | proiectul | itemul (`archive.org/details/…`) | `pages-articles.xml.bz2`, octeți (MĂSURAT) | SHA-1 (din `dumpstatus.json` = cea a IA) | cuvinte (SOCOTIT) | sub 1 GB? |
|---|---|---|---|---|---|---|
| 3.2 | Simple English Wikipedia | `simplewiki-20211220` | **212.455.104** | `edfea30ec0b58993da550ec5ab19f87bc486b9f3` | ~42 mil. (32–53) | **da** |
| 2.5 / 4.5 | Wikibooks EN | `enwikibooks-20211220` | **180.832.038** | `54377cf1b3fe9c7ef92bf432e2f9f00e50e8e296` | ~36 mil. (27–45) | **da** |
| 6.2 | Wikiversity EN | `enwikiversity-20211220` | **105.645.292** | `ac3a75d026ffc3b41b6bfc17c2ca5b85eef13a7d` | ~21 mil. (16–26) | **da** |
| 2.4 | Wikivoyage EN | `enwikivoyage-20211220` | **107.056.265** | `5a64d1bfb80066820992f75576eafdae7f376878` | ~21 mil. (16–27) | **da** |
| 7.1 | Wikisource EN | `enwikisource-20211220` | **2.843.831.812** | `830b9524987573d5bd482d838d696f09f0b4738a` | ~570 mil. (430–710), **vezi riscul 3** | nu (2,84 GB) |
| 12.1 | Wikipedia EN | `enwiki-20211220` | **19.309.712.308** | `b2cf905646034594f2ace0381b8a0365bb3365fd` | ~3,9 mld. (2,9–4,8) | nu (19,3 GB) |

Numele fișierului: `<proiect>-20211220-pages-articles.xml.bz2`, la `archive.org/download/<item>/<fișier>`. Cele patru
mici împreună: **605.988.699 o. (0,61 GB)**. Toate șase: **22.759.532.819 o. (22,8 GB)** — încape în cei 40 GB îngăduiți de
Adrian la 18:06 (`DECIZII.md`). Wikipedia EN există și în 61 de bucăți „multistream” de 25–552 MB (20.353.177.114 o. cu
totul), dacă Laboratorul vrea să o aducă pe bucăți, cu suma fiecăreia.

**Cum am socotit cuvintele.** Nu am desfăcut nimic. Am luat raportul măsurat de bibliotecă pe Wikipedia RO (arhiva de
796.568.860 o. → 1,12 GB de text curat, `CATALOG.md` 3.1), adică ~1,4 octeți de text la un octet de arhivă, și ~6–7 octeți
pe cuvânt englezesc cu spațiul lui: **~0,2 cuvinte pe octet de arhivă**, cu plaja 0,15–0,25. E grosier: fiecare proiect
are altă parte de șabloane, tabele și pagini tehnice. Cifra adevărată o dă `pachet_kronos` după aducere.

**Licența (pagina citită: `dumps.wikimedia.org/legal.html`, azi).** Textul e sub GFDL și Creative Commons
Atribuire–Distribuire în condiții identice; pagina de azi scrie versiunea 4.0. **Copia din 2021 e de dinaintea trecerii
la 4.0:** fișa fiecărui item de la Internet Archive scrie **CC BY-SA 3.0** — atribuirea din `ATRIBUIRI.md` trebuie să
spună 3.0 pentru aceste copii (plus GFDL). Ce cere: numele sursei („contribuitorii Wikipedia / Wikibooks … în engleză”,
cu adresa) și aceeași licență mai departe. Aceeași pagină avertizează că unele texte sunt puse prin „fair use”.

**`robots.txt` și regulile.** `dumps.wikimedia.org`: fără `robots.txt` (404); cere User-Agent și cel mult 3 conexiuni —
dar copia veche nu se ia de acolo. `archive.org/robots.txt` (citit azi): pentru toți roboții oprește doar `/control/` și
`/report/`; niciun semn despre antrenare. **Condițiile de folosire ale Internet Archive: DE RECITIT** — pagina
`archive.org/about/terms.php` se încarcă doar cu JavaScript și n-am putut-o citi (nici prin unealta de citire). De aceea
verdictul de mai jos e „de întrebat”, nu „trece”.

**Forma.** XML comprimat bz2, aceeași ca la arhivele de azi: se citește cu `pachet_kronos` (`bz2`, `xml_wiki`,
`wikitext`), fără program nou.

**Riscuri.**
1. **Condițiile Internet Archive necitite** (mai sus). Licența textului îngăduie oricui să-l dea mai departe, iar suma
   arată că e fișierul Wikimedia; rămâne de citit doar dacă site-ul pune vreo condiție pe descărcarea în masă.
2. **„Fair use”** (scris pe pagina de licență): la Wikibooks și Wikiversity pot fi citate lungi din cărți cu drepturi —
   de prins la proba de 30.
3. **Wikisource EN:** arhiva are și spațiul „Page:” (pagini de carte transcrise una câte una, unele necorectate, text
   scos de programe de citit literele) care se repetă în textele întregi — cuvintele unice sunt mai puține decât cifra
   socotită, poate la jumătate (SOCOTIT, neverificat). Regula celor 70 de ani pentru autor **și** traducător se aplică
   text cu text, ca la Wikisource RO; multe opere sunt libere în SUA, dar nu și la noi.
4. **Wikiversity:** calitate inegală (lecții neterminate, pagini de curs ale studenților, cu nume) — proba hotărăște.
5. **Wikipedia EN:** articole făcute de roboți din tabele (localități, specii), biografii ale oamenilor în viață
   (regula bibliotecii pentru date despre oameni), articole despre politică și religie (semnul `DELICAT`).
6. **Simple English Wikipedia** se suprapune ca subiecte cu Wikipedia EN, dar textul e altul (scris din nou, simplu).

**Verdictul.**
- **3.2, 2.5, 6.2, 2.4 (cele patru mici, 0,61 GB): trec la licență și la sumă; „de întrebat” doar pentru condițiile
  Internet Archive** (de citit de centru sau de pe TUF, o pagină). Dacă pagina nu pune piedici: pot porni azi.
- **7.1 Wikisource EN (2,84 GB) și 12.1 Wikipedia EN (19,3 GB): la fel**, plus riscurile 3 și 5; sunt peste 1 GB →
  intră în tabelul de la sfârșit cu cifra. Se pot aduce și pune deoparte nedesfăcute (hotărârea de la 18:06).
- **De întrebat centrul (tăietura):** sarcina mea spune „dinainte de 2022”; biblioteca a tăiat până acum la 31 dec 2022.
  Am mers pe cea mai strictă (20 dec 2021). Cu tăietura bibliotecii s-ar putea lua și 20 apr 2022 (ultima copie de la
  Internet Archive, cu ~1–3 % mai mare) — câștig mic, nu recomand.

---

## Fișa 5 — Project Gutenberg în engleză: ce a rămas neluat (1.7, 9.6, 11.2; `biblioteca/rafturi/gutenberg-en.md`)

**Ce e.** Cărți vechi în engleză, transcrise de voluntari. Biblioteca a pus deja pe rafturi 36.096 de cărți care trec
regula celor 70 de ani (toți oamenii cărții morți până în 1955) și sunt puse pe site până la 31 dec 2022.
**Luate până azi:** treptele 6 + 7 („gata”, 1.287 de cărți, 83.384.904 cuvinte MĂSURAT pe TUF), cele 36 de cărți de
rațiune (2,6 mil.), Boole și Rouse Ball; **în lucru:** felia „literatură pentru copii” (3.133 de cărți, ~130 mil. SOCOTIT).

**Numărătoarea, refăcută de mine azi (MĂSURAT).** Am adus doar catalogul (`gutenberg.org/cache/epub/feeds/pg_catalog.csv`,
21.303.820 o., SHA-256 `585d9527f0e569be…` — același fișier ca în fișa bibliotecii din 25 dec) și am rulat programul
bibliotecii `retete/gutenberg-en/rafturi_en.py` cu `potrivire/gutenberg_en.tsv`: **36.096 de cărți, aceleași cifre pe
fiecare raft**. Treptele 3, 9, 10, 2 le-am împărțit eu după prima clasă de bibliotecă din catalog.

**Licența și regulile (citite azi).** `gutenberg.org/policy/robot_access.html`: site-ul e doar pentru oameni; programele
au voie doar prin oglindă (`rsync`), prin adresa `robot/harvest` cu `wget -w 2`, și la catalog. `gutenberg.org/help/
mirroring.html`: recomandă `rsync` de la `rsync.ibiblio.org::gutenberg` sau `gutenberg.pglaf.org::gutenberg`, cu
`--exclude` pentru ce nu vrei. `gutenberg.org/robots.txt` răspunde (200); biblioteca l-a citit: oprește doar căutarea.
Licența textelor (domeniu public în SUA; se scot trimiterile la marca lor) e citită de bibliotecă în fișiere (5.7).

**Feliile neluate.** Cuvintele sunt SOCOTITE din mediile bibliotecii pe **carte din listă** (nu toate cărțile din listă
intră): literatură ~71.000 (proba de 36), restul treptei 11 ~48.000 (aceeași probă), celelalte trepte ~58.000 (media
MĂSURATĂ la treptele 6 + 7: 83.384.904 / 1.429). Poezia și teatrul au cărți mai scurte → cifra lor e un capăt de sus.
Octeții: ~6,5 octeți de fișier pe cuvânt păstrat (probele bibliotecii: 5,97 la copii, 7,03 la științe).

| felia (raftul din manifest) | cărți (MĂSURAT) | cuvinte (SOCOTIT) | mărimea (SOCOTIT) | sub 1 GB? | de știut |
|---|---|---|---|---|---|
| `t11-literatura-proza` (romane, povestiri) | 9.862 | ~700 mil. | ~4,6 GB | **nu** | se poate tăia în felii după anul morții autorului sau după numărul cărții |
| `t3` lumea: istorie universală (clasa D) 3.846, istoria SUA (E) 1.426, istorie locală a Americilor (F) 952, geografie și călătorii (G) 377, științe ajutătoare ale istoriei (C) 225, lucrări generale (A) 190 | 7.016 | ~410 mil. | ~2,7 GB | **nu** întreagă; **da** pe clase (D ~1,5 GB nu; E, F, G, C, A fiecare da) | istorie scrisă înainte de 1956: judecăți ale vremii despre popoare și colonii (semnul `DELICAT`, anul pe carte) |
| `t11-literatura-alte` (eseuri, scrisori, critică) | 1.919 | ~136 mil. | ~0,9 GB | la limită (da, dacă se ia în două) | |
| `t11-religie-teologie` | 1.840 | ~88 mil. | ~0,6 GB | da | **Î43 (c)** a bibliotecii: religia cere hotărâre |
| `t9` societate: psihologie veche (BF) 221, asistență socială și crimă (HV) 207, familie (HQ) 166, școală (LB) 82, economie (HB–HF) ~244, politică și drept (J, K) ~200, restul | 1.602 | ~93 mil. | ~0,6 GB | da | drept și economie depășite: anul pe carte; politică = `DELICAT` |
| `t11-literatura-poezie` | 1.483 | până la ~105 mil. | până la ~0,7 GB | da | |
| `t11-literatura-tradusa` (proză 808, alte 238, poezie 136, teatru 106) | 1.288 | ~91 mil. | ~0,6 GB | da | traducătorul scris în catalog și mort până în 1955 (regula e deja în program) |
| `t10` meserii: grădină și fermă (S) ≥ 330, medicină veche (R) ≥ 254, tehnică (T) ≥ 121, armată (U) ≥ 104, restul | 1.148 | ~67 mil. | ~0,45 GB | da | **medicina veche poate face rău** (punctul 4 al bibliotecii): felia R cere hotărâre |
| `t11-jocuri-umor` | 788 | ~38 mil. | ~0,25 GB | da | reviste de umor din anii '20 (Î43 d) |
| `t11-literatura-teatru` | 729 | până la ~52 mil. | până la ~0,35 GB | da | dialog scris de oameni — bun pentru conversație |
| `t11-arta-arhitectura` | 667 | ~32 mil. | ~0,2 GB | da | multe trimiteri la planșe (regula G17 le scoate) |
| `t11-filosofi-clasici` | 436 | ~21 mil. | ~0,14 GB | da | |
| `t11-muzica` | 249 | ~12 mil. | ~0,08 GB | da | |
| `t2` viața de zi cu zi: gătit (TX) 153, lucru de mână (TT) 35 | 188 | ~11 mil. | ~0,07 GB | da | rețete și pași — bun pentru „pas cu pas” |
| `t11-povesti-folclor` | 135 | ~6,5 mil. | ~0,04 GB | da | |
| `t4` matematică (QA) | 64 | ~3,7 mil. | ~0,02 GB | da | multe au formule doar în TeX (ca Boole) |
| `t11-lingvistica` | 46 | ~2,2 mil. | ~0,01 GB | da | |
| **împreună, neluat** | **29.460** | **~1,87 mld.** | **~12 GB** | | |

În afara tabelului: 610 reviste vechi puse deoparte, 190 fără raft (cărți despre cărți), 316 cu semn (rase, sex; Î43),
919 scoase, 37 de cărți de la treptele 6 + 7 fără text simplu (TeX / PDF), `t5` 21 (aproape toate luate la 5.7).

**Cât ne trebuie față de cât e.** Ne lipsesc ~150–200 de milioane de cuvinte. **Câteva felii sub 1 GB, fără subiecte
grele, le acoperă de două ori:** `t9` + `t10` fără medicină (R) + `t2` + `t4` + `t11-literatura-teatru` + `t11-literatura-alte`
≈ 93 + 52 + 11 + 3,7 + 52 + 136 ≈ **~350 mil.** (SOCOTIT) — sau doar `t11-literatura-alte` + teatrul + poezia (~290 mil.).

**Riscuri.**
1. **Viteza:** Laboratorul a măsurat ~3,4 cărți pe minut cu o cerere la 2 secunde → 1.000 de cărți ≈ 5 ore; proza
   (9.862) ≈ 48 de ore. Pagina lor recomandă `rsync` de la oglindă pentru aduceri mari — de încercat de Laborator
   (rețeta de azi folosește cereri una câte una).
2. **Semnele de ură din text** pe care catalogul nu le vede (regula G18 a bibliotecii: ~7 % din cărțile pentru copii
   puse deoparte) — de așteptat mai multe la istorie (`t3`) și la proză.
3. **Fapte depășite** (medicină, drept, știință) — anul morții autorului pe fiecare carte (Î43 b).
4. Cifrele de cuvinte sunt grosiere (±30 %): mediile vin din probe de 30–36 de cărți, iar cărțile sunt foarte inegale.

**Verdictul: trece** (licența și regulile sunt deja citite și folosite; rețetele G4 / G5 se refolosesc schimbând doar
raftul din listă). Fiecare felie cere totuși proba ei de 30 și, unde scrie mai sus, hotărârea centrului (religie,
medicină veche, istorie). **Sub 1 GB, pot porni azi:** toate, în afară de proza întreagă, `t3` întreagă și clasa D.

---

## Fișa 1 — Lucrările guvernului federal al SUA

**Regula care le leagă pe toate (citită azi).** `govinfo.gov/about/policies` redă legea (17 U.S.C. §105): o lucrare
făcută de un angajat federal în slujba lui nu are drept de autor în SUA; aceeași pagină avertizează că o publicație
oficială poate cuprinde material al altora, folosit cu voie, care rămâne al lor. `usa.gov/government-copyright` (citită
azi) adaugă: **în afara SUA aceste lucrări pot fi ocrotite** de legile altor țări, iar guvernul își poate cere acolo
drepturile. E exact întrebarea **Î42** a bibliotecii (manualele FAA), care **stă la Adrian** și până atunci e „nu”
(`biblioteca/HOTARARI.md`). **De aceea niciuna dintre sursele de mai jos nu poate avea azi verdictul „trece”:** cel mai
bun verdict e „de întrebat (Î42)”. Mai jos scriu ce s-ar putea lua **dacă** Î42 primește „da”, și ce nu merge oricum.

| # | sursa | ce e | pagina de drepturi citită azi și ce spune | `robots.txt` (citit azi) | mărimea și forma | riscuri | verdict |
|---|---|---|---|---|---|---|---|
| F1 | **Rapoartele Serviciului de Cercetare al Congresului (CRS)**, prin `everycrsreport.com` | explicații neutre pentru parlamentari, pe toate subiectele (economie, drept, sănătate, apărare, știință) — proză limpede, de om | `everycrsreport.com/about.html`, `/download.html`: site-ul unei asociații care republică rapoartele „pentru analiză și refolosire”; șterge telefonul și e-mailul analiștilor; adaugă o notă despre drepturi. **Pagina oficială a CRS (`crsreports.congress.gov/Home/About`) a dat 403 → DE RECITIT** | `everycrsreport.com`: nu are (404). `crsreports.congress.gov`: necitibil (în loc de `robots.txt` vine o pagină). `www.congress.gov`: **oprește pe nume roboții de antrenare AI, cu `Disallow: /`** | lista lor `reports.csv` (6.792.157 o., adusă azi doar ca listă): **23.701 rapoarte**; cu ultima versiune **până la 31 dec 2021 și cu HTML: 17.559** (MĂSURAT). Mărimea medie a unui HTML: 108.448 o. (MĂSURAT prin `HEAD` pe 30 luate la întâmplare, sămânța 20261228) → **~1,9 GB de HTML, ~150 mil. de cuvinte (plaja 100–190; SOCOTIT)** | (1) Î42; (2) rapoartele pot avea figuri și citate ale altora; (3) numele analiștilor; (4) politică = `DELICAT`; (5) `congress.gov` rezervă împotriva antrenării — rapoartele vin din alt loc, dar e același proprietar: după regula bibliotecii (Î6: nu ocolim o rezervare prin copia altuia) cere părerea centrului | **de întrebat** (Î42 + regula R-AI). Ca text, e cea mai bună sursă din fișa asta |
| F2 | **Federal Register**, arhivele anuale XML (`govinfo.gov/bulkdata/FR`) | monitorul oficial zilnic: reguli, propuneri, anunțuri | `govinfo.gov/about/policies` (mai sus); `govinfo.gov/bulkdata` e chiar depozitul lor pentru aducere în masă | `www.govinfo.gov`: fără semne AI; depozitul de arhive nu e oprit | **22 de arhive (2000–2021), 2.889.277.871 o.** (MĂSURAT din lista serverului); ~1,5–2,5 mld. de cuvinte (SOCOTIT, foarte grosier) | (1) Î42; (2) text sec, repetitiv, plin de trimiteri și tabele — puțin folositor unui model mic; (3) fiecare anunț are numele și telefonul unui funcționar | **de întrebat** (Î42); nu l-aș pune printre primele |
| F3 | **Codul reglementărilor federale (CFR)**, ediția 2021 (`govinfo.gov/bulkdata/CFR/2021`) | toate regulile în vigoare, pe 50 de titluri | ca F2 | ca F2 | `CFR-2021.zip` **182.786.938 o.** (MĂSURAT); ~100 mil. de cuvinte (SOCOTIT); o singură ediție ajunge (edițiile se repetă) | (1) Î42; (2) text de lege, sec; (3) „niciodată legea de azi” — eticheta anului | **de întrebat** (Î42); sub 1 GB |
| F4 | **Discursurile și actele președinților (PPP)**, 2009–2016 (`govinfo.gov/bulkdata/PPP`) | discursuri, conferințe de presă, mesaje | ca F2 | ca F2 | 26 de fișiere, **110.848.907 o.** (MĂSURAT); cuvintele nemăsurate | (1) Î42; (2) **politică, un om în viață** — punctul 3 al bibliotecii | **de întrebat**; nu recomand |
| F5 | **CDC: seria MMWR** (rapoarte săptămânale de sănătate publică) | articole scurte de epidemiologie | `cdc.gov/mmwr/about.html`: tot materialul seriei e în domeniul public, se cere doar citarea; `cdc.gov/other/agencymaterials.html`: cea mai mare parte a site-ului e liberă, cu excepții (materiale ale contractorilor, imagini) | `www.cdc.gov`: oprește câteva dosare tehnice, `/travel/`; fără semne AI | nemăsurat; pagini HTML, fără arhivă pentru aducere în masă | (1) Î42; (2) **medicină** (Î11, Î29: sfaturile medicale nu intră acum); (3) fără arhivă → ar însemna adunat pagină cu pagină | **de întrebat**; după setul de medicină |
| F6 | **NIH / NLM**: MedlinePlus (10.1), Institutul Național al Cancerului | pagini de sănătate pentru public | `nlm.nih.gov/web_policies.html`: lucrările guvernului de pe site-urile NLM se pot folosi liber **în SUA**, cu sursa; NLM nu garantează starea fiecărui material. `cancer.gov/policies/copyright-reuse`: textul NCI e liber dacă nu scrie altfel, cu sursa; imaginile sunt amestecate | `www.cancer.gov`: nimic oprit; `www.ncbi.nlm.nih.gov`: `Crawl-delay: 5`; MedlinePlus: `Disallow: /xml/` (Î11) | nemăsurat | (1) Î42; (2) medicină (Î11: „nu aducem acum”); (3) pagina de drepturi a NCBI Bookshelf nu s-a putut citi (JavaScript) → DE RECITIT | **de întrebat**; rămâne cum a hotărât centrul la Î11 |
| F7 | **NASA, depozitul de rapoarte tehnice (NTRS)** | rapoarte tehnice, lucrări de conferință | `sti.nasa.gov/disclaimers/`: lucrările guvernului nu au drept de autor în SUA, dar pot cuprinde lucrări private folosite cu voie, care nu devin libere; `sti.nasa.gov/harvesting-data-from-ntrs/`: adunarea e îngăduită, printr-o interfață deschisă | `ntrs.nasa.gov`: `Allow: /` | **689.660 de înregistrări, 362.083 cu document** (MĂSURAT, interfața lor); aproape tot PDF | (1) Î42; (2) drepturile sunt **pe fiecare document** (mulți autori sunt contractori sau universități); (3) PDF, multe scanate → nu avem încă un cititor de PDF bun; (4) formule | **de întrebat**; nu acum (PDF + licență pe document) |
| F8 | **USGS, depozitul de publicații** (`pubs.usgs.gov`) | geologie, ape, hărți, rapoarte | `usgs.gov/information-policies-and-instructions/copyrights-and-credits`: ce scrie sau produce USGS e socotit domeniu public în SUA; unele imagini și materiale ale altora sunt marcate și cer voie | `pubs.usgs.gov`: oprește doar `/archive/` | **187.547 de înregistrări** (MĂSURAT, interfața lor); PDF, multe vechi și scanate | (1) Î42; (2) PDF; (3) articolele din reviste trecute în depozit sunt ale editurilor | **de întrebat**; nu acum (PDF) |
| F9 | **Biblioteca Congresului**: „Country Studies”, ziarele vechi „Chronicling America” | cărți despre țări; ziare istorice citite de program | `loc.gov/legal/`: biblioteca **nu deține drepturile** asupra colecțiilor; fiecare hotărăște singur dacă un material e liber. Pagina de drepturi a „Country Studies” a dat **403 → DE RECITIT** | `www.loc.gov`: `Crawl-Delay: 5`, căutarea oprită; `chroniclingamerica.loc.gov`: **403, necitibil → ne oprim** | nemăsurat | (1) drepturi necunoscute pe colecție; (2) ziarele sunt text citit de program (multe greșeli) | **nu trece azi** (pagini necitibile) |
| F10 | **Vocea Americii (VOA)**, cu „Learning English” | știri; varianta în engleză simplă pentru cei care învață limba | `voanews.com/p/5338.html` (și aceeași pagină pe `learningenglish.voanews.com`): ce produce **doar** VOA e domeniu public, cu sursa; dar site-ul are și material al agențiilor AFP, AP și Reuters, sub licență doar pentru VOA | amândouă: oprite doar căi tehnice; fără semne AI | nemăsurat; fără arhivă de adus în masă | (1) Î42; (2) **amestec cu știri de agenție**, greu de despărțit sigur (multe articole sunt adaptări); (3) fără arhivă → adunat pagină cu pagină; (4) știri = politică | **de întrebat**; doar cu o regulă sigură de despărțire |
| F11 | **GAO** (curtea de conturi a Congresului), rapoarte | rapoarte de control, proză limpede | — | `www.gao.gov`: **403, necitibil → ne oprim** | — | — | **nu trece azi** |
| F12 | **`www.congress.gov`** (dezbateri, proiecte de lege) | — | — | **`Disallow: /` pentru roboții de antrenare AI, pe nume** (R-AI) | — | — | **nu trece** |
| F13 | **Hotărârile instanțelor americane** (`static.case.law`, proiectul bibliotecii de drept Harvard) | — | pagina de licență necitită | **`Disallow: /` pentru toți roboții** | — | nume de oameni în fiecare hotărâre | **nu trece** (în afara listei din sarcină; trecut ca să nu fie căutat a doua oară) |

**Pe scurt.** Colecția cea mai potrivită pentru Kronos din tot ce e federal sunt **rapoartele CRS** (F1): ~150 mil. de
cuvinte de explicație scrisă de oameni, toate dinainte de 2022, cu listă și sume gata făcute. Dar are două piedici care
nu sunt ale mele: **Î42** (dreptul de autor în afara SUA — la Adrian) și rezervarea împotriva antrenării de pe
`congress.gov`. Arhivele mari, curate ca formă, sunt Federal Register și CFR (F2, F3), dar textul e sec. NASA și USGS
sunt PDF cu drepturi pe document: nu acum. **Nicio sursă federală nu poate porni azi.**

---

## Fișa 4 — PubMed Central și arXiv, doar CC BY / CC BY-SA / CC0 și doar până în 2021 (10.6, 12.2, 12.3)

Hotărârea deja luată (Î12, `biblioteca/HOTARARI.md`): doar aceste licențe, doar din surse gratuite, **ultimele la rând**.
Fișa spune **cum** se aduce legal felia și **cât** ar fi.

### 4a. PubMed Central (articole de biologie și medicină)
**Ce e.** Arhiva de articole a Bibliotecii Naționale de Medicină a SUA: peste 10 milioane de articole (SCRIS DE SURSĂ,
`pmc.ncbi.nlm.nih.gov/about/intro/`). Doar o parte au licență care lasă refolosirea.

**Regulile, citite azi.** `pmc.ncbi.nlm.nih.gov/tools/openftlist/`: aducerea automată e îngăduită **numai** prin patru
servicii — PMC Cloud Service, OAI-PMH, E-Utilities, BioC; orice altă adunare în masă e interzisă („is prohibited”);
licența se citește la fiecare articol. `robots.txt` (`pmc.ncbi.nlm.nih.gov`): îngăduie `/articles/`, `/tools/`, `/api/`,
restul oprit, `Crawl-delay: 1`; fără semne AI. **Serverul vechi de fișiere (`ftp.ncbi.nlm.nih.gov`) are
`Disallow: /`** → nu se folosește (rețetele vechi care iau arhive de acolo nu mai sunt bune).

**Calea legală: PMC Cloud Service** (`pmc.ncbi.nlm.nih.gov/tools/pmcaws/` și `README.txt` din depozit, citite azi).
Un depozit public în nor, **gratuit, fără cont**, și prin HTTPS (`pmc-oa-opendata.s3.amazonaws.com`). Fiecare articol
are dosarul lui (`PMC<număr>.<versiune>/`) cu: XML-ul, **un fișier de text simplu scos de ei din XML** (`.txt`) și o
fișă JSON cu `license_code`, dacă e retras (`is_retracted`), dacă e text vechi citit de program (`is_historical_ocr`),
dacă e doar manuscris de autor (cod `TDM`, fără licență liberă) și suma MD5 a fiecărui fișier. Lista articolelor se
face cu serviciul de căutare E-Utilities, care are filtre de licență și de an — tot serviciu numit de ei.

**Cât e (MĂSURAT azi prin E-Utilities, doar numărători):** acces deschis cu totul 8.514.523; **CC BY publicate până în
2021: 2.615.974** (fără cele retrase: 2.615.913; intrate în arhivă până la 31 dec 2021: 2.549.880); **CC0 până în 2021:
162.236**; CC BY-SA până în 2021: 714. Mărimea textului: `HEAD` pe 30 de articole CC BY (cele mai noi de până în 2021,
nu o probă din toată plaja): 24 au fișierul `.txt` la versiunea 1, **media 46.548 o., mediana 45.503** (MĂSURAT) →
~7.000 de cuvinte pe articol cu tot cu bibliografie (SOCOTIT). **Toată felia: ~120 GB de text, ~18 miliarde de
cuvinte (SOCOTIT)** — de zeci de ori peste ce ne trebuie. **O felie de 1 GB = ~21.500 de articole = ~150 mil. de
cuvinte brute**, poate ~100 mil. după scoaterea bibliografiei și a tabelelor (SOCOTIT).

**Forma.** Text simplu făcut de sursă din XML (bun: fără PDF); XML JATS pentru cine vrea titlurile de secțiuni.

**Riscuri.** (1) **Medicină** — Î11 și Î29: sfaturile medicale nu intră acum; articolele de cercetare nu sunt sfaturi,
dar hotărârea e a centrului; se pot alege reviste de biologie, nu clinice. (2) **Atribuirea:** CC BY cere autorii și
sursa fiecărui articol → lista de atribuiri are un rând pe articol (se face din fișa JSON). (3) Într-un articol CC BY
pot fi figuri și citate ale altora; textul însuși e al autorilor. (4) Engleză științifică grea, multe prescurtări,
bibliografii lungi (de scos prin regulă). (5) Până în 2021 nu e text de model, dar sunt articole traduse sau scrise
de autori care nu au engleza ca limbă maternă — proba de 30 spune cât de curat e. (6) Nume de pacienți nu apar, dar
apar numele autorilor și adresele lor de e-mail (de scos prin regulă). (7) Lucrări retrase: se scot după fișă.

**Verdictul: trece** (licență pe articol, citită din fișa fiecăruia; cale de aducere numită de sursă, gratuită;
`robots.txt` respectat), **în condițiile Î12** — adică ultimele la rând și doar o felie aleasă după reguli scrise
(licența CC BY sau CC0, anul ≤ 2021, neretrase, fără text vechi citit de program). Felia de ~1 GB e sub prag.

### 4b. arXiv (lucrări de matematică, fizică, informatică)
**Regulile, citite azi.** `info.arxiv.org/help/license/index.html`: licența o alege autorul pentru fiecare versiune și
nu se mai poate schimba; pe lângă CC BY și CC BY-SA există NC-SA, NC-ND și licența proprie arXiv (care nu lasă
refolosirea) — acelea nu se iau. `info.arxiv.org/help/bulk_data/index.html`: textul întreg se ia de la **Amazon S3**
(PDF și surse LaTeX) sau de la **Kaggle** (doar PDF); metadatele (cu licența fiecărei lucrări) prin interfața lor sau
de la Kaggle; cere respectarea condițiilor interfeței și a licenței fiecărei lucrări.
`info.arxiv.org/help/bulk_data_s3.html`: depozitele S3 sunt **„requester pays” — cel care descarcă plătește Amazon**;
tot setul avea ~9,2 TB în aprilie 2025 (SCRIS DE SURSĂ), în arhive de ~500 MB care **amestecă toate licențele**.
`robots.txt`: `arxiv.org` — `Crawl-delay: 15`, îngăduie `/abs`, `/pdf`, `/html`, **oprește `/e-print` și `/src`**
(sursele LaTeX); `export.arxiv.org` — **`Disallow: /`**, deși pagina lor îl recomandă pentru felii mici (nelimpede).
Condițiile interfeței (`info.arxiv.org/help/api/tou.html`): pagina s-a deschis, dar n-am apucat să scot din ea regula
despre textul întreg → **DE RECITIT**.

**Cât e.** Câte lucrări sunt CC BY / CC BY-SA / CC0 și până în 2021: **nemăsurat** — se numără doar din fișierul de
metadate (câțiva GB), pe care nu l-am adus. Nu dau o cifră din memorie.

**Riscuri.** (1) **Bani:** calea cu surse LaTeX costă (S3 plătit) — regula proiectului: nu plătim nimic fără Adrian.
(2) Calea gratuită (Kaggle) dă doar PDF → ne trebuie un cititor de PDF bun, pe care nu-l avem; formulele ies stricate.
(3) Ca să scoți doar lucrările CC BY trebuie aduse arhivele întregi și aruncat restul (zeci–sute de GB pentru puțin).
(4) `robots.txt` oprește tocmai căile surselor pe site. (5) Text foarte greu, plin de formule: potrivit doar treptei 12.

**Verdictul: de întrebat, și nu acum.** Licența e limpede pe fiecare lucrare, dar nu există azi o cale **gratuită și
în formă de text** pentru felia noastră. Dacă centrul vrea totuși: întâi metadatele (numărătoarea pe licență și an),
apoi întrebarea despre bani la Adrian. PubMed Central (4a) dă același fel de text, gratuit și gata scos.

---

## Fișa 3 — Cărți și manuale deschise CC BY / CC BY-SA, cu text, dinainte de 2022, în afara catalogului

În catalog sunt deja: OpenStax, *Light and Matter*, Kuphaldt, Mechanics Map, Open RN, Open Textbook Library (harta),
*forall x*, SICP, Erickson, Open Data Structures, cărțile Rust, Go, Python, PostgreSQL. Aici sunt doar **altele**.
**Spus cinstit de la început:** am găsit puține surse gata de luat. Colecția mare (OAPEN) e în PDF și are o piedică de
reguli; cele limpezi la licență sunt mici. La mai multe n-am reușit să citesc licența azi — scrie DE RECITIT.

| # | sursa | ce e | licența — pagina citită azi | `robots.txt` (citit azi) | mărimea, forma | riscuri | verdict |
|---|---|---|---|---|---|---|---|
| M1 | **OAPEN Library** (`library.oapen.org`) — cărți academice cu acces deschis | monografii și volume de la edituri universitare, toate domeniile | licența e **pe fiecare carte**; numărătoarea de pe prima pagină (SCRIS DE SURSĂ): **CC BY 15.935**, **CC BY-SA 2.782**, CC BY-NC-ND 22.690, CC BY-NC 4.060 — toate limbile și toți anii; 45.665 de cărți și 7.711 capitole. `oapen.org/article/metadata`: lista titlurilor (cu licența) se dă gratuit bibliotecilor și agregatorilor | `library.oapen.org`: oprește căutarea și filtrele; fără semne AI. **Dar catalogul-frate `doabooks.org` scrie `Content-Signal: … ai-train=no`** | nemăsurat; aproape tot **PDF** (făcut din text, nu scanat) | (1) rezervarea împotriva antrenării a catalogului-frate, aceeași fundație (regula R-AI); (2) PDF → ne trebuie un cititor bun; (3) cărți grele, multe note și bibliografii; (4) multe nu sunt în engleză | **DOAB: nu trece. OAPEN: de întrebat**, și nu acum (PDF) |
| M2 | **Siyavula** (`siyavula.com/read`) — manualele școlare libere din Africa de Sud | matematică și științe, clasele 4–12: explicații, exemple rezolvate, exerciții | pagina de descărcare scrie licența lângă fiecare fișier: la mai multe manuale există **„ePUB (CC-BY)”** lângă „PDF (CC-BY-ND)”; clasele 7–9 doar CC-BY-ND; informatica nu e liberă | oprește doar căi tehnice ale contului; fără semne AI | nemăsurat; ePUB = text adevărat (XHTML) | (1) **doar fișierele marcate CC-BY** (ND = fără lucrări derivate → nu); (2) anul edițiilor și lista exactă a manualelor cu ePUB CC-BY: **DE RECITIT** pe pagină, fișier cu fișier; (3) programă sud-africană (unități, exemple locale) | **trece doar ePUB-urile CC-BY**, după recitirea listei; mic (sub 1 GB) |
| M3 | ***The American Yawp*** (`americanyawp.com`) | manual de istorie a SUA scris de sute de istorici | `americanyawp.com/text/about/`: CC BY-SA 4.0, „Free Cultural Work” | oprește doar câteva dosare de imagini și de administrare | o carte, HTML; nemăsurat | (1) site viu, îndreptat în fiecare an → trebuie o copie de până în 2021 (de unde: DE RECITIT); (2) istorie și politică = `DELICAT` | **trece la licență**; de întrebat doar copia veche |
| M4 | ***Dive into Deep Learning*** (`d2l.ai`) | manual despre rețele neuronale, cu cod | prima pagină: textul **CC BY-SA 4.0**, codul sub o licență MIT schimbată | `robots.txt` gol | o carte; sursa e într-un depozit git (copia de la sfârșitul lui 2021) | (1) carte vie → copia git ≤ 2021; (2) jumătate e cod și formule; (3) treapta 8 / 12, nu limbă de zi cu zi | **trece la licență**; mică; rețetă ca la cărțile Rust |
| M5 | **PlanetMath** (`planetmath.org`) | enciclopedie de matematică scrisă de voluntari, în LaTeX | prima pagină: intrările sunt sub Creative Commons „By/Share-Alike” (versiunea nu e scrisă acolo) | lipsă (404) | nemăsurat | versiunea licenței și locul arhivei: DE RECITIT; nu e manual | **de întrebat** |
| M6 | **Language Science Press** (`langsci-press.org`) | cărți de lingvistică | **DE RECITIT**: n-am găsit azi fraza de licență pe paginile deschise (`/about`, `/catalog`); catalogul arată **400 de titluri** (SCRIS DE SURSĂ) | `Crawl-delay: 5`; fără `ai-train` | PDF; surse LaTeX pomenite pe pagina lor de date deschise | licența necitită; text de specialitate | **de întrebat** (întâi licența) |
| M7 | **Lista AIM de manuale deschise de matematică** (`textbooks.aimath.org`) | harta manualelor universitare de matematică verificate de un comitet | pagina de criterii citită; **licența fiecărei cărți: DE RECITIT** (la *Linear Algebra* a lui Hefferon pagina scrie doar că sursa LaTeX e liberă; pagina de licență n-am găsit-o; la Levin și OpenIntro n-am prins licența) | oprește doar administrarea | zeci de cărți, multe cu sursă LaTeX / PreTeXt | licență pe carte; unele sunt NC sau ND | **hartă bună, nimic de luat azi** |
| M8 | **Stacks project** (`stacks.math.columbia.edu`) | tratat de geometrie algebrică | licența: DE RECITIT (n-am găsit pagina; depozitul a dat 403) | oprește căutarea și paginile de statistici | 7.760 de pagini (SCRIS DE SURSĂ) | mult prea greu pentru Kronos; viu | **nu acum** |
| M9 | **LibreTexts** | mii de manuale, toate domeniile | pagina de condiții: adresa încercată a dat 404 → **DE RECITIT**; licența e pe fiecare pagină și e amestecată (multe NC) | `Crawl-delay: 5`, „Request-rate: 1/5”; fără semne AI | foarte mare, nemăsurat | licență pe pagină; fără arhivă; ar însemna adunat pagină cu pagină, încet | **de întrebat**; nu azi |
| M10 | **Lumen / Boundless**, **Open Book Publishers**, **Citizendium** | manuale CC BY-SA, cărți academice, enciclopedie | — | paginile au dat **403 / 429 → ne oprim** (nu ocolim) | — | — | **nu trec azi** (necitibile din cloud; de reluat, poate de pe TUF) |
| M11 | **Pressbooks Directory** | catalog de mii de cărți deschise, licență pe carte | catalogul e o aplicație care nu se citește din terminal | catalogul nu oprește nimic; gazdele cărților au dat 403 bibliotecii (`CATALOG.md` 10.9, 10.10) | — | — | de reluat de pe TUF |

**Pe scurt.** Din pasul 3 nu iese azi nicio colecție mare gata de adus. Ies trei surse mici cu licență limpede
(Siyavula ePUB CC-BY, *The American Yawp*, *Dive into Deep Learning*) și o colecție mare cu două piedici (OAPEN).
Cea mai folositoare pentru un model mic ar fi Siyavula: explicații de nivel școlar, scrise de profesori.

---

## Tabelul 1 — sub 1 GB (pot porni azi, în ordinea în care le-aș lua)

„Pot porni” = licența și regulile sunt citite și calea de aducere e cunoscută. Tot ce e aici cere apoi proba de 30.

| # | sursa | mărimea | cuvinte (SOCOTIT) | verdict | ce mai lipsește |
|---|---|---|---|---|---|
| 1 | **Gutenberg EN, felii** (Fișa 5): `t9` societate; `t10` fără medicină; `t2`; `t4`; teatru; poezie; eseuri (în două); literatură tradusă; umor; artă; filosofi; muzică; povești; lingvistică; `t3` pe clase (E, F, G, C, A) | fiecare 0,01–0,7 GB (eseurile ~0,9) | de la 2 la ~136 mil. pe felie; împreună ~0,84 mld. | **trece** | rețeta există (G4 / G5): se schimbă doar raftul; ~5 ore la 1.000 de cărți |
| 2 | **Cele patru Wikimedia mici, copia din 20 dec 2021** (Fișa 2): Simple English Wikipedia, Wikibooks, Wikiversity, Wikivoyage | **0,61 GB** împreună (4 fișiere, sume verificate) | ~120 mil. | trece la licență și sumă; **de întrebat** condițiile Internet Archive | o pagină de citit (condițiile); uneltele există |
| 3 | **PubMed Central, o felie CC BY / CC0 ≤ 2021** (Fișa 4a) | ~1 GB = ~21.500 de articole | ~100–150 mil. | **trece** cu condițiile Î12 (ultimele la rând) | rețetă nouă: lista prin E-Utilities, aducerea prin PMC Cloud Service; alegerea revistelor |
| 4 | **Manuale mici** (Fișa 3): Siyavula ePUB CC-BY, *The American Yawp*, *Dive into Deep Learning* | mici (nemăsurat) | nemăsurat (puține milioane) | trec la licență | lista fișierelor Siyavula; copiile de până în 2021; rețete |
| 5 | **CFR, ediția 2021** (Fișa 1, F3) | 0,18 GB | ~100 mil. | **de întrebat (Î42)** | hotărârea lui Adrian la Î42; text sec |

## Tabelul 2 — peste 1 GB (cu cifra, pentru întrebarea către Adrian)

Adrian a îngăduit la 18:06 arhive peste 1 GB până la 40 GB cu totul, fiecare cu licența citită (`DECIZII.md`).

| # | sursa | mărimea | cuvinte (SOCOTIT) | verdict | de știut |
|---|---|---|---|---|---|
| 1 | **Wikipedia EN, 20 dec 2021** (Fișa 2) | **19,31 GB** (un fișier; sau 61 de bucăți, 20,35 GB) — MĂSURAT | ~3,9 mld. | trece la licență și sumă; de întrebat condițiile Internet Archive | cea mai mare sursă sigură; date despre oameni în viață, politică |
| 2 | **Gutenberg EN, proza** (Fișa 5) | ~4,6 GB (9.862 de cărți) | ~700 mil. | **trece** | ~48 de ore cu cereri una câte una; de încercat `rsync` |
| 3 | **Wikisource EN, 20 dec 2021** (Fișa 2) | **2,84 GB** — MĂSURAT | ~570 mil. brut (unice: poate jumătate) | ca la 1 | regula celor 70 de ani text cu text; pagini necorectate |
| 4 | **Federal Register 2000–2021** (Fișa 1, F2) | **2,89 GB** (22 de arhive) — MĂSURAT | ~1,5–2,5 mld. | de întrebat (Î42) | text sec; nu recomand |
| 5 | **Gutenberg EN, `t3` întreagă** (istorie și geografie) | ~2,7 GB (7.016 cărți); doar clasa D ~1,5 GB | ~410 mil. | **trece** | judecăți vechi despre popoare: `DELICAT` |
| 6 | **Rapoartele CRS ≤ 2021** (Fișa 1, F1) | ~1,9 GB de HTML (17.559 de fișiere) | ~150 mil. | de întrebat (Î42 + R-AI) | cel mai bun text federal |
| 7 | **PubMed Central, toată felia CC BY + CC0 ≤ 2021** | ~120–130 GB | ~18 mld. | peste 40 GB → doar felii (Tabelul 1, rândul 3) | — |
| 8 | **OAPEN** (cărți academice CC BY / CC BY-SA) | nemăsurat (18.717 titluri și capitole CC BY / CC BY-SA, PDF) | nemăsurat | de întrebat (R-AI); nu acum | — |
| 9 | **arXiv** | 9,2 TB tot setul (SCRIS DE SURSĂ), plătit | nemăsurat | nu acum | calea cu text costă bani |

**Socoteala celor 40 GB:** Wikipedia EN 19,31 + Wikisource EN 2,84 + tot Gutenbergul neluat ~12 + cele patru Wikimedia
mici 0,61 ≈ **~35 GB** — încap. **Ce ne lipsește (~150–200 mil. de cuvinte) se acoperă deja din Tabelul 1**, rândurile
1 și 2, fără nicio arhivă peste 1 GB.

## Întrebări pentru centru (adunate)
1. **Condițiile Internet Archive** (pagina n-am putut-o citi): o citește centrul sau Laboratorul de pe TUF? De ea
   atârnă toate copiile Wikimedia din 2021.
2. **Tăietura:** „dinainte de 2022” (sarcina mea) sau „până la 31 dec 2022” (biblioteca)? Am mers pe 2021.
3. **Î42** (lucrările guvernului SUA în afara SUA) ține acum pe loc ~250 mil. de cuvinte bune (CRS + CFR), nu doar FAA.
4. **Regula R-AI între site-uri-frate:** `congress.gov` rezervă, rapoartele CRS se iau din alt loc; `doabooks.org`
   rezervă, cărțile stau pe `library.oapen.org`. Le socotim rezervate și pe acestea? (Eu am scris „de întrebat”.)
5. **Medicina:** felia PMC și cărțile vechi de medicină din Gutenberg (`t10`, clasa R) — rămân pe mai târziu, ca la Î11?
