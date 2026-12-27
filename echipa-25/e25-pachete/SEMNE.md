# SEMNE.md — stricăciunile noi ale desfacerii pline: ce s-a reparat în `plin v3` și ce a rămas (e25-pachete, 25 dec 2026)

Nota centrului (25 dec 10:06) după Laboratorul (M-57: 1.110 rânduri STRICAT în 4.969 de texte recitite). Exemplele
cititorilor nu sunt în hub, așa că am găsit felurile singur, pe arhiva `rowiki-20261201` (SHA-256 `94929cf0…`), și le-am
citit sursa. SIMULARE pe procesor. Cifrele: `semne_plin_v3_20261201.json`; predicția: `PREDICTIE.md` (11:21).

## 1. Ce repară v3 (`pachet_kronos::plin v3`, câte un test pentru fiecare în `tests/plin.rs`, `v3_*`)
| felul (Laboratorul) | pricina găsită în sursă | reparația |
|---|---|---|
| dublare „în în latină” | `în {{langx\|hu\|…}}`: v2 punea și el „în”; pagina modulului șablonului scrie doar „<limba> <text>” (ca `{{hu\|…}}`) | `langx` fără „în”; al 3-lea parametru → „, transliterat: …” |
| valoare de două ori („Palestina Palestina”, „GLOBAL GLOBAL”) | `{{sort\|Palestina\|}}`: al doilea parametru scris dar gol afișează nimic; v2 scria cheia | `sort` cu text gol → nimic; `{{Flag\|X\|name=Y}}` → Y |
| coloană goală / steag pierdut; infocasetă ca tabel cu coloana din mijloc goală; tabelele de ieșiri (rute) care încep cu o celulă goală | coloana steagului / stemei / semnului era socotită „plină” din pricina unui al doilea rând de titlu `colspan` sau de cap: v2 sărea doar primul rând | o coloană e plină doar dacă are text într-o celulă de date a ei (nu în rânduri de cap, nu în celule `colspan`, nu în copii `rowspan` din cap) |

## 2. Cât a rămas (MĂSURAT, `semne_stricaciuni`; semnele numără și greșelile / golurile din sursă)
| semn | arhiva întreagă v2 → v3 | bucata W2 reparată (B, 194.514 texte) v2 → v3 |
|---|---|---|
| „în în” | 1.765 → **174** (−90,1 %; desfacerea de azi are 405, din sursă) | 961 → **22** (−97,7 %) |
| dublări noi față de desfacerea de azi | 7.819 → **5.173** (−33,8 %), 3.171 → 1.887 articole | — |
| toate dublările „X X” | 75.462 → 72.810 | 15.262 → 14.156 (−7,2 %) |
| rânduri care încep cu o celulă goală | 35.224 → **25.408** (−27,9 %) | 10.756 → **7.361** (−31,6 %) |
| rânduri cu o celulă goală în mijloc | 189.477 → 179.716 (−5,2 %) | 29.032 → 25.464 (−12,3 %) |
| articole schimbate | 4.649 (0,84 %) | — |
Ce înseamnă: dublarea prepoziției e practic închisă. Restul dublărilor noi sunt mai ales nume adevărate din tabelele care
acum apar („Bang Bang”, „Go Go”, „La La Land”) — semnul mecanic nu le poate despărți de stricăciuni. Celulele goale din mijloc
sunt aproape toate goale și în sursă (de ex. coloana „Ocupație” necompletată din listele de oameni): le lăsăm, nu ghicim.

## 3. Ce NU repară v3 (găsite, nefăcute — următorul pas)
- **Tabele deschise de un șablon** (`{{S-start}}`, „Début tableau des communes…” — acesta din urmă în ~1.480 de locuri): rândurile
  `| align=… |` scapă ca text („rest de marcaj”). Trebuie ca șablonul de deschidere / închidere să fie citit ca `{|` / `|}`.
- **Codurile de drum din imagini** (`[[File:DJ601-RO.svg|26px|DJ601]]`): codul e doar în textul imaginii; v3 îl pierde ca v2.
  Luarea textului imaginii ar aduce și etichete fără rost („Exit”, „Service area”): de hotărât de centru / Kronos.
- **Steagul ca singură țară** (`{{flagicon|ROU}}` lângă un nume): țara se pierde. Numele țării e în paginile
  „Country data …” ale arhivei — ar cere o a doua trecere prin arhivă. Neînceput.
- Rânduri de tabel cu `nowrap|`, legături `[url text]` tăiate („Forsa Forsa]”): puține, necercetate.
Fără cititorii M-57 nu pot spune ce parte din cele 1.110 rânduri STRICAT acoperă v3; de măsurat de Laborator cu
`fraze_noi` pe v3 față de v2 (doar textele schimbate: 0,84 %).

## 4. Comenzile
```sh
desface --plin rowiki-20261201-pages-articles.xml.bz2 > articole_plin_v3.jsonl       # „desfacere”: pachet_kronos::plin v3
semne_stricaciuni articole_azi.jsonl articole_plin_v2.jsonl articole_plin_v3.jsonl > semne.json   # .jsonl sau antrenare.txt
cargo test --release --offline --test plin                                            # 20 verzi (7 noi)
```

## 5. `plin v4` — după lista cititorilor (nota centrului 25 dec 11:55; `laborator-tuf/biblioteca/stricat-m57.md`, M-61)
Am citit cu ochii toate cele 152 de articole din listă, sursa (wikitext) lângă ieșirea v3, din arhiva publică
`rowiki-20261201-pages-articles-multistream.xml.bz2` (SHA-256 `5294ee26…`; aceleași texte: v3 iese tot `cdde49a2…`).
### 5.1 Pricinile găsite și reparate (câte un test în `tests/plin.rs`, `v4_*`, 11 noi)
| felul cititorilor | pricina din sursă | reparația v4 |
|---|---|---|
| coloană goală / steag; infocasetă ca tabel; „celule goale în plus” (consiliile comunelor) | celula `\| &nbsp;` (despărțire sau culoarea partidului) era socotită plină; la fel `\| {{culori partide/X}} \| &nbsp;` (șablonul ținea locul atributelor) | o celulă doar cu spații / `&nbsp;` / apostrofuri e goală; un șablon singur înaintea barei e atribut |
| celula dublată pe rând separat (handbaliste) | rând doar cu o celulă `rowspan=2`, iar restul pe rândul de sub el | rândul acela nu se mai scrie singur (copia apare pe rândul de sub el) |
| cap de tabel dublat (Box office, grupele) | capul pe două rânduri (`rowspan` + `colspan`) | un singur rând de cap: „Încasări Statele Unite \| Încasări Extern” |
| rândul de stemă: numele lipit de descriere; lista spartă în două coloane | tabel de așezare (o singură coloană plină, sau un rând fără cap cu liste) | iese ca text, cu paragrafele / lista celulei |
| perechile fără despărțitor; listele din celule lipite | `<br>` și elementele de listă din celulă se lipeau cu spațiu | `, ` înaintea unui element nou (literă mare, cifră), spațiu înaintea unei continuări |
| rest de legătură cu bară, textul legăturii dublat | `{{ill\|en\|Țintă{{!}}Text\|…}}` | doar textul de după `{{!}}` |
| titlul casetei lipsește | `{{white\|…}}` (culoarea textului) era necunoscut | `white` / `color` / `culoare` afișează textul |
| (găsite la măsura pe arhivă, nu în listă) | imaginea urmată de `'''`; `colspan=2 \| Total` peste coloanele steag + stemă umpleau coloana | ambele reparate, cu test |

### 5.2 Ce acoperă v4 din exemplele cititorilor (citit de mine, nu de cititori: de recitit cu `fraze_noi`)
- **Dublare (primele 20):** reparate **5** (Tamara Pál, Nikoletta Papp, Renașterea Disney, perechile de la Badminton, Regimentul 8)
  + capul dublu de la Stelarea; **10 sunt scrise așa în sursă** (9 sigur, văzute în wikitext: Gomphidius, Orton „Edinburgh,
  Edinburgh”, Papirusul — ISBN și din șablon și de mână, Sărăturile / Călimani — „Centrul acestuia Centrul sitului…”, Copiii
  verzi, Muntioru Ursoaia, A9 — două rânduri identice, Brunette — categoria de întreținere scrisă de două ori; probabil
  Sighișoara - Târnava Mare); **ITF** lăsat intenționat (celula `rowspan=2` din sursă acoperă și rândul de dublu); **3** n-am găsit
  dublarea (Țările de Jos Spaniole, Isfiya, Talismanul). Desfacerea nu poate repara greșelile din sursă fără să ghicească.
- **Steag / coloană goală (primele 20):** **19** reparate (8 rânduri de stemă, 11 casete de turneu); UCI World Tour: celulele
  sunt goale și în sursă (cursele încă nedisputate).
- Pe felurile mai mici, articole cu alt text în v4: infocasetă 20 / 20, listă cu `|` 20 / 20, tabel fără cap 17 / 20 (cele 13
  autostrăzi rămân: codurile de drum sunt doar în imagini, §3), valoare mutată 11 / 18, celulă goală 11 / 20, rest de marcaj 9 / 20.
  Toate listele: **112 din 152** de articole au alt text în v4.

### 5.3 MĂSURAT pe toată arhiva (551.002 articole), v3 → v4 (`semne_plin_v4_20261201.json`)
| semn | v3 | v4 |
|---|---|---|
| rânduri de tabel cu o celulă doar din spații / `&nbsp;` (căutare de lucru) | 18.663 (2.805 articole) | **444** (26 articole), −97,6 % |
| rânduri „rowspan singur” (rând fără ` \| ` urmat de el însuși + ` \| `) | 3.746 (339 articole) | **240** (43 articole), −93,6 % |
| `semne`: rânduri care încep cu o celulă goală | 25.408 | 25.318 (−0,4 %) |
| `semne`: rânduri cu o celulă goală în mijloc | 179.716 | 179.748 (+0,02 %) |
| `semne`: `[…]` | 944.276 | 914.227 (−3,2 %: șabloanele de culoare din celule nu mai sunt goluri) |
| `semne`: dublări „X X” / „în în” | 72.810 / 174 | 71.875 / 174 |
| articole cu alt text | — | 20.048 (3,64 %) |
Ce înseamnă: cele două semne noi (celula de spații, rândul dublat de `rowspan`) sunt practic închise. Semnul vechi
„rând care începe cu o celulă goală” abia se mișcă: rândurile acelea au de fapt o coloană plină în alte rânduri (de ex. pătrățelul
de culoare al partidului e `[…]` pe rândurile de date), iar v3 le scria cu spații în față, pe care semnul nu le număra; v4 strânge
spațiile, deci acum le numără (133 de articole „cresc”, 515 rânduri). Celulele goale din mijloc rămân goale și în sursă.
Versiunea: `desfacere` = `pachet_kronos::plin v4 …`; pe arhiva 20261201, `desface --plin` → SHA-256 `1d9eeb39…`.

## 6. `plin v5` — tabelele deschise de șabloane, țara din steag (nota centrului 25 dec 17:17)
Pe aceeași arhivă (`5294ee26…`). Cod: `src/plin_piese.rs` (scris de noi), date: `src/plin_date.rs` (scris de unealta
`proba/plin_date.py` din paginile publice „Format:” ale arhivei: corpul a 48 de șabloane-piesă, 376 de nume de șabloane care
scriu rânduri, 2.147 de chei „Country data … → nume de țară”). Cifrele: `semne_plin_v5_20261201.json`; predicția: `PREDICTIE.md` (19:20).
### 6.1 Ce face v5 (câte un test în `tests/plin.rs`, `v5_*`, 10 noi)
| felul | pricina din sursă | reparația v5 |
|---|---|---|
| casetele de succesiune pierdute, „\|-” rămas singur (§3) | `{{s-start}}` / `{{s-bef}}` / `{{s-ttl}}` / `{{s-aft}}` / `{{s-end}}` (și `Casetă succesiune`, `Cutie succesiune`, `s-off` …) scriu bucăți de tabel; erau pe rândul lor și dispăreau | corpul lor se pune în loc, cu parametrii (`{{{x\|implicit}}}`, `#if`, `#ifeq`, `#switch`, `{{!}}`), apoi tabelul se desface: „Predecesor: X \| Funcția, anii \| Succesor: Y” |
| „rest de marcaj” în tabelele comunelor (§3, ~1.480 de articole) | capul tabelului e în `{{Début tableau des communes…}}`, rândurile și `\|}` în articol | la fel: capul pus în loc, tabelul întreg |
| tabel care rămâne deschis / rânduri din alt șablon | `{{S-start}}` fără `{{S-end}}`; rânduri din `{{ElementRAN}}`, echipele de handbal | articolul rămâne **ca la v4** (refuz numărat) |
| `\|-`, `\|}` rămase singure în text | marcaj de tabel în afara oricărui tabel | rândul iese (numărat) |
| steag / coloană goală, „Țara” pierdută (§3) | `{{flagicon\|ROU}}` singur în celulă e o imagine; textul ei alternativ e numele țării | se scrie numele țării, **doar dacă** nu e deja în rând (altfel celula rămâne goală și coloana iese, ca la v4) |
| țara lipsă lângă `{{Drapel\|…}}` | `Drapel` (ținta lui `Flag`) afișează `[[țară\|nume]]`; v4 îl punea printre cele fără text | se scrie numele (5.310 locuri în arhivă) |
| (găsit la măsură) caseta cu un singur rând ieșea pe bucăți | regula v4 „un rând, celule pe mai multe rânduri = listă” | celula „etichetă:<br/>valoare” ține rândul; galeriile și listele ies ca la v4 |
### 6.2 Ce acoperă v5 din exemplele cititorilor (M-61, 152 de articole; citit de mine, de recitit cu `fraze_noi`)
v4 schimbase deja 112 din 152. v5 schimbă încă **5**: steag / coloană goală **2** (Bonnières-sur-Seine, Houdan: țara din
`{{Drapel}}` în lista orașelor înfrățite), rând / celulă goală **2** (Liga Campionilor EHF 2024–2025: „resturile de închidere
rămase singure” dispar; Cupa Laver 2025: coloana „Naț.” are acum țările — tabelul de participanți rămâne lipsă, e un tabel în
tabel), rest de marcaj **1** (Comitetul Patrimoniului Mondial: statele membre apar acum lângă mandate). Celelalte feluri: **0**
articole noi schimbate — ce a rămas în ele e scris așa în sursă (10 din 20 de „dublări”, §5.2; tabelele de autostrăzi fără cap,
unde codurile sunt `<span>` și imagini) sau ține de șabloane de rânduri pe care nu le punem încă (§6.4). Cât din cele **1.110 rânduri
STRICAT** acoperă v5 nu pot spune fără textul rândurilor: pe titluri, v5 atinge doar 5 articole din listă; restul câștigului e în
afara listei (6.3) și îl vor vedea cititorii prin `fraze_noi` (`RULARE-TUF.md` §M).
### 6.3 MĂSURAT pe toată arhiva, v4 → v5 (`semne_plin_v5_20261201.json`)
| semn | v4 | v5 |
|---|---|---|
| articole cu alt text | — | **7.710** (1,40 %) |
| rânduri doar cu marcaj de tabel (`\|-`, `\|}`, `{\|`) în text | **151.097** | **90** (−99,9 %) |
| rânduri cu celule brute (`\|\|`, `\| align=…`) în text | 158.230 | 134.701 (−14,9 %) |
| piese de tabel puse / articole | — | 15.279 / 4.058; **803 articole refuzate** (ca la v4) |
| steaguri singure scrise ca țară / articole | — | 17.210 / 575 |
| `semne`: `[…]` | 914.227 | 914.286 (+0,006 %) |
| `semne`: dublări „X X” / „în în” | 71.875 / 174 | 71.499 / 174 |
| `semne`: rânduri care încep cu o celulă goală / cu celulă goală în mijloc | 25.318 / 179.748 | 25.530 / 179.179 |
| octeți de text | 1.218.855.657 | 1.218.420.150 (−0,04 %: marcajul scos cântărește mai mult decât rândurile noi) |
Versiunea: `desfacere` = `pachet_kronos::plin v5 …`; `desface --plin` → SHA-256 **`8fb5e950…`** (v4 refăcut azi: `1d9eeb39…`, neschimbat). ~4 min.
### 6.4 Ce NU face v5 (următorul pas, dacă îl cere centrul)
- **803 articole refuzate:** tabelul din piese ar fi avut înăuntru rânduri din șabloane pe care nu le punem (`ElementRAN`
  25.789 de locuri, `Echipă de fotbal jucător` 20.007, echipele de handbal, `TwoLegResult`, `Nat fs player` …) sau rămânea
  deschis. Toate sunt șabloane-rând: același `expandeaza` le poate pune dacă intră în `plin_date.rs` (unele cer și `{{PAGENAME}}`,
  `#tag:ref`, `anchorencode`). E cea mai mare bucată rămasă (~75.000 de rânduri doar în primele șase șabloane-rând), dar fiecare șablon trebuie citit.
- Steagul lângă alt text („{{flagicon|FRA}} [[Paris]]”): dispare ca până acum (numele țării ar dubla des: „Bulgaria Bulgaria”).
- 90 de rânduri de marcaj rămân (tabele deschise de șabloane nepuse, `{{!}}}`); tabelele în tabel (casetele de participanți) rămân `SCHELET` / lipsă.

## 7. `plin v6` — dublarea din eșantionul v4 (nota centrului 25 dec 22:01)
Lista Laboratorului: `laborator-tuf/biblioteca/stricat-esantion-v4.md` (47 de titluri, fără text). Am citit sursa fiecăruia
(wikitext lângă ieșirea v5) din arhiva publică `rowiki-20261201-pages-articles-multistream.xml.bz2` (`5294ee26…`). Cod:
`src/plin_repetari.rs` (nou, scris de noi) și câteva reguli în `src/plin.rs`. Cifrele: `semne_plin_v6_20261201.json`;
predicția: `PREDICTIE.md` (~23:05). SIMULARE pe procesor.
### 7.0 Răspunsul limpede: v5 **nu** atinge dublarea
Pe eșantion v5 schimbă 3 din 573 de texte (Laboratorul, `de_citit_v5_sumar.json`: `lista_semne.dublat` 0). Pricina: din cele
20 de „dublări” arătate, **18 sunt scrise așa în sursă** — 16 liste de habitate ale siturilor Natura 2000 din Italia (roboții
care le-au scris au dat același nume românesc la două habitate diferite), un ISBN scris și cu `{{ISBN}}`, și de mână lângă el
(Karel Ančerl), o frază lăsată în engleză lângă nota ei tradusă (Roger Sweet); una e o categorie scrisă de două ori în sursă
(Brunette); **una singură e făcută de desfacere** (Cupa Internațională: capul „Clasament” pus în fața a 6 coloane).
### 7.1 Ce face v6 (câte un test în `tests/plin.rs`, `v6_*`, 12 noi)
| felul (eșantionul v4) | pricina | reparația v6 |
|---|---|---|
| element repetat într-o enumerare (habitatele) | sursa | într-o enumerare care începe după „: ”, cu **toate** elementele de ≥ 3 cuvinte și cel puțin 4 elemente, al doilea element identic (≥ 4 cuvinte, ≥ 25 de litere) iese; numărul scris în frază („9 habitate”) rămâne cum e în sursă |
| bucată lipită de ea însăși („ISBN xISBN x”, „este o specie de  este o specie de”) | sursa | „S S” / „SS” în afara tabelelor → „S”, doar dacă S are o cifră și ≥ 2 cuvinte **sau** ≥ 4 cuvinte diferite; marginea de cuvânt ține cont de cratimă („…de locotenent-major” rămâne) |
| categoria de două ori | sursa | a doua legătură spre aceeași categorie iese din wikitext (pagina o afișează o dată) |
| capul întins repetat la fiecare coloană | desfacerea | celula de cap peste ≥ 3 coloane, cu nume sub ea: o dată, cu „:” („Ani \| Clasament: Câștigător \| Puncte …”); fără nume sub ea (steaguri): ca la v4 |
| (găsite în aceleași articole) `{{fb\|X}}`, `{{fb-rt}}`, `{{fbu}}`, `{{FlagIOC}}`, `{{FlagIOCteam}}` erau `[…]` | desfacerea | numele țării din paginile „Country data …” (ca `{{flagicon}}` la v5) sau `name=`; cheie necunoscută → `[…]` ca înainte |
| „rest de șablon în celule” (Marele Premiu ×4, Supercupa) | desfacerea | atributul fără valoare `nowrap\|` e atribut, nu text |
| exponentul `m²` ajuns `[…]` (St. Jakobshalle) | desfacerea | `{{s\|2}}` (= `<sup>`) și `{{nobreak\|…}}` desfăcute |
**Încercat și lăsat (cinstit):** prima formă a regulilor scotea și rândul identic cu cel de dinainte, și orice bucată
repetată de ≥ 12 litere. Pe arhivă am citit exemplele: rândul repetat e adevărat în poezii și imnuri, în liste de piese și
în tabelele de episoade; bucata scurtă e adevărată în subspecii („Anas platyrhynchos platyrhynchos”), nume
(„Strategius Apio Strategius Apio”), rudenii („tatălui mamei tatălui mamei”), perechi „premiu, om, premiu, om”. Regulile de
mai sus sunt cele strânse după asta; cele patru feluri au teste că rămân (`v6_randurile_repetate_raman`, `v6_repetarile_adevarate_raman`).
### 7.2 Ce acoperă v6 din lista eșantionului (citit de mine, de recitit de Laborator)
- **Dublare: 19 din cele 20** arătate (toate 16 siturile, Karel Ančerl, Brunette, Cupa Internațională); rămâne Roger Sweet
  (fraza engleză și nota română spun același lucru în cuvinte diferite: nu e o copie).
- Rest de marcaj: **5 din 13** (Marele Premiu al Elveției / Luxemburgului / Pacificului / Suediei, Supercupa României 2023);
  celelalte 8 sunt în sursă (`{{ill-wd| Q…||…]]` stricat, `*` fără rând nou, apostrofi, trimiteri lipite).
- Celulă goală: **1 din 6** (St. Jakobshalle); Cupa Internațională are acum și țările (`{{fb}}`). Tabelele fără cap (8
  autostrăzi, DD-WRT): **0** — codurile sunt imagini / `<span>`, ca la v5.
- Pe titluri: **25 din 47** de articole au alt text în v6.
### 7.3 MĂSURAT pe toată arhiva (551.002 articole), v5 → v6
| semn | v5 | v6 |
|---|---|---|
| articole cu alt text | — | **6.487** (1,18 %) |
| `[…]` (`semne`) | 914.286 | **846.679** (−7,39 %: mai ales `{{fb}}` și `{{FlagIOC}}`) |
| categorii scrise de două ori, scoase / articole | — | 670 / 460 |
| bucăți lipite de ele însele, scoase / articole | — | 1.055 / 777 |
| elemente repetate din enumerări, scoase / articole | — | 102 / 93 |
| `semne`: dublări „X X” | 71.499 | 71.447 |
| `semne`: rânduri care încep cu o celulă goală / celule goale în mijloc | 25.530 / 179.179 | 25.530 / 179.180 |
Versiunea: `desfacere` = `pachet_kronos::plin v6 …`; pe arhiva 20261201, `desface --plin` → SHA-256 `7836acbd…`
(v5 `8fb5e950…` neschimbat, refăcut aici). Timpul: ~4 min v5, ~6 min v6 (aici, un fir; repetările costă ~40 %).
### 7.4 Ce aștept de la măsura Laboratorului (SOCOTIT, nu măsurat)
Pe eșantion: 98 de texte cu STRICAT (17,1 %). Dacă cele 25 de texte din listă pe care v6 le schimbă ies curate, rămân ~73
(**~12,7 %**) — **ținta de 5 % nu e atinsă de v6**. Ce lipsește: felul „altele” (38–44 de rânduri) nu e în listă pe titluri,
deci nu i-am putut citi sursa; și 18 din 20 de „dublări” sunt greșeli ale sursei, pe care le scot doar când sunt copii
exacte. Dacă cititorii notează greșelile sursei ca `SURSA` (nu `STRICAT`, ca la §K / §M din `RULARE-TUF.md`), cifra de
comparat cu 5 % e alta — hotărârea e a centrului.

## 8. `plin v7` — lista „altele” din eșantionul v4 (nota centrului 26 dec 01:04)
Lista Laboratorului (M-68): `laborator-tuf/biblioteca/stricat-esantion-v4.md`, „altele”, 38 de rânduri în 36 de articole.
Am citit sursa fiecăruia (wikitext lângă ieșirea v6) din arhiva publică `rowiki-20261201-…-multistream.xml.bz2`
(`5294ee26…`); paginile „Format:” și „Categorie:” tot din ea (date). Predicția: `PREDICTIE.md` (commitul de la 03:06, înaintea codului). SIMULARE pe procesor.
### 8.1 Ce face v7 (câte un test în `tests/plin.rs`, `v7_*`, 6 noi)
| felul („un cuvânt” al Laboratorului) | pricina | reparația v7 |
|---|---|---|
| șablon-englezesc (5 rânduri) | desfacerea | toate cinci sunt `[[Category:Articles with hCards]]`, scrisă de traduceri în fruntea articolului sau printre categorii: categoriile **de urmărire în engleză** (`Articles …`, `Pages …`, `CS1 …`, `Webarchive template …`, `Infobox mapframe …`, `Short description …`, `Living people` …; lista în `src/plin_repetari.rs`) ies. Pe arhivă: 620 de legături, 502 articole; 444 duc la categorii pe care ro le are **ascunse** (pagina nu le arată), 152 la categorii fără pagină |
| fără-cap (5) | desfacerea | 4 din 5 sunt `{| {{AchievementTable|…}}`: capul tabelului vine din șablon (pagina „Format:AchievementTable”, pusă în `plin_date.rs` de `proba/plin_date.py`) → „An \| Competiție \| Locație \| Loc \| (Eveniment \|) Note” |
| entitate-HTML (5) | 2 desfacerea, 3 sursa | `&nu;`, `&rho;`, `&isin;` … (literele grecești, semnele de matematică, literele latine cu semne, din lista publică a standardului HTML) desfăcute, într-o singură trecere; desfacerea de azi (forma W2) rămâne neschimbată |
| locțiitor (4) | 3 desfacerea, 1 formule | `{{AFI|it|transcriere|lang}}` dădea `[lang]` / `[pron]`: cu codul limbii întâi, transcrierea e a doua |
| (găsit în aceleași articole) | desfacerea | `{{TBA}}` în celulă → „Va fi anunțat” (sau parametrul 1), ca pe pagină |
| loc-greșit: `]` singur în fruntea textului (Locuințe începute) | desfacerea | golul `[…]` al unui șablon necunoscut chiar înainte de `]]` / `]` închidea legătura cu paranteza lui (`[[Fișier:X|… {{legendă|…}}]]` → `]` rămas; `[url Titlu {{x}}]` → `[… Titlu]`): cât se scot legăturile, golul stă sub un semn privat; `{{legendă}}` (numele românesc al lui `{{legend}}`) desfăcut |
### 8.2 Ce acoperă v7 din cele 38 de rânduri (citit de mine, de recitit de Laborator)
- **Reparate: 14** — loc-greșit 1 / 4 (Locuințe începute); șablon-englezesc 5 / 5 (Peter Magubane, Käärijä, Angus Cloud, Anna Asti, Mickey Cottrell); fără-cap 3 / 5
  (Anamaria Nesteriuc, Ioana Doagă, Marcia Garbey); entitate-HTML 2 / 5 (Redefinirea unităților…, Număr Lewis); locțiitor 3 / 4
  (Giorgio Moroder ×2, Legiunea Flamandă).
- **SURSA: 7** — Damage CTRL (`[edit source]` scris ca text în sursă), Sidney M. Wolfe și Giorgio Moroder (`&amp;amp;` în sursă: pagina arată `&amp;`), README (`<span title=…>` scris
  în `<nowiki>`: pagina îl arată ca text), Jacob Elordi (capul „Year | Title | Role | Notes” scris în engleză), Cazul Bolintin-Vale
  (`[[Categorie]]` scrise ca legături în text), Trei săgeți (categoria cu numele tăiat).
- **Rămase: 17** — Suzy Favor Hamilton (articolul refuzat de v5: infocaseta are rânduri `{{MedalCompetition}}` nepuse);
  Singularitate goală (formulele `<math>`: `[…]` e felul (a), implicit, hotărât de Kronos cu Adrian); Hidrogen verde (indicii
  `<sub>` se scriu ca cifre, ca în W2: „GH2 sau GH2”); Keith Lee („([…]) […] un wrestler”: `{{dbio}}` și `{{este}}`, §8.4); celelalte
  13 (coloane 5 — la „Clasamentul antrenorilor din Cupa Ligii” prima coloană e o coloană de poze, deci goală și pe pagină —,
  loc-greșit 3, lipire 2, altul 2, frază-ruptă 1) nu le-am lămurit încă.
### 8.3 MĂSURAT pe toată arhiva (551.002 articole), v6 → v7 (`semne_plin_v7_20261201.json`)
| semn | v6 | v7 |
|---|---|---|
| articole cu alt text | — | **3.653** (0,66 %) |
| `[lang]` / `[pron]` | 228 / 249 | **1 / 16** |
| entități `&nume;` rămase | 895 | **563** (cele mai multe `&amp;…` și `&nbsp;` scrise de două ori în sursă) |
| capuri „An \| Competiție \| Locație” | 4 | **528** (din 703 articole cu `AchievementTable`; restul refuzate de v5, ca Suzy Favor Hamilton) |
| „Articles with hCards” | 99 | **0** |
| rânduri care sunt doar `]` (sau încep cu `] `) / articole | 1.061 / 684 | **72 / 63** |
| goluri tăiate „[… text]” (golul care închidea o legătură externă) | 75 | **3** |
| `[…]` (`semne`) | 846.679 | 846.625 (golurile din legături nu mai pierd paranteza; legendele puse) |
| `semne`: dublări „X X”, rânduri care încep cu celulă goală, celule goale | 71.447 / 25.530 / 179.180 | neschimbate |
Versiunea: `desfacere` = `pachet_kronos::plin v7 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`9e32259c…`** (v6 `7836acbd…`
refăcut aici, neschimbat; o primă formă v7, fără golul ferit, dădea `54853c15…` și 1.816 articole — nu se folosește).
~5 min 40 s, un fir.
### 8.4 Pentru centru (MĂSURAT, neaplicat): cele mai mari goluri din biografii vin din Wikidata
- `{{date biografice}}` / `{{dbio}}` (datele vieții, luate de pagină din Wikidata): **71.369** de locuri în 71.361 de articole →
  „Nume ([…]) este …”. 42.362 dintre ele au în categorii și „Nașteri în AAAA”, și „Nașteri pe Z L” (32.549 și „Decese …”).
- `{{este}}` („este” / „a fost”, după data morții din Wikidata): **31.582** de locuri → „Nume ([…]) […] un …”; 7.742 de articole
  au o categorie „Decese …”.
Fără Wikidata, singurul semn e în pagina însăși (categoriile ei). Varianta: `{{este}}` → „a fost” dacă articolul are „Decese în / pe …”,
altfel „este”; `{{dbio}}` → „(n. 10 iulie 1998)” / „(10 iulie 1998 – 31 iulie 2023)” din categorii, doar când sunt toate. Nu e „ghicit”
din afară, dar nici ce arată pagina; de aceea întreb (Blocaje). Tot pentru centru: **toate categoriile ascunse** (nu doar cele
englezești) ar însemna 49.260 de legături în 48.694 de articole (45.954 sunt „Articole despre … create automat”).
### 8.5 Ce aștept de la măsura Laboratorului (SOCOTIT, nu măsurat)
Măsura (nota 01:04): texte cu cel puțin un rând STRICAT **al desfacerii**, din 573. v4: 98 − 1 SURSA = 97 (16,9 %). Socoteala v6
(§7.4): ~73 (12,7 %). v7: din cele 36 de articole „altele”, **19** ar ieși fără niciun rând STRICAT al desfacerii (12 reparate de tot,
7 doar SURSA), dacă n-au rânduri și în alte feluri → **~54 (≈ 9,4 %)**. Ținta de 5 % (≤ 28 de texte) **nu** e atinsă de v7; ce
rămâne mare: cele 13 rânduri „altele” nelămurite, tabelele fără cap ale autostrăzilor (imagini), articolele refuzate de v5.

## 9. `plin v8` — regresia habitatelor din v6 (nota centrului 26 dec 08:40, M-69)
Predicția: `PREDICTIE.md` (commitul de la 09:01, înaintea codului). Cifrele: `semne_plin_v8_20261201.json`. Unealta de măsură:
`examples/habitate.rs` (rândul „habitate naturale:” al fiecărui articol, pe v5 / v7 / v8). SIMULARE pe procesor.
### 9.1 Ce era (MĂSURAT pe arhiva `5294ee26…`, v5 → v7)
- Din **19.086** articole cu „habitate naturale:”, **340** au lista mai scurtă în v7 decât în v5, **344** de elemente pierdute
  (Laboratorul: 351 / 363 din 19.254, numărat altfel — aceeași pricină).
- **342 din 344** sunt copii **literă cu literă identice** în wikitext (329: „Pajiști uscate seminaturale … (Festuco-Brometalia)
  (* situri importante pentru orhidee)” scris de două ori — Camposauro, Dinkelberg und Röttler Wald …). În sursă sunt două
  habitate diferite (varianta obișnuită și cea prioritară) cu **același** nume românesc; diferența s-a pierdut la scrierea
  articolului, deci nicio regulă care compară textul nu le poate deosebi.
- Cine le scotea: **269** alăturate — regula 2 („S S”: S = „X,” urmat de „ X,”); **75** despărțite — regula 3 (enumerarea).
- **2** erau habitate **diferite**: regula 2 a luat drept „S S” o bucată peste granița dintre elemente („… din zone de pădure
  fino-scandinave, Pajiști” de două ori) și a scos „Pajiști din zone de pădure fino-scandinave” (Allekvia löväng,
  Bergbofjärden-Häverö Prästäng).
### 9.2 Ce face v8 (`src/plin_repetari.rs`; teste `v8_*`, 2 noi, și `v6_elementul_repetat_din_enumerare_ramane_din_v8`)
- **Regula 3 scoasă**: copia identică dintr-o enumerare rămâne (sursa nu spune care e de prisos). Câmpul `enumerari` rămâne,
  mereu 0.
- **Regula 2 nu trece peste „, ”** și nu se termină în „,”: „ISBN xISBN x” și „Consiliul … Consiliul …” se repară ca în v6;
  „X, X” dintr-o înșiruire nu se mai atinge.
- Testul cerut, cu exact cazul acesta: două habitate cu același nume, „(* …)” la amândouă, alăturate și despărțite → rămân
  amândouă; „Nume” lângă „Nume (* …)” → rămân amândouă; plus cazul fino-scandinav.
### 9.3 MĂSURAT pe toată arhiva (551.002 articole), v7 → v8
| semn | v7 | v8 |
|---|---|---|
| liste „habitate naturale:” mai scurte decât în v5 / elemente pierdute | 340 / 344 | **0 / 0** (și toate 19.086 de liste identice cu v5) |
| articole cu alt text | — | **531** (359 cu habitate; v8 doar adaugă text, nicăieri nu scoate) |
| bucăți lipite de ele însele scoase / articole (regula 2) | — (v6: 1.055 / 777) | **562 / 339** |
| elemente din enumerări scoase (regula 3) | — (v6: 102 / 93) | **0** |
| `semne`: dublări „X X” | 71.447 | 71.458 |
| `[…]`, rânduri care încep cu celulă goală, celule goale | 846.625 / 25.531 / 179.180 | neschimbate |
Din cele 172 de articole schimbate fără habitate: în **19** regula 2 scotea o bucată **diferită** (liste de păsări din
Delta Dunării, Parcul Natural Bucegi, Bazinul Fizeșului …; „o halbă la prânz, o halbă …” din Bere), acum puse la loc; în 153
rămâne o copie identică scrisă așa în sursă („Avram Traian I. Nicolae, Avram Traian I. Nicolae” — poate fi adevărat).
Versiunea: `desfacere` = `pachet_kronos::plin v8 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`eb942e37…`** (v7
`9e32259c…` refăcut aici, neschimbat). ~6 min, un fir. `cargo test --release --offline`: **271 verzi** + 4 la cerere.
### 9.4 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
Cele 25 de texte PĂSTREZ → GAURA din M-69 au din nou lista întreagă, ca în v5 → ar trebui să revină la PĂSTREZ. Copia
identică a habitatului se vede din nou; e a sursei → `SURSA` (nota 01:04), deci cifra STRICAT de v7 (53 de texte, 9,2 %)
nu ar trebui să crească. Ținta de 5 % tot nu e atinsă: urmează cele 47 de texte neatinse de v7 (ordinea din nota 08:40).

## 10. `plin v9` — §8.4 (`{{este}}` / `{{dbio}}` din categoriile paginii) și toate categoriile ascunse (nota centrului 26 dec 07:07, punctele 1–2)
Predicția: `PREDICTIE.md` (commitul de la 09:29, înaintea codului). Cifrele: `semne_plin_v9_20261201.json`. Cod nou: `src/plin_bio.rs`,
`src/plin_ascunse.rs` (date, scrise de `proba/categorii_ascunse.py` din paginile „Categorie:” / „Format:” ale arhivei),
`examples/masura_v9.rs`. SIMULARE pe procesor. Punctele 3 (cele 13 rânduri) și 4 (Î50 i, pas separat) nu sunt în v9.
### 10.1 Ce face v9 (teste `v9_*`, 4 noi)
- **`{{dbio}}` / `{{Date biografice}}`** (cele trei condiții ale centrului): datele doar din categoriile scrise în pagină
  („Nașteri în AAAA”, „Nașteri pe Z L”, „Decese în / pe …”) sau din parametrii scriși de pagină (1–4); forma e cea a
  paginii: „n. 10 iulie 1998”, „n. 6 mai 1856 – d. 23 septembrie 1939” (între ele spațiu de nedespărțire, ca pe pagină);
  locurile doar din parametrii 2 / 4 (altfel vin tot din Wikidata). Fără toate datele, șablonul iese: **singur între
  paranteze → paranteza iese cu el**; ultimul / primul dintr-o paranteză („(născută X, {{dbio}})”) → iese și despărțitorul;
  trimiterile `<ref>` lipite de el ies odată cu el. Cu `q=` (alt element Wikidata): rămâne `[…]`, ca înainte.
- **`{{este}}`** → „a fost” doar cu o categorie „Decese …”, altfel „este”.
- **Categoriile ascunse, toate**: o categorie e ascunsă dacă pagina ei are `__HIDDENCAT__` sau include un format care o
  ascunde (`Categorie ascunsă`, `Tracking category`, `Categorie cioturi`, `CategorieIC` și redirecționările lor — și
  `#REDIRECTEAZA` —, plus `Categorie Wikipedia` cu `hidden=da`): **3.300** de categorii, listă în ordinea octeților, căutare înjumătățită.
### 10.2 MĂSURAT pe toată arhiva (551.002 articole), v8 → v9
| semn | v8 | v9 |
|---|---|---|
| `{{dbio}}` scrise cu datele / articole | — | **41.426** / 41.426 |
| `{{dbio}}` scoase (lipsea o dată) / din care cu paranteza lor | — | **29.770** / **24.843** |
| `{{dbio}}` rămase `[…]` (cu `q=`) | — | 69 |
| `{{este}}` puse / din care „a fost” | — | **31.582** / **7.740** (1 rămas, cu `q=`) |
| legături spre categorii ascunse scoase / articole | — | **49.446** / **48.824** (+ 585 de urmărire în engleză, ca în v7, numărate după scoaterea comentariilor) |
| articole cu alt text | — | **88.132** (16,0 %) |
| `[…]` (`semne`) | 846.625 | **743.855** (−12,1 %) |
| `semne`: dublări, rânduri care încep cu celulă goală, celule goale | 71.458 / 25.531 / 179.180 | neschimbate |
Rămâne: în **153** de articole se vede încă „, )” / „(; ” lângă un dbio scos (îngroșări și alte forme rare, de ex. Fidel Castro), citit
pe un eșantion de 10, nu pe toate. Versiunea: `desfacere` = `pachet_kronos::plin v9 …`; pe arhiva 20261201, `desface --plin` →
SHA-256 **`84892f80…`** (v8 `eb942e37…`). ~6 min, un fir. `cargo test --release --offline`: **275 verzi** + 4 la cerere.
### 10.3 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
Din cele 573 de texte, cele cu `[…]` sunt SEMN · `GAURA` (nu se citesc), deci v9 mută texte de la GAURA spre citit, nu
schimbă direct cifra STRICAT a celor citite; Keith Lee („([…]) […] un wrestler”) iese din lista celor 17 rămase dacă are
categoriile. **Nu** prezic cifra de < 5 %: cele 47 de texte STRICAT neatinse de v7 nu sunt atinse nici de v8 / v9 (lista lor
pe titluri și feluri lipsește din hub — Blocaje).

## 11. `plin v10` — Î50 (i) de la bibliotecă: legăturile fără etichetă, `mw` / `wmf` / `voy`, `{{f}}` / `{{ill2}}` (nota centrului 26 dec 07:07, punctul 4)
Pas separat, cum a cerut centrul. Predicția: `PREDICTIE.md` (commitul de la ~11:00, înaintea codului; adaosul de la ~11:30,
înaintea rulării a doua). Cifrele: `semne_plin_v10_20261201.json`. Unealta de măsură: `examples/masura_v10.rs`. SIMULARE pe procesor.
Doar desfacerea plină se schimbă: `desface` fără `--plin` dă **la octet** același fișier (`2815edc2…`), iar `discutii` fără
`--desfacere` aceleași `fire.jsonl` / `perechi.jsonl` / manifest (`cmp`).
### 11.1 Ce face v10 (`src/wikitext.rs` `fara_externe_opt`, `fara_legaturi_opt`, `adresa_de_utilizator`; `src/plin.rs` `r_f`, `r_ill2`; teste `v10_*`, 4 noi)
- **`[adresă]` fără etichetă** (sau cu eticheta goală) → adresa scrisă în text. `[mailto:…]` rămâne scos (o adresă de e-mail
  nu intră în text). **Paza adăugată după prima rulare:** o adresă spre pagina, discuția sau contribuțiile unui utilizator
  (`Utilizator:`, `User:`, `Discuție Utilizator`, `Special:Contribuții/…`, și scrise cu `%XX`; parametrul `user=` cu valoare)
  → semnul `[NUME]` al lui `anonimizeaza`, nu adresa (prima rulare ar fi scris nume de oameni în ~70 de fire).
- **`mw`, `wmf`, `voy`** nu mai sunt luate drept limbi: legătura rămâne cu textul ei (ca pe pagină).
- **`{{f|X}}`** (și `Tl`, `T1`, `T`, redirecționări spre `Format:F`) → `{{X}}`, cu parametrii 2–5 fără nume și `subst:`, ca
  pagina „Format:F” din arhivă; acoladele sunt ferite (nu se mai desfac). **`{{ill2|A|…}}`** → `A` (pagina „Format:Ill2” arată
  `[[A]]` și apoi trimiterile spre alte limbi, ca `{{ill}}`, căruia îi dăm deja doar titlul românesc).
### 11.2 MĂSURAT, v9 → v10
| | articole (551.002) | discuții (`--desfacere plin --formule latex --cod pastrat`, 9.230 de fire) |
|---|---|---|
| adrese scrise în text / texte | **24.751** / 10.180 | ~1.487 de adrese noi |
| adrese spre utilizatori → `[NUME]` | **85** | **66**, în 40 de fire |
| legături `mw:` / `wmf:` / `voy:` păstrate | 4 | nenumărate separat |
| `{{f}}` / `{{tl}}` desfăcute | 5 | ~2.130 de `{{` noi în text |
| `{{ill2}}` desfăcute | 485 (139 de articole) | — |
| `[…]` | 743.855 → **743.425** (−0,06 %) | 4.078 → **1.966** (−51,8 %) |
| texte cu alt text | **10.323** (1,9 %) | **1.576** (17,1 %); id-urile și numărul de replici la fel la toate 9.230 |
| `semne`: dublări „X X” | 71.458 → 71.467 (+9, copii scrise de autori: „[adresă] adresă”) | — |
Versiunea: `desfacere` = `pachet_kronos::plin v10 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`b268fe62…`** (v9 `84892f80…`
refăcut aici, neschimbat). `discutii --desfacere plin …` → `fire.jsonl` `ee57c102…` (v9 `b062b2b4…`). `cargo test --release --offline`:
**279 verzi** + 4 la cerere (1 așteptare schimbată în `tests/discutii.rs`: `{{f|X}}` dădea `[…]`, acum `{{X}}`).
### 11.3 Ce n-a făcut v10 (găsit, pentru centru)
- **Adresele spre utilizatori scrise ca text simplu** (nu `[adresă]`) erau deja în discuții, și în desfacerea veche: **80 de adrese
  în 68 de fire** (MĂSURAT pe `fire.jsonl` v9 și pe cel vechi, aceleași). `anonimizeaza` nu le vede (numele e în adresă, adesea
  cu `%XX`). Aceeași pază (`adresa_de_utilizator`) se poate pune și pe adresele simple; n-am făcut-o, fiindcă ar schimba și
  desfacerea veche, pe care se hotărăște ce fir intră (Blocaje).
- Alte prefixe de 2–3 litere care nu sunt limbi: n-am căutat (cererea a numit trei).

## 12. `plin v11` — cele 47 de texte neatinse de v7 (nota centrului 26 dec 08:40, pasul 2; lista M-70), întâi tabelele de traseu
Predicția: `PREDICTIE.md` (commitul `4209d0ff8`, înaintea codului). Cifrele: `semne_plin_v11_20261201.json`. Unealta de măsură:
`examples/masura_v11.rs`. SIMULARE pe procesor. Doar desfacerea plină se schimbă: `desface` fără `--plin` dă **la octet** același
fișier (`2815edc2…`, refăcut aici). Am citit în sursă (arhiva 20261201) toate cele 47 de pagini.
### 12.1 Ce face v11 (`src/plin.rs`: `pictograme`, `text_pictograma`, `punct_dupa_note`, în `tabel` `fara_cap` / `cap_simplu`; teste `v11_*`, 5 noi)
- **Pictograma mică cu text** (lățimea scrisă, cel mult 50 px) dintr-o celulă de date care ține un singur rând → textul ei
  (`alt=` sau ultimul parametru care nu e o opțiune): „[[Fișier:AB-AS.svg|30px|Ieșire]] 18 - Allonzier” → „Ieșire 18 - Allonzier”.
  Pazele, puse după prima rulare pe arhivă: textul nu se scrie dacă are un cuvânt care e deja în celulă („Coat of arms of
  Canillo” lângă „Canillo”), dacă doar numește imaginea (sigla, steagul, stema, harta, afișul…), dacă are un cuvânt englezesc /
  franțuzesc din cele mai dese în textele alternative („Exit”, „Yellow jersey”, „Unchanged”), dacă e în capul tabelului sau
  într-o celulă întinsă peste rânduri (eticheta „Concurenți” de la Eurovision s-ar fi repetat în 17 rânduri); două pictograme
  lipite cu același text → o dată. Un simbol singur din afara ASCII contează (`♳`, codul rășinii); punctuația nu.
- **Tabel fără nicio celulă `!`, fără titlu și fără cap scris cu `|`:** celulele goale din **fața** rândului nu se mai scriu
  (nici „ | ” la început); un rând scris la fel ca rândul de dinainte iese. Cele din mijloc rămân: prima rulare le scotea pe
  toate și strica tabelele de puncte (Eurovision: căsuța „nu se votează singură”) și de medalii (locul 2 liber la egalitate).
- **Capul scris cu `|`** (primul rând, cel puțin două celule, toate cu text și colorate sau îngroșate, spre deosebire de
  rândurile de dedesubt): o coloană care are text doar în el (fotografiile antrenorilor) iese și din cap.
- **Punctul de după note:** `196 p.<ref/>.` (pe pagină „196 p.[1].”) → „196 p.”; trei puncte nu se ating.
- **`{{nbsp}}` / `{{nbsp|N}}`** → un spațiu (dădea `[…]`: „Ordin: Anseriformes[…]Familie: Anatidae”).
- Ce n-am făcut: steagurile și pictogramele fără text rămân scoase ca înainte („Péage”, taxa, din mijlocul frazei, lasă un
  spațiu dublu); al doilea tabel care continuă primul (DD-WRT) nu primește capul de deasupra.
### 12.2 Cele 47 de texte (51 de rânduri), unul câte unul (citit de mine în sursă și în ieșirea v11; de recitit de Laborator)
| Articol (pagina) | Rândul cititorului | Ce am găsit | v11 |
|---|---|---|---|
| Autostrada A410, A430, A501, A502, A515, A520, A570, A68 (Franța) — 8 texte | tabelul traseului fără cap | sursa n-are cap; prima coloană = pictogramă cu text („Ieșire”, „Intersecție”) sau nimic; v10 scria rânduri care încep cu „ \| ” | **reparat**: „Ieșire 18 - Allonzier \| Orașe deservite: … \| RD1201”, niciun rând cu „ \| ” în față |
| Autostrada A50 (Franța) | valoare dublată, tabelul traseului | „A50” / „A50”: două pictograme diferite (început și sfârșit de tronson) cu același număr | **reparat**: rândul repetat iese (și cele de mai sus) |
| Autostrada A63 (Franța) | fără cap, un rând dublat, un rând de secțiune repetat | capul: ca mai sus; „25 - Cestas” și „De la ieșirea 17 …” sunt de două ori **în sursă**, la distanță | **reparat** capul; dublările: `SURSA` |
| Clasamentul antrenorilor din Cupa Ligii · … din Supercupa României | coloana a pierdut valorile / rămasă goală | capul e scris cu `\|` colorat („Ediții” / „Imagine”), coloana are doar fotografii | **reparat**: coloana iese și din cap |
| Cod de identificare a rășinii | tabelul a pierdut prima coloană | prima coloană = simbolul codului ca pictogramă cu text (`♳` … `♹`) | **reparat**: „♳ \| Fibre de poliester, …” |
| Francis Dessart | punct dublat după valori | `196 p.<ref/>.` — nota între două puncte | **reparat**: „196 p.” |
| Lista păsărilor din Macedonia de Nord | […] în loc de despărțitor | `{{nbsp\|3}}` necunoscut → gol | **reparat**: spațiu |
| REN21 | paragraf dublat | paragraful e de două ori **în sursă** | `SURSA` |
| Cazul Bolintin-Vale (2 rânduri) | Note / Bibliografie dublat; categorii fără nume | blocul e de două ori **în sursă**; `[[Categorie]]`, `[[Categorie din 2022]]` scrise așa în sursă | `SURSA` |
| George Necula | apostrofi dubli rămași | sursa: `<nowiki>''</nowiki>Titlu<nowiki>''</nowiki>` — apostrofii se văd și pe pagină | `SURSA` |
| Număr Péclet | șablon ill-wd nedesfăcut | `{{ill-wd\| Q…\|\|text]]` — șablonul nu e închis în sursă | `SURSA` |
| Refugiat urban (rândul cu steluța) | două elemente lipite, cu steluța | în sursă `</ref> (…)*[[Cape Town]]` pe același rând | `SURSA` |
| Biserica Sfinții Trei Ierarhi din Cernăuți | rest de legătură cu bară | în sursă `ouă încondeiate\|ouăle încondeiate` fără `[[ ]]` | `SURSA` |
| Căderea regimului Milošević | valoarea din șablonul de limbă stâlcită | textul sârbesc e stâlcit **în sursă** | `SURSA` |
| Cărți de identitate în SEE (adresa în coloanele Față / Spate) | adresa fișierului în loc de imagine | în sursă celulele au adresa scrisă, nu o imagine | `SURSA` (celelalte 2 rânduri: necercetate) |
| Damage CTRL, Sidney M. Wolfe, README, Jacob Elordi, Trei săgeți | — | `SEMNE.md` §8.2 | `SURSA` (de mai înainte) |
| DD-WRT | coloane fără cap | al doilea tabel e continuarea primului, cu capul gol (capul e în tabelul de deasupra) | nereparat (ar cere lipirea a două tabele) |
| Suzy Favor Hamilton, Singularitate goală, Hidrogen verde, Keith Lee | — | lămurite în §8.2 (infocaseta refuzată de v5; formulele: felul (a), hotărât de Kronos cu Adrian; indicii ca în W2; `{{dbio}}` / `{{este}}`: v9) | neschimbate de v11 |
| celelalte 14 texte (Boală virală, Faraoani, Kurahove, Handbal 2023, Cele șapte peceți, Dellamorte, Orfanii, Franz Boehm, Nemzeti Bajnokság, Neyron, Roderick Strong, Royal Rumble, Râul Kir, Sclavia copiilor) și 2 rânduri din Refugiat urban / Cărți de identitate | — | necercetate în sesiunea aceasta | neschimbate (la octet ca în v10) |
Pe scurt: **15 texte schimbate** de v11 din cele 47 (toate cele 10 de traseu, cele 2 clasamente, codul rășinii, Dessart, păsările);
**11 texte** `SURSA` (5 de mai înainte + 6 găsite azi: REN21, Bolintin-Vale, Necula, Péclet, Trei Ierarhi, Milošević; plus câte un
rând din A63, Refugiat urban și Cărți de identitate); celelalte 32 de texte, neschimbate (la octet ca în v10).
### 12.3 MĂSURAT pe toată arhiva (551.002 articole), v10 → v11 (`semne_plin_v11_20261201.json`)
| | v10 | v11 |
|---|---|---|
| articole cu alt text | — | **4.166** (0,76 %) |
| rânduri care încep cu „ \| ” (`semne`: `rand_incepe_gol`) | 25.531 | **16.768** (−34,3 %) |
| pictograme scrise cu textul lor / articole | — | **10.638** / 496 |
| celule goale din fața rândului nescrise / rânduri repetate scoase (tabele fără cap) | — | 7.983 / 668 (614 / 215 articole) |
| coloane goale scoase și din capul scris cu `\|` | — | 131 (66 de articole) |
| punctul de după note scos / „..” rămase (fără „...”) | — / 9.365 | 3.913 (2.988 de articole) / **5.492** |
| `[…]` (`{{nbsp}}` și rândurile repetate) | 743.425 | **740.941** (−2.484) |
| `semne`: texte cu semne / dublări „X X” / celule goale | 33.528 / 71.467 / 179.180 | 33.088 / **71.467** / 179.014 |
Versiunea: `desfacere` = `pachet_kronos::plin v11 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`cb0dba6a…`** (v10 `b268fe62…`
refăcut aici, neschimbat). Prima rulare (fără paze) schimba 4.464 de articole și aducea dublări noi (+16, „Coat of arms of
Canillo Canillo”) și coloane mutate (Eurovision); pazele de mai sus le-au adus la 0 dublări noi; am citit de mână câte 10–14
articole schimbate, alese la întâmplare, după fiecare rulare.
Discuțiile (`discutii --desfacere plin --formule latex --cod pastrat`): 9.230 de fire, aceleași id-uri, **1** fir cu alt text
(`fire.jsonl` v10 `ee57c102…` refăcut, v11 `94fc1ed0…`): firul despre locul notelor, unde `exemplu.<ref/>.` e scris anume, în
`<code>`, ca exemplu de „două puncte”; v11 îl face „exemplu.” — singurul loc găsit unde regula punctului schimbă sensul.
### 12.4 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
Din cele 53 de texte cu STRICAT pe v7, v11 schimbă 15. Dacă toate 15 trec, rămân 38 (6,6 %); dacă se socotesc și cele 11 `SURSA`
(5 de mai înainte, 6 de azi), rămân **27 (4,7 %)** — sub țintă **doar** dacă cititorul primește `SURSA`-urile de azi. v11 atinge
0,76 % din articole, deci pe cele 573 de texte cam 4 texte schimbate în afara listei: de recitit (`fraze_noi`), pot aduce STRICAT nou.

## 13. `plin v12` — cele 14 texte necercetate din §12.2 (+ 2 rânduri), lista M-70 (nota centrului 26 dec 08:40, pasul 2)
Predicția: `PREDICTIE.md` (commitul de dinaintea codului). Cifrele: `semne_plin_v12_20261201.json`. Unealta de măsură:
`examples/masura_v12.rs`. SIMULARE pe procesor. Am citit în sursă (arhiva 20261201) toate cele 16 pagini. Desfacerea veche:
la octet aceeași (`2815edc2…`, refăcută aici); v11 refăcut aici: `cb0dba6a…`.
### 13.1 Ce face v12 (`src/plin_v12.rs`; teste `v12_*`, 3 noi)
- **(a) `<br>` din textul obișnuit → un spațiu**, doar între două semne care nu sunt albe (în tabele se desface ca înainte):
  „Bál<br>int<br>már<br>ton” dădea „Bálintmárton”; acum „Bál int már ton”, cum anunță fraza de dinainte.
- **(b) Semnul de notă `<sup>1</sup>`** (1–2 cifre) lipit după un nume (cuvânt de cel puțin 3 litere care nu e unitate; la o
  legătură `[[…|X]]` contează eticheta X; sau după ghilimele) **se scoate**: „CA Oradea1” → „CA Oradea”, „Arabia Saudită2” →
  „Arabia Saudită”. Exponenții rămân: după cifre (`10<sup>8</sup>`), după o literă singură (`x<sup>2</sup>`), după unități și
  funcții (`km<sup>2</sup>`, `[[…|km]]<sup>2</sup>`, `sin<sup>2</sup>`); literele scrise sus nu. **După `)` nu se scoate:** prima
  rulare pe arhivă scotea și exponentul din „(3.n)<sup>2</sup>” (Icosidodecaedru), așa că Roderick Strong („(1)1”) rămâne;
  **cel puțin 3 litere și nu doar majuscule:** a doua rulare (discuțiile) scotea exponentul din „E = mc<sup>2</sup>”, a treia
  ediția din „DOOM<sup>2</sup>” (a doua ediție a dicționarului), a patra exponentul din „1 milă<sup>2</sup>” (unitățile scrise cu
  numele lor: milă, picior, inch, țol, yard, leghe, metru intră în listă). Am citit câte 14 articole schimbate, alese la
  întâmplare, după fiecare rulare.
- **(c) Rândul doar cu imagini în mijlocul unui paragraf se scoate** (în afara șabloanelor și tabelelor, între două rânduri de
  text, primul fără semn de sfârșit de frază — după ce i se scot notele și șabloanele de la coadă): „Mai” / rând gol / „multe
  femei …” → „Mai” / „multe femei …”, fără rândul gol care rupea fraza. Prima formă nu scotea notele de la coadă și lipea
  paragrafe întregi („… în 1933.<ref>…</ref>” / imagine / „Cu toate că …”): am văzut-o în 14 articole luate la întâmplare și am
  strâns regula înainte de măsura de mai jos.
- **(d) neaplicat** (făcut în v13, §14; **citit greșit aici**: „Format:FRA” afișează și numele, `[[Franța]]` după imagine): șabloanele-țară cu cod (`{{FRA}}`, `{{SWE}}`) nu afișează la fel: „Format:SWE” și „Format:ITA” scriu steagul
  și numele, „Format:FRA” doar steagul (numele e doar textul alternativ al imaginii), „Format:ROU” trece prin alt șablon. Ca să nu
  ghicesc, ar trebui scos din arhivă, pentru fiecare din cele ~600 de pagini „Format:XXX”, ce text afișează (ca la `plin_date`).
### 13.2 Cele 14 texte + 2 rânduri, unul câte unul (citit de mine în sursă și în ieșirea v12; de recitit de Laborator)
| Articol | Rândul cititorului | Ce am găsit | v12 |
|---|---|---|---|
| Biserica de lemn „Sfântul Martin” din Faraoani | inscripția lipită | `<br>` între silabe, în text | **reparat** (a) |
| Nemzeti Bajnokság II 1916–1917 | trimiterea la notă lipită de nume | `[[…]]<sup>1</sup>` în tabel | **reparat** (b) |
| Roderick Strong | trimitere la notă lipită în listă | `(1)<sup>1</sup>`, după paranteză | nereparat: după `)` poate fi exponent (`(3.n)<sup>2</sup>`) |
| Royal Rumble (2025) | fraze rupte în paragrafe | o imagine pusă pe rândul ei în mijlocul frazei, de două ori | **reparat** (c) |
| Boală virală | coloane unite | lipsește o bară `\|` în sursă: lista „Boli” e în celula „Transmitere” (2 rânduri) | `SURSA` |
| Bătălia de la Kurahove | cuvânt lipit, terminație greșită | „acumulareului” e scris așa în sursă | `SURSA` |
| Cele șapte peceți | versetul înaintea titlului | citatul e înaintea titlului în sursă | `SURSA` |
| Dellamorte Dellamore | bucată dublată lipită | „Severin Films.[[Severin Films]].” în sursă | `SURSA` |
| Franz Boehm | bucată dublată | fraza e de două ori în sursă | `SURSA` |
| Fenomenul orfanilor … | valoare trunchiată | „24,97” în sursă | `SURSA` |
| Neyron | trimitere la notă rămasă | „[a 10]” scris de mână în sursă | `SURSA` |
| Cărți de identitate în SEE (cele 2 rânduri rămase) | adresa / „Față” în coloane; rând dublat | celulele au legături `[adresă Față]` și o adresă goală; Irlanda e de două ori în sursă | `SURSA` |
| Campionatul Mondial de Handbal Feminin 2023 | un nume și în rândul altei țări | Herbert Müller e în două rânduri în sursă; dar coloana „Țară” iese `[…]` (`{{FRA}}`) | `SURSA` + (d) neaplicat |
| Râul Kir | rest de șablon de hartă la legături | „Static image” e eticheta legăturii în sursă; citările din listă (`{{Cite web}}`) dau `[…]` | nelămurit (citările din liste: neatinse) |
| Sclavia copiilor | tabelul rezumat pus ca rânduri | n-am găsit niciun tabel în sursă (nici `{\|`, nici o casetă) | nelămurit: de cerut rândul |
| Refugiat urban (rândul cu anii) | rânduri cu mai puține celule decât coloanele | celulele goale de la coada rândului se scot (de la v1) | neschimbat: o alegere (vezi Blocaje) |
Pe scurt: **3 texte reparate** (Faraoani, Nemzeti, Royal Rumble), **9 texte `SURSA`** + 2 rânduri din Cărți de identitate,
Roderick Strong nereparat, 3 nelămurite. Din cele 47 ale listei M-70: 18 schimbate de v11 + v12, 20 `SURSA`, 9 rămase (DD-WRT,
Suzy Favor Hamilton, Singularitate goală, Hidrogen verde, Keith Lee — lămurite în §8.2 / §12.2 —, Roderick Strong, Râul Kir,
Sclavia copiilor, Refugiat urban).
### 13.3 MĂSURAT pe toată arhiva (551.002 articole), v11 → v12 (`semne_plin_v12_20261201.json`)
| | v11 | v12 |
|---|---|---|
| articole cu alt text | — | **1.763** (0,32 %) |
| semne de notă `<sup>N</sup>` scoase / articole | — | 1.302 / 426 |
| `<br>` din text scrise ca spațiu / articole | — | 4.976 / 1.133 |
| rânduri doar cu imagini scoase din mijlocul paragrafelor / articole | — | 589 / 486 |
| `semne`: texte cu semne / dublări „X X” / rânduri cu „ \| ” în față / `[…]` | 33.088 / 71.467 / 16.768 / 740.941 | 33.089 / **71.468** / 16.768 / 740.941 |
Singura dublare nouă: refrenul unei poezii populare, scris de două ori în sursă pe două rânduri (`<br>`), acum pe același rând.
Versiunea: `desfacere` = `pachet_kronos::plin v12 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`3e86b1ca…`** (v11 `cb0dba6a…`
refăcut aici, neschimbat). Discuțiile: 9.230 de fire, aceleași id-uri, **59** fire cu alt text (55 doar albul, din `<br>`; 4 semne
de notă), `fire.jsonl` v11 `94fc1ed0…` refăcut, v12 `640c8289…`.
### 13.4 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
Din cele 53 de texte cu STRICAT pe v7: v11 schimbă 15, v12 încă 3; cu `SURSA` de la v11 (11) și de azi (9), ar rămâne **15
(2,6 %)** — sub țintă doar dacă cititorul primește toate cele 20 de `SURSA` și dacă cele 18 schimbate trec. v12 atinge 0,32 % din
articole: pe cele 573 de texte, cam 2 schimbate în afara listei, de recitit cu `fraze_noi`.

## 14. `plin v13` — șabloanele-țară cu cod (`{{FRA}}`, `{{SWE}}`, `{{ROU}}` …), §13.1 (d)
Predicția: `PREDICTIE.md` (commitul `2160562e2`, înaintea codului). Cifrele: `semne_plin_v13_20261201.json`. Unealta de date:
`proba/sabloane_tara.py` (citește paginile „Format:” din arhivă, scrie `src/plin_tari_cod.rs`, ca `plin_date.py`); de măsură:
`examples/masura_v13.rs`. SIMULARE pe procesor. Desfacerea veche: la octet aceeași (`2815edc2…`, refăcută aici); v12 refăcut
aici: `3e86b1ca…`.
### 14.1 Ce am găsit în arhivă (paginile „Format:” cu nume din 3 majuscule, citite toate)
596 de pagini (123 redirecționări). După corpul paginii-țintă (partea care se include): **367** afișează o imagine de steag
(sau `{{flagicon|X}}`) și o legătură / un nume scris (`[[Imagine:Flag of France….svg|23 px|border|Franţa]] [[Franța]]`);
**6** trec prin `{{drapelțară|X}}` (ROU, ROM, MDA, MOL, MLD, EUR: numele din „Country data X”, `shortname alias` sau `alias`,
ca în pagina `Drapelțară/core`); **19** prin `{{Drapel|X}}` (BEL, DEN …: numele X); **204** altceva — casete de navigare,
legături externe, `#invoke`, `{{TOC}}`, pagini care cer un parametru (`WRC`) — și rămân ca azi. Tabelul: **392** de coduri.
În articole: 169.269 de apeluri fără parametri cu nume din 3 majuscule (FRA 36.681, UKR 11.265, BUL 6.131 …).
### 14.2 Ce face v13 (`src/plin_tari_cod.rs` + `regula` / `r_tara_cod` / `numele_alaturi` în `src/plin.rs`; teste `v13_*`, 2 noi)
- `{{FRA}}` **fără parametri** → numele afișat de pagină („Franța”), în text și în celule; cu parametri → `[…]`, ca azi.
- **Paza „alături”** (pusă după prima rulare pe arhivă, care aducea 14 dublări noi: `{{RUS}} [[Rusia]]`, `{{SWE}} Suedia`): când
  același nume e scris chiar înainte sau chiar după șablon (sărind albul și `&nbsp;`; la o legătură contează eticheta), șablonul
  nu se mai scrie — ca `{{flagicon}}`; albul rămas se strânge (niciun spațiu dublu, niciunul înaintea punctuației).
- Handbal 2023 (M-70): coloana „Țară” iese „Germania | Markus Gaugisch, Herbert Müller (Austria)”, nu `[…]`.
### 14.3 MĂSURAT pe toată arhiva (551.002 articole), v12 → v13
| | v12 | v13 |
|---|---|---|
| articole cu alt text | — | **2.785** (0,51 %) |
| șabloane-țară scrise ca nume / articole | — | 76.765 / 2.863 |
| nescrise fiindcă numele era alături / articole | — | 8 / 6 |
| `[…]` (`semne`) | 740.941 | **666.486** (−74.455, −10,0 %) |
| `semne`: texte cu semne / dublări „X X” / celule goale / rânduri cu „ \| ” în față | 33.089 / 71.468 / 179.014 / 16.768 | 33.091 / **71.474** / 179.016 / 16.768 |
Dublările noi (6) se văd toate așa și pe pagină: cheia de sortare ascunsă (`display:none`) scrisă ca text încă de la v1, lângă
steag (3, o singură listă de jucători); doi oameni din aceeași țară în aceeași celulă (1); `{{BRA}} {{BRA}}` în sursă (1);
`{{URU}} <s>[[Uruguay]]</s>` (1: paza nu trece peste `<s>`). Am citit diferențele a 28 de articole luate la întâmplare (două
rulări, câte 14): tabele de medalii, de turnee, de antrenori, liste de înfrățiri („Franța: Douai”), formații, decorații.
Versiunea: `desfacere` = `pachet_kronos::plin v13 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`dd4591cf…`** (prima
rulare, fără paza „alături”: `6843001e…`). Discuțiile: 9.230 de fire, aceleași id-uri, **3** fire cu alt text (un steag pus în
frază, „un anonim din Bosnia și Herțegovina”), `fire.jsonl` v12 `640c8289…` refăcut, v13 `8eab93c3…`. `cargo test`: 290 / 0 / 4.
### 14.4 Ce n-a făcut v13 (găsit, pentru centru)
- Cheia de sortare ascunsă `<span style="display:none">…</span>` e scrisă ca text de toate versiunile (de aici 3 din dublări). **Făcut în v14 (§15).**
- În unele tabele refuzate rămâne marcajul `||` („| Webb||Regatul Unit||13”, Doi ani de vacanță): neatins de v13, de la v1. **Listele planetelor minore (115.074 de rânduri din 121.231): făcut în v15 (§16).**
- Decorațiile din infocasete ies „Italia Ordinul de Merit al Republicii Italiene” — așa arată și pagina (steag + nume + ordin).
### 14.5 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
v13 atinge 0,51 % din articole: pe cele 573 de texte, cam 3 schimbate, cele mai multe tabele; Handbal 2023 rămâne `SURSA`
(Herbert Müller e în două rânduri în sursă), dar fără `[…]` în coloana „Țară”. Nu schimbă socoteala din §13.4 (15 / 573 = 2,6 %).

## 15. `plin v14` — conținutul pe care pagina nu-l arată (`display:none`, `visibility:hidden`), §14.4
Predicția: `PREDICTIE.md` (commitul `382169d01`, înaintea codului). Cifrele: `semne_plin_v14_20261201.json`. Unealta de măsură:
`examples/masura_v14.rs`. SIMULARE pe procesor. v13 refăcut aici la octet (`dd4591cf…`).
### 15.1 Ce am găsit în arhivă (wikitextul brut, numărat înaintea codului)
`<span … display:none>` 4.857 (175 de articole: chei de sortare din tabele, scrise înaintea textului văzut — „338-08-02”,
„.”, „ZZZ-municipality”, „7019120000000000000♠”; virgula ascunsă a șablonului de nume japoneze; terminații ascunse
„Câștigăto<ascuns>a</ascuns>r<ascuns>e</ascuns>”); `<div … display:none>` 103 (41: resturi ale uneltei de traducere, cu sursa
șabloanelor înăuntru, pe mai multe rânduri); `<sup … display:none>` 3; `<span … visibility:hidden>` 117 (12: „&nbsp;†” pus doar
ca să alinieze coloana); `<div … visibility:hidden>` 1.
### 15.2 Ce face v14 (`src/plin_v14.rs`, pas pus după `literal`, înaintea formulelor și șabloanelor; teste `v14_*`, 2 noi)
- Eticheta `span` / `sup` / `sub` / `small` / `font` / `div` al cărei `style` spune `display:none` sau `visibility:hidden` (fără
  albi, litere mici sau mari) **se scoate cu tot conținutul**, cu imbricare pe același nume.
- La etichetele din rând închiderea trebuie să fie pe același rând; altfel nu ating nimic (conținutul rămâne, ca la v13) și
  număr refuzul. `div` poate ține mai multe rânduri.
- Albul nu se dublează: după alb, `|`, `!` sau început de rând, albul de după bucata scoasă nu se mai scrie; „X <ascuns>.” → „X.”.
- Desfacerea veche: codul ei (`wikitext.rs`) neatins; refăcută aici, la octet aceeași (`2815edc2…`).
### 15.3 MĂSURAT pe toată arhiva (551.002 articole), v13 → v14
| | v13 | v14 |
|---|---|---|
| articole cu alt text | — | **203** (0,04 %) |
| etichete ascunse scoase / articole (`masura_v14`) | — | 5.073 / 226 (din ele `visibility:hidden` 118 / 13) |
| etichete ascunse neînchise pe rând, lăsate | — | 3 / 3 |
| `semne`: texte cu semne / dublări „X X” / `[…]` | 33.091 / 71.474 / 666.486 | 33.090 / **71.469** / 666.460 |
| rânduri cu „ \| ” în față / celule goale | 16.768 / 179.016 | **16.774 / 179.023** |
Cele 13 celule goale noi (5 articole: Lista primelor doamne ale SUA, clădirile din New York, Botnet, două campionate de handbal)
sunt celule care aveau **doar** cheia ascunsă: pe pagină sunt goale. Dublările scad doar cu 5: cheia stătea de cele mai multe ori
lipită de textul văzut, fără spațiu („18648 ianuarie, 1864”, „j5 ani”, „ZZZ-municipalitymunicipal”), deci numărătorul „X X” nu
le vedea; după v14 ies „8 ianuarie, 1864”, „5 ani”, „municipal”. Am citit diferențele a 28 de articole luate la întâmplare (două
rulări, câte 14): tabele de medalii, de calificări („0018 martie 2016” → „18 martie 2016”), de cutremure („1910050400001910-05-04”
→ data o dată), liste de stele, de orașe, de secretari generali, infocasete cu datele ISO ascunse („(2020-03-06)” scos),
numele japoneze (virgula ascunsă), resturile uneltei de traducere („Official websiteURL…” scos). N-am găsit nicio bucată
văzută pe pagină care să fi dispărut; am verificat în sursă cele trei care păreau ciudate („Câștigătoare” → „Câștigător”,
„20” → „2”, virgula de la numele japoneze): toate sunt ascunse în sursă.
Versiunea: `desfacere` = `pachet_kronos::plin v14 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`88fe45a8…`**.
Discuțiile: 9.230 de fire, aceleași id-uri, **1** fir cu alt text (un spațiu invizibil arătat ca exemplu: „( )” → „()”),
`fire.jsonl` v13 `8eab93c3…` refăcut, v14 `9d176b1b…`. `cargo test --release --offline`: 292 / 0 / 4.
### 15.4 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
v14 atinge 0,04 % din articole: pe cele 573 de texte, cam 0–1 schimbat. Nu schimbă socoteala din §13.4 (15 / 573 = 2,6 %).
Pentru cititori: o celulă goală unde sursa avea doar cheia de sortare ascunsă e cum arată pagina, nu STRICAT.

## 16. `plin v15` — listele planetelor minore și etichetele `<noinclude>` / `<onlyinclude>`, §14.4 (al doilea punct)
Predicția: `PREDICTIE.md` (commitul `a62e3ce7e`, înaintea codului). Cifrele: `semne_plin_v15_20261201.json`. SIMULARE pe procesor.
### 16.1 Ce am găsit (ieșirea v14 și wikitextul brut, numărat înaintea codului)
**121.231** de rânduri cu marcaj `||` rămas, în 1.613 articole; **115.074** în cele **1.150** de pagini „Lista planetelor
minore/…”. Pagina își deschide tabelul cu `<noinclude>{{List of minor planets/header1}}</noinclude>` și îl închide cu
`{{…/Helper|N}}` (redirecționare spre „Format:Lista planetelor minore/Ajutor”, care scrie `{{…/footer}}` = `|}`, un navigator
cu `#expr` și o categorie). Șabloanele nu erau piese de tabel, iar `{|` venit din ele n-ar fi stat la început de rând.
### 16.2 Ce face v15 (`src/plin_v15.rs`; `proba/plin_date.py` → `src/plin_date.rs`; `src/plin_piese.rs`; test `v15_*`, 1 nou)
- **(a)** În desfacerea plină, etichetele `<noinclude>` / `<onlyinclude>` (doar etichetele) se scot înaintea șabloanelor: când
  pagina e citită direct, ele nu schimbă ce se vede. `<includeonly>` (84 de articole) nu e atins — de lămurit (§16.4).
- **(b)** Trei piese noi, luate din paginile arhivei de `plin_date.py`, **doar partea de tabel**: din `header1` tabelul (de la
  `{|`; fraza de navigare cu `{{PAGENAME}}` și căsuța de căutare nu sunt text de articol), din `Ajutor` doar `{{…/footer}}`,
  `footer` întreg; plus 6 redirecționări. `plin_date.rs`: intrările vechi la octet aceleași; din `RANDURI` ies cele 2 nume
  de `footer` (acum piese).
- **(c)** Paza paginilor-index: `{{…/header1|main=yes}}` (300 de pagini „Lista planetelor minore: 5001–6000” …) nu se pune.
  Paginile acestea sunt făcute **doar** din subpagini transcluse (`{{:Lista planetelor minore/5001–5100}}`), care sunt
  articole separate în arhivă; prima rulare le punea capul și ieșea un rând fără sens („Nume 5001–5100 editare […] | …”). Rămân
  ca la v14 (marcaj); propunerea mea e să fie scoase din pachete (vezi Blocaje în stare).
### 16.3 MĂSURAT pe toată arhiva (551.002 articole), v14 → v15
| | v14 | v15 |
|---|---|---|
| articole cu alt text | — | **1.266** (1.150 de liste de planete + 116 cu `<noinclude>` / `<onlyinclude>`) |
| rânduri cu marcaj `\|\|` / articole | 121.231 / 1.613 | **5.375 / 425** (planete: 0) |
| `semne`: texte cu semne / dublări „X X” / `[…]` | 33.090 / 71.469 / 666.460 | 33.092 / 71.469 / 666.423 |
| rânduri cu „ \| ” în față / celule goale | 16.774 / 179.023 | 16.769 / 179.023 |
O listă de planete iese acum: „Nume | Denumire provizorie | Data descoperirii | Locul descoperirii | Descoperitor(i)” și câte un
rând „39401 - | 7572 P-L | 27 septembrie 1960 | Palomar | C. J. van Houten, …”. Am citit 14 din cele 116 articole schimbate în
afara planetelor (luate la întâmplare): tabele de clasament și de episoade care ieșeau ca marcaj (`! style=…| Nr. în serial`,
`|}` singur) ies acum ca rânduri; nicio bucată de text pierdută. Tabelele de episoade („Supernatural (sezonul 2)”, „Hell on
Wheels”) ies doar cu capul: rândurile lor vin din `{{Episode list}}`, care lipseau și la v14 (§16.4).
Versiunea: `desfacere` = `pachet_kronos::plin v15 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`d472a956…`** (prima
rulare, fără paza (c): `6bb188ab…`). Desfacerea veche refăcută aici: la octet aceeași (`2815edc2…`). Discuțiile: 9.230 de fire, `fire.jsonl` la octet ca la v14
(`9d176b1b…`).
### 16.4 Ce n-a făcut v15 (găsit, pentru centru)
- Cele 300 de pagini-index ale planetelor minore: fără text propriu (doar transcluderi); de scos din pachete sau marcate.
- `{{Episode list}}`: rândurile tabelelor de episoade lipsesc (v1–v15). `<includeonly>`: conținutul ar trebui să nu se vadă.
- Rămân 5.375 de rânduri cu `||` în 425 de articole (tabele refuzate din alte pricini).
### 16.5 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
v15 atinge 0,23 % din articole, aproape toate liste de planete; pe cele 573 de texte, cam 1 schimbat. Socoteala din §13.4
rămâne 15 / 573 (2,6 %).

## 17. `plin v16` — rândurile tabelelor de episoade (`{{Episode list}}`, `{{Episode table}}`) și `<includeonly>`, §16.4
Predicția: `PREDICTIE.md` (commitul `e25-pachete: predictia plin v16`, înaintea codului). Cifrele: `semne_plin_v16_20261201.json`.
Unealta de măsură: `examples/masura_v16.rs`. SIMULARE pe procesor. v15 refăcut aici la octet (`d472a956…`).
### 17.1 Ce am găsit în arhivă (wikitextul brut și paginile „Format:” / „Modul:”, numărat înaintea codului)
**11.733** de apeluri `{{Episode list}}` (și `/sublist`, `Listă episoade`, `Lista episoade`) în **376** de articole; **5.805** dintre
ele în parametrul `episodes=` al unui `{{Episode table}}` (464 de apeluri, 210 articole). „Format:Listă episoade” scrie rândul în
HTML (`<tr>`, `<th>`, `<td>`), deci nu e piesă de tabel wiki: până la v15 rândul dispărea și tabelul ieșea doar cu capul.
`{{Episode table}}` = „Modul:Tabel de episoade” (Lua): capul din parametri, apoi `episodes=`; tot tabelul era `[…]`.
`<includeonly>`: 305 bucăți în 84 de articole, cele mai multe `MainList=<includeonly>…</includeonly>` și `<includeonly>\n|}</includeonly>`
(tabelul se închide acolo doar când pagina e inclusă în alta; citită direct, tabelul continuă).
### 17.2 Ce face v16 (`src/plin_v16.rs`, pas pus după v15, înaintea formulelor și șabloanelor; `r_start_date` … în `src/plin.rs`)
- `<includeonly>…</includeonly>` scos cu tot conținutul (pagina citită direct nu-l arată); neînchis = neatins (0 în arhivă).
- `{{Episode list|…}}` într-un tabel → rând de tabel wiki: o celulă pentru fiecare parametru dat (chiar gol), în ordinea șablonului
  (numărul episodului ca cap de rând, numărul în sezon, titlul „…” cu RTitle și „AltTitle”, Aux1, regia, scenariul, Aux2, Aux3,
  data, AltDate, codul, audiența, Aux4), apoi rezumatul (`ShortSummary`) pe rând separat. Merge și lipit (`}}{{Episode list|…}}`),
  fiindcă șablonul scrie HTML; în afara unui tabel rămâne ca la v15 și se numără.
- `{{Episode table|…}}` → `{|`, capul (coloanele date, cu numele implicite din modul: „Nr. în serial”, „Titlu”, „Regizat de”,
  „Scris de”, „Data difuzării” / „Data lansării”, „Cod de producție”, „<țara> telespectatori (milioane)”; `…T` = numele scris de
  autor, `…R` = nota de lângă nume), rândurile din `episodes=`, `|}`; și în mijlocul rândului (`{{clear}}{{Episode table|…}}`).
- Șabloane noi în celule: `{{Start date}}` (ora, data ca `{{Dată}}`, fusul; partea ascunsă nu), `{{StoryTeleplay}}` („Poveste de:”,
  „Scenariu de:”), `{{Double-dagger}}` → ‡, `{{Dagger}}` → †, `{{Episode cast}}` → „Distribuție:”.
- Desfacerea veche: cod neatins; refăcută aici, la octet aceeași (`2815edc2…`).
### 17.3 MĂSURAT pe toată arhiva (551.002 articole), v15 → v16
| | v15 | v16 |
|---|---|---|
| articole cu alt text | — | **657** (0,12 %) |
| rânduri de episod scrise / articole (`masura_v16`) | 0 | **11.586 / 375** (din ele cu rezumat 3.431) |
| tabele `{{Episode table}}` scrise / articole | 0 | **472 / 216** |
| apeluri lăsate (în afara unui tabel) / articole | — | 94 / 5 |
| `<includeonly>` scoase / articole | 0 | 302 / 82 |
| `semne`: texte cu semne / dublări „X X” / `[…]` | 33.092 / 71.469 / 666.423 | 33.166 / 71.533 / **659.319** |
| rânduri cu „ \| ” în față / celule goale / rânduri cu `\|\|` | 16.769 / 179.023 / 5.375 | 16.770 / 179.442 / **4.982** |
Octeții celor 657 de articole: 4,61 MB → 7,30 MB. Cele 64 de dublări noi (38 de articole) le-am citit: toate sunt în sursă (titluri
ca „The Yada Yada”, „Piggy Piggy”, „Bye Bye Bertie”). Cele 419 celule goale noi sunt parametri dați goi (`|ProdCode =`): goale și
pe pagină. **162 de articole au textul mai scurt**: 133 doar fiindcă `[…]` a devenit „†” / „‡”; 29 la tabele. Pe cele 26 cercetate (prima
rulare): `<includeonly>\n|}</includeonly>` — tabelul nu mai e tăiat în două,
rândurile de după ieșeau ca marcaj („|align="left"| …”) și acum ies ca rânduri (Lista membrilor distribuției Harry Potter 28.601 →
11.150 caractere, niciun nume pierdut). Cuvinte pierdute (fără marcaj) în cele 26: în 9 articole — 8 cu text pus de autori în
`<includeonly>` (pagina nu-l arată: o frază la „Egeu”, un tabel la „Represent”, o categorie la „Multiplayer”), plus capul unei
coloane rămase goale („Referințe” la WWE Championship, scos de regula coloanelor goale).
Am citit diferențele a 14 + 4 articole luate la întâmplare: liste de episoade (Seinfeld sezonul 4: capul + 24 de rânduri, înainte
capul + 22 de `[…]`), filme (X-Men: data lansării în loc de `[…]`), Battlestar Galactica, Casa Dragonului; nicio bucată pierdută.
Versiunea: `desfacere` = `pachet_kronos::plin v16 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`30f6ba9f…`** (rulări
intermediare: `9b11b41b…`, `a4f8d3fc…`, în `semne_plin_v16_20261201.json`). Discuțiile: 9.230 de fire, `fire.jsonl` la octet ca v15
(`9d176b1b…`). `cargo test --release --offline`: **297 / 0 / 4**.
### 17.4 Ce n-a făcut v16 (găsit, pentru centru)
- Cele 4 articole cu `MainList` = propriul titlu (124 de apeluri, cele mai multe „Lista episoadelor din Totul despre sex”): pagina
  ascunde rezumatele, desfacerea nu știe titlul și le scrie. Text scris de om, dar pe care pagina nu-l arată.
- 5 articole (94 de apeluri) au `|}` în sursă între rânduri: rândurile de după rămân ca la v15 (`SURSA`).
- Antetele de secțiune puse în interiorul unui tabel ies ca marcaj („== Personaje principale ==”), ca înainte.
### 17.5 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
v16 atinge 0,12 % din articole (aproape toate liste de episoade și filme); pe cele 573 de texte, cam 0–1 schimbat. Socoteala din §13.4
rămâne 15 / 573 (2,6 %).

## 18. `plin v17` — rândurile cu `||` rămase (4.982 în 419 articole), §17.4
Predicția: `PREDICTIE.md` (commitul `e25-pachete: predictia plin v17`, înaintea codului). Cifrele: `semne_plin_v17_20261201.json`.
Unelte de măsură: `examples/bare_pricini.rs` (pricinile), `examples/masura_v17.rs`, `examples/plin_jsonl.rs` (probe pe o parte din
arhivă). SIMULARE pe procesor. v16 refăcut aici la octet (`30f6ba9f…`), din arhiva multistream.
### 18.1 Ce am găsit (textul pregătit al celor 419 articole, înaintea codului)
Rândurile cu `||` vin din tabele pe care desfacerea **nu le vedea ca tabele**: (1) `{|` fără pereche, 2.511 rânduri (83 de
articole) — aproape mereu un **șablon neînchis în sursă** înăuntru (`{{nts|11.675 ||`, `{{flagathlete| … ||`, `{{centrat|</center>`,
`{{FormatZahl|{{#expr:…`), o rundă `{{{Abbr|c}}` (trei deschise, două închise) sau un tabel fără `|}` până la sfârșit; (2) tabele
deschise de un șablon care nu era piesă: `{{Tabel cast}}` 913 (68), `{{awards table}}` 290 (21), apoi câte 10–20; (3) tabel în
tabel 289 (4); (4) restul. Stiva desfacerii lua un `{{` fără pereche drept deschis până la sfârșitul articolului, deci tabelul din
jur nu mai avea capăt.
### 18.2 Ce face v17 (`src/plin_v17.rs`; regula celulei și întoarcerea în `src/plin.rs`; `pune_piese_v` în `src/plin_piese.rs`)
- **(a)** Acoladele pe care analizorul nu le împerechează (runda de pe vârful stivei, 3 dacă sunt de o parte și de alta, altfel 2;
  ce rămâne din rundă și ce rămâne deschis la sfârșit = literă) primesc un semn privat înaintea pieselor și redevin `{` după
  șabloane. Tabelul din jur se vede; o celulă `| {{nts|11.675` iese `11.675` (partea dinaintea barei, fără `[[`, e atribut, ca pe
  pagină); în afara tabelelor rămâne literal, ca la v16. `{{{!}}` / `{{!}}}` (un tabel scris în parametrul unei infocasete) se
  împerechează acum ca pe pagină, deci infocaseta e tratată ca toate infocasetele (până la v16 ieșea ca marcaj).
- **(b)** 9 piese noi, din paginile arhivei (`proba/plin_date.py`): `Tabel cast`, `Awards table`, `Fb cl header`, `Fb cl footer`,
  `International goals collapsed header`, `ÎnceputTabelRamsar`, `Monarhi - table header`, `Tabel standard`, `Filmography table
  begin`. Piesele vechi și țările: la octet aceleași; din `RANDURI` iese `Fb cl footer` (acum piesă).
- **(c)** Un `{|` rămas fără pereche se închide după **ultimul lui rând de tabel** dinaintea primului titlu de secțiune sau a
  următorului `{|` (un șablon început pe rând e ținut întreg). Nu se închide dacă înăuntru e un rând de text înaintea oricărei
  celule (desfacerea tabelului l-ar scoate): rămâne ca la v16.
- **Paza:** dacă un articol atins de v17 are mai multe tabele refuzate decât la v16 (un tabel văzut acum, dar cu alt tabel
  înăuntru, ar ieși cu totul), articolul rămâne **la octet ca la v16** (`Acolade::inapoi`; 2 articole).
- Desfacerea veche: cod neatins; refăcută aici, la octet aceeași (`2815edc2…`).
### 18.3 MĂSURAT pe toată arhiva (551.002 articole), v16 → v17
| | v16 | v17 |
|---|---|---|
| articole cu alt text | — | **499** (0,09 %) |
| rânduri cu marcaj `\|\|` / articole | 4.982 / 419 | **1.194 / 242** (180 de articole cu mai puține, 0 cu mai multe) |
| acolade făcute litere / articole (`masura_v17`) | — | 959 / 256 |
| tabele neînchise închise / articole | — | 366 / 276 |
| piese noi puse / articole | — | 213 / 110 |
| articole lăsate ca la v16 (paza) | — | 2 (Canelo Álvarez, Lista medaliaților olimpici la box) |
| `semne`: texte cu semne / dublări „X X” / `[…]` | 33.166 / 71.533 / 659.319 | 33.185 / 71.530 / 659.314 |
| rânduri cu „ \| ” în față / celule goale | 16.770 / 179.442 | 16.814 / 179.901 |
Octeții celor 499 de articole: 4,95 MB → 4,74 MB (439 mai scurte: marcajul `style=`, `align=`, `||` și infocasetele de mai sus ies).
**Prima rulare (`0e337677…`, nefolosită)** închidea tabelul neînchis înaintea titlului, cu tot ce era între: în ~20 de articole
textul dintre `{|` și primul rând (Linia 41 de tramvai: tot articolul; Robert Downey, Jr.: filmografia, cu un al doilea tabel
înăuntru) se pierdea. Le-am găsit numărând cuvintele care lipsesc din v17 față de v16 în fiecare articol schimbat (`23.929` în
prima rulare, **2.817** acum), apoi am pus regula „după ultimul rând”, oprirea la următorul `{|`, șablonul pe mai multe rânduri
ținut întreg, paza textului dinaintea celulelor și întoarcerea la v16. Cuvintele care lipsesc acum le-am cercetat pe primele 25 de
articole: marcaj (`italic`, `value`, `position`, `flagathlete`, culori), infocasete și `{{footballbox}}` care acum se împerechează
(ies ca toate celelalte), o notă `{{{efn|…}}` și un `{{Citat}}` împerecheat (ies ca peste tot în v16). Am citit diferențele a 15
articole luate la întâmplare (sămânța 20261227): tabele ieșite ca rânduri (Naruto: „1 | Naruto Uzumaki 1. Naruto Uzumaki! … | 3 martie
2000”, A PFG 1988-1989, Pharrell Williams, Cupa României 1978-1979, rezervele internaționale: 194 → 0), nicio bucată de text pierdută.
Celulele goale noi (+459) și rândurile cu „ | ” în față (+44) sunt din tabelele care acum se văd (celule goale și în sursă).
Versiunea: `desfacere` = `pachet_kronos::plin v17 …`; pe arhiva 20261201, `desface --plin` → SHA-256 **`46b8e285…`**. Discuțiile:
9.230 de fire, **15 schimbate** (tabele de așezare în jurul mesajelor: marcajul iese, textul rămâne; un `{{{ut|…}}` cu un nume de
utilizator devine `[…]`), `fire.jsonl` → `b69e4eb8…` (v16 refăcut aici: `9d176b1b…`). `cargo test --release --offline`: **305 / 0 / 4**.
### 18.4 Ce n-a făcut v17 (găsit, pentru centru)
- Rămân 1.194 de rânduri cu `||` în 242 de articole: tabel în tabel 299 (3 articole), câte un rând după un `|}` singur 82 (82 de
  articole, între ele districte din Thailanda), casete de succesiune neînchise 114, `{{Handball table start}}` 56, alte șabloane care
  deschid tabele cu `#expr` / HTML 176 (`Fb rbr pos header`, `Football player statistics 1` …), 467 nevăzute de unealta de pricini
  (în cele 2 articole lăsate ca la v16 și în tabele din parametri de șabloane).
- `{{Fb cl header}}` are 183 de apeluri, dar se pune doar unde rândurile sunt scrise de mână; unde rândurile vin din `{{Fb cl team}}`
  (șablon de rânduri) articolul rămâne ca la v16.
### 18.5 Ce aștept pe eșantion (SOCOTIT, nu măsurat)
v17 atinge 0,09 % din articole; pe cele 573 de texte, cam 0–1 schimbat. Socoteala din §13.4 rămâne 15 / 573 (2,6 %).
