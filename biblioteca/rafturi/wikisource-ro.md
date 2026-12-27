# Fișa „Wikisource RO” — textele vechi în română (pasul B3) — sesiunea `biblioteca`, 24 dec 2026

**Starea: împărțit și verificat pe probă; NU e „gata”** (declararea o cere centrului, punctul 8, după Î19 și după citirea
cuvânt cu cuvânt). Arhiva e deja pe TUF (`laborator-tuf/biblioteca/b2b3-20261224/`). Niciun text în hub.

## 1. Sursa și licența
- `rowikisource-20261201-pages-articles-multistream.xml.bz2`, 53.322.417 o., SHA-1 `0c985df9…` = lista publică, SHA-256
  `485baae8…` (MĂSURAT aici și pe TUF); plus tabelele categoriilor `…-categorylinks.sql.gz` (808.239 o., SHA-1 `7a3bbab0…`)
  și `…-linktarget.sql.gz` (589.988 o., SHA-1 `df21a1a3…`), sume la fel cu lista publică (MĂSURAT 24 dec 18:46).
- Paginile: CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit 24 dec 18:44). **Operele:** regula centrului
  (18:01) — autorul **și** traducătorul morți de peste 70 de ani (până în 1955 inclusiv), sau publicate fără nume acum
  peste 70 de ani; „neclar” = nu intră. Program: `texte_vechi` cu `pachet_kronos::drepturi` (`e25-pachete`, `TEXTE-VECHI.md` §5).

## 2. Ce iese (MĂSURAT aici, la fel ca la `e25-pachete`)
| verdict | texte | MB |
|---|---|---|
| luate de cititor (fără cuprinsuri, pagini scanate necorectate, prea scurte, autori `Copyvio`) | 12.689 | 138,9 |
| **intră (regula celor 70 de ani)** | **9.112** | **101,7** |
| nu intră (Biblia 1982: 1.203; traducere fără traducător: 148; altele: 18) | 1.369 | 5,6 |
| neclar = nu intră (fără nume și fără an: 1.265; autor străin fără traducător: 782; fără anul morții: 161) | 2.208 | 31,6 |

## 3. Ce e deja în datele lui Kronos (copia din 1 dec 2023) și ce e nou
Am adus aici lista copiei din 2023 pe care a folosit-o W2 (`wikimedia/wikisource`, `20231201.ro`, 81.375.524 o., SHA-256
`eb52fd71…` = cel scris de server; 12.921 de rânduri) și am pus alături doar **id-ul și titlul** (MĂSURAT):
- din cele 9.112 care intră: **8.130 (92,1 MB) erau și în 2023**, **982 (9,5 MB) sunt noi**;
- din toate cele 12.689: 11.449 (117,7 MB) erau, 1.240 (21,2 MB) sunt noi.
- **Ce e nou cu adevărat nu e textul, ci curățenia:** în 2023 au intrat **toate** paginile, fără regula celor 70 de ani
  (deci și Biblia 1982, traducerile nesemnate, autorii sub drepturi). Asta e de spus lui Kronos (`PREDARE → kronos`).

## 4. Împărțirea pe autori și pe fel (din cele 9.112 care intră)
- **434 de autori.** Cei mai mulți: Eminescu 528, Macedonski 419, Caragiale 378, Traian Demetrescu 315, Ion Pillat 298,
  Alecsandri 293, Coșbuc 287, Cincinat Pavelescu 260, Goga 243, Ilarie Voronca 228, Topîrceanu 223, Bolintineanu 222.
  303 texte au traducător (toți traducătorii morți până în 1955, MĂSURAT din tabel; anul unuia l-am verificat și pe web:
  Petre Grimm, 1881–1944).
- **Fel (SOCOTIT după forma textului: versuri = cel puțin 4 rânduri, cu mediana sub 70 de caractere):** versuri 6.726 de
  texte / 27,0 MB · proză sub 20 KB 1.686 / 13,1 MB · proză 20–200 KB 634 / 37,2 MB · proză peste 200 KB 66 / 24,3 MB.
- **Genul după categorii** e scris doar la puține pagini (cele mai multe au doar categoria autorului): basme, povești și
  legende 202 (3,2 MB), fabule 101, romane 32 (9,9 MB), teatru 28, eseuri / critică / filosofie 7 (1,6 MB) ș.a. **Rafturile
  pe gen (povești, fabule, filosofie) nu se pot face din categorii**; propun raftul „literatură veche” întreg, cu genul
  ca etichetă doar unde e scris, iar filosofia (catalog 9.5) prin listă de autori (de ex. eseiștii), după citire.

## 5. Proba: 30 de texte „intră” luate la întâmplare (sămânța 20261224), citite de mine (începutul și sfârșitul)
**28 curate** (2 dintre ele în ortografia veche cu `ĭ ŭ`, păstrată după regulă) · **1 în altă limbă** (un cântec francez
copiat de un autor român) · **1 cu un rest de scanare** („stă+n”, îndreptabil cu mâna, 1 cuvânt) · 0 bănuieli de text
generat · 0 dubluri · 0 autori sau traducători greșit judecați. **28 / 30 (93 %).** Proba lui `e25-pachete` (pe toate
cele 12.689, sămânța 1524): 26 / 30, cu 3 texte cu rânduri rupte în mijlocul frazei (570 de texte au peste 5 asemenea
rânduri, SOCOTIT de ei) → regula „lipirea rândurilor” de la `e25-note` trebuie trecută înainte.
Subiecte delicate prezente (punctul 3, doar le pomenesc): scrieri politice vechi, unele despre etnii; texte religioase.

## 6. Ce cer
- Centrului: **Î19** (folclorul fără an, Biblia de la București din 1688, legile din 1968).
- `e25-note`: ghicirea limbii pe text (franceza) și lipirea rândurilor rupte, apoi rularea pe TUF.
- Ordinea de citire (`CITITOR.md`): întâi cele 982 de texte noi (9,5 MB), apoi proza scurtă, apoi versurile, apoi romanele;
  **totul întreg** (e literatură: textele lungi sunt curate, dar rândurile rupte se văd doar citind).

## 7. Tura a nouăsprezecea (25 dec 2026, 16:38–16:55) — curățarea prin program, limba, dublurile; proba nouă
**Ce am făcut:** arhiva și cele două tabele aduse din nou în sesiune, în afara hub-ului (sumele = lista publică, MĂSURAT);
`texte_vechi` (`pachet_kronos` la `18951c02b`) dă aceleași 12.689 / 9.112 ca pe 24 dec. Pe cele 9.112 am rulat
**regulile scrise ale lui `e25-note`** (`curatare`, §1 diacritice și codări, §2 forma) prin unealta nouă
`unelte/curata_texte`, apoi limba (§4) și dublurile (§3, §3b). Rețeta pentru TUF: `retete/wikisource-ro/RETETA.md`
(sumele la octet). **Nicio îndreptare de mână** (0 cuvinte).

| pas | texte | cuvinte (MĂSURAT) | ce iese |
|---|---|---|---|
| intră după regula celor 70 de ani | 9.112 | — | — |
| după curățare și limbă | 9.088 | — | `ALTA_LIMBA` 24 (4.865 de cuvinte): poezii franceze ale unor autori români, textele franceze puse lângă traduceri, o listă de cărți |
| după dubluri | 8.909 | — | 179 (identice 14, aproape 55, cuprinse 110; se păstrează textul mai mare) |
| **raftul „literatură veche RO”** | **8.902** | **15.510.960** | `LEGE` 7 (15.623 de cuvinte) → raftul „legi istorice” (Î21) |

**Corecturile prin program** (`p1/jurnal.jsonl`, 120.685 de rânduri, rămâne pe TUF; de acolo se întorc): 3.287 de texte
atinse din 9.088, aproape toate spații (capăt de rând 93.496, spații ciudate 13.358, duble 10.289); sedila → virgula 1.937
(20 de texte); `ã` → `ă` 84 (3 texte, bătute cu `ã` în loc de `ă`; cele 434 de locuri unde textul are și `ă` au rămas
neschimbate, ca ambigue); punctuație lipită 821 (119 texte); cuvinte rupte la capăt de rând 148. Am citit câte 8–10
locuri la întâmplare din fiecare regulă: bune, afară de o „despărțire fără dovadă” din 10 („ușurându-⏎mă” → „ușurândumă”;
riscul e scris de `e25-note`; 76 de locuri în tot raftul). A doua trecere a regulilor peste textul curățat nu mai schimbă
nimic (0 texte, MĂSURAT): regulile sunt stabile.

**Lipirea rândurilor (§2b, `--lipeste`) NU se folosește aici.** Am încercat-o: ar fi lipit 138.006 rânduri în 2.335 de texte,
dar din 15 lipiri luate la întâmplare **13 erau în poezii** cu versuri lungi (sonete, alexandrini: „Tu pui pe sân mărgeanul…
⏎ Dar cât ai fi de beată…”), pe care regula le ia drept proză. Spun lui `e25-note` (prin centru). Pe Wikisource nici nu e
nevoie: rândurile rupte vin din altă parte (mai jos).

**Limba:** `curatare::limba` spune „altceva” la 264 de texte; din 30 luate la întâmplare doar 6 erau în altă limbă, restul
erau în română veche (`ĭ ŭ ĕ`, „sînt”). De aceea regula `ALTA_LIMBA` cere în plus **sub 10 semne românești la mia de
litere** (la textele spuse `ro`, cel mai mic 1 % are 53, MĂSURAT): ies cele 24, toate franceze sau listă de cărți (citite
toate, după titlu și primele rânduri). Rămân, știute: o odă în latină cu dedicație, două manuscrise ale lui Eminescu cu
note în germană și scrisoarea lui Neacșu cu textul chirilic alături (au și română; în total sub 10 texte).

**Proba de 30** (sămânța 20261225, pe textele curățate; toate 30 sunt și pe raft, neschimbate de pașii următori), citită
de mine — începutul (~380 de semne) și sfârșitul (~200): **30 / 30 curate** (fără marcaj, în română, scrise de oameni,
nicio dublură). 2 au câte o greșeală măruntă a omului care a bătut textul („Șă fie” pentru „Să fie”; „in” pentru „în”),
pe care nu le-am îndreptat. Fel: 20 de poezii, 6 proze (Creangă, Gârleanu, Hasdeu, Delavrancea, Urmuz, Ardeleanu), 2 studii
(Iorga, Pop-Reteganul), 2 cursuri de filosofie ale lui Nae Ionescu (1925). 0 bănuieli de text generat sau tradus automat.
Lucruri delicate prezente în raft (punctul 3, doar le pomenesc): poezie politică din 1907, scrieri religioase, cursurile
de filosofie a religiei, scrieri politice vechi; proba nu a avut nimic de scos pentru asta.
**Față de proba din 24 dec (28 / 30):** textul francez e acum scos prin `ALTA_LIMBA`; restul de scanare („stă+n”) nu l-am
mai întâlnit.

**Ce rămâne stricat, numărat (MĂSURAT pe cele 9.112, înainte de dubluri), toate din desfacere, nu din text:**
- 23–31 de texte (după două măsuri) cu **versuri lipite**, fără spațiu („intra,Cafele că răsturna,Ciubuce…”): `<br>` dispare la desfacere fără
  să lase rând nou (WIKITEXT.md regula 10). Cel mai mult în *Istoria literaturii române* (Adamescu, 69 de locuri);
- 5 texte cu **eticheta paginii scanate** rămasă în text („Pagină:Nicolae Iorga - …”);
- 26 de texte cu resturi de marcaj (`{{`, `[[`, etichete HTML, entități); 3 cu `U+FFFD` (semne pierdute în sursă).
→ **PREDARE → e25-pachete (prin centru):** (1) `<br>` → rând nou în `WIKITEXT.md` (sau doar în `texte_vechi`); (2) în
afara lui `<poem>`, un singur rând nou între două rânduri de text e un spațiu (așa îl arată situl), iar două sunt paragraf
nou; (3) eticheta „Pagină:…” să nu rămână în text. După reparație, pașii 2–5 ai rețetei se refac și sumele se schimbă.

**Ce cer:** **Î47** (aprobare, punctul 8): raftul „literatură veche RO” (8.902 texte, 15,5 mil. cuvinte) **gata**, cu
`PREDARE → kronos` după ce Laboratorul scoate sumele la octet; cele trei reparații de mai sus nu-l opresc (sunt sub 0,4 %
din texte), dar dacă centrul vrea, aștept reparația. Ordinea de citire rămâne cea din §6.

## 8. PREDARE → kronos: raftul „literatură veche RO” (tura a douăzecea, 25 dec 2026, 20:40)
- **Î47: DA, varianta (a)** (nota centrului, 17:17). **Laboratorul a rulat rețeta v1 pe TUF (M-64, 18:56; nota centrului
  19:41):** cele două tabele aduse cu sumele rețetei, arhiva verificată (`485baae8…`), `curata_texte` 3 teste verzi + „proba
  trece”, pașii 2–5 cod 0 și **toate cele 7 sume SHA-256 la fel cu tabelul rețetei** (`retete/wikisource-ro/RETETA.md`).
  Numărătorile din `laborator-tuf/biblioteca/wikisource-ro-20261201/raft.numaratori.json`: **8.902 texte**, `texte_schimbate`
  0, `SCOS_DIN_LISTA` 186 / 396.303 de cuvinte — **la fel** cu §7 (MĂSURAT pe TUF și aici).
- **PREDARE → kronos: raftul „literatură veche RO” e gata de trecut prin filtrul lui Kronos** (scurgeri față de examene).
  Fișierul pe TUF: `raft/curat.jsonl` al rețetei (SHA-256 `edc0bdea…8668`), **8.902 texte, 15.510.960 de cuvinte,
  100.893.951 o.** (MĂSURAT). Licența: paginile CC BY-SA 4.0 + GFDL, cu mențiunea „Text de la contribuitorii Wikisource în
  limba română (`ro.wikisource.org`)” ținută lângă date; operele trec regula celor 70 de ani (autorul și traducătorul).
  Proba: 30 / 30 (§7).
- **De știut pentru filtru:** (1) **8.130 din 9.112 texte erau deja în datele lui Kronos** (copia din 1 dec 2023, W2; §3):
  raftul e mai ales **aceleași texte, mai curate** (fără Biblia 1982, fără traducerile nesemnate și autorii sub drepturi, cu
  diacriticele și spațiile îndreptate prin program) — nu literatură nouă; (2) delicate prezente (doar pomenite, nimic scos
  pentru ele): poezie politică din 1907, scrieri religioase, cursuri de filosofie a religiei, scrieri politice vechi;
  (3) rămân stricate de desfacere, numărat, sub 0,4 % din texte: versuri lipite (`<br>`), eticheta „Pagină:…”, resturi de
  marcaj (§7; cererea către `e25-pachete` e la centru); (4) cele 7 `LEGE` stau pe raftul separat „legi istorice” (Î21).
- **Ce intră în antrenare hotărăște Adrian**, după filtru; eu nu marchez nimic „aprobat”.

## 9. Folclorul cules de Alecsandri (1866) — Î19 (a) (tura a douăzeci și patra, 26 dec 2026)
**Starea: rețetă fără descărcare (`retete/alecsandri-1866/RETETA.md`), probele 28 / 30 și 29 / 30; NU „gata”** (cer
centrului, punctul 8). Arhiva și pașii 2–3 ai rețetei `wikisource-ro` refăcuți aici: aceleași sume (`c2590b58…`, `24aa5277…`).
- **Ce e:** 193 de pagini din grupul „neclar” (fără nume și fără an), toate în categoria „Vasile Alecsandri”, legate din
  secțiunea „Poezii populare ale românilor (1866)” a paginii `Autor:Vasile Alecsandri` (citită de mine: cântece
  bătrânești, doine, hore, cântece). Paginile scriu „Poezie populară culeasă de Vasile Alecsandri”; la „Miorița”:
  „culeasă de Alecu Russo, prelucrată și publicată de Vasile Alecsandri”. Culegătorul a murit în 1890; anul 1866 e anul
  scris pe pagina citită. Notele de subsol (260, MĂSURAT în wikitext) sunt ale lui Alecsandri (de ex. „Iașii… fostei
  capitale”); desfacerea le lasă în text doar la câteva pagini (3).
- **Rămân afară din cele 201 ale categoriei:** 8 subpagini din „Călătorie în Africa” (proză a lui Alecsandri, 33.604 de
  cuvinte) — nu sunt folclor; sunt „neclar” dintr-o greșeală de clasare (mai jos), nu din drepturi.
- **Ce iese (MĂSURAT):** 193 → curățate (16 texte cu spații la capăt de rând; **11 rânduri „Note” goale** scoase cu regula
  nouă `--fara-note-goale`) → 4 dubluri (citate întregi în două studii ale lui Maiorescu de pe raft) → **189 de texte,
  38.902 cuvinte** (sub 0,3 % din raftul „literatură veche RO”). Toate în română, `ALTA_LIMBA` 0.
- **Proba 1 (sămânța 20261226, 30 de texte, începutul ~380 de semne și sfârșitul ~200, citite de mine), înainte de
  regula „Note”: 28 curate / 2 cu resturi** (rândul „Note” gol la sfârșit) / 0 altă limbă / 0 text generat sau tradus /
  0 dubluri / 0 greșite. Am scris regula (11 texte pe toată partea), apoi **proba 2 (sămânța 20261227): 29 / 30 curate**,
  1 cu resturi: un `:` la începutul primului vers (semnul de alineat lipit de `<poem>`; 4 texte în toată partea).
  Ce am citit e română veche firească, versuri populare, cu notele lui Alecsandri unde au rămas.
- **Delicate (doar pomenite, nimic scos; punctul 3):** ballade cu turci și tătari ca dușmani (în 18 și 11 texte),
  violență de baladă (capete tăiate, blesteme), un portret de „arap” cu trăsături batjocorite („Chira”), o „Hora
  țigănească” (cântec de dragoste). Ca la restul raftului: de știut pentru filtrul lui Kronos.
- **Corecturi de mână:** 0 (n-a fost nevoie).

### 9b. Ce am găsit pe drum, pe tot raftul (pentru centru și `e25-pachete`)
- **Subpaginile cu autorul scris, dar fără anul morții → „neclar”:** în `tv/texte.jsonl`, **131 de texte (554.098 de
  cuvinte, MĂSURAT)** au `autor` scris (Paul Zarifopol 48, Alexandru Vlahuță 20, Garabet Ibrăileanu 15, Ion Ghica 14,
  Ion Budai-Deleanu 13, Dimitrie Cantemir 13, Vasile Alecsandri 8) și `regula_70 = neclar`, „fără nume și fără an”, deși
  același autor are anul morții pe alte pagini (1934, 1919, 1936, 1897, 1820, 1723, 1890). Sunt subpagini
  („Scrisori către Vasile Alecsandri/…”, „Călătorie în Africa/…”): `pachet_kronos::drepturi` nu ia anul morții pentru
  ele. Dacă `e25-pachete` îl ia (de la pagina-mamă sau de la autorul cu același nume), ~118 texte ar trece regula celor
  70 de ani; la Cantemir (13) rămâne întrebarea traducătorului (a scris în latină). → **Î53**.
- **Raftul „literatură veche RO” (deja predat lui Kronos) are aceleași două resturi:** **217 texte** din 9.088 se termină
  cu rândul „Note” gol (MĂSURAT pe `p1/curat.jsonl`), iar **30 de texte** au un rând care începe cu `:` (33 de rânduri).
  Proba de 30 a raftului (25 dec) nu le-a prins (2,4 % și 0,3 %). → Î53 (2).

## 10. Folclorul lui Alecsandri: „gata” (tura a treizeci și una, 27 dec 2026, Î53 a, Î59 (2))
- Laboratorul a rulat rețeta `retete/alecsandri-1866/` pe TUF fără descărcare (M-73, 27 dec 16:20): **toate cele 9 sume la
  fel cu rețeta**; a doua trecere `texte_schimbate: 0` (`laborator-tuf/biblioteca/alecsandri-1866-20261201/`).
- **PREDARE → kronos: adaos la raftul „literatură veche RO”**: `raft/curat.jsonl` (SHA-256 `a5b9a9fb…`), **189 de texte**,
  38.902 de cuvinte (MĂSURAT), cu anul și pagina culegerii (1866) citite; licența și atribuirea ca la raftul „literatură veche RO” (§8).
