# Fișa „Wikimedia RO mic” (Î1) — sesiunea `biblioteca`, 24 dec 2026, tura a treia

Șase arhive mici ale proiectelor Wikimedia în română, copia din **1 decembrie 2026**. Aprobarea: `HOTARARI.md` Î1 (rețeta
și proba aici; copia bibliotecii o aduce Laboratorul pe TUF). Rețeta: `retete/wikimedia-ro-mic/RETETA.md`.
**Niciun raft nu e „gata”.** Nimic din texte nu e în hub: aici doar numărători, titluri și concluzii.

## 0. Ce s-a adus aici și cum
Aduse în sesiune, în afara hub-ului (dosarul de lucru al sesiunii), una câte una, viteza limitată la 2 MB/s, cu un
User-Agent care spune cine suntem (cererea din `legal.html` și politica Wikimedia). **Toate cele 6 sume SHA-1 sunt la fel
cu lista publică** `…-20261201-sha1sums.txt` (MĂSURAT 24 dec 18:36):

| proiect | fișier `…-20261201-pages-articles-multistream.xml.bz2` | octeți | SHA-256 (început) | pagini principale |
|---|---|---|---|---|
| Wikisource | `rowikisource` | 53.322.417 | `485baae8…` | 14.863 (+4.353 redirecționări) |
| Wikționar | `rowiktionary` | 33.075.231 | `c769fa0e…` | 171.627 |
| Wikicitat | `rowikiquote` | 1.295.907 | `569a0f38…` | 653 |
| Wikimanuale | `rowikibooks` | 2.169.579 | `cd550c19…` | 841 |
| Wikivoyage | `rowikivoyage` | 1.212.533 | `1e1410ef…` | 939 |
| Wikiștiri | `rowikinews` | 2.135.168 | `c3a1629d…` | 1.710 |

Programele: `pachet_kronos` din `echipa-25/e25-pachete` (neschimbat; construit aici, `target/` în afara hub-ului):
`texte_vechi`, `proverbe`, `dictionar` (cititoarele scrise pentru noi) și `desface` (articolele, pentru celelalte trei).
Cifrele lor de aici sunt **la fel** cu cele scrise de `e25-pachete` și cu cele de pe TUF (`laborator-tuf/biblioteca/b2b3-20261224/`).
Proba: 30 de texte luate la întâmplare (sămânța 20261224; la proverbele românești 1224), citite de mine — la textele lungi
începutul (~500 de caractere) și sfârșitul (~150), restul doar căutat cu programul (date, nume, resturi).

## 1. Licențele (citit de mine 24 dec 18:44: `https://dumps.wikimedia.org/legal.html`)
- Wikisource, Wikționar, Wikicitat, Wikimanuale, Wikivoyage: textul original **CC BY-SA 4.0 + GFDL**; excepție: texte
  puse prin „fair use” (folosite în alt context pot încălca dreptul de autor). Cere: „contribuitorii <proiect> în limba
  română”, adresa `ro.<proiect>.org`, aceeași licență mai departe.
- **Wikiștiri:** din **25 sep 2005 CC BY 2.5**; ce e publicat înainte, **domeniu public** (aceeași pagină). Cere numele
  sursei. **Dar** vezi §5: aproape jumătate din știri sunt preluate de pe un alt site de știri.
- Wikisource, operele: libere doar dacă autorul **și** traducătorul au murit de peste 70 de ani (`HOTARARI.md` 18:01).

## 2. Ce e deja în datele lui Kronos (copia din 1 dec 2023, `CE-AVEM.md`)
Doar **Wikisource** (12.241 de texte, ~0,13 GB, în W2). Wikicitat, Wikționar, Wikimanuale, Wikivoyage, Wikiștiri **nu
sunt** în W2: totul e nou. Wikisource nou față de 2023: pasul B3 (pe autori și genuri).

## 3. Wikicitat — proverbele (raft `t1-povesti-folclor`, felul a)
Cititorul `proverbe` (24 de pagini cu categoria „Proverbe”): **1.894 de proverbe** (MĂSURAT; 587 cu explicație, 293 cu
traducere), din care **„Proverbe românești”: 1.145**.
- **Proverbe românești — proba 30:** 28 curate · 1 cu un rest („dacă...(?)”) · 1 care nu e proverb, ci o frază de azi ·
  0 altă limbă · 0 bănuială de text generat · 0 greșite. **28 / 30 (93 %) → trece pragul de 9 din 10.** Dubluri exacte în
  pagină: 7 (MĂSURAT) → se scot prin program. 2 din 30 sunt vulgare (zicători populare cunoscute, nu ură): rămân, cu
  eticheta pe raft. Explicațiile sunt scrise de voluntari, fără sursă: nu am cum ști dacă unele sunt luate dintr-un
  dicționar de expresii (de citit la cititori, codul `COPIAT` dacă există).
- **Proverbele altor popoare (749) — proba 30, regula Î3 („română firească”):** 23 firești · **5 stângace sau greșite**
  (3 traduceri latinești cuvânt cu cuvânt, 1 traducere greșită, 1 titlu de secțiune luat drept proverb) · 2 cu resturi
  (originalul și traducerea în același rând). **23 / 30 (77 %) < 90 % → după Î3, tot raftul „proverbe ale altor popoare”
  iese.** Nu propun altă alegere (ar fi o regulă care hotărăște „ce e mai bun”, punctul 6).

## 4. Wikționar — proba Î4 pe intrările fără DEX: **3 sau mai multe copiate → afară**
Hotărârea centrului (18:01): intrările cu „DEX '98 via dexonline” nu se iau; pe celelalte, proba Î4.
- Intrări luate de `dictionar`: 72.879; fără „DEX '98 via dexonline”: 13.627 (`e25-pachete`); **fără niciun „DEX” la
  referințe: 9.004** (MĂSURAT de mine; am luat-o pe cea mai strânsă).
- Proba: 30 de intrări la întâmplare; pentru fiecare, pagina cuvântului din dicționarul online mare (30 de pagini, cu
  pauză de 3 s între ele, cum cere `robots.txt` al sitului: `Crawl-delay: 2`; paginile n-au intrat în hub și au fost șterse).
  Am căutat fiecare definiție, întreagă, în textul paginii (după aducerea ş/ţ la ș/ț și a spațiilor la unul).
- **Rezultat (MĂSURAT): 14 din 30 de intrări au cel puțin o definiție identică, cuvânt cu cuvânt** (de ex. definițiile
  lungi de la „taluz”, „scarabeu”, „ogar”, „periscop”, „tetratlon”; la „ajutor” 4 din 5 sensuri). Celelalte 16 diferă
  de obicei printr-un singur cuvânt („a răci” față de „a (se) răci”) — tot din aceeași formulă. 9 din 30 sunt formula
  „acțiunea de a … și rezultatul ei” (forma unui dicționar, foarte probabil pusă de un program).
- **Concluzia, după regula Î4: toată sursa → `NU-SE-POATE.md`.** Arhiva dicționarului nu se aduce pe TUF.

## 5. Wikiștiri — raftul separat „știri vechi” (Î5)
`desface`: 1.710 articole (MĂSURAT). Data scrisă de autori stă în formatul `{{byline|dată=…}}` (1.376 de pagini) sau
îngroșată la început (98); **236 n-au dată** (pagina principală, vremea, statistici, editoriale fără dată…) → afară (Î5).
- **Problema: desfacerea de azi pierde data** (formatul `byline` dispare; doar 208 texte păstrează data în primele 200 de
  caractere) → cer lui `e25-pachete` să o păstreze ca prim rând, **așa cum e scrisă** (fără nicio etichetă a noastră).
- **Problema mare (licență amestecată, punctul 1):** **755 din cele 1.474 de știri cu dată (1,07 MB din 1,92) sunt
  preluate de pe un site de știri al guvernului SUA pentru Europa de Sud-Est** (formatul `{{setimes|…}}` la „Sursă”,
  numele autorilor acelui site, rezumatele „(AFP, AP, Mediafax - 07/06/10)”). Pagina de ghid a Wikiștiri cere ca o
  știre preluată să fie liberă sau în domeniul public — dar formatul nu scrie nicio licență, iar autorii erau ziariști
  locali plătiți de acel site. Situl nu mai există (n-am ce citi). → **Î16**.
- **Proba 30** (din cele cu dată): 12 preluate de pe acel site · 18 scrise de voluntari, dintre care: 11 curate (cu
  restul „Referințe” + eticheta de regiune la coadă, scoase prin regulă), 1 cu multe greșeli și o cifră greșită
  („171 din 126 de voturi”), 1 cu **numele unor eleve** și locurile lor la un concurs (minori, punctul 2), 1 cu **numele
  de utilizator** al unui voluntar, 1 care pare copiată dintr-un comunicat de presă, 3 scurte (sub 300 de caractere).
  Toate sunt politică, crime, dezastre, religie → subiecte delicate (punctul 3); nu intră în niciun set implicit (Î5).
- Ce rămâne, dacă centrul scoate preluările: **719 știri, 0,85 MB** (SOCOTIT din textul desfăcut), din 2005–2026.

## 6. Wikimanuale (raftul după carte: limbă, matematică, informatică, drept…)
`desface`: 841 de pagini, 3,44 MB (MĂSURAT). Cărțile mari: „Engleză” și „Română” (37 de pagini fiecare), „LaTeX” (34),
„Analiză matematică” (34), apoi **un grup de cărți despre custodie, divorț și sentințe CEDO** (cel puțin 230 de pagini,
1,02 MB, după titlu).
- **Proba 30:** 9 curate · 7 cu resturi (navigare, „tbd”, nume la coadă) · 8 cioturi sau pagini de navigare · 2 de
  matematică **stricate** (formulele `<math>` dispar la desfacere: rămân doar cuvintele) · 2 amestecate cu engleză ·
  1 „traducere preluată” de pe un site cu drepturi · **1 bănuială de text generat** (un „ghid” de clinici dentare,
  revizuit după 2023, cu fraze de prezentare comercială). Din cele 30, **7 sunt din grupul custodie / CEDO**: sfaturi
  juridice dintr-o singură parte și **numele unor părți din procese de familie, cu copii** (punctele 2 și 3) → **Î17**.
- **9 / 30 curate: nu e „gata”.** Ce trebuie: formulele păstrate (cer `e25-pachete`), pagina scoasă dacă are sub 300 de
  litere în rânduri de cel puțin 6 cuvinte (rămân 559 din 841, MĂSURAT), rândurile de navigare scoase, apoi proba din nou.
- 117 pagini au ultima revizie din 2023 încoace (MĂSURAT): nu știu cine și când le-a scris → **Î18** (istoricul).

## 7. Wikivoyage (raftul `t3-locuri`, felul c — sfaturi)
`desface`: 939 de articole, 1,65 MB (MĂSURAT); jumătatea are sub 266 de caractere (mediana).
- **Proba 30:** 13 cu text adevărat (din ele 12 cu eticheta de categorie la coadă, scoasă prin regulă) · 13 cioturi
  („X este un oraș în Spania.”) · 2 schelete (doar titluri goale: „Cu avionul / Cu mașina”) · 2 doar liste de nume.
  0 altă limbă, 0 bănuială de text generat; telefoanele sunt ale hotelurilor (nu date personale).
- **Nu e „gata”.** Regula: rândurile-titlu fără text sub ele scoase, eticheta de categorie de la coadă scoasă, articolul
  păstrat doar cu cel puțin 300 de litere în rânduri de cel puțin 6 cuvinte → **352 de articole, 1,54 MB** (MĂSURAT). Apoi
  proba de 30 din nou. Câștigul e mic; îl țin fiindcă e felul (c) în română, rar.

## 8. Wikisource — pasul B3 (aici doar numărul)
`texte_vechi`: **12.689 de texte luate, 128,8 M litere** (MĂSURAT aici, la fel ca pe TUF). Proba de 30, autorii și
genurile, ce e nou față de 2023: B3, sesiunea următoare.

## 9. Ordinea de citire pentru cititori (`CITITOR.md`)
1. Proverbe românești — **întregi** (1.145 de rânduri scurte, ~0,1 MB: o felie).
2. Wikiștiri fără preluări (după Î16) — întregi (0,85 MB, ~4 felii).
3. Wikivoyage după regulă — întreg (1,5 MB).
4. Wikimanuale după regulă și după Î17 — întreg; întâi „Română”, „LaTeX”, „Analiză matematică”.
5. Wikisource — după B3.

## 10. Tura a optsprezecea (25 dec 2026, 12:36–12:55) — regulile §4 prin program, probele din nou
Arhivele aduse din nou în sesiune (aceleași sume SHA-1 / SHA-256 ca în rețetă, MĂSURAT), desfăcute cu `desface --plin
--formule latex` și `desface --wikitext` (`pachet_kronos` la `d3156d038`, neschimbat). Programul nou
**`unelte/curata_mic`** (Rust, fără dependențe; martorul Python `retete/wikimedia-ro-mic/martor/martor_mic.py`): ieșirea
lui e **la octet aceeași** cu a martorului pe toate cele trei arhive (MĂSURAT). Regulile, pe larg: rețeta §4 (v2).
Hotărârile aplicate: Î5, Î16, Î17 (grupul afară **și** „ultima revizie după 31 dec 2022 → afară”), Î18.

| proiect | pagini | intră | cuvinte (MĂSURAT) | ce iese (MĂSURAT) |
|---|---|---|---|---|
| Wikimanuale | 841 | **166** | 110.642 (747.316 o.) | grupul Î17 334 · revizie după 2022 117 · scurte 125 · deoparte (Î45) 40 · LaTeX, codul pierdut 39 · altă limbă 11 · paginile proiectului 6 · dubluri 2 · date personale 1 |
| Wikivoyage | 939 | **241** | 107.382 (723.043 o.) | scurte (schelete, cioturi) 520 · revizie după 2022 169 · găuri 6 · altă limbă 3 |
| Wikiștiri | 1.710 | **544** | 108.032 (721.720 o.) | preluări Î16 778 · revizie după 2022 134 · scurte 142 · fără dată 104 · contact (e-mail, telefon) 5 · elevi la concurs 1 · altă limbă 1 · găuri 1 |

Rândurile scoase din paginile intrate (MĂSURAT): Wikivoyage 847 de titluri goale, 334 de rânduri-categorie, 82 de
secțiuni de legături, 39 de locuri goale de șablon („<număr de telefon>”), 33 de rânduri de navigare, 22 de nume de
pagină puse la loc; Wikimanuale 118 categorii, 63 de titluri goale, 58 de secțiuni de legături, 38 de adrese singure pe
rând, 3 semnături; Wikiștiri 487 de categorii, 375 de secțiuni „Referințe / Sursă”, 113 date puse ca prim rând în
locul golului lăsat de `byline`. **Nicio îndreptare de mână** în tura asta (0 cuvinte).

**Probele de 30** (la întâmplare, câte o sămânță nouă la fiecare repetare; citite de mine: începutul ~250–450 de caractere
și sfârșitul ~200; „curat” = fără resturi de marcaj, în română, scris de om, fără date personale):
- **Wikivoyage:** 10/30 (sămânța 20261225, regulile vechi) → 20/30 (…26: categoriile oriunde, navigarea, secțiunile de
  legături, etichetele goale) → 24/30 (…27: categoriile scrise cu literă mică, locurile goale de șablon) → 26/30 (…28:
  găurile, adresele singure) → **28/30 (…29, regula finală)**. Cele 2: un rest de infocasetă („CapitalăRoma”, Italia), un
  „Dobrogea […]” la început. 0 altă limbă, 0 bănuială de text generat, 0 dubluri. De știut: prețuri, telefoane de
  hoteluri și „lei vechi” (fapte învechite, nu periculoase); ~45 de pagini de mănăstiri (descrieri, nu predici); 2–3
  pagini cu politică (Kosovo, Transnistria). → **Î46 (aprobare: raft gata).**
- **Wikimanuale:** 12/30 (…25: 11 din 30 erau din grupul Î17 pe care numele cărții nu-l prindea) → 21/30 (…26) →
  24/30 (…27) → **23/30 (…28)**. **Nu e „gata”.** Ce rămâne: textul unui elev cu fapte greșite, liste de navigare, cod
  pierdut la programare, adrese lungi, rânduri în engleză. Bănuieli și lucruri delicate → **Î45**.
- **Wikiștiri:** 26/30 (…25) → 26/30 (…26: semnăturile cu luna scrisă mare, „Știri înrudite”, „A se vedea și”) →
  **28/30 (…27)**. Cele 2: o listă de legături fără titlu la coadă, o știre fără data în text. Toate sunt știri (politică,
  crime, accidente): raftul rămâne separat, în niciun set implicit (Î5).

**Ce s-a schimbat față de predicția din §5–§7:** cu tăietura „revizie după 2022” (Î17), Wikivoyage iese 241 de articole
(nu 352) și Wikiștiri 544 de știri (nu 719); Wikimanuale 166 de pagini (nu ≤ 559).

## 11. Wikivoyage RO: PREDARE → kronos (25 dec 2026, 16:58)
- **Î46: DA** (nota centrului, 13:03). **Laboratorul a rulat rețeta v2 §3 pe TUF (M-62, 15:20):** cele 6 sume SHA-256 din
  rețeta §6 ies **la octet** (`plin.jsonl` și `curat.jsonl`, pe toate trei proiectele), testele `curata_mic` 9 / 9;
  numărătorile din `laborator-tuf/biblioteca/wikimedia-mic-20261201/*.numaratori.json` sunt **aceleași** cu cele din §10
  (Wikivoyage 241 / 939, 107.382 de cuvinte, 723.043 o.; MĂSURAT pe TUF și aici).
- **PREDARE → kronos: raftul `t3-locuri` „Wikivoyage RO” e gata de trecut prin filtrul lui Kronos** (scurgeri față de
  examene). Fișierul pe TUF: `curat.jsonl` al proiectului `calatorii` (SHA-256 `3e6b6da8…a8c9`), 241 de articole,
  107.382 de cuvinte (MĂSURAT). Licența: CC BY-SA 4.0, cu mențiunea „Text de la contribuitorii Wikivoyage în limba
  română (`ro.wikivoyage.org`)” ținută lângă date (rețeta §5). Proba: 28 / 30 (§10). De știut (din probă): prețuri,
  telefoane de hoteluri și „lei vechi” — fapte învechite, nu periculoase; 2–3 pagini cu politică. **Ce intră în
  antrenare hotărăște Adrian**, după filtru; eu nu marchez nimic „aprobat”.
- **Wikiștiri** (544 / 108.032, 28 / 30): pe raftul separat „știri vechi” (Î5), în niciun set implicit; nu se predă.
- **Wikimanuale** (166 / 110.642, 23 / 30): nu e gata; rămâne întreg pentru cititori (Î45), când revin.

## 12. Wikiștiri și proverbele: „gata” (tura a treizeci și una, 27 dec 2026, Î59 (1))
- **Î59 (1): da** (nota centrului, 27 dec 14:17). Sumele erau deja confirmate pe TUF (M-62: `curat.jsonl` la octet, rețeta §6).
- **PREDARE → kronos: Wikiștiri RO, raftul separat „știri vechi”** (Î5): `curat.jsonl` al proiectului `stiri` pe TUF
  (SHA-256 `cdd49335…42bc4`), 544 de știri, 108.032 de cuvinte (MĂSURAT), proba 28 / 30 (§10). Data e cea scrisă de autori,
  prim rând; în niciun set implicit („fapte datate”); atribuirea din rețetă §7 (CC BY 2.5; înainte de 25 sep 2005 domeniu public).
- **PREDARE → kronos: proverbe românești (Wikicitat), raftul `t1-povesti-folclor`:** din ieșirea `proverbe` de pe TUF
  (`laborator-tuf/biblioteca/b2b3-20261224/`, arhiva `rowikiquote-20261201` SHA-256 `569a0f38…1f99`) doar pagina
  „Proverbe românești”: **1.145 de proverbe** (501 cu explicație; MĂSURAT), proba 28 / 30 (§3). „Proverbele altor popoare”
  rămân afară (Î3, 23 / 30). Licența: CC BY-SA 4.0, „Text de la contribuitorii Wikicitat în limba română (`ro.wikiquote.org`)”.
- Ce intră în antrenare hotărăște Adrian, după filtrul lui Kronos; nimic „aprobat” de mine.
