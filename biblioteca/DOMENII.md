# Biblioteca pe domenii (C-219) — ce avem, ce se mai poate lua, cât

Scris de sesiunea `biblioteca`, 30 dec 2026, 23:33–23:58 (tura a cincizeci și șasea), la comanda C-219 (Adrian, 30 dec
23:25: „text de calitate… proverbe, tâlcuri, sfaturi, raționament, cultură generală, fapte despre lume… fizică, chimie,
geografie, natură, știința de bază… filosofie, socializare, biografii despre oameni mari cu caracter… credința în Dumnezeu
și ce îi face pe oameni să fie buni… câteva pasaje din Biblie”). **Nimic nu e „aprobat” aici**: ce intră și ce se scoate
hotărăște Adrian; centrul semnează rafturile. Cifrele: **MĂSURAT** (numărat de un program, pe TUF sau la mine), **SCRIS DE
SURSĂ**, **SOCOTIT** (de mine, cu regula lângă). Niciun text din surse nu e în hub.

**Domeniile** (le folosesc la fel peste tot, și în `potrivire/domenii_c219.tsv`): **D01** povești, proverbe, tâlc, sfaturi ·
**D02** raționament, filosofie · **D03** cultură generală, fapte despre lume · **D04** fizică, chimie, știința de bază ·
**D05** geografie · **D06** natură · **D07** socializare (oameni împreună, conversație) · **D08** biografii · **D09** credință,
ce îi face pe oameni buni · **D10** Biblia. Restul: „altele” (drept, politică, literatură, programare, inginerie).

## 1. Ce e „gata” azi, pe domenii (din `GATA-PENTRU-KRONOS.md` §1, §1c; cuvinte MĂSURATE pe TUF)
| domeniu | raftul | limba | cuvinte | licența (citită în pagina sursei) |
|---|---|---|---|---|
| altele — literatură (în ea: D01, D02, D09 pe bucăți, vezi dedesubt) | literatură veche RO (Wikisource) | ro | 15.510.960 | CC BY-SA 4.0; opere în domeniul public (autor și traducător morți de peste 70 de ani) |
| D01 | folclorul lui Alecsandri (1866) | ro | 38.902 | CC BY-SA 4.0; text în domeniul public |
| D01 | proverbe românești (Wikicitat) | ro | 1.145 de proverbe (cuvinte nenumărate, puține) | CC BY-SA 4.0 |
| D05 | Wikivoyage RO | ro | 107.382 | CC BY-SA 4.0 |
| altele — drept | DGT-Acquis 2004–2011 · DGT-TM 2012 · Curtea UE 2007–2012 · legi istorice | ro | 22.340.464 · 4.472.103 · 11.799.586 · 65.844 = **38.677.997** | cesiunea Comisiei (Decizia din 12 dec 2011); pagina „Drepturi de autor” a Curții; Legea 8/1996 art. 9 lit. b |
| altele — politică (dezbateri) | Europarl v7 2007–2011 | ro | 9.569.243 | avizul juridic al Parlamentului European |
| D07 (vorbele lui Adrian) | „datele noastre”: ChatGPT, Claude, canale, cărți | ro | 83.326 | ale lui Adrian (fiecare cu eticheta lui) |
| D07 | Taskmaster-1 · MultiWOZ 2.0 (dialoguri scrise) | en | 769.903 · 1.362.213 | CC BY 4.0 · MIT |
| D02 | raționament EN (Gutenberg vechi, Boole, Rouse Ball, *forall x*) | en | 2.822.025 | domeniu public; CC BY 4.0 |
| D04 + altele (științe și scris, cărți vechi) | Gutenberg treptele 6 + 7 (1.287 de cărți) | en | 83.384.904 | domeniu public |
| D04 | manual de fizică *Light and Matter* (Crowell) | en | 243.190 | CC BY-SA 3.0 |
| altele — inginerie · programare | Kuphaldt · SICP, Go, Rust, Python, PostgreSQL | en | 618.971 · 3.031.441 | CC BY 4.0 · licențele lor |

**Româna „gata” pe domenii (SOCOTIT din rândurile de sus, 63.904.484 de cuvinte):** drept **60,5 %** (38,68 mil.), literatură
veche **24,3 %** (15,55 mil., cu Alecsandri), politică **15,0 %** (9,57 mil.), geografie 0,2 % (0,11 mil.).
**În domeniile lui Adrian, în română, „gata” e aproape doar literatura veche.** Fizică, chimie, natură, filosofie,
biografii, credință: **0 cuvinte pe raft în română** — de aici începe C-219.

**Ce e în literatura veche, pe bucăți** (MĂSURAT la mine pe 24 dec, `rafturi/wikisource-ro.md` §4; doar unde categoria spune
genul — cele mai multe pagini au doar categoria autorului): basme, povești și legende 202 de texte (3,2 MB, ~0,5 mil. de
cuvinte SOCOTIT la ~6,5 octeți pe cuvânt) → D01; fabule 101 → D01; eseuri, critică, filosofie 7 (1,6 MB; în ele *Opere
filosofice* ale lui Conta, *Curs de filosofie a religiei*) → D02 / D09; scrieri religioase pomenite în fișă → D09.
**Deoparte (nu intră, dar sunt pe TUF):** „știri vechi” (Wikiștiri, 108.032, D03, fapte datate), Biblia de la București 1688
(846.082, D10, Î51 la Adrian), discuțiile Wikipediei (2.128.152, D07, Î71), romanele ELTeC (4.456.581, literatură, Î74),
Taskmaster-3 (1.703.515, en, D07).

## 1b. Wikipedia RO pe domenii — MĂSURAT (31 dec 2026, Laborator M-99, rețeta `retete/wikipedia-ro-domenii/` v0.1; judecata §7)
**Nu e pe raft încă** (Î88 (2)–(4) deschise; fără proba de 30). Copia din 1 dec 2026, desfacerea „plin” v7; s-au scos înainte:
articolele făcute de program (71.548), oamenii în viață (24.358), cele sub 300 de caractere (143.418). „W2” = articolul era și
în copia din 2023 pe care Kronos a învățat-o deja (în forma de atunci); „nou” = nu era. „Ciot” = sub 100 de cuvinte. „Calitate”
= articolele votate de comunitate („de calitate”, „bune”). Cuvintele MĂSURATE; procentele SOCOTITE de mine din ele.
| domeniu | articole | cuvinte | în W2 (din cuvinte) | **nou** (cuvinte) | cioturi (din articole / din cuvinte) | calitate (art. · cuvinte) |
|---|---|---|---|---|---|---|
| D01 povești, proverbe, tâlc | 825 | 0,60 mil. | 84 % | 0,09 mil. | 8 % / 1 % | 2 · 0,01 mil. |
| D02 raționament, filosofie | 8.080 | 7,46 mil. | 78 % | 1,61 mil. | 10 % / 1 % | 23 · 0,15 mil. |
| D03 cultură generală, fapte | 45.792 | 38,77 mil. | 83 % | 6,63 mil. | 12 % / 1 % | 162 · 1,28 mil. |
| D04 fizică, chimie, știința de bază | 41.642 | 12,94 mil. | 82 % | 2,28 mil. | **66 %** / 14 % | 55 · 0,33 mil. |
| D05 geografie | 45.566 | 22,55 mil. | 91 % | 2,00 mil. | 23 % / 3 % | 88 · 0,73 mil. |
| D06 natură | 18.117 | 12,94 mil. | 77 % | 2,91 mil. | 18 % / 2 % | 55 · 0,28 mil. |
| D07 socializare | 9.358 | 9,40 mil. | 82 % | 1,72 mil. | 9 % / 1 % | 27 · 0,22 mil. |
| D08 biografii (fără oameni în viață) | 45.377 | 29,10 mil. | 89 % | 3,21 mil. | 14 % / 2 % | 109 · 0,84 mil. |
| D09 credință, religie | 14.977 | 10,89 mil. | 89 % | 1,21 mil. | 15 % / 1 % | 38 · 0,30 mil. |
| **D01–D09, o dată fiecare articol** | **170.699** | **93,77 mil.** | 86 % | **13,33 mil.** | 30 % / 4 % | **362 · 2,56 mil.** |
| (alături) matematică · așezări · politică | 8.058 · 75.798 · 11.021 | 5,68 · 13,82 · 12,56 mil. | 82 · 91 · 82 % | 0,99 · 1,20 · 2,29 mil. | 28 · 68 · 9 % din art. | 26 · 13 · 57 art. |
**Atenție la adunare:** un articol poate sta pe mai multe domenii (de ex. un fizician: D04 și D08), deci coloanele nu se adună;
rândul „D01–D09” numără fiecare articol o singură dată (suma pe rânduri ar da 144,6 mil., cu 50,9 mil. numărate de două ori).
**Ce înseamnă pentru ținta C-219 (încă 20–50 mil. în română):** doar partea **nouă** dă **13,3 mil.** (sub țintă); cu tot cu
articolele văzute în W2 (în forma din 2026, mai lungă) dă **93,8 mil.**; doar cele votate de comunitate dă 2,6 mil. Fără
cioturi: 90,4 mil. Alegerea e la Î88 (2).

## 2. Sursele noi, pe domenii (C-219 (A)(1)) — întâi cele mari și sigure
„Licența” = citită de mine azi, cu pagina; „DE RECITIT” = luată de la altă sesiune, necitită de mine azi (nu intră în nicio
rețetă până o citesc). Coloana „cât de curat” spune ce știu, nu ce sper.
| dom. | sursa | licența | cuvinte așteptate | cât de curat | starea / ce trebuie |
|---|---|---|---|---|---|
| **D01–D09** | **Wikipedia RO, copia 1 dec 2026, pe domenii** (rafturile B2 → domenii; deja pe TUF, nimic de adus) | CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, recitit 30 dec 23:44) | **93,8 mil. MĂSURAT** (31 dec, §1b), din care **13,3 mil. noi** față de W2 | curat la desfacere „plin”; în D04 două treimi din articole sunt cioturi; articolele făcute de roboți și oamenii în viață scoși | **numărat** (M-99, V1–V8 trec); **Î88** (2)–(4) |
| D01–D09 | același, **doar articolele cu semn de calitate al comunității** („Articole de calitate”, „Articole bune”) | ca mai sus | **2,56 mil. MĂSURAT** (362 de articole numărate; 692 au semnul în toată copia) | ales de oameni, după votare | numărat în aceeași rulare |
| D10 (D09) | **Biblia 1914, ediția Sfântului Sinod** (Wikisource RO, `Biblia 1914`, 81 de pagini) — **găsită azi**; e în arhiva `rowikisource` aflată deja pe TUF, scoasă de regula „traducere fără traducător” | paginile CC BY-SA 4.0; tipăritura din 1914, fără nume de traducători (instituție) | **854.113 de cuvinte în 80 de cărți** (SOCOTIT cu un program de probă în Python, pe cele 3 fluxuri ale arhivei care o au, aduse azi în sesiune, fără antet, trimiteri și marcaj; 7.288.830 de octeți de wikitext MĂSURAȚI în tabelul `page`). Pe bucăți: Evangheliile 79.643, Psaltirea 39.778, Pildele 15.663, Eclisiastul 5.369, Iov 17.557, Înțelepciunea lui Solomon 9.781, Sirah 25.698, Faptele Apostolilor 22.829 | text cules curat, diacritice ș/ț; scrierea din 1914 („erà”, „pre”, „Avraàm”); trimiteri între versete (de scos prin program); pagina nu spune după ce exemplar s-a cules | **Î89** — cea mai apropiată de „vorbele de azi” dintre Bibliile libere |
| D10 | Biblia Cornilescu (1921 / 1924), și în Wikisource (70 de pagini, 5.719.469 de octeți) | — | — | — | **nu**: Cornilescu a murit în 1975 (Wikipedia EN, copie păstrată din 4 sep 2026: „4 April 1891 – 1975”) → liberă din 2046; `NU-SE-POATE.md` |
| D07 | *Sociologie Românească* (revistă, din 1990) | CC BY 4.0 pe pagina fiecărui articol, și la cele din 1990 (pusă de site; „Authors retain copyright”); nimic în PDF — **recitit 31 dec**, `rafturi/reviste-ro.md` §4 | **mult sub 5,4 mil.**: 1990–2003 scanări fără text, din 2019 mai mult engleză (MĂSURAT pe 16 articole); româna 2004–2022 nemăsurată | PDF cu text din 2004; registru academic | **Î91** (recomand doar 2020–2022) |
| D02 | ***Studii de istorie a filosofiei românești*** (SIFR, Institutul de Filosofie „C. Rădulescu-Motru”) | „Versiunea online a SIFR deține licența … CC-BY” (pagina „Politica SIFR”, citită 31 dec); DOAJ: din 2020 | **~0,6–0,8 mil.** cu tot (SOCOTIT: 130 de articole MĂSURATE × ~5.000); 2020–2022: 39 de articole | text curat în PDF, numai română (2 / 2 citite); câteva bibliografii (liste) de scos | **Î91** (recomand 2020–2022) — singura filosofie românească liberă găsită |
| medicină | **Buletinul AȘM – Științe Medicale** (`bulmed.md`, Chișinău) | „Copyright (c) <anul> Bulletin…” + CC BY 4.0 pe fiecare articol, drepturile ale revistei (citit 31 dec pe 18) | ~9–10 mil. până în 2021 (după `e25-surse-ro2`) | PDF cu text la toți anii; 16 / 18 română | **Î91** (recomand 2005–2022, raft separat, anul pe text) |
| D03 | **Global Voices în română** (`ro.globalvoices.org`) | **CC BY 3.0**: pagina de republicare (`globalvoices.org/about/global-voices-attribution-policy/`, copie din 30 dec) și subsolul site-ului RO (citit 30 dec 23:45); excepție: fotografiile altora; `robots.txt` `Crawl-delay: 10`, fără oprire pentru noi | **mic: ~350 de articole până în 2022** (SOCOTIT: 79 de luni în harta site-ului × ~4,4 articole pe lună, din 10 luni numărate), **~0,3 mil.** | traduceri ale voluntarilor din engleză (cum se traduce, nescris) | **Î90** (părere): doar catalogat |
| D03 | comunicatele Guvernului R. Moldova 2014–2021 (`old.gov.md`) | CC BY-SA 4.0 (recitit 30 dec) | ~1,6 mil. (SOCOTIT de `e25-surse-ro2`) | HTML curat; politic | **Î87** (aștept) |
| D01 | proverbele lui Iuliu Zanne (1895–1912, 10 volume) | operă în domeniul public (Zanne † 1912) | mare (zeci de mii de proverbe, nenumărat) | **n-am găsit text**, doar poze: ParemioRom (`stel2.ub.edu/paremio-rom`) are doar fișa cărții; Diacronia doar un articol despre ea („Toate drepturile sînt rezervate”) | **nu acum**: `NU-SE-POATE.md` (fără text cules) |
| D01, D07 | teatrul RoDraCor (29 de piese noi) · romanele ELTeC | CC0 · domeniu public | 0,32 · 4,46 mil. (MĂSURAT) | OCR cu greșeli (24 / 30, 16 / 30) | Î76, Î74 (aștept) |
| D04 | cărți de popularizare a științei, vechi, în română (Antipa, Simionescu, Racoviță, Haret…) | domeniul public, după autor | — | **nicăieri ca text cu licență** (doar scanări la bibliotecile digitale, fără licență de refolosire — `NU-SE-POATE.md`); în Wikisource RO n-am găsit titluri ale lor (lista titlurilor din 1 dec, citită azi) | gol, spus cinstit |

**Ce nu există, cinstit:** în română, cu licență liberă, **nu am găsit nicio carte de fizică, chimie sau știința naturii
scrisă de oameni**, nici culegeri de povești cu tâlc în afara Wikisource, nici o Biblie în limba de azi. Wikipedia rămâne
singura sursă mare pentru D02–D09; în engleză le avem (Gutenberg t6, Crowell), dar Adrian cere română.

## 3. Socoteala față de ținta C-219 (încă 20–50 mil. de cuvinte în română)
- **Wikipedia pe domenii (Î88): 93,8 mil. cu tot, MĂSURAT** (31 dec, §1b) — ținta se atinge doar dacă intră și articolele pe care
  Kronos le-a văzut în W2 (în forma din 2023); **partea nouă e 13,3 mil.** (MĂSURAT), sub țintă singură.
- Biblia 1914 ~0,85 · *Sociologie Românească* mult sub 5,4 (scanări și engleză, 31 dec) · SIFR ~0,7 · `old.gov.md` ~1,6 ·
  Global Voices ~0,3 (toate SOCOTITE, cu întrebări); medicina din Buletinul AȘM (~9–10 mil.) e în afara domeniilor C-219.
- Pe drum, din afara C-219: stenogramele Camerei (75 mil., politică, refuzate de site, neocolite).

## 4. Pentru alegerea lui Adrian (ce s-ar putea scoate) — doar cifre, nu hotărăsc nimic
Din cele 63,9 mil. de cuvinte românești „gata”, **38,7 mil. (60,5 %) sunt drept european tradus oficial** și 9,6 mil.
(15 %) dezbateri politice; acestea sunt cele mai departe de domeniile lui Adrian. Ce se scoate și cu ce se înlocuiește
hotărăște el, după verdictul primei linii (`DECIZII.md` 30 dec 23:25); tabelul de la §1 îi dă cifrele.
