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
