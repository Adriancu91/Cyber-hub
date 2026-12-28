# Fișe de surse — text românesc scris de oameni, cu licență curată

Sesiunea `e25-surse-ro`, 28 dec 2026 (18:08–19:04). Comanda C-216. Livrabilul din `SARCINA.md`.

**Cum citești fișele.** „Citit de mine” = am deschis pagina azi, din această sesiune (adresa e scrisă). „Citit de
`biblioteca`” = e deja în `biblioteca/CATALOG.md` sau `NU-SE-POATE.md`, nu l-am recitit. MĂSURAT = număr luat azi
dintr-un răspuns al serverului sursei (interogare de numărare, listă, tabel al sursei). SOCOTIT = înmulțire a mea, cu
presupunerile scrise lângă. N-am descărcat nicio arhivă și niciun text: doar pagini de licență, `robots.txt`, liste și
numărători. Verdictul e părerea mea; hotărârea e a centrului și a lui Adrian.

**Ce NU am refăcut** (e deja în catalog): Wikimedia în română, DGT-Acquis (Jurnalul Oficial al UE 2004–2011, seriile
L și C — predat lui Kronos pe 27 dec), Europarl (Î68), DGT-TM (Î69), portalul `legislatie.just.ro` (nu), Senatul (nu),
JRC-Acquis (nu), MARCELL (Î22), FuLG (nu).

Fișele sunt în ordinea pașilor din sarcină (1–5). Tabelul „cuvinte bune pe oră de muncă” e la sfârșit.

---

## Pasul 1 — Reviste științifice cu acces deschis, CC BY / CC BY-SA, în română (România și R. Moldova)

- **Ce e:** articole de cercetare scrise de oameni (științe sociale, drept, educație, filologie, medicină, istorie),
  cu licență scrisă. Felul (a); registru academic. Am pus aici și revistele din R. Moldova (pasul 5), fiindcă se
  caută și se aduc la fel.
- **De unde știu:** catalogul DOAJ, citit de mine azi prin interfața lui publică (`doaj.org/api/v4/search/journals/…`,
  pe țări). `doaj.org/robots.txt` (citit) scrie că vrea conținutul folosit fără restricții, „including for AI use”
  (`Content-signal: … ai-train=yes`), și oprește doar căutarea din pagini și conturile.
- **Câte — MĂSURAT** (fișele DOAJ, 28 dec):
  | | reviste în DOAJ | din care au româna printre limbi | CC BY | CC BY-SA | NC / ND / proprie (nu trec) |
  |---|---|---|---|---|---|
  | România | 362 | 85 | 27 | 3 | 55 |
  | R. Moldova | 38 | 29 | 23 | 1 | 5 |
  Rămân **54 de reviste** (30 + 24) cu licență bună pe fișă. Pentru fiecare am citit azi: `robots.txt` al site-ului ei,
  pagina de pornire și pagina de licență trecută în DOAJ (unde s-a deschis).
- **Cum am socotit mărimea:** DOAJ ține și fișe de articole. Pentru fiecare revistă am cerut **numărul articolelor cu
  anul ≤ 2021** (MĂSURAT) și o **probă de cel mult 50 de titluri**, pe care un program simplu al meu le-a împărțit în
  „românesc / englezesc / nu știu” (diacritice și cuvinte de legătură). „Articole românești, SOCOTIT” = numărul de
  articole × partea titlurilor românești din probă. **Slăbiciuni:** multe reviste dau în DOAJ titlul în engleză chiar
  când articolul e în română (deci cifra e mai degrabă prea mică); unele reviste nu-și trimit deloc articolele la DOAJ
  („nemăsurat” — nu înseamnă că n-au articole); o probă de 50 e mică. Limba textului întreg n-am măsurat-o (n-am
  deschis niciun articol).
- **Licența pe site:** „confirmată pe site” = programul a găsit legătura sau numele licenței Creative Commons în pagina
  revistei; „doar pe fișa DOAJ” = pagina revistei n-a arătat-o programului meu (pagini care se încarcă doar în
  browser, fișiere PDF) — trebuie citită de un om înainte de rețetă.
  La 5 reviste (Polis, Revista de Studii Financiare, Akademos, Economica, Arta Medica) am citit-o eu a doua oară, în textul paginii.

**România**

| revista (site) | licența | acces deschis din | articole ≤ 2021 în DOAJ | titluri românești în probă | articole românești, SOCOTIT | `robots.txt` | OAI-PMH | verdict |
|---|---|---|---|---|---|---|---|---|
| Sociologie Românească (`revistasociologieromaneasca.ro`) | CC BY; confirmată pe site (BY 4.0) | 1990 | 1569 | 43 din 50 | 1349 | liber | da | **trece** |
| Revista Transilvană de Ştiinţe Administrative (`rtsa.ro`) | CC BY; doar pe fișa DOAJ | 1998 | 598 | 47 din 48 | 586 | nu are (404) | da | de întrebat (licența doar pe DOAJ) |
| Polis: Revista de Stiinte Politice (`revistapolis.ro`) | CC BY; confirmată pe site (BY 4.0, în text) | 2013 | 456 | 27 din 38 | 324 | liber | — | **trece** |
| Diacronia (`diacronia.ro`) | CC BY; confirmată pe site (BY 4.0) | 2015 | 331 | 30 din 50 | 199 | liber | — | **trece** |
| Symbolon (`uartpress.ro`) | CC BY; doar pe fișa DOAJ | 2001 | 231 | 12 din 18 | 154 | nu are (404) | da | de întrebat (licența doar pe DOAJ) |
| Medicamentul Veterinar (`veterinarypharmacon.com`) | CC BY; confirmată pe site (BY 2.0) | 2007 | 256 | 9 din 46 | 50 | liber | — | **trece** |
| Analele Ştiinţifice ale Universităţii "Al.I. Cuza" din Iaşi. Ş (`pub.law.uaic.ro`) | CC BY; confirmată pe site (BY 4.0) | 2021 | 75 | 22 din 42 | 39 | liber | — | **trece** |
| Farmacist.ro (`medichub.ro`) | CC BY; doar pe fișa DOAJ | 2017 | 31 | 28 din 28 | 31 | liber | — | de întrebat (licența doar pe DOAJ) |
| Psihiatru.ro (`medichub.ro`) | CC BY; doar pe fișa DOAJ | 2015 | 21 | 18 din 18 | 21 | liber | — | de întrebat (licența doar pe DOAJ) |
| Journal of Humanistic and Social Studies (`jhss.ro`) | CC BY; confirmată pe site (BY 4.0) | 2010 | 214 | 3 din 42 | 15 | nu are (404) | — | probabil puțin în română |
| Revista de Studii Financiare (`revista.isfin.ro`) | CC BY; confirmată pe site (BY 4.0, în text) | 2016 | 69 | 8 din 46 | 12 | liber | — | **trece** |
| Diversitate si Identitate Culturala in Europa (`diversite.eu`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 303 | 1 din 30 | 10 | nu are (răspuns fără reguli) | — | probabil puțin în română |
| Informatică economică (`revistaie.ase.ro`) | CC BY; confirmată pe site (BY 4.0) | 2017 | 885 | 0 din 39 | 0 | nu are (404) | — | probabil puțin în română |
| Amfiteatru Economic (`amfiteatrueconomic.ro`) | CC BY; confirmată pe site (BY 4.0) | 2010 | 714 | 0 din 47 | 0 | liber | — | probabil puțin în română |
| Metacritic Journal for Comparative Studies and Theory (`metacriticjournal.com`) | CC BY; confirmată pe site (BY 4.0) | 2015 | 152 | 0 din 46 | 0 | nu are (404) | — | probabil puțin în română |
| Romanian Journal of Applied Psychology (`reference-global.com`) | CC BY; confirmată pe site (BY 4.0) | 2009 | 11 | 0 din 11 | 0 | liber | — | probabil puțin în română |
| Studii de Istorie a Filosofiei Româneşti (`filosofieromaneasca.institutuldefilosofie.ro`) | CC BY; confirmată pe site (BY 4.0) | 2020 | 6 | 5 din 5 | — | liber | — | **trece** |
| ORL.ro (`medichub.ro`) | CC BY; doar pe fișa DOAJ | 2015 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Banatica (`banatica.ro`) | CC BY; confirmată pe site (BY 4.0) | 2024 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Jurnalul Artelor Spectacolului (`magazines.ulbsibiu.ro`) | CC BY; doar pe fișa DOAJ | 2009 | 0 | — | — | nu are (404) | — | de întrebat (nemăsurat) |
| Noua Revistă de Drepturile Omului (`revistadrepturileomului.ro`) | CC BY; confirmată pe site (BY 4.0) | 2021 | 0 | — | — | `ai-train=no` | — | **nu** (`robots.txt`) |
| Analele Universităţii "Constantin Brâncuşi" din Târgu Jiu: Ser (`alss.utgjiu.ro`) | CC BY; confirmată pe site (BY 4.0) | 2008 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Terra Sebus: Acta Musei Sabesiensis (`cclbsebes.ro`) | CC BY-SA; confirmată pe site (BY-SA 4.0) | 2009 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Litua (`litua.ro`) | CC BY; confirmată pe site (BY 4.0) | 2015 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Revista Biserica Ortodoxă Română (`revistabor.ro`) | CC BY; confirmată pe site (BY 4.0) | 2021 | 0 | — | — | nu are (răspuns fără reguli) | — | de întrebat (nemăsurat) |
| Transilvania (`revistatransilvania.ro`) | CC BY; confirmată pe site (BY 4.0) | 2010 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Anuarul Arhivei de Folclor (`anuar.iafar.ro`) | CC BY; doar pe fișa DOAJ | 2022 | 0 | — | — | liber (`ai-train=yes`) | — | de întrebat (nemăsurat) |
| Romanoslavica (`romanoslavica.ro`) | CC BY; confirmată pe site (BY 4.0) | 2017 | 0 | — | — | nu are (răspuns fără reguli) | — | de întrebat (nemăsurat) |
| Studia Antiqua et Archaeologica (`saa.uaic.ro`) | CC BY-SA; confirmată pe site (BY-SA 4.0) | 2012 | 0 | — | — | `ai-train=no` | — | **nu** (`robots.txt`) |
| Historia Universitatis Iassiensis (`hui.uaic.ro`) | CC BY-SA; doar pe fișa DOAJ | 2010 | 0 | — | — | liber | — | de întrebat (nemăsurat) |

**Republica Moldova**

| revista (site) | licența | acces deschis din | articole ≤ 2021 în DOAJ | titluri românești în probă | articole românești, SOCOTIT | `robots.txt` | OAI-PMH | verdict |
|---|---|---|---|---|---|---|---|---|
| Studia Universitatis Moldaviae: Stiinte Sociale (`social.studiamsu.md`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 1499 | 49 din 49 | 1499 | liber | — | de întrebat (pe articolul vechi scrie doar „©”: văzut de `e25-surse-ro2`, §6.2) |
| Studia Universitatis Moldaviae: Stiinte Umanistice (`humanities.studiamsu.md`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 1597 | 36 din 39 | 1474 | liber | — | de întrebat (pe articolul vechi scrie doar „©”: văzut de `e25-surse-ro2`, §6.2) |
| Studia Universitatis Moldaviae: Stiinte ale Educatiei (`educational.studiamsu.md`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 1692 | 34 din 41 | 1403 | liber | — | de întrebat (pe articolul vechi scrie doar „©”: văzut de `e25-surse-ro2`, §6.2) |
| Studia Universitatis Moldaviae: Stiinte reale si ale naturii (`natural.studiamsu.md`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 1160 | 35 din 39 | 1041 | nu are (răspuns fără reguli) | — | de întrebat (pe articolul vechi scrie doar „©”: văzut de `e25-surse-ro2`, §6.2) |
| Buletinul Academiei de Ştiinţe a Moldovei: Ştiinţe Medicale (`bulmed.md`) | CC BY; confirmată pe site (BY 4.0) | 2005 | 486 | 45 din 47 | 465 | liber | da | **trece** |
| Agricultural Science (`press.utm.md`) | CC BY; doar pe fișa DOAJ | 2005 | 537 | 21 din 27 | 418 | necitit (403) | — | necitit (site-ul nu se deschide) |
| Revista Institutului Naţional de Justiţie (`inj.md`) | CC BY; doar pe fișa DOAJ | 2007 | 254 | 38 din 48 | 201 | `ai-train=no` | — | **nu** (`robots.txt`) |
| Revista Naţională de Drept (`revistestiintifice.md`) | CC BY; doar pe fișa DOAJ | 2014 | 103 | 46 din 48 | 99 | necitit (000) | — | necitit (site-ul nu se deschide) |
| Tyragetia (`nationalmuseum.md`) | CC BY; confirmată pe site (BY 4.0) | 2007 | 439 | 9 din 46 | 86 | nu are (răspuns fără reguli) | — | **trece** |
| Revista de Etnologie şi Culturologie (`ethnology.ich.md`) | CC BY; confirmată pe site (BY 4.0) | 2006 | 74 | 32 din 43 | 55 | liber | — | de întrebat (pe articolul vechi scrie doar „©”: văzut de `e25-surse-ro2`, §6.2) |
| Psihologie (`key.upsc.md`) | CC BY; confirmată pe site (CC-BY) | 2009 | 103 | 11 din 46 | 25 | liber | — | **trece** |
| Dialogica: Revistă de Studii Culturale și Literatură (`dialogica.usm.md`) | CC BY; confirmată pe site (BY 4.0) | 2019 | 32 | 17 din 29 | 19 | liber | — | **trece** |
| One Health & Risk Management (`journal.ohrm.bba.md`) | CC BY; doar pe fișa DOAJ | 2020 | 212 | 4 din 47 | 18 | necitit (503) | — | necitit (site-ul nu se deschide) |
| Arta Medica (`artamedica.md`) | CC BY-SA; confirmată pe site (BY-SA 4.0 până în 2026) | 2016 | 106 | 5 din 47 | 11 | nu are (răspuns fără reguli) | — | probabil puțin în română |
| Economica (`ase.md`) | CC BY; confirmată pe site (CC BY, în text) | 2006 | 249 | 0 din 50 | 0 | liber | — | probabil puțin în română |
| Journal of Social Sciences (`jss.utm.md`) | CC BY; doar pe fișa DOAJ | 2019 | 164 | 0 din 45 | 0 | necitit (403) | — | necitit (site-ul nu se deschide) |
| Supremația Dreptului (`suprematia.revistestiintifice.md`) | CC BY; doar pe fișa DOAJ | 2020 | 29 | 0 din 28 | 0 | necitit (000) | — | necitit (site-ul nu se deschide) |
| Legea și Viața (`academy.police.md`) | CC BY; confirmată pe site (BY-SA 4.0) | 2016 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| EcoSoEn: Ştiinţe Economice, Sociale şi Inginereşti = Economics (`ecosoen.ulim.md`) | CC BY; confirmată pe site (CC BY) | 2018 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Philologia (`philologia.usm.md`) | CC BY; confirmată pe site (BY 4.0) | 2013 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Limbă, Literatură, Folclor (`llf.usm.md`) | CC BY; confirmată pe site (BY 4.0) | 2020 | 0 | — | — | liber | — | de întrebat (nemăsurat) |
| Akademos: Revista de Ştiinţă, Inovare, Cultură şi Artă (`akademos.asm.md`) | CC BY; confirmată pe site (semnul „cc-by”) | 2015 | 0 | — | — | liber | da | de întrebat (nemăsurat) |
| Moldoscopie (`revistestiintifice.md`) | CC BY; doar pe fișa DOAJ | 2000 | nemăsurat | — | — | necitit (000) | — | necitit (site-ul nu se deschide) |
| Problems of the Regional Energetics (`journal.ie.asm.md`) | CC BY; confirmată pe site (BY 4.0) | 2005 | nemăsurat | — | — | liber | — | de întrebat (nemăsurat) |

Notă la „probabil puțin în română”: titlurile din DOAJ sunt englezești; *Amfiteatru Economic* și alte câteva pot avea totuși și textul românesc al articolului — nemăsurat.

**Totaluri — SOCOTIT** (un articol ≈ 4.000 de cuvinte, presupunerea mea; între 3.000 și 5.000):
| grupa | reviste | articole ≤ 2021 | articole românești | cuvinte românești |
|---|---|---|---|---|
| România, „trece” | 7 | 2.762 | ~1.970 | **~7,9 milioane** (5,9–9,9) |
| România, licența doar pe DOAJ (de citit de om) | 4 | 881 | ~790 | ~3,2 milioane |
| România, nemăsurat (11 reviste fără articole ≤ 2021 în DOAJ: Transilvania, Litua, Terra Sebus, Romanoslavica, Analele „Brâncuși” ș.a.) | 11 | ? | ? | ? |
| R. Moldova, „trece” | 4 | 1.060 | ~595 | **~2,4 milioane** după DOAJ — dar vezi nota despre Buletinul AȘM |
| R. Moldova, de întrebat (*Studia Universitatis Moldaviae* ×4 și Revista de Etnologie: licența nu e pe articolele vechi) | 5 | 6.022 | ~5.470 | ~22 de milioane (16–27) |
| R. Moldova, site-ul nu se deschide din cloud | 6 | ≥ 1.045 | ≥ 535 | ≥ 2 milioane |

- **Îndreptare după sesiunea-soră `e25-surse-ro2`** (ea a deschis articole; eu nu): (a) la *Studia Universitatis
  Moldaviae* și la *Revista de Etnologie și Culturologie* licența CC BY e pe site și în DOAJ, dar **pe articolul
  vechi scrie doar „©”** → le-am mutat de la „trece” la „de întrebat”; (b) la *Buletinul AȘM – Științe Medicale*
  licența e scrisă pe pagina fiecărui articol, iar site-ul are **3.342 de fișe până în 2021** (ea: ~9–10 milioane de
  cuvinte) — de șapte ori mai mult decât cele 486 din DOAJ. **Deci numărătorile mele din DOAJ sunt un minim**, nu
  mărimea adevărată a revistelor.
- **Revista *Transilvania*** (Sibiu; „nemăsurat” în tabel): pagina ei `revistatransilvania.ro/open-access-statement/`
  (citită de mine) scrie acces deschis din 2010 și CC BY 4.0, autorii își păstrează drepturile; are arhivă pe site.
  Nu-și trimite articolele la DOAJ, deci n-am o numărătoare — merită măsurată pe site (revistă de cultură, în română).
- **Cea mai mare bucată:** *Studia Universitatis Moldaviae* (Universitatea de Stat din Moldova), 4 serii cu titluri
  aproape toate românești: **5.948 de articole până în 2021** (MĂSURAT), ~5.400 românești (SOCOTIT) — în jur de
  20 de milioane de cuvinte. Site-urile seriilor sunt WordPress (fără OAI-PMH): articolele se iau ca PDF, pagină cu
  pagină. A doua: *Sociologie Românească* (1.569 de articole, are OAI-PMH).
- **Cum se aduc:** unde scrie „da” la OAI-PMH, lista articolelor vine printr-o interfață standard (am verificat doar că
  răspunde la `verb=Identify`); textul e aproape peste tot **PDF** (făcut din calculator, nu scanat — de verificat pe
  probă pentru anii vechi). La celelalte: program mic pentru fiecare site, cu pauze.
- **Riscuri:** (1) **licența de azi și articolele vechi** — site-ul scrie CC BY acum; pentru articolele dinainte de
  anul în care revista a trecut la CC BY, licența nu e scrisă pe fiecare PDF → **de întrebat** dacă luăm doar anii de
  după „acces deschis din” sau doar articolele care poartă licența pe ele; (2) doar articolele **până în 2021**
  (tăietura de text făcut de modele); (3) rezumate în engleză, bibliografii, tabele și formule în PDF → curățare;
  unele articole sunt în rusă, engleză sau franceză → sită de limbă; (4) română academică, uneori greoaie; în R. Moldova
  și ortografia cu „î” → pondere mică, raft separat „articole științifice”; (5) medicină (Buletinul AȘM, Medicamentul
  Veterinar, Farmacist.ro, Psihiatru.ro) → punctul 4 / semnul obișnuit; (6) CC BY cere **numele autorilor** — se
  păstrează în manifest, nu se scot; (7) un site (`hui.uaic.ro`) are text de reclamă străină băgat în pagină
  (pare spart) → de ocolit.
- **Verdict:** **trec 11 reviste** (7 din România, 4 din R. Moldova), cu întrebarea (1) pusă centrului; 5 din
  R. Moldova (cele mai mari) sunt „de întrebat”; 4 cer un om
  care să citească pagina de licență; 3 nu trec (`ai-train=no`: Noua Revistă de Drepturile Omului, Studia Antiqua et
  Archaeologica, Revista Institutului Național de Justiție); restul sunt mici, nemăsurate sau necitite.

---

## Pasul 2 — Hotărâri și texte oficiale românești, libere după lege

**Ce am găsit, pe scurt:** legea le lasă libere (art. 9 lit. b din Legea 8/1996, citit de `biblioteca`), dar **aproape
toate site-urile mari ale statului fie nu răspund din cloud, fie au scris „nu pentru antrenare”**. De pe site-urile
lor nu iese nicio sursă mare gata de luat; Curtea Constituțională trebuie citită de pe un calculator din România.
Urma cea mai mare e o **colecție gata făcută** a stenogramelor Parlamentului, pe depozitul european ELRC-SHARE (2.6).

### 2.1 Curtea Constituțională a României (`ccr.ro`) — **de întrebat: nu se poate citi din cloud**
- **Ce e:** deciziile și hotărârile Curții, din 1992 încoace; text românesc original (nu traducere), argumentat.
- **Licența:** textele instanțelor sunt libere după lege; condițiile site-ului **nu le-am putut citi**.
- **`robots.txt`:** **necitit** — din terminal legătura e respinsă, iar unealta de citit pagini răspunde că regulile
  site-ului nu se pot citi (două încercări, 18:16 și 18:27). Regula noastră: fără `robots.txt` citit, nu adunăm.
- **Mărimea:** nemăsurată. Un singur reper citit: în 2021 Curtea a pronunțat 904 decizii (știre Agerpres din
  28.03.2022 despre raportul de activitate, `agerpres.ro/justitie/2022/03/28/…892517`). Totalul pe 30 de ani nu l-am
  citit nicăieri → nu-l scriu.
- **Riscuri:** numele celor care ridică excepțiile (oameni obișnuiți) apar în decizii; teme politice (legi electorale,
  justiție) → semnul `DELICAT`.
- **Verdict: de întrebat.** Propunere: Laboratorul (TUF, din România) citește `ccr.ro/robots.txt` și pagina de
  condiții; dacă sunt libere, e cea mai bună sursă de drept românesc original rămasă.

### 2.2 Site-uri oficiale care nu răspund din cloud — **necitite**
`scj.ro` (Înalta Curte), `rolii.ro` (hotărâri ale instanțelor), `data.gov.ro`, `gov.ro`, `sgg.gov.ro`, `presidency.ro`,
`cdep.ro`, `clr.ro` (Consiliul Legislativ), `insse.ro`, `ier.gov.ro`, `mae.ro`, `consiliulconcurentei.ro`: legătura e
respinsă (încercat azi 18:26, o singură dată fiecare). **Nu am aflat nimic despre ele** și nu le dau verdict.
Hotărârile instanțelor obișnuite (`scj.ro`, `rolii.ro`) au oricum nume de părți → date personale.

### 2.3 Site-uri oficiale care au scris „nu pentru antrenare” — **nu trec**
| site | ce scrie `robots.txt` (citit de mine azi) |
|---|---|
| `just.ro` și `portal.just.ro` (Ministerul Justiției, portalul instanțelor) | `Content-Signal: search=yes,ai-train=no` + 7 roboți de antrenare opriți pe nume |
| `curteadeconturi.ro` (rapoartele Curții de Conturi) | la fel |
| `csm1909.ro` (Consiliul Superior al Magistraturii) | 7 roboți de antrenare opriți pe nume (regula R-AI) |
| `monitoruloficial.ro` | oprește pentru toți roboții căile numerelor (`/Monitorul-Oficial--`) și cititorul de PDF (`/*viewflowpdf`); magazinul rămâne deschis — adică tocmai textul e oprit |

### 2.4 Consilii cu hotărâri publicate și `robots.txt` liber — **de întrebat (valoare mică–medie)**
- **CNCD** (`cncd.ro/hotarari`): `robots.txt` gol (nimic oprit); **~11.500 de hotărâri** (MĂSURAT: 1.446 de pagini a
  câte 8), fișiere PDF; în subsol nicio licență. Sunt cauze de discriminare: subiect **delicat**, cu oameni (numele par
  scoase, n-am verificat). Cuvinte: nemăsurat.
- **CNSC** (`cnsc.ro/decizii`): `robots.txt` liber (oprește doar administrarea); decizii în achiziții publice, PDF,
  pe site până în 2015, apoi pe un portal separat (necitit); subsol „Toate drepturile rezervate”. Părțile sunt firme
  și autorități — puține date personale. Cuvinte: nemăsurat.
- **Avocatul Poporului** (`avp.ro`): fără `robots.txt` (404); rapoarte anuale și speciale în PDF; „Copyright ©” în
  subsol. Un raport nu e limpede „text oficial” în sensul art. 9.
- **Verdict: de întrebat**, toate trei — mențiunea „drepturi rezervate” a site-ului față de art. 9 lit. b e aceeași
  întrebare ca la Senat (acolo răspunsul a fost „nu”). PDF-urile cer scoaterea textului; unele pot fi scanate.

### 2.5 Hotărârile CEDO traduse în română (HUDOC) — **nu trece**
- **Citit de mine:** `echr.coe.int/disclaimer` — reproducerea e îngăduită doar pentru folosire privată sau pentru
  informare și educație, gratuit; folosirea comercială cere voie scrisă. `echr.coe.int/en/case-law-translations-rum`:
  traducerile în română nu sunt ale grefei și au drepturi de autor proprii; nu se pot republica fără voia titularului.
- **Verdict: nu trece** (necomercial + drepturile traducătorilor).

### 2.6 Stenogramele Parlamentului României 1996–2018 (colecția de pe ELRC-SHARE) — **de întrebat; cea mai mare urmă de azi**
- **Ce e:** „Romanian Parliament Transcripts 1996–2018”: peste 500.000 de luări de cuvânt de la tribuna Camerei
  Deputaților, luate de pe `cdep.ro`, într-un fișier CSV; pusă pe ELRC-SHARE (depozitul de date de limbă al Comisiei
  Europene) în septembrie 2019. Text original românesc (nu traducere), vorbire consemnată de stenografi — felurile
  (a) și (d). Totul e dinainte de 2019, deci fără text de modele.
- **Licența, citită prin unealta de citire** (pagina mi-a venit dintr-o copie păstrată, nu proaspătă):
  `elrc-share.eu/repository/browse/romanian-parliament-transcripts-1996-2018/bb6b7e66…` scrie licența „Public Domain”,
  cu lămurirea că resursa e liberă de orice restricție legală cunoscută. Citat: „The resource is free of all known
  legal restrictions.”
- **Mărimea — SCRIS DE SURSĂ:** **75.000.000 de cuvinte** (cifră rotundă a lor; nemăsurată de mine).
- **`robots.txt`:** al ELRC-SHARE **nu s-a putut citi** (nici din terminal, nici prin unealtă); al `cdep.ro` la fel
  (și la `biblioteca`, pe 24 și 28 dec). Pagina nu spune dacă pentru descărcare trebuie cont.
- **Riscuri:** (1) e o **copie a unui site al statului** ale cărui reguli nu le-am putut citi — precedentul Î22
  (MARCELL) și hotărârea de la Senat („nu”, dar acolo site-ul scria el însuși „necomercial”); (2) **politică pe față**:
  discursuri de partid, atacuri, promisiuni — semnul `DELICAT` pe tot raftul și pondere mică; (3) numele vorbitorilor
  sunt ale unor oameni publici, dar în discursuri apar și oameni obișnuiți; (4) limbă vorbită, cu repetiții și
  formule de procedură; (5) „Public Domain” e eticheta pusă de cine a urcat colecția, nu de Cameră.
- **Verdict: de întrebat.** Dacă centrul o primește, singură acoperă jumătate din gol; cere o citire proaspătă a
  paginii și a regulilor de pe TUF și o probă de 30. Alături, pe același depozit (citite la fel, din copii păstrate):
  „Monolingual Romanian corpus in the culture domain” — 2.922.196 de cuvinte-semn, 6.384 de fișiere de pe `cimec.ro`
  (Institutul Național al Patrimoniului), licență „Open Under-PSI” (informație a sectorului public), adunat în 2016;
  „…in the public administration domain” — 9.064.764 de cuvinte de pe site-uri guvernamentale, **licența nu apărea**
  în pagina primită; stenogramele 2016–2018 ale Camerei (fișă fără licență vizibilă; sunt cuprinse în colecția mare).
- **A doua urmă, aceeași sursă de bază:** lucrarea „ParlaMint-RO: Chamber of the Eternal Future” (atelierul
  ParlaCLARIN, 2022; citită de mine: `aclanthology.org/2022.parlaclarin-1.19.pdf`) descrie un corpus al ședințelor
  Camerei Deputaților **2000–2020: 1.832 de ședințe, peste 109 milioane de cuvinte** (SCRIS DE SURSĂ), făcut tot din
  stenogramele de pe `cdep.ro`. Lucrarea nu scrie sub ce licență e dat corpusul și nici unde se descarcă (doar
  programele, pe GitHub); `biblioteca` a găsit că ParlaMint-RO lipsește din ParlaMint 5.0. E o confirmare a mărimii
  (zeci de milioane de cuvinte de stenograme există), nu o sursă gata.

### 2.7 Alte resurse românești de pe ELRC-SHARE — **doar urme, de citit proaspăt**
Citite prin unealta de citire, din copii păstrate și trunchiate (unde scriu „nu apărea”, câmpul lipsea din textul
primit, nu neapărat din pagină):
| resursa | ce scrie pagina | licența | părerea mea |
|---|---|---|---|
| „Monolingual Romanian corpus in the law domain” | 38.063.991 de cuvinte-semn; de unde sunt textele — nu apărea | nu apărea | de întrebat; dacă vine de pe portalul legislativ, e cazul Î22 |
| „MAPA – Anonymization package – Romanian” (Pangeanic, proiect european) | 20.309.775 de cuvinte, 60 MB (cele două cifre nu prea se potrivesc), plus 10.000 de nume de persoane; făcută în februarie 2022; sursa textelor — nu apărea | CC-BY-4.0 | de întrebat: sursa necunoscută, an 2022, nume de persoane |
| „Monolingual Romanian corpus in the public administration domain” | 9.064.764 de cuvinte, de pe site-uri guvernamentale | nu apărea | de întrebat |
| „Monolingual Romanian corpus in the culture domain” | 2.922.196 de cuvinte-semn, 6.384 de fișiere XML, `cimec.ro`, 2016 | „Open Under-PSI” | probabil trece (informație publică); de citit licența proaspăt |
| „Romanian – English literature corpus” (Academia Română, ICIA) | cărți „freely available”, aliniate cu engleza, verificate de mână; mărimea nu apărea | CC-BY 4.0 | mic; de văzut ce cărți și ce traduceri |

---

## Pasul 3 — Curtea de Justiție a UE, în română

### 3.1 Hotărârile, concluziile și ordonanțele Curții, 2007–2012, în română — **trece (cu două condiții)**
- **Ce e:** hotărârile Curții de Justiție, ale Tribunalului și ale Tribunalului Funcției Publice, concluziile
  avocaților generali și ordonanțele, în traducerea oficială românească (făcută de juriștii-lingviști ai Curții; româna
  e limbă oficială din 1 ian 2007). Text juridic îngrijit, cu raționament pas cu pas — felul (a) și (c).
- **Licența, citită de mine:** `curia.europa.eu/site/jcms/d2_5167/ro/drepturi-de-autor`. Spune că deciziile din baza
  de jurisprudență pot fi reproduse, iar conținutul editorial și jurisprudența — cu menționarea sursei; avertizează că
  în unele documente apar lucruri ale altora (imagini de mărci, opere de artă), pentru care trebuie întrebat titularul.
  Citat: „Puteți reproduce deciziile judiciare care se găsesc în baza de date a jurisprudenței”. A doua pagină citită,
  `curia.europa.eu/common/juris/en/avertissement.html`: textele pot fi reproduse dacă se spune sursa și faptul că
  varianta de pe site nu e cea autentică și e gratuită. Pentru aceleași documente luate prin EUR-Lex: politica de
  refolosire a Comisiei (Decizia 2011/833/UE), citită de `biblioteca` (catalog 9.2), nu de mine — pagina de ajutor a
  EUR-Lex despre refolosire nu mi s-a deschis azi (a venit altă pagină).
- **`robots.txt`:** `curia.europa.eu/robots.txt` (citit de mine): oprește doar o listă scurtă de documente anume
  (câteva cauze, după număr) și un dosar; restul e liber. **Acele documente nu se iau** (probabil cereri de ștergere a
  numelor). `publications.europa.eu/robots.txt` (Oficiul pentru Publicații, de unde se aduc în masă): `Allow: /`,
  oprite doar pagini de cont, coș și căutări cu parametri; serviciul de interogare nu e oprit.
  `eur-lex.europa.eu/robots.txt`: nu mi s-a dat (răspuns gol); `biblioteca` l-a citit pe 24 dec (`Crawl-delay: 10`,
  căi oprite) → **nu se adună de pe paginile EUR-Lex**, ci de la Oficiul pentru Publicații.
- **Mărimea — MĂSURAT** (o interogare de numărare la `publications.europa.eu/webapi/rdf/sparql`, azi 18:18; documente
  datate 2007–2012 care au un fișier în română):
  | felul | cu fișier HTML/XHTML în română | cu orice variantă românească |
  |---|---|---|
  | hotărâri | 3.516 | 4.238 |
  | concluzii ale avocaților generali | 1.126 | 1.128 |
  | ordonanțe | 1.064 | 1.281 |
  | **împreună** | **~5.700** | 6.647 |
  Pe ani, hotărâri cu variantă românească: 644, 637, 687, 711, 809, 750 (2007 → 2012).
  **Cuvinte — SOCOTIT, nemăsurat:** dacă o hotărâre are în medie ~6.500 de cuvinte, o concluzie ~10.000 și o ordonanță
  ~2.500 (presupunerile mele, de verificat pe o probă de 30), ies **~35 de milioane de cuvinte** (între 25 și 45).
- **Forma:** XHTML / HTML, parte și Formex (XML-ul Oficiului: 2.132 de hotărâri, 1.077 de concluzii), PDF. Se aduc
  document cu document, după identificatorul CELEX, de la Oficiul pentru Publicații (lista vine dintr-o interogare).
  Nu există o singură arhivă: programul de adus trebuie scris (ritm blând, cu pauze).
- **Riscuri:** (1) **nume de oameni obișnuiți** — părțile din cauze sunt uneori persoane fizice, cu numele în titlu și
  în text (abia din 2018 Curtea le ascunde în trimiterile preliminare) → fie semn/înlocuire a numelor de persoane, fie
  doar cauzele între firme, state și instituții; (2) e **traducere** (oficială, de oameni; tăietura Î9 — sfârșitul lui
  2012 — e respectată); (3) limbaj juridic foarte uniform: 35 de milioane de cuvinte din același registru pot apăsa
  prea tare pe felul de a vorbi al lui Kronos → raft separat „drept UE”, cu pondere hotărâtă de centru; (4) părți de
  politică (azil, sancțiuni) — semnul `DELICAT` obișnuit.
- **Verdict: trece**, dacă (a) centrul spune ce facem cu numele persoanelor fizice și (b) documentele oprite în
  `robots.txt` rămân afară. E **cea mai mare sursă cu verdictul „trece” găsită azi**.

### 3.2 Jurisprudența dinainte de 2007 tradusă în română — **mică; de luat odată cu 3.1**
- **Ce e:** hotărârile „istorice” ale Curții (dinainte de aderare), traduse în română pentru aderare.
- **Mărimea — MĂSURAT** (aceeași interogare): cu fișier în română sunt doar **~54 de hotărâri și ~93 de concluzii**
  la Oficiul pentru Publicații (deși ~8.900 de hotărâri vechi au o „variantă” românească în catalog, cele mai multe
  fără fișier — probabil doar titlul). SOCOTIT: sub 1,5 milioane de cuvinte. Colecția de pe site-ul Curții n-am numărat-o.
- **Licența, `robots.txt`, riscuri:** ca la 3.1. **Verdict: trece**, dar nu merită un program separat.

### 3.3 Jurnalul Oficial al UE, seria C, în română, până în 2012 — **deja făcut (2007–2011); rămâne doar 2012**
- Seria C (comunicări, avize, rezumatele cauzelor) din mai 2004 – dec 2011 e **deja** în DGT-Acquis (catalog 9.3:
  15.436 de acte, 22,3 milioane de cuvinte, predate pe 27 dec). Nu se mai aduce o dată.
- **Rămâne anul 2012**, care e în DGT-TM (catalog 9.12, întrebarea Î69: 6 arhive, 592 MB cu toate limbile).
  N-am ce adăuga: răspunsul la Î69 hotărăște.
- **Verdict:** nimic nou de făcut aici.

---

## Pasul 4 — Literatură română în domeniu public, în afara Wikisource

### 4.1 ELTeC-rom (colecția de romane românești 1840–1920) — **trece (86 din 100 de romane)**
- **Ce e:** 100 de romane românești vechi (haiduci, mistere, romane istorice; Eminescu, Macedonski, N. D. Popescu,
  Bucura Dumbravă ș.a.), text întreg, marcat TEI. Făcut la Iași (Universitatea „Al. I. Cuza”), în proiectul european
  COST „Distant Reading”. Proză lungă, exact ce lipsește pe lângă Wikisource — felul (a).
- **Licența, citită de mine:** `raw.githubusercontent.com/COST-ELTeC/ELTeC-rom/master/README.md` — toate textele sunt
  în domeniul public, iar marcajul e CC BY 4.0. Citat: „All texts included in this collection are in the public
  domain.” Pe Zenodo (`zenodo.org/records/4662599`, versiunea 0.9.0 din aprilie 2021) scrie „Other (Open)”.
- **`robots.txt`:** `zenodo.org/robots.txt` (citit): fișierele înregistrărilor sunt îngăduite, `Crawl-delay: 10`.
  **Greșeala mea:** am cerut întâi `zenodo.org/api/records/…` și abia apoi am citit `robots.txt`, care oprește `/api`
  (în afara fișierelor); n-am folosit nimic de acolo — mărimea de mai jos e din pagina obișnuită a înregistrării.
- **Mărimea:** **100 de texte, 5.951.910 cuvinte** (SCRIS DE SURSĂ: tabelul `distantreading.github.io/ELTeC/rom/`,
  starea din 2022-10-05). Arhiva de pe Zenodo: 13,7 MB (95 de romane, versiunea din 2021).
  **După regula celor 70 de ani** (MĂSURAT de mine pe tabelul sursei, din anii scriși lângă autori):
  | | romane | cuvinte |
  |---|---|---|
  | autor mort până în 1955 | **86** | **5.336.764** |
  | autor mort după 1955 (Agârbiceanu †1963, Sarina Cassvan †1978) | 2 | 207.421 |
  | fără anul morții (6 anonimi sau pseudonime, 6 autori fără an) | 12 | 407.725 |
- **Forma:** TEI XML, un fișier pe roman (un `.zip` pe Zenodo sau depozitul Git).
- **Riscuri:** (1) textele au fost **scanate și citite cu un program de recunoaștere a literelor, apoi curățate de
  mână** (scrie în README, cu numele celor care au curățat) — nu e text „scris de un model”, dar pot rămâne greșeli
  de literă → proba de 30 hotărăște; (2) ortografie veche (ca la Wikisource, Î1: rămâne cum e); (3) cele 2 romane cu
  autor mort după 1955 **ies**; cele 12 fără an — de întrebat (anonimele din 1865–1894 sunt aproape sigur libere,
  dar regula cere anul); (4) Eminescu, „Geniu pustiu” și alte câteva sunt probabil și în Wikisource → de scos dublurile.
- **Verdict: trece** pentru cele 86 (5,3 milioane de cuvinte). O singură arhivă mică, format curat: **cel mai ieftin
  câștig de azi**.

### 4.2 RoDraCor (teatru românesc 1840–1944, pe DraCor) — **trece, dar peste jumătate e deja la noi**
- **Ce e:** 93 de piese în română (Alecsandri 37, Iorga 17, Caragiale 9, Hașdeu, Delavrancea, Slavici, Sebastian…),
  marcate TEI, cu replicile despărțite pe personaje — felul (d), dialog scris de oameni. Făcut la Sibiu (proiectul METRA).
- **Licența, citită de mine:** fișa corpusului la `dracor.org/api/v1/corpora/ro` scrie **CC0**; README-ul
  `raw.githubusercontent.com/dracor-org/rodracor/main/README.md` numește editorii și perioada (1849–1944).
- **`robots.txt`:** `dracor.org/robots.txt` oprește doar `/api/corpora/` (forma veche) și `/api/v0/`; restul e liber.
  Textele stau și în depozitul Git al proiectului.
- **Mărimea — SCRIS DE SURSĂ** (aceeași fișă): **93 de piese, 924.319 cuvinte** (898.988 în replici).
  **De unde sunt luate** (MĂSURAT pe fișă): **53 din Wikisource** (le avem deja pe raftul B3 — 28 de piese — sau în
  arhiva de pe TUF), **40 din biblioteci** (Dacoromanica 18, BCU 8, Biblioteca Metropolitană 5, BCU Iași 4 ș.a.) —
  acestea sunt partea nouă: SOCOTIT ~400.000 de cuvinte (40 / 93 din total).
- **Riscuri:** (1) regula celor 70 de ani: autorii pe care îi știu au murit toți până în 1946 (ultimul: Victor Ion
  Popa), dar **anii sunt din memoria mea, nu citiți** — fișa dă identificatorul Wikidata al fiecărui autor, deci se
  verifică ușor; doi autori nu-i cunosc (D. V. Manio, Ioan Dumitrescu-Movileanu) → de verificat; (2) piesele din
  biblioteci vin din scanări citite cu program și corectate; (3) una are sursa „Scribd” → de scos, proveniență neclară.
- **Verdict: trece** pentru piesele din biblioteci, după verificarea anilor; cele din Wikisource — doar dacă forma lor
  (replici curate) e mai bună decât a noastră.

### 4.3 Bibliotecile digitale cu scanări (BCU Cluj, Biblioteca Digitală a Bucureștilor, Biblioteca Națională, Moldavica) — **nu trec deocamdată**
- **BCU Cluj** (`dspace.bcucluj.ro`, citit de mine): 292.063 de documente cu fișier (MĂSURAT pe pagina de pornire),
  mai ales periodice vechi; în subsol doar „Copyright © BCU Cluj”, **nicio licență de refolosire scrisă**;
  `robots.txt` lasă citirea, oprește căutarea și o listă de programe de copiat site-uri. Fișierele sunt PDF-uri din
  scanări (textul, unde există, e ieșirea brută a programului de citit literele).
- **Biblioteca Digitală a Bucureștilor** (`digibuc.ro`): pagina de pornire e doar un meniu al programului de arhivă,
  `robots.txt` lipsește (404), condiții de folosire n-am găsit.
- **Biblioteca Națională** (`bibnat.ro`): `robots.txt` liber; are o pagină „Termeni și condiții de utilizare a bazelor
  de date”, necitită (pagina Bibliotecii Digitale mi-a dat eroare).
- **Moldavica** (Biblioteca Națională a R. Moldova, `moldavica.bnrm.md`): „Copyright © BNRM”, fără licență scrisă,
  fără `robots.txt`.
- **Colecțiile de PDF-uri de pe Zenodo din care s-a făcut ELTeC-rom** („Hajduks Library”, „PopLite_ShadowRepo”,
  „Biblioteca DHL_Iasi”; citite 3 înregistrări): scanări PDF, la două dintre ele fișierele sunt închise (se cere
  acces cu motivare); textul curat e deja în ELTeC-rom → nimic de luat de acolo.
- **Verdict: nu trec deocamdată** — gratuit nu înseamnă liber (ca la Presa Universitară Clujeană), iar textul ar fi
  citire brută de program, autor cu autor neverificat. Dacă centrul le vrea, drumul cinstit e o **cerere scrisă** către
  bibliotecă pentru cărțile cu autor mort de peste 70 de ani — e treaba lui Adrian, nu a noastră.

### 4.4 Culegeri de pe Hugging Face care par libere, dar nu sunt — **nu trec**
- **`readerbench/ro-stories`** (citit README): 1.263 de povestiri de la 19 autori, etichetă Apache-2.0 — dar printre
  autori sunt și oameni în viață, iar eticheta e pusă pe culegere, nu dată de autori; partea veche (Creangă,
  Caragiale, Slavici) e oricum în Wikisource.
- **`littlewho/Rupert`** (citit README): poezie românească „scraped from the web”, etichetă MIT, fără nicio vorbă
  despre drepturile poeților.
- **„The Romanian Language Repository”** (`lmidriganciochina.github.io/romaniancorpus`): ~5,5 milioane de cuvinte de
  la 381 de autori; pagina nu scrie nicio licență.
- **Verdict: nu trec** (licența nu acoperă textele; aceeași judecată ca la FuLG).

---

## Pasul 5 — Republica Moldova (textele oficiale; revistele sunt la pasul 1)

**Legea:** `biblioteca` a citit Legea 139/2010 (art. 8: documentele oficiale nu sunt ocrotite) și a notat că e
„înlocuită”. Am aflat azi de ce lege: **Legea nr. 230 din 28.07.2022** privind dreptul de autor și drepturile conexe,
în vigoare din 9 oct 2022, care abrogă Legea 139/2010 (citit prin unealta de citire pe
`wipo.int/wipolex/en/legislation/details/21987`). **Textul ei nu l-am putut deschide** (fișierul nu se dă roboților),
deci articolul despre documentele oficiale din legea nouă rămâne **DE RECITIT**. Până atunci, la tot ce e mai jos
verdictul nu poate fi „trece”.

| sursa | ce am citit azi | verdict |
|---|---|---|
| **Curtea Constituțională** (`constcourt.md`) — hotărâri, decizii, avize, sesizări, 1995–2026, în română (și rusă, engleză), baza „CCDOC” | `robots.txt`: `Allow: /` (oprite 3 dosare tehnice); subsol „Toate drepturile rezervate”; pagină de condiții nu există; lista bazei se încarcă doar în browser → mărime nemăsurată | **de întrebat** (legea nouă necitită; mențiunea din subsol). Cea mai curată sursă oficială moldovenească la care am ajuns |
| **Monitorul Oficial al R. Moldova** (`monitorul.gov.md`) | `robots.txt`: nimic oprit; edițiile sunt listate, dar site-ul vinde abonamente („Cumpărați Monitorul”, autentificare); subsol „Toate drepturile rezervate” | **de întrebat**, mai degrabă nu (text cu plată) |
| **Portalul legilor** (`legis.md`) | `robots.txt` → 403, pagină de verificare (la fel ca pe 24 dec) | **nu se adună** |
| **Parlamentul** (`parlament.md`), **Guvernul** (`gov.md`) | pagină de verificare „nu ești robot” în locul site-ului (la `gov.md` `robots.txt` se citește, pagina nu) | **oprit** (regula noastră) |
| **Portalul instanțelor** (`instante.justice.md`) | `robots.txt`: `Crawl-delay: 10`; hotărâri cu numele părților | **nu** (date personale) |
| **Biroul Național de Statistică** (`statistica.gov.md`) | pagina de condiții (`/en/copyright-139.html`): conținutul site-ului e sub **CC BY 4.0**, și comercial, cu sursa; `robots.txt`: nimic oprit | **licența trece**; dar sunt mai ales cifre și comunicate scurte — puțin text bun; mărime nemăsurată |
| **Portalul de date deschise** (`date.gov.md`) | 1.237 de seturi, 17.640 de resurse (SCRIS DE SURSĂ); folosire liberă, și comercială, cu licența fiecărui set; `robots.txt` liber | licența trece, dar sunt **tabele, nu text** |
| **IBN** (`ibn.idsi.md`, biblioteca națională de articole științifice) | `robots.txt`: `Content-Signal: search=yes,ai-train=no` | **nu trece** — păcat: e locul unde stau toate revistele moldovenești la un loc; revistele rămân de luat una câte una, de pe site-urile lor (pasul 1) |
| **Moldavica** (biblioteca digitală) | vezi 4.3 | nu deocamdată |

---

## Tabelul final — în ordinea „cuvinte bune pe oră de muncă”

„Cuvinte” = cele din fișe (MĂSURAT / SCRIS DE SURSĂ / SOCOTIT, cum scrie acolo). **„Ore” sunt socoteala mea, din
burtă** (scrisul programului de adus, curățarea, proba de 30), nu măsurători — ordinea contează, nu cifra.

| loc | sursa | fișa | cuvinte românești | ore (părerea mea) | cuvinte pe oră | verdict | ce o ține în loc |
|---|---|---|---|---|---|---|---|
| — | **Stenogramele Parlamentului 1996–2018** (ELRC-SHARE) | 2.6 | 75 mil. SCRIS DE SURSĂ | ~4 (un singur fișier CSV) | ~19 mil. | **de întrebat** | copie a `cdep.ro`; reguli necitite; politică |
| 1 | Curtea de Justiție a UE, 2007–2012 (hotărâri, concluzii, ordonanțe) | 3.1 | ~35 mil. SOCOTIT (25–45); ~5.700 de documente MĂSURAT | ~12 | ~3 mil. | trece, cu condiții | hotărârea despre numele persoanelor fizice; pondere (registru juridic) |
| 2 | ELTeC-rom, 86 de romane 1840–1920 | 4.1 | 5.336.764 SCRIS DE SURSĂ | ~3 | ~1,8 mil. | trece | proba de 30 (greșeli de literă); dublurile cu Wikisource |
| 3 | *Studia Universitatis Moldaviae*, 4 serii | 1 | ~21,7 mil. SOCOTIT (16–27) | ~20 | ~1 mil. | **de întrebat** | pe articolele vechi scrie doar „©” (`e25-surse-ro2`); PDF; fără OAI |
| 4 | *Sociologie Românească* | 1 | ~5,4 mil. SOCOTIT | ~6 | ~0,9 mil. | trece, cu întrebare | licența pentru anii vechi (acces deschis „din 1990”) |
| 5 | Celelalte 4 reviste „trece” din R. Moldova și 6 din România (Buletinul AȘM medical, Polis, Diacronia, Tyragetia ș.a.) | 1 | ~4,9 mil. SOCOTIT după DOAJ, împreună (Buletinul AȘM singur: ~9–10 mil. după `e25-surse-ro2`) | ~27 (câte un program mic pe site) | ~0,19 mil. | trece, cu întrebare | multe site-uri mici; medicina |
| 6 | RoDraCor, cele 40 de piese care nu vin din Wikisource | 4.2 | ~0,4 mil. SOCOTIT | ~2 | ~0,2 mil. | trece | anii morții autorilor, de citit pe Wikidata |
| 7 | 4 reviste din România cu licența doar pe fișa DOAJ (RTSA, Symbolon, Farmacist.ro, Psihiatru.ro) | 1 | ~3,2 mil. SOCOTIT | ~10 + cititul licențelor de un om | ~0,3 mil. | de întrebat | pagina de licență |
| 8 | Jurisprudența UE dinainte de 2007, în română | 3.2 | sub 1,5 mil. SOCOTIT | ~1 (cu programul de la 3.1) | — | trece | se ia odată cu 3.1 |
| — | Curtea Constituțională a României | 2.1 | nemăsurat (904 decizii doar în 2021) | ? | ? | de întrebat | site-ul nu se citește din cloud → de citit de pe TUF |
| — | Curtea Constituțională a R. Moldova; CNCD; CNSC; Avocatul Poporului | 5, 2.4 | nemăsurat | ? | ? | de întrebat | „toate drepturile rezervate” pe site; legea nouă a R. Moldova necitită |
| — | Biroul de Statistică al R. Moldova (CC BY 4.0) | 5 | puțin text | — | mic | licența trece | mai ales cifre |

**Ce nu trece** (pe scurt; amănuntele în fișe): CEDO în română (necomercial), Ministerul Justiției / portalul
instanțelor / Curtea de Conturi / CSM (`ai-train=no` sau roboți AI opriți), Monitorul Oficial (calea textului oprită
în `robots.txt`), IBN din R. Moldova (`ai-train=no`), `legis.md` / `parlament.md` / `gov.md` (pagină de verificare),
bibliotecile digitale cu scanări (fără licență scrisă), culegerile „libere” de pe Hugging Face cu autori în viață,
cele 55 + 5 reviste NC / ND, 3 reviste cu `ai-train=no`.

**Socoteala mare (SOCOTIT, cu toate presupunerile de mai sus):** locurile 1, 2, 4, 5 și 6 (cele cu „trece”) adună
**în jur de 55–60 de milioane de cuvinte românești** (35 + 5,3 + 5,4 + ~5–12 + 0,4), din care două treimi sunt drept
european tradus; cu *Studia* (dacă revista confirmă licența) ar fi ~80. Din golul de 100–150 de milioane rămâne deci
cam jumătate neacoperit. Cele mai bune urme pentru rest: **stenogramele
Parlamentului de pe ELRC-SHARE (75 de milioane, 2.6 — dacă centrul le primește, golul aproape se închide)**, Curtea
Constituțională a României (de pe TUF) și revistele nemăsurate (Transilvania ș.a.).

## Întrebări pentru centru (le-am trecut și în stare)
1. **Numele persoanelor fizice din hotărârile Curții UE** (3.1): înlocuire cu semn, doar cauzele fără persoane fizice,
   sau deloc?
2. **Reviste CC BY: și articolele dinainte ca revista să scrie licența?** (pasul 1, riscul 1)
3. **ELTeC-rom: cele 12 romane fără anul morții autorului** (anonime din 1865–1920) — intră sau nu? Și: textul citit
   de program și curățat de mână înainte de 2021 e primit (ca la Wikisource)?
4. **Curtea Constituțională a României:** poate Laboratorul să citească de pe TUF `robots.txt` și condițiile `ccr.ro`?
5. **Stenogramele Parlamentului de pe ELRC-SHARE** (2.6, 75 de milioane de cuvinte, etichetă „Public Domain”): le
   primim, deși sunt copia unui site (`cdep.ro`) ale cărui reguli nu le putem citi din cloud? Și cu ce pondere, fiind
   politică?
6. **Mențiunea „toate drepturile rezervate” pe site-urile instituțiilor** (CCR Moldova, CNSC, Avocatul Poporului) față
   de legea care lasă libere textele oficiale: aceeași hotărâre ca la Senat („nu”)?

## Ce n-am făcut (cinstit)
- N-am deschis niciun articol, nicio hotărâre și niciun roman: **limba, calitatea și mărimea reală a textului nu sunt
  măsurate pe probă** nicăieri în fișele de azi. Proba de 30 rămâne de făcut la fiecare sursă înainte de rețetă.
- Mărimea în octeți a hotărârilor UE am încercat s-o măsor cu `HEAD` pe 120 de documente: serverul nu spune mărimea
  → cuvintele de la 3.1 rămân SOCOTITE.
- Pagina EUR-Lex despre refolosire, legea nouă a R. Moldova (230/2022) și condițiile Bibliotecii Naționale: nu s-au
  deschis. Site-urile `.ro` de la 2.2: nicio informație.
- Greșeală: la Zenodo am cerut o adresă `/api/…` înainte să citesc `robots.txt`, care o oprește (o singură cerere;
  n-am folosit răspunsul).
- Hugging Face, GitHub și CLARIN nu le-am căutat sistematic pentru alte corpusuri românești; Internet Archive deloc.
  ELRC-SHARE l-am atins abia la sfârșit (2.6): merită o trecere întreagă prin lista lui de resurse românești.
- Fișele ELRC-SHARE și legea R. Moldova le-am citit prin unealta de citire, care mi-a dat **copii păstrate** ale
  paginilor (nu proaspete) — de recitit înainte de orice rețetă.
