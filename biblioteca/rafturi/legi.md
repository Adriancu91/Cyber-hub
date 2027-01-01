# Fișa „legi” — pasul B4, doar verificarea — sesiunea `biblioteca`, 24 dec 2026 (19:35–19:50)

**Starea: verificat, NIMIC adus pentru raft, nimic de rulat pe TUF.** Coada cere la B4 „întâi doar verificarea: ce spune
legea, ce permite site-ul oficial, în ce formă se pot aduna, cât e”. Răspunsul pe scurt, pentru Adrian:
**legile în sine sunt libere, dar locul de unde s-ar lua toate (Portalul legislativ al Ministerului Justiției) a scris
limpede, din 2026, că nu dă voie la antrenarea modelelor.** Ce rămâne liber și curat e puțin (~0,9 MB, din Wikisource).
Întrebările pentru centru: `INTREBARI.md` Î20–Î22. Niciun text din surse în hub.

## 1. Ce spune legea (Legea nr. 8/1996, republicată în 2018)
Citită 24 dec într-o **copie neoficială** (PDF pe `ispaim.mapn.ro`, „forma actualizată valabilă la 27 februarie 2025”, cu
legile 15/2019, 8/2020, 39/2022, 69/2022 cuprinse); pagina oficială `legislatie.just.ro/Public/DetaliiDocument/221527` a
răspuns **520** (eroare de server) și azi → numerele de articol de mai jos sunt **DE RECITIT** pe pagina oficială.
- **Art. 9 lit. b):** nu sunt ocrotite de dreptul de autor „textele oficiale de natură politică, legislativă,
  administrativă, judiciară şi traducerile oficiale ale acestora”. Lit. c): simbolurile oficiale (stema, sigiliul, drapelul…).
  Deci **textul unei legi, al unei hotărâri de guvern, al unei decizii de instanță e liber** (în România).
- **Art. 140–143, drepturile „sui-generis” ale fabricanților bazelor de date:** cine a făcut „o investiţie substanţială”
  într-o bază de date are dreptul să interzică „extragerea şi/sau reutilizarea” întregii baze sau a unei părți
  însemnate; 15 ani, socotiți din nou la fiecare schimbare însemnată (art. 143). **Așa că textele sunt libere, dar
  colecția lor, cu formele actualizate făcute de minister, poate fi ocrotită ca bază de date.**
- **Art. 36^2 (extragerea de text și de date, din Legea 69/2022, după Directiva 2019/790):** extragerea e permisă „cu
  condiţia ca utilizarea … să nu fi fost rezervată în mod expres” de titular, „cum ar fi mijloace care pot fi citite
  automat în cazul conţinutului făcut public online”. Un `robots.txt` cu `ai-train=no` e exact o asemenea rezervare.
- Nu sunt avocat; ce scriu e citirea mea, pentru centru.

## 2. Portalul legislativ (`legislatie.just.ro`, Ministerul Justiției)
- **Cât e (SCRIS DE SURSĂ, pagina N-Lex a UE despre baza românească, `n-lex.europa.eu/n-lex/info/info-ro/index?lang=ro`):**
  „peste 150 000 de acte”, din 1989 până azi și câteva mai vechi, actualizată zilnic. Gratuit pentru toți din 2014–2015
  (angajamentul OGP RO0021). Un „serviciu web” pentru reutilizare a fost promis în 2013–2015; pagina lui
  (`ServiciulWebLegislatie.htm`) răspunde **520** azi — **DE RECITIT** dacă există.
- **`robots.txt` (citit de mine 24 dec 19:3x; 2.676 o., SHA-256 `3073d1e3…`):**
  `User-agent: *` → `Content-Signal: search=yes,ai-train=no,use=reference`, cu fraza că orice restricție de felul acesta
  e o „rezervare expresă de drepturi după articolul 4 al Directivei 2019/790”; plus `Disallow: /` pentru 30 de roboți de
  antrenare (printre ei `CCBot`, `GPTBot`, `ClaudeBot`, `anthropic-ai`). Paginile cu acte: **520** toată ziua.
- **Concluzia mea:** după legea lui Kronos („respecți `robots.txt` și regulile site-ului”) și după precedentul Î6
  (Stack Exchange: condiția sitului se respectă, nu se ocolește prin copia de pe alt sit), **portalul nu se adună** — nici
  prin program, nici „cu mâna, act cu act” pentru antrenare (rezervarea e pentru folosire, nu doar pentru roboți).
  Trecut în `NU-SE-POATE.md`. **Î20** pentru centru: confirmare, și dacă Adrian ar vrea să ceară voie ministerului
  (eu nu trimit nimic nimănui).

## 3. Celelalte locuri oficiale
| sursa | ce am aflat | starea |
|---|---|---|
| **Monitorul Oficial** (`monitoruloficial.ro`) | acces gratuit permanent la forma electronică, părțile I și II, „în varianta pentru citire”, din 1 iunie 2017 (o lege care schimbă Legea 202/1998; articolul de presă din 28.10.2016 nu dă numărul legii — OGP scrie 195/2016, **DE RECITIT**). Tipăritul rămâne cu plată. | `robots.txt` → **403** (pagină de verificare a sitului, nu fișierul) → regulile nu se pot citi → **mă opresc** (regula noastră). „Pentru citire” sună a nedescărcabil. |
| Camera Deputaților (`cdep.ro`, baza „legis”), Curtea Constituțională (`ccr.ro`), ÎCCJ (`scj.ro`), `rolii.ro` (hotărâri), `data.gov.ro` | — | **necitite**: legătura din sesiune e tăiată (conexiune respinsă), nu le-am putut deschide. **DE RECITIT.** Hotărârile instanțelor au oricum nume de părți → punctul 2, întrebare separată când ajungem acolo. |
| **Senatul** (`senat.ro`) | `robots.txt` → 404 (nu are) | nedeschis mai departe; **DE RECITIT** ce acte are în formă de text |
| **MARCELL, subcorpusul românesc** (ELRC-SHARE; articolele LREC 2020 „Collection and Annotation of the Romanian Legal Corpus” și „The MARCELL Legislative Corpus”) | 163.274 de fișiere, acte din 1881–2021 (pagina ELRC, citită de agentul de citire); v1: 144.131 de documente, 66,9 M cuvinte după un articol, 375 M jetoane după celălalt (nelămurit); **„obtained via crawling from the public Romanian legislative portal”**; doar adnotare (fără OCR, fără traducere automată) | **licența nu apare** în textul paginii primite; pagina nu se deschide din terminal → **DE RECITIT**. Chiar cu licență liberă, e o copie a bazei portalului → **Î22** (precedentul Î6). |
| **Actele UE în română** | catalog 9.2 / 9.3 | după Î9 (doar DGT-Acquis și EUR-Lex până în 2012), raft separat |

**Anul traducerii automate la Comisie, citit 25 dec 2026 (Î9):** pagina oficială a direcției de traducere
(`translation.ec.europa.eu/language-data-and-ai-using-ai-break-down-language-barriers/ai-based-multilingual-services-using-eu-language-data-innovate_en`,
„last updated on 28 May 2026”) scrie că Comisia lucrează cu traducerea automată din anii 1980, „expanding into an internally
built system in 2013”, iar unealta nouă (eTranslation) a pornit în 2017; pagina despre traducerea la Comisie
(`…/translation-european-commission_en`) spune că traducătorii pot folosi ieșirea programului „as an optional resource”.
Niciuna nu spune de când e folosită la actele oficiale. **Deci tăietura de la Î9 (acte până la sfârșitul lui 2012) se
potrivește cu anul citit: rămâne așa.** Pagina generală despre eTranslation a trimis spre altă adresă, necitită.

## 4. Wikisource RO: legile care sunt deja în arhiva de pe TUF (fără nicio aducere nouă)
Măsurat aici pe `rowikisource-20261201-pages-articles.xml.bz2` (52.228.608 o., SHA-1 `083bfa1c…` = lista publică;
arhiva e copia celei multistream de pe TUF, nu ceva nou). Licența paginilor: CC BY-SA 4.0 + GFDL; textele de lege:
art. 9 lit. b) (cele românești); **cele ale Republicii Moldova** sunt după legea lor (recitit 1 ian 2027: Legea 230/2022
art. 8 lit. b), §15).
- **Cum le-am ales (program `legi_ws.py`, martor Python în afara hub-ului):** spațiul 0, fără redirecționări; categoriile
  `Documente legislative`, `Documente constituționale`, `Constituții ale României`, `Legi`, `Legi ale României`,
  `Legi ale Republicii Moldova` și ale celor trei legi cu anexe, plus titlurile care încep cu „Legea nr”, „Decretul”,
  „Constituția”, „Codul”, „Hotărârea”, „Ordonanța”, „Regulamentul”, „Statutul”, „Înalt”.
- **MĂSURAT (octeți de marcaj wiki, nu text curat):** 114 pagini, 3,35 MB. Din ele **52 sunt anexe** (liste de
  localități, 0,86 MB) → **afară** (liste, nu text). Rămân **62 de pagini, 2,49 MB**: **12 ale Republicii Moldova
  (1,57 MB, din care Codul penal 1,02 MB)** și **50 ale României (0,92 MB)** — 10 constituții (1864–2003), decrete și legi
  1848–1922, acte 1948–1989, Legea 8/1996 (copie din 2011), OUG 13/2017, Regulamentul Camerei (2012).
- **Proba de 30, luată la întâmplare din cele 114 (sămânța 20261224), citită de mine (început și sfârșit):**
  **14 texte de lege curate** (după scoaterea marcajului; 1 cu mult tabel HTML — Codul penal al RM; 1 în ortografia veche
  cu `ŭ ĭ`, păstrată) · **12 liste** (anexe cu localități; cele din 1968 fără diacritice) · **2 goale** (statutele de partid
  din 1945 și 1948: pagina doar trimite la scanări, textul e în spațiul „Pagină”) · **2 nu sunt legi** (o poezie și o
  schiță cu „Legea” în titlu — sunt deja pe raftul de literatură) · 0 altă limbă · 0 bănuieli de text generat · 0 dubluri.
  **14 / 30 nu trece**; după regulile de mai jos (anexele afară, doar categoriile + titlul „Legea nr…”, paginile goale
  trimise la cititorul de scanări al lui `e25-pachete`) ar rămâne doar texte de felul celor 14 — **proba se repetă
  pe cele 62 după regulă**, la tura următoare.
- **Proba a doua, după regulă (anexele afară): 30 din cele 62 (sămânța 1224), citite de mine:** **21 curate** · **4 cu
  resturi** (2 constituții, 1923 și 1938, scrise parțial fără diacritice; 2 legi ale RM cu mult marcaj HTML, una dintre ele
  copiată „cu scop informativ” de pe situl ministerului lor, cu liste rupte) · **5 goale** (o pagină de dezambiguizare,
  un cuprins de constituții, un decret-lege din 1989 cu doar antetul și legăturile, două pagini care doar trimit la
  scanări) · 0 altă limbă · 0 generat · 0 dubluri · **2 învechite** printre cele curate (OUG 13/2017, abrogată după
  câteva zile; Legea 59/1974, cu un număr de lege nepotrivit între titlu și text). **21 / 30 = 70 % → nu e „gata”.**
  **Reguli noi:** (1) afară paginile cu sub 100 de cuvinte după scoaterea marcajului și dezambiguizările; (2) paginile
  care trimit la scanări → cititorul de scanări al lui `e25-pachete` (`TEXTE-VECHI.md`); (3) marcajul HTML (tabele,
  `font`, `div`) scos prin program; (4) diacriticele lipsă **nu se pun la loc** fără întrebare (punctul 5) — rămân „cu
  resturi”. Pe cele 25 nevide ar rămâne 21 / 25 = 84 % (SOCOTIT) → tot sub 9 din 10, din cauza celor 4 cu resturi.
- **De întrebat (Î21):** (1) **actele fostelor partide** (statutele PCR / PMR, Hotărârea CC al PMR, codul eticii
  comuniștilor) nu sunt „texte oficiale” ale statului — șablonul paginii le dă ca domeniu public guvernamental; după
  regula noastră (autori fără nume, peste 70 de ani) trec doar cele din 1945 și 1948; (2) **legile vechi sau abrogate**
  (punctul 4: Legea 8/1996 în forma din 2011, legile din 1968 și 1974, constituțiile vechi) — raft „legi istorice”, cu anul
  din titlu, niciodată ca „legea de azi”; (3) **legile Republicii Moldova** — raft separat (alt stat, altă lege).
- Subiecte delicate prezente (punctul 3, doar le pomenesc): hotărârea CFSN din 24 dec 1989 (procesul Ceaușeștilor),
  acte ale regimului comunist, legea limbilor din RSSM (1989).

## 5. Ce înseamnă pentru Kronos (SOCOTIT)
- Liber și curat azi: **~0,9 MB de legi românești** (plus ~1,6 MB ale Republicii Moldova) — prea puțin pentru un „Kronos
  avocat”. Grosul (peste 150.000 de acte) e pe portal, oprit prin `ai-train=no`.
- Ce mai poate da drept românesc fără portal: actele UE în română (Î9), Wikipedia pe domeniul „drept” (B2, explicații,
  nu texte de lege), și — dacă centrul / Adrian vor — **voia scrisă a ministerului** (Î20 b).

## 6. Ordinea de citire (`CITITOR.md`), dacă se aprobă
Wikisource-legi: toate cele 62 de pagini **întregi** (sunt puține); întâi cele 50 românești, apoi Moldova.

## 7. Republica Moldova: ce spune legea lor despre textele oficiale (Î21 c, hotărât 20:40; citit 24 dec, 21:0x)
- **Legea nr. 139 din 02.07.2010 privind dreptul de autor și drepturile conexe** (Monitorul Oficial nr. 191–193/630,
  1 oct 2010; în vigoare din 1 ian 2011), **art. 8 lit. a)**: protecția „nu se extinde asupra” documentelor oficiale
  „de caracter normativ, administrativ sau politic (legi, hotărîri judecătorești etc.)” și nici asupra traducerilor
  lor oficiale — la fel ca art. 9 din legea noastră. Culegerile pot fi ocrotite doar pentru alegere și așezare (art. 7
  alin. 3 lit. b, art. 17 alin. 5), nu pentru textele din ele.
- **Cum am citit:** pagina WIPO Lex a legii (`wipo.int/wipolex/en/details.jsp?id=9795`, textul în română), citită prin
  agentul de citire (din terminal WIPO Lex și `legis.md` dau o pagină de verificare anti-roboți: `legis.md/robots.txt`
  → 403, deci **portalul lor nu se adună**, ca la Î20). **WIPO Lex scrie la această versiune „Superseded Text”**
  (înlocuită), fără să văd de ce lege → **DE RECITIT** forma în vigoare înainte de rețetă.
- **Pentru raft:** cele 12 pagini ale Republicii Moldova din Wikisource (1,57 MB marcaj) pot sta pe raftul separat „legi
  ale Republicii Moldova (istorice)”, cu anul scris, după aceleași reguli ca §4; nu intră în niciun set până nu recitesc
  legea în vigoare și până nu hotărăște Adrian.

## 8. Raftul „legi istorice” din Wikisource RO (tura a douăzeci și cincea, 26 dec 2026, 16:40) — regulile și predicția, scrise ÎNAINTE de rulare
Hotărârea: Î21 (a)+(b)+(c) (`HOTARARI.md`, 24 dec 20:40). Fără nicio aducere nouă: aceeași arhivă și aceleași două tabele
ca rețeta `wikisource-ro` (pe TUF). Intrarea: `tv/texte.jsonl` scos de `texte_vechi` (`c2590b58…`, 12.689 de rânduri,
MĂSURAT aici azi, la fel ca la rețeta `wikisource-ro`). Unealta nouă: `unelte/alege_legi` (doar alege și etichetează; nu
schimbă niciun text). Curățarea: `curata_texte` (regulile `curatare` §1 + §2, `--limba-ro`, `--fara-note-goale`) plus o
regulă proprie nouă, `--fara-coada-wiki` (0.4.0): la sfârșitul textului, titlurile de navigare ale sitului rămase fără
text („Vezi și”, „Referințe”, „Legături externe”, „External Reference”, „Note de subsol”, „Note”, „Anexe” goale) și
șirurile de trimiteri spre subpaginile-anexă; la început, rândul de navigare „Secțiunile documentului: …”.

**Regulile `alege_legi` 0.1.0 (în ordine; primul motiv câștigă):**
1. **Candidat:** o categorie din `Documente legislative`, `Documente constituționale`, `Constituții ale României`, `Legi`,
   `Legi ale României`, `Legi ale Republicii Moldova`; sau titlul începe cu „Legea nr”, „Decretul”, „Constituția”, „Codul”,
   „Hotărârea”, „Ordonanța”, „Regulamentul”, „Statutul”, „Înalt” (ca la §4); sau e o subpagină (`…/…`) a unui asemenea titlu.
2. `LISTA` — subpagină `…/Anexa…` (liste de localități).
3. `NERECUNOSCUT` — actele unei entități care nu e nici România, nici Republica Moldova (titlul are „Nistren”): nici
   art. 9 al legii noastre, nici art. 8 al legii lor nu le acoperă.
4. `PARTID_NECLAR` — actele unui partid (titlul are „Partid”, „PMR”, „PCR” sau „comuniștilor”) care nu trec regula
   celor 70 de ani (`regula_70` ≠ `intra`); cele care trec rămân, cu eticheta `DELICAT` (Î21 b).
5. `SCURT` — sub 100 de cuvinte (§4, regula 1).
6. `FARA_DIACRITICE` — sub 20 de semne românești la mia de litere și fără ortografia veche: textul a fost bătut fără
   diacritice; nu le pun eu la loc (punctul 5). Pragul: lângă cel al lui `ALTA_LIMBA` (10) și sub cel mai mic text bun văzut.
7. **Raftul:** `md` („Basarabia și Republica Moldova”) dacă o categorie e `Republica Moldova`, `Legi ale Republicii Moldova`
   sau `Basarabia`, ori titlul are „Republicii Moldova” sau numărul de legislatură al lor („-XI/”, „-XII/”, „-XIII/”,
   „-XIV/”, „-XV/”, „-XV ”), ori primele 300 de semne ale textului au „Republica Moldova”, „Republicii Moldova”,
   „R. Moldova”, „R.Moldova” sau „R.S.S. Moldova”; altfel `ro`.
8. **Anul** (doar etichetă lângă text, textul nu se atinge): din titlu — întâi un an în paranteze, apoi primul an după
   „din”, apoi un an după „/”, apoi primul an; altfel `publicare` a lui `texte_vechi`; altfel din tabelul mic
   `retete/legi-istorice/ani.tsv` (anul citit de mine în antetul sau încheierea actului, cu locul); altfel `null`.
9. `DELICAT` (etichetă, punctul 3): actele de partid care rămân, plus titlurile cu „Tribunalului Militar Excepțional”
   (procesul din dec. 1989), „13/2017” (ordonanța abrogată după protestele din 2017), „funcționarea limbilor”.

**Predicția (SOCOTIT pe probe de citire cu un martor Python, înainte de Rust):** 107 candidați = **30 `ro`** + **17 `md`**
+ 52 `LISTA` + 3 `FARA_DIACRITICE` (constituțiile din 1938, 1952, 1965) + 2 `SCURT` + 2 `PARTID_NECLAR` + 1 `NERECUNOSCUT`.
`curata --dubluri` pe `md`: 0–2 (aceeași lege din 2001 în două forme). **Proba:** raftul `ro` are 30 de texte, deci se
citesc toate (început, o fereastră din mijloc luată la întâmplare cu sămânța 20261226, sfârșit). **Regula de judecată:**
≥ 27 / 30 curate → cer centrului „gata” (punctul 8); 24–26 → îndrept regula și repet; sub 24 → raftul rămâne în lucru.
Știute dinainte ca riscuri: constituția din 1923 (36 la mie, parțial fără diacritice), Legea 59/1974 (în antet scrie
„Nr. 58”: e așa în sursă, se numără „greșit”, nu se îndreaptă). Raftul `md` nu se predă azi (vezi §9, întrebarea despre
copiile de pe portalul lor).

**Ce a ieșit (MĂSURAT, 26 dec 16:41–16:50; rețeta `retete/legi-istorice/RETETA.md`):**
- **Alegerea a ieșit exact cum era prezisă:** 107 = 30 `ro` + 17 `md` + 52 `LISTA` + 3 `FARA_DIACRITICE` + 2 `SCURT` +
  2 `PARTID_NECLAR` + 1 `NERECUNOSCUT`; `alege_legi` la octet cu martorul Python (în afara hub-ului). Din cele 7 `LEGE`
  scoase din raftul de literatură, 5 sunt aici; actul de 66 de cuvinte din 1863 e `SCURT`, constituția din 1952 e
  `FARA_DIACRITICE`. Dublurile `md`: 1 (legea din 2001, cuprinsă în forma ei cu modificări), în predicție.
- **Proba întâi (toate cele 30 `ro`, început + fereastră din mijloc + sfârșit): 20 curate · 9 cu resturi · 1 greșit →
  20 / 30 = 67 %. Predicția (≥ 27) a picat.** Resturile: (1) `Art. 1. :` în constituțiile din 1866 și 1948 — restul
  listei de definiții wiki (`;Art. 1. :`), văzut în marcajul paginii; (2) cuprinsul rămas la sfârșitul Regulamentului
  Camerei (pagina are în text doar capitolul I, secțiunile 1–4; restul sunt doar titluri); (3) titlul „ANEXA 1” rămas fără
  anexă la Legea 2/1968; (4) constituția din 1923 bătută pe jumătate fără diacritice; (5) antetul unei baze de date la
  Legea 59/1974 („Emitor… Dată act…”, cu „Nr. 58” în loc de 59 — așa e în sursă); (6) semnăturile lipite (din tabel) la
  legea stemei din 1921; (7) copertele trunchiate ale celor două statute de partid („Statutu”, „PARTIDULU”, „ROMÂ”).
  Greșit: „Distribuția steagurilor la oștire” (1863) e o dare de seamă din Monitorul Oficial, nu un act.
- **Regulile îndreptate (a doua versiune, scrise înainte de proba a doua):** `curata_texte` 0.4.0: `--def-wiki` (`Art. N. :`
  → `Art. N. `, doar cu punct sau spațiu înaintea lui `:`); în `--fara-coada-wiki` pașii (1b) titlul de anexă rămas fără
  anexă și (1c) cuprinsul de la sfârșit (≥ 10 rânduri scurte fără punct, de la un rând „Capitolul / Titlul / Secțiunea /
  Partea”); `alege_legi` 0.2.0: pragul `FARA_DIACRITICE` 40 la mie (constituția din 1923 iese; cel mai mic text bun fără
  ortografie veche are 42). Fără opțiunile noi, `curata_texte` 0.4.0 dă la octet ieșirea lui 0.3.0 (încercat pe tot
  Wikisource-ul, cu `--fara-note-goale`).
- **Proba a doua (toate cele 29; 25 de texte la octet ca la proba întâi, 4 schimbate și recitite): 24 curate · 4 cu
  resturi (5–7 de mai sus) · 1 greșit → 24 / 29 = 83 %. Tot sub 9 din 10: raftul NU e „gata”.** Ce rămâne nu se mai
  prinde cu reguli de program fără să ating textul: (5) e un antet de bază de date (și o întrebare de proveniență), (6) și
  (7) sunt ~10 cuvinte lipite sau trunchiate — îndreptări de mână sub 1 % din fiecare text —, iar dare de seamă trebuie
  mutată sau scoasă. Întrebarea: **Î54**. Cu (6) și (7) îndreptate și darea de seamă scoasă: 27 / 28 (SOCOTIT).
- Etichete: anul din titlu la 24 de texte, din tabelul `ani.tsv` (citit de mine în actul însuși) la 4, lipsă la 1
  (Regulamentul Camerei: pagina nu scrie anul formei). `DELICAT`: 4 (`ro`: cele două statute, hotărârea CFSN din
  24 dec 1989, ordonanța 13/2017).

## 9. Raftul `md` („Basarabia și Republica Moldova”) — făcut, necitit pe probă, așteaptă Î54 (2)
17 texte, 125.406 cuvinte (MĂSURAT), din care Codul penal 73.561. **7 din 17 poartă în antet semnele portalului legislativ al
lor** („ID intern unic”, „Publicat : …”, „MODIFICAT”, „copie a celui de pe site-ul Ministerului Justiției”; MĂSURAT pe
primele 600 de semne): voluntarii Wikisource le-au copiat de acolo; alte 3 au doar antetul „Monitorul Oficial al R.
Moldova nr. …” (poate din același loc, poate din Monitor); 7 nu au niciun semn. Portalul lor nu ne lasă să-i citim regulile (403, §7),
iar la portalul nostru (Î20) am hotărât că nu luăm „nici act cu act”. Textele sunt libere după legea lor (art. 8), dar
proveniența e întrebarea. Mai sunt: tabele de localități scrise cu spații (2 legi, 22.066 de spații ciudate prinse de §2) și
două declarații din 1918 (Sfatul Țării, zemstva Bălți), puse aici după categoria „Basarabia”.

## 10. Actele UE în română: DGT-Acquis și JRC-Acquis (tura a douăzeci și șasea, 26 dec 2026, 20:40–21:30) — doar verificarea, fără nicio aducere
**Ce am citit azi (paginile deschise de mine, din terminal):** pagina DGT-Acquis a Centrului Comun de Cercetare
(`joint-research-centre.ec.europa.eu/language-technology-resources/dgt-acquis_en`), pagina JRC-Acquis
(`…/language-technology-resources/jrc-acquis_en`), articolul care le descrie (Steinberger ș.a., 2014, „An overview of the
European Union's highly multilingual parallel corpora”, PDF-ul de pe aceeași pagină, 13.093 de cuvinte, MĂSURAT) și
RFC 9309 (regulile `robots.txt`, `rfc-editor.org/rfc/rfc9309.txt`). `robots.txt` al site-ului JRC: nu oprește paginile citite.

**DGT-Acquis (catalog 9.3):**
- **Ce e (SCRIS DE SURSĂ):** actele din Jurnalul Oficial al UE, seriile L (legislație), LM, C, CA și CE (informări și
  comunicări), **din mai 2004 până în decembrie 2011**, în 23 de limbi; făcut de Direcția Generală Traducere (DGT) cu o
  firmă externă, prima ediție în dec. 2012, neactualizat de atunci (tabelul 1 din articol). **Toate actele sunt de dinainte
  de 2012, deci toate trec tăietura de la Î9** (anul sistemului intern de traducere automată: 2013, citit 25 dec, §3).
- **Licența (citită azi, „Conditions for Use”):** datele sunt ale Comisiei, care le cedează gratuit, în toată lumea, „for
  all kinds of use which comply with” Decizia Comisiei din 12 dec. 2011 (JO L 330/39); se cere: adresa sursei, data ultimei
  actualizări și mențiunea că datele rămân ale Comisiei; programul însoțitor e sub EUPL. **Limpede, și pentru folosire
  comercială** (aceeași politică ca EUR-Lex, 9.2).
- **Traducere de om? (punctul 8):** articolul spune că actele sunt traduse de traducători profesioniști, cu revizie juridică
  și lingvistică în mai mulți pași; limba de pornire nu se mai știe (cele mai multe din engleză) și unele pot fi „traduceri
  ale traducerilor” (prin altă limbă, tot de oameni). Pagina DGT spune, fără an, că traducerea automată e folosită la Comisie
  „și ca ajutor de traducere”. **Nu e nicio dovadă de traducere automată înainte de 2013**, dar nici o garanție: proba de 30
  urmărește codul `MASINA` (Î9).
- **Forma și mărimea (SCRIS DE SURSĂ):** patru pachete: datele originale (81 GB, doar la cerere), Formex 4 pe fișiere (9 GB,
  la cerere), text simplu pe fișiere (5 GB toate limbile, câte o arhivă pe limbă și pe colecție — pagina cu lista
  `…/dgt-acquis/da1-ft` a răspuns azi „server indisponibil” (429), **DE RECITIT**) și **paragrafe aliniate, câte o
  arhivă pe limbă: `data.ro.txt.zip` 92 MB** (un paragraf pe rând, rândul gol unde limba lipsește) + `data.a1.txt.zip`
  1 MB (pe fiecare rând, numele fișierului de unde vine paragraful — din el se refac documentele în ordine). Mărimea
  exactă a arhivei românești, din antetul serverului: **96.284.001 octeți** (MĂSURAT, o cerere `HEAD`, fără descărcare;
  fișierul e din 15 mar. 2024). Cuvinte în română: nescrise de sursă; ~60 de milioane (SOCOTIT: engleza are 98 mil. de
  cuvinte la 144 MB, româna 92 MB) — de măsurat.
- **Regulile site-ului de unde se descarcă — aici m-am oprit (punctul 1):** arhivele stau pe alt server
  (`wt-public.emm4u.eu`), al cărui `robots.txt` răspunde **403** (pagina „403 Forbidden” a serverului, nu o pagină de
  verificare ca la Monitorul Oficial). RFC 9309 §2.3.1.3 spune că un răspuns 4xx la `robots.txt` înseamnă „fișier
  indisponibil” și că atunci robotul „MAY access any resources on the server”; pagina proprietarului dă legăturile directe
  spre arhive. Regula noastră e mai strictă („dacă nu le poți citi, te oprești”), iar la Monitorul Oficial și la Moldova
  am numărat 403 ca „necitibil”. **Copia de rezervă a JRC** (`jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/`, unde portalul de
  date al UE arată DGT-TM) trimite azi spre pagina „serviciu indisponibil până la 4 ianuarie”. → **Î55 (1)**.
- **Ce aș scoate prin reguli (propunere, de încercat pe probă — punctele 2 și 3):** (a) **doar seriile L și LM** la început:
  seria C are anunțuri, comunicări și rezumate de cauze (de verificat pe probă: nume de persoane în părți, numiri); (b) în L,
  actele cu **liste de persoane** — măsurile restrictive (sancțiuni) dau nume, date de naștere și numere de pașaport, numirile
  dau nume (știut din felul actelor, SOCOTIT; de măsurat în date) — scoase întregi după tipare scrise („data nașterii”,
  „pașaport”, „privind numirea”…); (c) dublurile (aceleași paragrafe în multe acte: formule, considerente) cu `curata
  --dubluri`; (d) documentele cu sub 100 de cuvinte românești sau cu `ALTA_LIMBA` (rânduri lăsate în engleză) afară;
  (e) eticheta anului din numele fișierului (actele din 2004–2011, multe abrogate de atunci: punctul 4, ca la Î21 — „cu anul
  scris, niciodată legea de azi”).
- **Ce rămâne de făcut după Î55:** aducerea celor două arhive (93 MB) în sesiunea mea, unealta care reface documentele din
  `a1` (Rust, cu martor), numărătorile pe serie și an, proba de 30 cu `MASINA` / `NUME` urmărite, rețeta pentru TUF.

**JRC-Acquis (catalog 9.9, nou):** acte UE din 1958–2006 (CELEX), versiunea 3.0; în română **6.573 de texte** (9,19 mil.
cuvinte în corpul textului) plus colecția „ro-19211” (19.211 texte, 30,8 mil. cuvinte), SCRIS DE SURSĂ; textele românești
au fost prelucrate de Academia Română (traducerea acquis-ului dinainte de aderare). **Licența e amestecată (punctul 1):**
aceeași pagină scrie întâi cesiunea „for all kinds of use” după Decizia din 2011, apoi condiții mai vechi („including for
the purpose of further non-commercial dissemination”, avertismentul că doar ediția tipărită e autentică) și, mai sus, că
Oficiul pentru Publicații a acceptat ca textele să fie date „to research partners for non-commercial use”. Mai scrie că la
unele documente au existat doar traduceri provizorii și că textele lăsate în engleză au fost scoase cu un program, fără
verificare de mână. → **Î55 (2)**; recomand să nu-l luăm.

**EUR-Lex (9.2):** `robots.txt` a răspuns azi **202 fără conținut** (azi nu se poate citi; pe 24 dec avea `Crawl-delay: 10`)
→ nimic de făcut acum. Actele 2004–2011 sunt oricum în DGT-Acquis; ce ar aduce în plus EUR-Lex până în 2012 sunt actele din
2012 și ediția specială în română a acquis-ului vechi — **DE RECITIT** când răspunde.

## 11. Raftul „drept UE (traducere oficială)” din DGT-Acquis (tura a douăzeci și noua, 27 dec 2026, 08:40–09:20) — adus pentru probă, rețeta v1
**Hotărârea:** Î55 (27 dec 07:06): (1)(a) cele două arhive aduse în sesiunea mea pentru unealtă și probă; (2) JRC-Acquis „nu”
(→ `NU-SE-POATE.md`); (3)(a)–(d). Rețeta: `retete/legi-ue/RETETA.md` v1; manifestul: `manifeste/legi-ue-dgt.json`; unealta
`unelte/dgt_acquis` 0.2.0 (12 teste pe texte inventate), martorul `retete/legi-ue/martor/dgt_martor.py` — la octet pe date și
pe două probe inventate (cu și fără `--serii`). Datele stau în afara hub-ului, în sesiunea mea; nimic din text nu intră aici.
- **Licența:** citită 26 dec în pagina JRC (§10); recitirea de azi n-a mers (unealta de citire n-a primit voie la timp).
- **Ce e în sursă (MĂSURAT):** 4.900.254 de rânduri (= pagina), 45,6 % rânduri românești goale, 174.023 de documente în `a1`,
  niciun nume reluat; seriile L 2,57 mil. rânduri, C 1,09, CE 1,06, CA 0,18; **nu există seria LM** în date. Numele are forma
  `serie-an-număr-…`; 65.146 au în coadă `-doc` (aproape toate gemene cu cel fără `-doc`, iar 64.601 n-au text românesc) și
  `-toc` e cuprinsul unui număr al Jurnalului Oficial.
- **Proba 1** (unealta cu SERIE, CUPRINS, NU_E_PROZA_RO, DUBLURA; 17.961 de acte; sămânța 20261227): la cele mai multe
  regulamente titlul întreg stă de două ori la început (o dată pe un rând, apoi pe 3–4 rânduri) → **DA9**; un `-doc` e o
  bucată ruptă dintr-o listă; semnătura demnitarului la 14 din 30.
- **Proba 2** (după DA9; sămânța 271220262): **27 / 30** — 3 cu titlul unui articol lipit de text („ObiectivSe stabilește”)
  → **DA10** (întâi cu 10 cuvinte de început). **Proba 3** (sămânța 3112027): **25 / 30** — lipiturile sunt mai multe
  decât cele 10 cuvinte → DA10 cu lista din date (cuvintele care deschid ≥ 50 de paragrafe; 1.418 cuvinte). **Proba 4**
  (sămânța 4271226): **26 / 30** — 3 cu câte o lipitură rămasă, 1 cu formula de semnare în 23 de limbi la sfârșit → **DA11**
  (prima formă scotea și „Articolul 11” și liste de instituții străine: pragul urcat la 10 semne, cuvintele de titlu
  românești păstrate). **Proba 5** (sămânța 51227): **21 / 30** — 5 acte-șablon aproape la fel („valorile forfetare de
  import”, cu alte date), 3 cu sedilă amestecată cu virgulă, 2 cu câte o lipitură → **DA12** și **DA13**.
- **Proba 6, pe ieșirea finală** (15.436 de acte; sămânța 6271226; început + trei locuri din mijloc + sfârșit, ~700 de semne
  din fiecare act — actele lungi nu le-am citit întregi): **29 curate · 1 cu resturi** (un cuvânt lipit, „bugetarePachetul”,
  într-un act de 3.461 de cuvinte) · 0 altă limbă · **0 bănuieli de text generat sau tradus automat** (`MASINA`) · 0 dubluri ·
  0 greșite. **29 / 30 → peste prag.** Îndreptări de mână: 0. Greșeli ale omului lăsate cum sunt (1 % e voie, dar nu
  le-am atins): „ajutorului de pentru operare”, „T2 ou T2F”.
- **Ce rămâne știut:** ~3.600 de lipituri în tot raftul, cele mai multe nume de firme scrise lipit (corect); formularele-model
  cu „…” de completat (sunt textul actului); multe acte sunt abrogate de atunci — eticheta anului, „niciodată legea de azi”.
- **`NUME` (punctul 2):** actele se încheie cu numele demnitarului care semnează (comisar, președintele Parlamentului
  European) — la ~7.300 de acte (SOCOTIT: penultimul rând „Pentru …” și ultimul nu e „Președintele”); oameni publici, în
  funcția lor, ca la legile românești. Listele de persoane (sancțiuni, numiri) au ieșit întregi: 877. Firmele (ajutoare de
  stat) rămân. → **Î57** (2).
- **Ce înseamnă pentru Kronos (SOCOTIT):** 22,3 mil. de cuvinte de limbă juridică scrisă îngrijit, ~1,4 × raftul de
  literatură veche; e traducere de om (oficială), deci un raft separat, cu greutatea hotărâtă de Adrian.

## 12. „Legi istorice” v0.3 (tura a douăzeci și noua, 27 dec 2026, după Î54) — proba a treia
Arhiva Wikisource și cele două tabele aduse din nou în sesiunea mea (sumele = rețeta `wikisource-ro` §1); `tv/`, `ales/` și
ieșirea v0.2 refăcute la octet. Apoi, după Î54: `scoase.jsonl` (2: `NU_E_ACT`, `COPIE_BAZA_DATE`), `corecturi.tsv` (3 acte)
puse de `curata_texte` 0.5.0 `--corecturi` (opțiune nouă, cu test; fără ea, ieșirea e la octet cea a lui 0.4.0), `md_7.jsonl`.
- **Îndreptările de mână (regula de 1 %):** 3 texte, **9 cuvinte** din 65.844 ale raftului (0,014 %; cel mai mult într-un
  text: 4 din 1.237 = 0,32 %) — coperta „Statutu / PartiduluiComunist” (1945), coperta „STATUTU / PARTIDULU / … / ROMÂ”
  (1948), semnăturile lipite ale legii stemei (1921), despărțite pe rânduri fără nicio literă schimbată. Locul, cum era și
  cum e acum: în `corecturi.tsv` (în hub, cu „da”-ul de la Î54) și în `jurnal.jsonl` (pe TUF).
- **Proba a treia, `ro` (27 de texte, toate):** 24 la octet ca la proba a doua (curate atunci), cele 3 îndreptate recitite
  (început și locul îndreptat) → **27 / 27 curate** (MĂSURAT). Cifrele raftului: **27 de texte, 65.844 de cuvinte**.
  → „gata” cerut: **Î58** (1).
- **Proba întâi, `md` (toate cele 7; început, un loc din mijloc ales cu sămânța 20261227, sfârșit): 4 / 7 curate.** Cu
  resturi: legea limbilor (1989) și declarația suveranității (1990) au rândurile rupte la capăt de rând (de la tipar), iar
  declarația începe cu „Declarați” (cuvânt ciuntit); **Codul silvic** are, în corpul textului, notele bazei de date
  oficiale a lor („[Art.12 în redacția LP327 din 18.07.03, MO200/19.09.03, art.771]”) — un semn al portalului pe care
  primele 600 de semne nu-l arătau. → **Î58** (2).

## 13. „Gata” la drept UE și la legi istorice `ro`; `md` v0.4 (tura a treizecea, 27 dec 2026, 12:36–)
Hotărârile centrului din 27 dec 11:39 (Î57 și Î58, „(a) la toate”), în `HOTARARI.md`. Laboratorul a lucrat la 12:04–12:21
(M-72): `laborator-tuf/biblioteca/legi-ue-dgt-20261227/SUME.md` și `…/legi-istorice-20261201/SUME.md`.
- **Drept UE (traducere oficială), DGT-Acquis seria L:** cele două arhive aduse pe TUF (93 MB), **7 / 7 sume = rețeta v1**,
  martorul Python la octet → **15.436 de acte, 22.340.464 de cuvinte** (MĂSURAT pe TUF). Semnăturile demnitarilor rămân
  (Î57 (2) (a)). → **gata**; `PREDARE → kronos` (în stare): raft separat, eticheta anului (2004–2011), „niciodată
  legea de azi”, în niciun set fără Adrian.
- **Legi istorice `ro` (Wikisource):** **9 / 9 sume = rețeta v0.3** → **27 de texte, 65.844 de cuvinte**, 1848–2017
  (MĂSURAT). → **gata**; `PREDARE → kronos`: raft separat, eticheta anului, „niciodată legea de azi”.
- **`md` v0.4 (Î58 (2) (a)):** arhiva Wikisource și tabelele aduse din nou în sesiune (sumele = rețeta `wikisource-ro` §1),
  `tv/`, `ales/` și ieșirea `md` v0.3 refăcute la octet. Codul silvic (id 27143) iese. **La recitire am găsit același
  semn și în alte două acte pe care proba întâi le socotise curate** (primele 600 de semne nu-l arătau): Constituția
  R. Moldova (id 4923, 10.162 de cuvinte) are **65** de note „[Art.… în redacția Legii nr.…]”, iar legea limbilor din 1989
  (id 6006, 2.707 cuvinte) are în cap „Notă: vezi Hot. Parl. …” — note ale bazei lor de date oficiale. După regula deja
  hotărâtă (Î54 (2 b): doar actele fără niciun semn al portalului) ies și ele; n-am mai cerut o hotărâre nouă, fiindcă e
  varianta mai strictă a aceleiași reguli. **Rămân 4 acte, 2.360 de cuvinte** (MĂSURAT): declarația de independență
  (1991), declarația suveranității (1990), actul unirii (1918), hotărârea zemstvei din Bălți (1918). `--lipeste` nu mai
  schimbă nimic (rândurile rupte erau doar în legea limbilor; încercat, la octet). **Proba (toate 4, întregi): 3 / 4** —
  declarația suveranității începe cu titlul ciuntit „Declarați” (o literă lipsă); n-o îndrept de mână, fiindcă lista de
  îndreptări ar aduce în hub text din actele R. Moldova, a căror lege e încă DE RECITIT. `md` rămâne în afara oricărui set.
- **Ce mai e de rulat pe TUF:** doar pasul 2 al rețetei v0.4 pentru `md` (sub 1 s, fără descărcare): suma nouă
  `p_md/curat.jsonl` = `ab028882…7d27`. Nu e grabă (`md` nu intră în niciun set).

## 14. „Drept UE 2012” din DGT-TM, ediția 2013 (tura a patruzecea, 28 dec 2026, ~20:40–21:00) — sumele v1, proba pe ieșire, TM8
- **Licența:** cesiunea Comisiei (Decizia din 12 dec 2011), aceeași ca la DGT-Acquis (§10); serverul: „da”-ul centrului
  (Î69 a, 28 dec 18:09). Rețeta: `retete/dgt-tm-2012/RETETA.md` v2; manifestul `manifeste/dgt-tm-2012.json`.
- **Sumele Laboratorului (M-80, 19:25–19:41):** 6 / 6 arhive cu mărimea din rețetă, Vol_2012_1 = suma mea; `dgt_tm` 0.1.0 =
  martorul (`cmp`), 2 teste; **v1: 2.526 de acte, 5.139.859 de cuvinte** (MĂSURAT; 77 % din cuvintele românești, peste cele
  53 % din arhiva 1: arhiva 1 are multe îndreptări TM3 — 147.354 din 407.610 cuvinte —, celelalte puține).
- **Am adus eu arhivele 1 și 4** (în afara hub-ului, pentru probă; sumele = cele de pe TUF), am rulat unealta și am citit:
  proba 1 **24 / 30**, cu **un act cu listă de sancțiuni (date despre oameni)** → regula **TM8** (`dgt_tm` 0.2.0, martorul la
  octet, 3 teste); proba 2 **27 / 30**, date despre oameni obișnuiți 0. Totul în rețetă §4a–§4c.
- **Corecturi de mână:** 0. Rămân de semnalat: segmentele lipite de sursă fără spațiu („[1].Acest”) și ordinea segmentelor în
  câteva acte foarte scurte — sub prag, nu le schimb.
- ~~Ce mai trebuie: rerularea cu 0.2.0~~ — făcută (mai jos, v2).

### 14b. v2 la sume, proba pe arhivele nevăzute, v3 (tura a patruzeci și una, 29 dec 2026, 00:34–00:55)
- **Sumele v2 (M-82, 20:55–20:57):** 3 teste, Rust = martorul (`cmp`), verificările §4c = rețeta; **2.362 de acte, 4.902.779 de
  cuvinte** (MĂSURAT; `tm2/texte.jsonl` `24b664fd…e9a7`); TM8 180 de acte, în plaja 50–250; cuvintele puțin peste plaja
  4,4–4,8 mil. (de ce: rețeta, după §4c). Am adus aici toate 6 arhivele: sumele = cele de pe TUF (6 / 6).
- **Proba 3, pe arhivele 2, 3, 5, 6 (pe care nu le citise nimeni): 20 / 30** — tabele, „schelete” de acte rămase din formule
  repetate, lipiri. Proba 2 (27 / 30) acoperea doar arhivele 1 + 4. → **nu era gata**.
- **v3 = `dgt_tm` 0.3.0** (rețeta §4d): TM9 schelete, TM10 celule de tabel (≤ 8 cuvinte fără semn de sfârșit), TM11 alt
  alfabet, TM12 lipiri (un spațiu la cusătură), TM4 îndreptat, TM5 doar față de actele păstrate, **TM8 lărgit** (proba 6 a
  găsit încă o listă de sancțiuni, cu „născut la …” și „pașaport rusesc”). Probele 4–7 (sămânță nouă de fiecare dată,
  regulile înghețate înainte): 25, 26, 28 (cu date despre oameni 1 → picat), **28 / 30** (oameni obișnuiți 0).
- **Raftul v3, fără `--ferit` (MĂSURAT aici): 1.907 acte, 4.969.497 de cuvinte**; cu `--ferit` pe TUF: 4,2–4,7 mil. (predicție).
  Ce iese în plus față de v2 (fără `--ferit`): TM10 351.450 de cuvinte, TM9 89.530, TM8 +61.082, TM11 2.562.
- **Corecturi de mână:** 0. **Întrebare:** Î75 (TM8c: actele de „măsuri restrictive” care vorbesc de liste de persoane).
- **Ce mai trebuie:** rerularea §4 cu 0.3.0 pe TUF (~15 s), sumele, apoi „gata” cu semnătura centrului (punctul 8).

### 14c. v3 la sume (M-82 bis, Laboratorul, 29 dec 2026 02:43–02:45; citit de tura a patruzeci și doua, 04:45)
- **Sumele:** 5 teste verzi; cele 3 rulări fără `--ferit` dau **exact cele 6 sume din rețeta §4f** (MĂSURAT pe TUF); raftul
  `tm3` cu `--ferit`: Rust = martorul, la octet (`cmp`). `tm3/texte.jsonl` `dc81975c…cd7e`; `tm3/numaratori.json`
  `b09ca44c…7f49` (în hub: `laborator-tuf/biblioteca/dgt-tm-2012/tm3.numaratori.json`).
- **Pe raft: 1.779 de acte, 4.508.787 de cuvinte** (MĂSURAT pe TUF) — **în plaja scrisă înainte** (1.700–1.900; 4,2–4,7 mil.).
  TM8 204 / 393.641, TM4 9.581, TM10 108.105 / 351.450, TM11 329 / 2.562, TM12 420 = exact ca fără `--ferit`, cum spunea
  predicția. TM7 40.889 de segmente (593.399 de cuvinte), TM5 17.600, TM9 1.039 de acte (179.080; fără `--ferit` 911 — TM7
  lasă mai multe acte schelet, cum s-a prezis).
- **Socoteala mea pe numărători (SOCOTIT):** 3.140 de acte cu română − TM3 118 − TM8 204 − TM9 1.039 = **1.779** (= raftul).
  Cuvintele: 6.713.577 − TM3 − TM8 − TM10 − TM11 − TM7 − TM5 − TM9 = 4.563.014; diferența de 54.227 față de raft sunt
  segmentele TM4 (trimiteri la Jurnalul Oficial), pe care unealta le scoate fără să le numere cuvintele (DEDUS, nu MĂSURAT).
- **Ce lipsește până la „gata”:** doar Î75 (TM8c: cele 19 acte de „măsuri restrictive”, 41.024 de cuvinte; recomand să iasă
  — ar fi o rerulare de ~15 s cu 0.3.1) și semnătura centrului (punctul 8). Corecturi de mână: 0.

### 14d. v3.1 = `dgt_tm` 0.3.1 cu TM8c (Î75 (1) = (a); tura a patruzeci și șaptea, 30 dec 2026, ~01:00)
- **TM8c** (rețeta §4g): actul cu „măsuri restrictive” și „lista persoanelor” / „pe lista” iese întreg; tiparele = căutarea care
  găsise cele 19 acte (refăcută azi: 19 / 41.024, MĂSURAT). Pe arhive (fără `--ferit`): 21 de acte la TM8c, raftul **1.887 de acte,
  4.928.283 de cuvinte** (−20 de acte față de 0.3.0; MĂSURAT); Rust = martorul la octet; 6 teste.
- **Proba 8: 28 / 30** (sămânța 2026123000; 1 lipire, 1 adrese de firme în engleză; oameni obișnuiți 0, traducere automată 0).
- **Corecturi de mână:** 0. **Ce lipsește:** rularea Laboratorului cu `--ferit` (rețeta §4g, predicția 4.465.000–4.470.000 de
  cuvinte, 1.755–1.762 de acte); în plajă → „gata” fără altă semnătură (centrul, 29 dec 21:35).

### 14e. v3.1 la sume (M-89, Laboratorul, 30 dec 2026 02:15; citit de tura a patruzeci și noua, ~04:40)
- 6 teste, 6 / 6 sume fără `--ferit` = rețeta §4g, Rust = martorul la octet; **1.761 de acte** (în plajă), **4.472.103 cuvinte**
  (MĂSURAT; **2.103 peste** plaja 4.465.000–4.470.000). De ce: rețeta §4h — socoteala mea n-a scăzut cele 6.164 de cuvinte ale
  actelor TM8c pe care TM7 le scotea deja; regula și datele, cum s-au scris. Centrul (30 dec 04:41): diferența explicată → **„gata”** (`GATA` §1, rândul 18).
  Corecturi de mână: 0.

## 15. Legea R. Moldova în vigoare, recitită (tura a șaizeci și șasea, 1 ian 2027, ~12:40)
- **Ce era DE RECITIT** (§4, §9, §13): ce spune legea moldovenească **de azi** despre textele oficiale; copia WIPO Lex citită
  pe 25 dec era a legii vechi, marcată „Superseded Text”.
- **Legea în vigoare: Legea nr. 230 din 28.07.2022 privind dreptul de autor și drepturile conexe** (Monitorul Oficial
  nr. 278–282, 9 sep 2022, art. 578; în vigoare din 9 oct 2022). Pagina WIPO Lex `wipo.int/wipolex/en/legislation/details/21987`
  o dă ca „Latest Version”, cu textul oficial în română (PDF `md162ro_1.pdf`, 1.336.903 o., MĂSURAT; citit de mine din terminal,
  în afara hub-ului). `www.wipo.int/robots.txt` nu oprește `/wipolex/` (citit azi).
- **Art. 8, „Obiecte neprotejate prin dreptul de autor”, lit. b):** nu au drept de autor „actele normative, actele cu caracter
  administrativ, politic sau judiciar și nici traducerile oficiale ale acestora” — la fel ca art. 9 lit. b) din legea noastră.
  (Tot acolo, lit. d): „expresiile folclorului” — de știut la proverbe, nu schimbă nimic azi.)
- **Ce înseamnă pentru raft:** cele 4 acte `md` din v0.4 (declarația de independență 1991, declarația suveranității 1990,
  actul unirii 1918, hotărârea zemstvei din Bălți 1918) sunt acte politice / normative → fără drept de autor; paginile
  Wikisource rămân CC BY-SA 4.0 + GFDL. Nu mai lipsește nimic de citit; „gata” și îndreptarea de mână a titlului ciuntit
  („Declarați” → o literă lipsă, 1 cuvânt din 2.360 = 0,04 %, sub 1 %) cer centrul → **Î98**. `md` rămâne în afara oricărui set.
- Tot de aici: Curtea Constituțională a R. Moldova (`CATALOG` 9.17) — hotărârile sunt acte judiciare, lit. b); rămâne deoparte
  pentru nume și pentru baza lor, nu pentru licență.
