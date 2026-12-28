# Fișa „Gutenberg EN pe rafturi” (catalog 11.2, cu 9.6; treptele 6, 7, 11)

Scris de sesiunea `biblioteca`, 25 dec 2026, 08:36–08:55 (tura a șaisprezecea). Pagina pentru Adrian e §1; restul e pentru
centru. **Treptele 6 + 7 sunt „gata” din 28 dec 2026** (§9: 1.287 de cărți, 83.384.904 cuvinte, MĂSURAT pe TUF); restul
fișei e împărțirea pe rafturi după catalog, cu probele de așezare și probele de text.
Nicio carte adusă pe TUF; în hub nu e niciun text din cărți (doar numere, clase, subiecte, cifre).

## 1. Pe scurt, pentru Adrian
- Din cele **36.096** de cărți în engleză care trec regula celor 70 de ani (`retete/gutenberg-en/NUMARATOARE-EN.md`),
  **24.022** cad pe treptele 6, 7 și 11 (MĂSURAT): științe **1.246**, scris și limba engleză **183**, cultură și creație
  **22.593** (din ele 18.432 de cărți de literatură). Restul sunt pe alte trepte (istorie, geografie, drept, tehnică…),
  pentru pașii lor.
- **Mărimea (SOCOTIT dintr-o probă de 36 de cărți aduse și curățate):** științe ~80 mil. cuvinte, scris ~12 mil.,
  literatură ~1,3 miliarde, restul treptei 11 ~0,2 miliarde. Adică **cam de 2–3 ori tot textul românesc pe care îl avem**:
  engleza veche e cea mai mare rezervă de text scris de oameni pe care o putem lua. E peste 5 GB, deci aducerea cere centrul.
- Cărțile **sunt vechi** (autorii morți până în 1955): știința din ele e a vremii lor (în proba de științe, 4 din 30
  au idei depășite). Propun ca fiecare carte să poarte anul morții autorului (e deja în listă).
- **Scoase:** 33 pentru adulți sau de ură (MĂSURAT), 886 de traduceri la care catalogul nu scrie traducătorul (regula
  noastră). **Puse deoparte până răspunde centrul:** 316 despre rase, sclavie și sex — pot fi și bune, și urâte (**Î43**).

## 2. Licența și regulile site-ului
- Ca la 5.7 (`RETETA-RATIUNE.md`): cărțile sunt în domeniul public în SUA; licența din fișiere (§1.C, §1.E.2) cere doar să
  scoatem trimiterile la marca lor — le scoate `gutenberg_text` (G1). Pentru noi, în afara SUA: regula celor 70 de ani pentru
  **toți** oamenii cărții, din catalog (SCRIS DE SURSĂ).
- Catalogul: `https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv`, adus azi, 08:35: **21.303.820 o.**, SHA-256
  `585d9527f0e569be358c8941a811431c62794e22773bbb8088c1c464073c2841` (MĂSURAT; același cu cel numărat la 06:43).
  Pagina lor de cataloage îl dă pentru programe; `robots.txt` oprește doar căutarea (citite azi la 06:4x, tura trecută).
- Cărțile de probă (36): din oglinda oficială `gutenberg.pglaf.org`, câte o cerere la 2 secunde (ca în `RETETA-RATIUNE.md`).

## 3. Regula de așezare (scrisă înainte de numărătoarea finală; schimbată doar după probele de mai jos)
Programul-martor `retete/gutenberg-en/rafturi_en.py` + potrivirea `potrivire/gutenberg_en.tsv` (toate regulile, cu motivul).
1. Intră doar cărțile care trec regula celor 70 de ani și sunt puse pe site până la 31 dec 2022 (ca `numara_en.py`:
   ies tot **36.096** — MĂSURAT, aceeași cifră, deci aceeași regulă).
2. **Afară / semn** după subiectele bibliotecarilor (LCSH): conținut pentru adulți, de ură (§5); subiecte delicate → semn.
3. **Traducerile:** o carte dintr-o literatură străină (clasele PA, PG, PH, PJ, PK, PL, PQ, PT, sau subiect „Translations
   into English”) fără traducător scris în catalog → afară (HOTARARI, e25-p 3).
4. **Treapta 7, scrisul:** subiectul **începe** cu: letter writing, rhetoric, composition, style, report writing, authorship,
   public speaking, oratory, elocution, debates, journalism — și nu e roman, istorie, izvoare, anecdote sau umor.
5. **Clasa de bibliotecă** (LoCC, pusă de bibliotecarii lor): prima clasă a cărții care are rând în potrivire; o subclasă
   nescrisă se ia după litera ei (DA → D). Literatura (P*) se împarte după formă (umor, copii, teatru, poezie, proză, alte).
   La clasele de limbi mici (PB–PM), o carte fără „language” în subiecte e literatură tradusă (proba 11).

## 4. Cât e pe fiecare raft (MĂSURAT în catalog; cuvintele SOCOTIT)
| raft | cărți | | raft | cărți |
|---|---|---|---|---|
| t6-biologie | 723 | | t11-literatura-proza | 9.862 |
| t6-stiinta-generala | 124 | | t11-literatura-copii | 3.151 |
| t6-pamant-clima | 110 | | t11-literatura-alte (eseuri, scrisori, critică) | 1.919 |
| t6-astronomie | 106 | | t11-literatura-poezie | 1.483 |
| t6-fizica | 86 | | t11-literatura-teatru | 729 |
| t6-anatomie-fiziologie | 52 | | t11-literatura-tradusa (proză 808, alte 238, poezie 136, teatru 106) | 1.288 |
| t6-chimie | 45 | | t11-religie-teologie (**Î43 c**) | 1.840 |
| **treapta 6** | **1.246** | | t11-jocuri-umor | 788 |
| t7-limba-engleza (gramatici, dicționare, abecedare) | 112 | | t11-arta-arhitectura | 667 |
| t7-scris-retorica | 71 | | t11-filosofi-clasici | 436 |
| **treapta 7** | **183** | | t11-muzica | 249 |
| | | | t11-povesti-folclor | 135 |
| | | | t11-lingvistica | 46 |
| | | | **treapta 11** | **22.593** |
Celelalte (doar numărate, pentru pașii lor): t3 7.016 · t9 1.602 · t10 1.148 · t2 188 · t4 64 · t5 21 · reviste vechi deoparte
610 · fără raft (clasa Z: cărți despre cărți, tipar; AZ, AS, AM) 190 · afară 919 · semn 316. Total **36.096**.
Lista (doar numere: `Text#`, raft, anul morții): `manifeste/gutenberg-en-rafturi.tsv` (26.057 de rânduri: treptele 6, 7,
11, afară, semn). Lista întreagă (toate treptele, 36.096) se reface pe TUF cu același program: SHA-256
`6dc04860349a57a9c7cbd707c0a5ec0b096acc3260f0a214e54bfe63041d0e8c` (MĂSURAT).

**Cuvintele (SOCOTIT):** proba de 36 de cărți (luate la întâmplare pe grupe, sămânța 20261225): 35 au text simplu, 33 trec
de `gutenberg_text` (1 fără semnele de început/sfârșit, 1 sub 2.000 de cuvinte), **2.289.967 de cuvinte păstrate**
(MĂSURAT). Media pe carte: științe 67.771 (10 cărți), scris 71.755 (4), literatură 77.804 (13), restul treptei 11 52.294 (6).
Înmulțit cu cărțile și cu 33/36: **treapta 6 ~77 mil., treapta 7 ~12 mil., literatura ~1,31 miliarde, restul treptei 11
~0,20 miliarde de cuvinte** — grosier (probe mici, cărți foarte inegale: de la 3.100 la 153.901 de cuvinte).

## 5. Probele citite de mine
**A. Așezarea (titlu, clasă, subiecte; e raftul potrivit?)** — 30 de cărți la întâmplare pe raft:
| proba | rezultat | ce era greșit | ce am schimbat |
|---|---|---|---|
| treapta 6 | **30/30** pe raftul bun | 2 sunt vieți de oameni de știință (Darwin, Huxley), nu știință; **4 cu idei depășite** (Pământul gol pe dinăuntru, „urmele Creatorului” contra evoluției, culorile lui Goethe, *Micrographia* din 1665) | nimic (vezi Î43 b) |
| treapta 7, proba 1 | **24/30** | „authorship” prindea cearta despre cine a scris piesele lui Shakespeare, romane despre scriitori, o biografie, discursurile lui Lincoln | „conține” → „începe cu”, fără romane |
| treapta 7, proba 2 | **25/30** | scrisorile familiei Paston (sec. XV, izvoare de istorie: 4), o carte de critică | fără „-- history / -- sources / -- anecdotes” |
| treapta 7, proba 3 | **28/30** | o culegere de povestiri umoristice, amintiri cu povestiri; după probă am mai văzut un roman pentru copii | fără „-- humor”, fără „juvenile fiction” |
| treapta 11 | **39/40** | memoriile lui Mistral (tradus din provensală, clasa PC) la lingvistică | PB–PM fără „language” → literatură tradusă |

**B. Textul (30 de paragrafe la întâmplare din cele 33 de cărți curățate):** **26 curate**, 4 cu resturi (două trimiteri
de bibliografie, un titlu „ILLUSTRATIONS”, un rând de tipografie „NEW HAVEN:”), 0 altă limbă, 0 bănuială de text generat
sau tradus automat, 0 dubluri, 0 greșite. **26/30 e sub 9/10** → am scris regula **G16** în `gutenberg_text` (`--g16`,
oprită implicit; testul `g16_resturi`; fără ea ieșirea e aceeași la octet: SHA-256 `a5191458…` în ambele rulări, MĂSURAT):
titlul gol al unei liste de desene și trimiterile scurte de bibliografie (`p.` + cifră, trei cuvinte cu punct, fără verb) ies.
Pe cele 35 de cărți scoate **130 de paragrafe, 1.115 cuvinte (0,05 %)**, MĂSURAT; din 30 de paragrafe scoase luate la
întâmplare, 29 erau într-adevăr resturi (unul era o intrare de dicționar de argou cu trimitere).
**Proba 2 (G16 pornită, alte 30 de paragrafe, sămânța 1608): 27 curate**, 3 cu resturi (un număr de capitol „XI.” singur;
două cu marcajul `~cuvânt~` al unei cărți, dicționarul de argou 42108), 0 altă limbă, 0 generat sau tradus automat,
0 dubluri, 0 greșite. Trei paragrafe sunt din *King John* după ediția din 1623, cu ortografia de atunci („haue”, „vp”):
text adevărat, dar vechi — de ținut minte pentru treapta 7. **27/30 = 9/10:** pragul e atins pe probă; declararea raftului
„gata” rămâne a centrului (punctul 8), după proba pe cărțile aduse pe TUF. De încercat: `~cuvânt~` → cuvânt (G0c).

## 6. Ce rămâne
- **Î43** (părerea centrului): semnele (rase, sclavie, sex), vechimea științei, religia, revistele de umor din anii '20.
- G0c (marcajul `~…~`) și rețeta de aducere pe TUF (peste 5 GB → aprobare, punctul 7),
  în felii: întâi treapta 6 și 7 (mici), apoi literatura.
- Ordinea de citire pentru cititori: treapta 7 întreagă (183 de cărți), treapta 6 întreagă; literatura doar pe probă.

## 7. Treptele 6 și 7: rețeta G4 și trei probe de text (tura a treizecea, 27 dec 2026, 12:45–13:05)
Rețeta: `retete/gutenberg-en/RETETA-T6T7.md` (1.429 de cărți, ~0,52 GB SOCOTIT). Proba: 30 de cărți alese la întâmplare
din listă (sămânța 20261227; `retete/gutenberg-en/t6t7/proba-30-alese.tsv`), aduse aici din oglinda oficială, câte una la
2 s: **28 cu text simplu, 2 doar TeX / PDF** (29782, 56506). Cele 28: 10.949.985 o. (MĂSURAT, sumele în `t6t7/`).
- **Proba 1 (G1–G16, ca la G1; 30 de bucăți de 600–1.300 de semne, sămânța 20261228): 20 / 30 curate.** Resturi: liste
  de portrete și de pagini numerotate (2), marcajul `+…+` / `~…~` (3), reclamele editurii de la sfârșit (3), o carte
  veche de conversație franceză–engleză cu numerele rândurilor (1), trimiteri scurte pe margine (1). 0 bănuieli de
  text generat sau tradus automat, 0 dubluri; o idee depășită (canalele de pe Marte), ca la Î43 (b): se ia, cu anul.
- **Regula nouă G17** în `gutenberg_text` 0.2.0 (`--g17`, oprită implicit: fără ea, ieșirea e la octet cea de până acum
  — încercat pe cele 28 și în test), cu 3 teste noi (10 în total). Pe cele 28 (MĂSURAT): marcaj scos 1.355, liste 7,
  paragrafe de reclamă 921 (cu catalogul de la sfârșit al 4 cărți), note de voluntar cu nume / e-mail 2, trimiteri la
  planșe și note de bibliografie 205, paragrafe franceze 160, o carte în două limbi afară întreagă; semne `{123}` 417.
  Pierdut: **1.557.000 → 1.518.809 cuvinte (−2,5 %)**. Verificat ce scoate: **30 / 30** dintre paragrafele de reclamă
  scoase erau reclame; **30 / 30** dintre trimiteri și paragrafele franceze scoase erau într-adevăr resturi.
- **Proba 2** (G17 (a)–(d), încă fără semnele `{123}`, planșe și franceză; sămânța 20261229): **25 / 30**.
- **Proba 3** (G17 întreagă; sămânța 20261230; 30 de bucăți de 500–800 de semne): **28 / 30 curate** (MĂSURAT, citite de
  mine): 1 listă de desene cu intrări pe mai multe rânduri, 1 trimitere de bibliografie cu „p.” rămasă la început de
  bucată. 0 altă limbă, 0 generat / tradus automat, 0 dubluri, 0 greșite. **28 / 30 ≥ 9 / 10.**
- **Cât aduce (SOCOTIT):** 26 de cărți, 1.518.809 cuvinte din 30 alese → ~50.600 de cuvinte pe carte din listă →
  **~72 mil. de cuvinte** pe toată lista (plaja 60–85 mil.; rețeta §4).
- Rafturile deja predate (literatura veche, G1 rațiunea) **nu se schimbă**: G17 e oprită implicit. Pentru G1 (cele 33 de
  cărți), G17 ar fi o versiune nouă a raftului — doar dacă cere centrul.
→ **PREDARE → centru:** rețeta G4 (aducere sub 1 GB) — **Î61**.

## 8. Treapta 11, felia „literatură pentru copii”: rețeta G5 și două probe (tura a treizeci și una, 27 dec 2026, 16:37–17:05)
Aprobarea: Adrian, 27 dec 15:37 („2 da”, prin centru, `DECIZII.md`) — doar felia, restul treptei 11 nu. Rețeta:
`retete/gutenberg-en/RETETA-T11-COPII.md`. Lista: raftul `t11-literatura-copii` din manifest, **3.151**, minus **18 fără
niciun an al morții** (în catalog doar ilustratorul sau „Anonymous” / „Various”; regula mai strictă C1) = **3.133** (MĂSURAT).
Proba: 30 de cărți la întâmplare (sămânța 20261231; `t11copii/proba-30-alese.tsv`), aduse din oglinda oficială, câte una
la 2 s: **30 / 30 cu text simplu**, 8.317.035 o. (MĂSURAT) → ~0,87 GB pe toată felia (SOCOTIT).
- **Cuvintele (MĂSURAT, `gutenberg_text` 0.2.0 cu G13n, G16, G17, ca la G4):** 29 de cărți intră, **1.393.344 de cuvinte**
  (afară 49624, prea scurtă). G17 a scos 109 paragrafe de reclamă, 5 liste, 3 paragrafe franceze; G7 424 de ilustrații.
- **Proba 1 (toate cele 29; 30 de bucăți de 500–800 de semne, sămânța 20261231): 29 / 30 curate**, 1 cu resturi (un cuprins
  cu rezumatele capitolelor). 0 altă limbă, 0 generat / tradus automat, 0 dubluri, 0 greșite. Îndreptări de-ale mele: 0.
  De știut: 2 / 30 sunt predici creștine în poveste (cărți morale ale secolului XIX) — le-am numărat curate, sunt ficțiune.
- **Semnele de ură din text (punctul 3):** am numărat pe fișierele aduse insultele rasiale tari: **2 cărți din 30** le au
  (23263: 10; 37357: 2) — cărți de aventuri din secolul XIX; catalogul nu le-a prins (subiectele nu spun nimic de rase).
  Am scris regula **G18** (§3a din rețetă, o comandă `grep` cu lista de cuvinte): cartea cu măcar un semn stă **deoparte**,
  nimic șters, până hotărăște centrul (**Î62**). Cuvintele mai slabe („savage” 111, „redskin” 10, „coon” 7 — și ratonul) rămân.
- **Proba 2 (cele 27 de cărți fără semne, ce intră de fapt pe raft; sămânța 20261232): 30 / 30 curate** (dialoguri, versuri,
  un titlu de capitol; un vechi „I'll you what” al autorului lăsat cum e). **Cât aduce (SOCOTIT):** 1.246.356 de cuvinte din
  30 alese → ~41.500 pe carte din listă → **~130 mil. de cuvinte** (plaja 100–160 mil.), ~7 % din cărți deoparte la G18.
- **Se poate „gata” până pe 3 ianuarie: da** — aducerea ține ~2,5–3,5 ore, curățarea câteva minute; rămân sumele.
→ **PREDARE → centru:** rețeta G5 (Î62).

## 9. Treptele 6 și 7: sumele Laboratorului și „gata” (tura a treizeci și treia, 28 dec 2026, 00:36)
Laboratorul a adus și a curățat lista pe TUF (M-73, 27 dec 16:20–23:20; raportul `laborator-tuf/biblioteca/gutenberg-t6t7-20261227/`).
Judecata e cea scrisă înainte, în rețetă §4; am refăcut eu fiecare punct din fișierele urcate:
1. **Testele:** 10 verzi (scris de Laborator). ✓
2. **Oglinda:** cele 28 de sume ale probei (`t6t7/proba-28-sha256.txt`) se găsesc toate în `sume.txt`: **28 / 28** (MĂSURAT de mine). ✓
3. **Programul:** `proba28.numaratori.json` al Laboratorului are aceeași SHA-256 ca al meu (`a84306a1…3c50`, MĂSURAT). ✓
4. **Rularea întreagă:** **1.287 de cărți intră, 83.384.904 cuvinte**, 1.293.104 paragrafe (MĂSURAT pe TUF). Plaja scrisă
   înainte: 1.200–1.330 de cărți și 60–85 mil. de cuvinte → **în plajă la amândouă** (cuvintele spre capătul de sus:
   mijlocul socotit era ~72 mil.). ✓
- **Socoteala listei (MĂSURAT de mine din `numaratori.json`, `fara_text.txt` și manifest):** 1.429 = 1.287 intră + 105 afară
  + 37 fără text simplu. Afară: 62 prea scurte, 26 dubluri G9b, 8 dubluri, 7 fără semne, 2 în două limbi (G17g).
- **Pe rafturi (intră / afară / fără text):** biologie 656 / 59 / 8, științe generale 112 / 9 / 3, Pământ și climă 99 / 8 / 3,
  astronomie 96 / 4 / 6, fizică 73 / 3 / 10, anatomie 50 / 0 / 2, chimie 40 / 5 / 0; limba engleză 97 / 12 / 3,
  scris și retorică 64 / 5 / 2. Treapta 6: **1.126 de cărți**, treapta 7: **161**.
- **O predicție care n-a ieșit (nu era regulă de judecată):** socotisem ~100 de cărți fără text simplu (2 / 30 în probă);
  au fost **37** (2,6 %). Proba de 30 a fost prea mică pentru o cifră atât de rară; nu schimbă nimic la raft. Cele 37 rămân
  pentru TeX / PDF, mai târziu (după 5 ianuarie), fiecare cu rețeta ei.
- **Proba citită:** proba 3 din §7 (28 / 30 curate) a fost făcută pe ieșirea aceluiași program, iar punctul 3 arată că pe TUF
  programul dă la octet aceeași ieșire. Îndreptări de mână: 0. Idei depășite: cărțile sunt de dinainte de 1956 → fiecare
  carte poartă anul morții autorului (Î43 b).
- **„Gata”** după hotărârea centrului din 27 dec 14:17 (Î61: „gata” la sumele Laboratorului). Raftul: **„științe și scris
  (en, vechi)”**. Nu e „aprobat” pentru antrenare: trece întâi prin filtrul lui Kronos față de examene.
→ **PREDARE → kronos:** `~/biblioteca-kronos/gutenberg-t6t7-20261227/raft/texte.jsonl` pe TUF, SHA-256
`302bd597…dca9e` (`numaratori.json` `1cb41e59…f543`); atribuirea în `ATRIBUIRI.md`.


## 10. Treapta 11, felia „copii”: sumele Laboratorului (tura a patruzecea, 28 dec 2026, ~20:50) — engleza e amânată (Adrian 18:09), aici doar verificarea
Laboratorul a adus și a rulat `RETETA-T11-COPII` (28 dec 09:16–19:59; `laborator-tuf/biblioteca/gutenberg-t11copii-20261227/SUME.md`).
Judecata scrisă înainte (rețeta §4):
1. testele: 10 verzi — **DA**; 2. oglinda: cele 30 de fișiere ale probei au sumele mele (30 / 30) — **DA**;
3. G18 pe cele 30 = cifrele mele (23263 → 10, 37357 → 2) — **DA**; 4. proba28: `521bb089…a1669` / `2e430837…7ad11` = rețeta — **DA**;
5. predicția rulării întregi — **NU**: G18 pune deoparte **601 din 3.116 cărți (19,3 %)**, nu 3–12 %; pe raft **2.340 de cărți**
   (nu 2.700–3.000), **117.370.921 de cuvinte** (în plaja 100–160 mil.).
**De ce a ieșit în afara plajei (m-am uitat, cum cere §4.5):** plaja mea era prea strânsă pentru o probă de 30. În probă au
fost 2 cărți cu semne din 30: intervalul de 95 % pentru 2 / 30 e 0,8–22 % (Clopper–Pearson, SOCOTIT), iar dacă adevărul e
19,3 %, să vezi 2 sau mai puține din 30 se întâmplă în ~5 % din probe (SOCOTIT). Greșeala e a predicției, nu a programului:
pașii 1–4 dau la octet ce am dat eu. În `deoparte-g18.tsv` (601 rânduri, 3.196 de semne, MĂSURAT): 231 de cărți au un singur
semn, 78 au 10 sau mai multe — literatura pentru copii de dinainte de 1930 folosește des aceste cuvinte, mai ales în dialoguri.
**Regula nu se schimbă după cifră** (Î62 (a): deoparte, nimic șters). Variante pentru mai târziu (doar ale centrului): (a) cele
601 rămân deoparte; (b) cititorii (`CITITOR.md`) citesc întâi cele 231 cu un singur semn, ca să vadă dacă semnul e al cărții sau
al unui personaj judecat de carte.
**Starea:** pașii 1–4 trecuți; raftul „literatură pentru copii (en)” e **candidat la „gata”** cu 2.340 de cărți / 117.370.921
de cuvinte — „gata” cere centrul (punctul 8), cu predicția ratată spusă limpede. Engleza fiind amânată, nu-l trec în
`GATA-PENTRU-KRONOS.md` §1 până nu spune centrul.
