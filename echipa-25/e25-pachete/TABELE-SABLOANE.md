# TABELE-SABLOANE — ce pierde desfacerea din tabele și din șabloane, și reparația (runda a șaptesprezecea; e25-pachete, 24 dec 2026)

Nota centrului din 24 dec 20:40: cititorii de pe TUF au găsit că desfacerea pierde tabelele și valorile din șabloane.
Totul e SIMULARE pe procesor, pe arhiva publică `rowiki-20261201-pages-articles-multistream.xml.bz2` (dumps.wikimedia.org,
CC BY-SA 4.0 + GFDL; SHA-1 `6382c911…25a`, aceeași ca în lista publică), adusă doar în sesiune. În hub: doar numere.

## 1. Definițiile (scrise înainte de rulare, 24 dec 21:15)
- **Articol:** pagină din spațiul principal, fără redirecționare (`Pagina::e_articol`, ca la `desface`).
- **Tabel:** o bucată `{| … |}` de pe nivelul de sus al articolului (după comentarii, `nowiki`, note), exact cele pe care
  pasul 4 din `WIKITEXT.md` le aruncă. Tabelele din interiorul șabloanelor (casete) nu se numără.
- **Gol:** un șablon `{{…}}` de pe nivelul de sus, scris pe un singur rând, cu text pe același rând înainte sau după el
  (nu doar spații sau semne de listă; un alt șablon lipit după nu e text). Desfacerea de azi îl scoate și lasă fraza fără
  el. **Fraza** golului = rândul + numărul de `. ` / `! ` / `? ` dinaintea lui pe rând. Șabloanele pe rândul lor (casete,
  navigări, „alte sensuri”) nu sunt goluri.
- **Schelet înainte:** articol cu tabel, al cărui text desfăcut azi (fără literele numelor de categorii) are sub **300 de
  litere**, iar tabelele lui au mai multe litere decât acest text.
- **Proba de 30:** din articolele cu id-ul divizibil cu 101, în ordinea arhivei: primele 10 cu titlul „Listă…” / „Lista …”
  și cu tabel; primele 10 fără titlu de listă, cu tabel; primele 10 fără tabel, cu cel puțin 3 goluri. Le citesc eu,
  înainte și după reparație, și scriu pentru fiecare: mai bun / la fel / mai rău.

## 2. Măsura pe arhiva întreagă (MĂSURAT, `masura_sabloane`, ~6 min, un fir; numerele în `masura_sabloane_20261201.json`)
| | desfacerea de azi (`desface`, forma W2) | desfacerea plină (`desface --plin`) |
|---|---|---|
| articole | 551.002 | 551.002 |
| articole cu tabel scris în articol | **43.942 (7,97 %)**, 103.562 de tabele — toate aruncate | 99.409 de tabele desfăcute (96,0 %) în **1.866.825 de rânduri**; 4.153 lăsate (cu alt tabel înăuntru) |
| articole „schelet” | **5.775 (1,05 %)**; 13.914 articole au în tabele mai mult text decât în rest | **223** cu semnul `SCHELET` |
| goluri (șablon scos din mijlocul unui rând) | **1.483.665** în **342.883 de articole (62,2 %)**, în **1.093.264 de fraze**; dintre ele ~361.000 sunt șabloane fără text (note, steaguri, arhivări: nimic pierdut), deci **~1,12 milioane cu text pierdut** | **2.272.822 de șabloane desfăcute** în text; rămân **362.705 goluri în fraze**, toate marcate `[…]`, în 147.326 de articole (26,7 %) — **cu 67,7 % mai puține** decât cele cu text pierdut; + 503.044 de `[…]` în celulele tabelelor noi |
| articole al căror text se schimbă | — | **314.777 (57,1 %)**; 272.939 dintre ele fără niciun tabel (doar șabloanele) |
| litere de text | 796.081.472 | 869.068.896 (**+9,17 %**, +73,0 milioane) |

**Primele 30 de șabloane din goluri** (goluri / articole): Ill-wd 156.057 / 18.281 · formatnum: 111.953 / 46.909 · Mp
104.376 / 1.174 · Webarchive* 99.406 / 55.925 · Date înlănțuite de la Wikidata 90.446 / 33.239 · Date biografice 69.326 /
69.318 · Flagicon* 57.194 / 2.597 · Dată 50.751 / 25.106 · Sfn* 45.999 / 2.640 · #tag:* 37.526 / 13.219 · Dim 36.108 / 31.484
· Uk 34.061 / 33.546 · En icon* 33.219 / 14.093 · Este 31.583 / 31.577 · Coord 26.571 / 26.296 · Listă de la Wikidata 25.946 /
20.516 · Lang 13.515 / 2.568 · Formatnum 13.040 / 5.617 · Dts-ro 12.077 / 12.076 · Ill 11.788 / 2.949 · ISBN 11.354 / 3.541 ·
Rp* 10.498 / 2.021 · Mvar 9.536 / 976 · Legătură nefuncțională* 9.484 / 7.598 · Sfnp* 8.962 / 332 · Plural 8.596 / 5.964 ·
Small 8.353 / 414 · Math 8.140 / 625 · Ill-WD 7.600 / 2.344 · Nihongo 7.414 / 2.100. (* = fără text de afișat: 8 din 30.)
Primele 30 fac 77,6 % din toate golurile; lista până la 120 e în fișierul JSON.

**Ce rămâne marcat după** (primele): Date înlănțuite de la Wikidata 90.522, Date biografice 69.327, Este 31.583, Listă de la
Wikidata 25.946, Introducere așezare, Cod aeroport — **valori luate din Wikidata la afișare** (primarul, partidul, populația,
datele de naștere și moarte, „este / a fost”): nu sunt în arhivă, deci nu se pot desface fără o a doua sursă (arhiva
Wikidata, ~100 GB); în tabele: FlagIOC 43.299 (cod de țară → nume), Fb / ClubFotbal (echipe), F1 race position (culori de
celule). Acestea sunt următoarea listă de reguli, dacă se vrea.

## 3. Reparația (`pachet_kronos::plin`, `no_std + alloc`, fără dependențe)
- **`desface` rămâne neschimbat la octet** (forma W2, cu sumele fixate în teste). Desfacerea nouă e alături: `plin::desface_plin`,
  `desface --plin`, `wiki_nou --plin` (în manifest: `pachet_kronos::plin v1`). Pașii 1–3 și 5–12 sunt aceiași; doar pasul 4 e nou.
- **Tabelele:** fiecare rând de tabel → un rând de text, celulele despărțite de ` | ` (capul de tabel la fel, titlul `|+` pe
  primul rând); atributele celulelor (`style=… |`) scoase; `rowspan` umplut pe rândurile de dedesubt, `colspan` ținut ca o
  celulă; `<br>` → spațiu; o coloană goală în toate rândurile de date (stemă, steag, imagine) iese și din capul de tabel;
  semnele `# * : ; =` de la începutul rândului ferite (nu sunt liste). Un tabel cu alt tabel înăuntru nu se desface (se
  numără); dacă articolul rămâne apoi sub 300 de litere (fără numele categoriilor) primește `SCHELET`.
- **Șabloanele de valori** (regulile noastre, citite din pagina „Format:” a fiecăruia; ~60 de nume): numerele (`formatnum`,
  `Nts`: mii cu `.`, zecimale cu `,`), unitățile (`Dim`, `Conversie` / `Convert`: valoarea și unitatea, fără conversie, `C` →
  `°C`, `km2` → `km²`), datele (`Dată`, `Dts`, `Dts-ro`: „12 martie 1901”), limbile (`{{hu|X}}` → „maghiară X”, autorii scriu
  „în” înainte; `lang-xx` → „engleză X”; `Lang` → textul; `Langx` → „în germană X” — *probabil*, modulul nu l-am citit),
  traducerile lipsă (`Ill`, `Ill-wd` cu textul dat; fără text → `[…]`), `Plural` (numărul + forma, regula din documentație;
  *probabil* că modulul pune și numărul), `Coord` (grade, minute, emisfera), `Alt`, `ISBN`, `CodLMI`, `Nihongo`, `AFI`,
  `Mp`, `Sort`, `Sortname`, `Br`, `Math`, `Mvar`, `Small`, `Nowrap`, `Snd`, `Ndash`, `·`, `!`, `SERVER` / `localurl:`.
- **Fără text** (dispar fără gol, ca înainte): note și trimiteri (`Sfn`, `Rp`, `Efn`, `#tag:ref` …), întreținere
  („necesită citare”, legătură nefuncțională), arhivări, steagurile mici, „(în engleză)” din bibliografii, săgețile de
  creștere / scădere.
- **Necunoscut în frază** → `[…]` (și `goluri` în rândul JSONL; un rând rămas doar cu `[…]` se scoate). Pe rândul lui →
  dispare, ca înainte (casete, navigări).

## 4. Testele (`tests/plin.rs`, articole inventate; așteptările scrise înaintea rulării)
13 teste: tabel simplu, celule pe rânduri și atribute, `rowspan`, `#` la început, tabel în tabel + `SCHELET`, 27 de șabloane
de valori, șabloanele fără text, golul marcat (și desfacerea de azi care lasă fraza ciuntită), numele, rândul JSONL, golul
singur pe rând, șabloanele din celule. **La prima rulare: 3 din 10 picate** — două greșeli de cod (o virgulă zecimală luată
drept despărțitor de mii; `#` singur într-o celulă luat drept semn de listă), reparate, și o așteptare a mea greșită (`Ill`:
textul afișat e al 4-lea parametru, nu al 3-lea); după reparare a mai ieșit una de-a mea (`{{math|E = mc}}`: cu `=` e
parametru cu nume, ca la MediaWiki). Restul crate-ului: **toate testele vechi verzi** (173 trecute cu tot cu cele 13 noi, 4 doar la cerere) —
`desface` dă aceiași octeți.

## 5. Proba pe 30 de articole adevărate (regula din §1; citite de mine, înainte / după)
| fel | articole (id) | după |
|---|---|---|
| „Listă…” cu tabel | 32623, 36360, 122210, 147864, 209979, 297445, 465105, 661247, 792244, 1016565 | **10 mai bune**: de la 62–450 de litere (doar introducerea) la 300–4.365, cu rândurile tabelului (comunele, comitatele cu populația, țările cu vorbitorii); 792244 are 21 de `[…]` (șablonul episoadelor) |
| cu tabel | 101, 202, 1818, 5151, 8181, 8383, 9696, 16160, 28280, 29795 | **10 mai bune**: tabelele apar (versiunile, populația pe ani, alfabetul katakana, organizarea Moldovei); unde celula avea un steag-cod de țară (5151) sau valori din module (16160, 29795) rămâne `[…]` |
| fără tabel, ≥ 3 goluri | 303, 505, 707, 2323, 5555, 5656, 6868, 6969, 7474, 10403 | **7 mai bune** (populația „de 106.954 locuitori”, procentele, distanțele „170 km”, temperaturile „−20 °C”, „în germană Kreis Weißenburg”; primarul / partidul din Wikidata → `[…]` în loc de „Primarul, , de la , ”), **3 la fel** (golurile lor erau șabloane fără text) |
**27 mai bune, 3 la fel, 0 mai rele.** Ce se vede încă: tabelele folosite doar ca așezare în pagină (liste de nume pe coloane)
ies ca un rând lung cu ` | `; tabelele mari cu coduri de țară au multe `[…]`.

## 6. Cât din ce a învățat Kronos e atins (cinstit: MĂSURAT pe arhiva din 2026, SOCOTIT pentru pachet)
- Textul W2 (Wikipedia din 1 nov 2023, copia publică) e scos cu alt program, dar la fel fără tabele și fără valorile
  șabloanelor (am văzut-o în runda a zecea, `WIKITEXT.md` §1: „Karate-dō ()”). Pe arhiva din 2026 (MĂSURAT): **62,2 % din
  articole** au cel puțin un loc din care lipsește ceva, **~1,12 milioane de locuri cu text pierdut**, **8 % din articole**
  și-au pierdut tabelele, iar desfacerea plină are **+9,17 % litere** — adică textul de azi are cu **~8,4 % mai puțin**
  decât ar putea (73,0 M din 869,1 M litere). Pe W2 n-am măsurat (nu am textul lui aici): presupun că e la fel, nu știu.
- În pachetul de azi (SOCOTIT): Wikipedia e cel puțin 45,7 % din cele 40,6 % de ferestre trase din nou în S225 = **≥ 18,6 %
  din ferestre**; partea ei din restul (K-C1) o știe Kronos. Un loc cu text pierdut la ~709 litere de Wikipedia; o fereastră
  de 512 simboluri are ~1.500–2.000 de litere, deci **cele mai multe ferestre de Wikipedia** (dacă locurile ar fi
  răspândite la întâmplare, ~88–94 %; sunt grupate în articolele de localități și de liste, deci ceva mai puțin) conțin cel puțin
  o frază ciuntită („populația era de  locuitori”, „( %)”). Kronos a învățat deci și tiparul „frază cu cuvânt lipsă”.
- Ce se poate face fără să atingem ce e deja pe stick: pachetele noi (Wikipedia nouă, bucata `wiki_nou`) se fac cu
  `--plin`; cititorii pot ține deoparte rândurile cu `goluri > 0` sau doar frazele cu `[…]`. Hotărârea e a lui Kronos /
  a lui Adrian.
