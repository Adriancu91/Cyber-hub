# Formulele din Sheets: regulile de calcul și lista funcțiilor

Scris de agentul `suita-os`, 23 dec 2026 (pasul 3b din `suita-os/COADA.md`), împreună cu `suita-os/formate/sheets.md` (formatul `.ssheet`). Sursa: depozitul suitei, citit la commitul `56cb20f`.
Descriere scrisă de noi, din citirea motorului de formule al suitei (scris de la zero, fără biblioteci) și din probe rulate cu el; niciun rând de cod din suită. Cifrele de mai jos sunt rezultatele motorului pe fișierul de probă `probe/sheets/formule.ssheet` (§8).

## 1. Pe scurt
- O celulă cu formulă începe cu `=`. **Fișierul nu ține rezultatul**: cititorul din OS calculează totul la deschidere.
- Motorul suitei știe **527 de funcții** (§9), cu numele obișnuite în engleză (`SUM`, `VLOOKUP`) și **54 de nume românești** (`SUMA`, `CAUTAREV`, `DACA`…), scrise cu sau fără diacritice, cu litere mari sau mici.
- Formulele se scriu „românește”, cu `;` între argumente și virgulă zecimală (`=ROUND(2,5;0)`), sau „ca în engleză”, cu `,` și punct zecimal (`=ROUND(2.5,0)`). **O singură regulă decide** (§2).
- Rezultatele arată românește: `0,3333333333`, `ADEVĂRAT`, `FALS`.
- Rezultatele unor funcții (SORT, FILTER, UNIQUE, SEQUENCE…) **se varsă** în celulele de sub și din dreapta (§6).
- Pentru laborator: o aplicație de foi din OS e „ca suita” la formule când dă pe `formule.ssheet` exact `formule.asteptat.json` (197 de celule). Ordinea de lucru recomandată e în §8.

## 2. Cum se scrie o formulă
- **Despărțitorul.** Dacă formula conține **undeva** un `;` (chiar și într-un text între ghilimele), atunci `;` desparte argumentele, iar o virgulă **lipită între cifre** e virgulă zecimală (`2,5`; merge și `2.5`). Dacă **nu** conține niciun `;`, virgula desparte mereu argumentele și zecimala se scrie cu punct. Deci `=ROUND(2,5;0)` = 3, `=ROUND(2.5,0)` = 3, dar `=INT(-2,5)` = INT cu două argumente = #N/A, iar `=0,1+0,2` = #EROARE!.
- **Numele de funcții și de nume definite** nu țin cont de litere mari / mici și de diacritice: `sumă(…)`, `SUMA(…)`, `SUM(…)` sunt același lucru. Singura excepție: `RÂND` (cu Â) e ROW, iar `RAND` (fără) e numărul la întâmplare.
- **Texte** între ghilimele duble; ghilimelele dintr-un text se dublează: `"spune ""da"""`. Un text neînchis → #EROARE!.
- **Valori logice:** `ADEVĂRAT`, `ADEVARAT`, `TRUE`, `FALS`, `FALSE`.
- **Erori scrise în formulă:** `#N/A`, `#DIV/0!`, `#VALUE!`, `#REF!`, `#NAME?`, `#NUM!`, `#NULL!`, `#SPILL!`, `#CALC!`, `#GETTING_DATA`.
- **Numere:** cifre, cu zecimale după regula de mai sus, și exponent (`1E-20`, `2,5E3`). Fără puncte de mii.
- **Constante tabel** între acolade. În formulele cu `;`: `;` sau `\` între coloane, `|` între rânduri, virgulă zecimală: `{1;2|3;4}` = 2 rânduri × 2 coloane. În cele fără `;`: `,` între coloane, `|` între rânduri, punct zecimal. Elementele pot fi numere (și cu `%`), texte, valori logice, erori; toate rândurile la fel de lungi, cel mult 100.000 de elemente.
- **Argument lipsă:** `=IF(A1;;5)` — locul gol e o valoare lipsă (unele funcții îl iau ca 0 sau ca „implicit”).
- Spațiile dintre semne nu contează. Ce rămâne neînțeles → **#EROARE!** (eroarea suitei pentru formula scrisă greșit).

## 3. Referințele
| Scris | Înseamnă |
|---|---|
| `B4`, `$B$4`, `B$4` | o celulă; `$` contează doar la copiere, nu la calcul |
| `A1:C6` | o zonă (colțurile pot fi scrise în orice ordine) |
| `C:C`, `B:D` | coloane întregi; în calcul se opresc la ultimul rând completat al foii |
| `2:5` | rânduri întregi |
| `Date!C2`, `'Foaie nouă'!A1` | altă foaie; numele cu spații sau semne între apostrofuri (apostroful din nume se dublează). Foaie inexistentă → #REF! |
| `'Date:Foaie nouă'!A1` | aceeași celulă pe toate foile de la prima până la a doua (doar celule și zone, nu coloane întregi) |
| `[Buget.xlsx]Foaie1!A1` | alt registru: valorile din `links` (`sheets.md` §7.3) |
| `TVA`, `Sume` | un nume definit (`sheets.md` §7.1); nume necunoscut → #NAME? |
| `(A1;C3)` (sau `(A1,C3)` fără `;`) | unirea a două zone, între paranteze |
| `A1:B3~F2` | tot unire de zone, cu `~` |
| `A1:INDEX(…)`, `OFFSET(…):B9` | zona dintre două referințe calculate |

Celulele numărate în afara foii (rândul 0, peste 1.048.576) → #REF!.
**Intersecția implicită:** o zonă folosită în afara unei funcții, la nivelul de sus al formulei, înseamnă celula de pe **rândul formulei** (sau de pe coloana ei): `=Date!C2:C40*1` scris în rândul 37 = `Date!C37*1`. În funcții zona rămâne întreagă (`=SUM(C2:C40*2)`). Funcțiile care așteaptă un singur număr (ABS, ROUND, LN…) primesc la fel celula de pe rândul formulei; fără celulă comună: #VALUE!.

## 4. Operatorii, de la cel mai legat la cel mai puțin legat
1. `:` (zonă), apoi `~` (unire)
2. `%` după număr (împarte la 100; `50%%` = 0,005)
3. `-` și `+` în fața unui număr — **legate mai strâns decât puterea**: `=-2^2` = 4
4. `^` putere, de la stânga la dreapta: `=2^3^2` = 64
5. `*` `/`
6. `+` `-`
7. `&` lipirea textelor: `=1+2&3` = „33”
8. comparațiile `=` `<>` `<` `>` `<=` `>=` (dau ADEVĂRAT / FALS)

Toate de la stânga la dreapta. `+` în față nu schimbă nimic (nici un text). Un rezultat infinit sau nedefinit (`=10^400`) → #NUM!.

## 5. Valorile, conversiile, comparațiile, criteriile, datele
**Cinci feluri de valori:** număr, text, valoare logică, eroare, gol. Celula goală, citită direct (`=Z99`), arată **gol** (nu 0); în calcul e 0 (`=Z99+1` = 1), lipită de text e `""`.
**Când trebuie un număr:** textul care arată ca număr (cu virgulă sau punct), ca dată sau ca oră se transformă (`="23.12.2026"+0` = 46379, `'00123` + 1 = 124); ADEVĂRAT = 1, FALS = 0; textul gol `""` sau alt text → #VALUE!; o eroare merge mai departe neschimbată.
**Când trebuie un text:** numărul se scrie românește (`1,5`), ADEVĂRAT / FALS cu cuvintele românești.
**Funcțiile cu liste (SUM, AVERAGE, MIN, MAX, COUNT, STDEV…):** din zone iau **doar numerele** (textul, valorile logice și golurile se sar); argumentele scrise direct se transformă (`=SUM(1;"2")` = 3, `=SUM(1;"x")` = #VALUE!). O eroare din zonă dă eroarea. Fără niciun număr: SUM 0, PRODUCT 0, MIN / MAX 0, AVERAGE #DIV/0!. AND / OR din zone sar peste text și goluri; fără nicio valoare logică: #VALUE!. COUNTA numără și `""` dintr-o formulă; COUNTBLANK numără și `""`.
**Comparații:** numere între ele, texte între ele **fără litere mari / mici, după alfabetul românesc** (`"mere"="MERE"` și `"Ă"="ă"` sunt ADEVĂRAT, dar `"ă"="a"` e FALS: ă e altă literă); între feluri diferite: **număr < text < logic** (`=5<"a"` e ADEVĂRAT, `="10"=10` e FALS). Golul se compară ca 0 sau ca `""`, după celălalt.
**Literele mari / mici** (UPPER, LOWER, PROPER) după regulile limbii române: `ș` → `Ș`.
**Criteriile** (SUMIF, COUNTIF, AVERAGEIF, …IFS, MAXIFS, funcțiile D…): un text cu semn în față `>100`, `<=5`, `<>Nord`, `=Ana` sau fără semn (egal); `*` = oricâte semne, `?` = un semn (doar la egal / diferit; nu există `~` pentru un `*` adevărat); `""` = celulele goale, `"<>"` = cele completate; criteriul număr se potrivește doar cu numere; criteriul eroare (`#N/A`) cu aceeași eroare. Cu `match: "regex"` în registru, criteriile text cu semne speciale sunt expresii regulate pe toată celula.
**Datele și orele** sunt numere de zi: ziua 0 = 30.12.1899, ziua 1 = 31.12.1899, 1.03.1900 = 61, 23.12.2026 = 46379; ora e partea zecimală. Atenție la diferența față de obiceiul fișierelor `.xlsx`: acolo ziua 60 e un 29 februarie 1900 care n-a existat; aici nu, deci **zilele dinainte de 1 martie 1900 au numărul cu 1 mai mare** (`=DATE(1900;1;1)` = 2). De la 1 martie 1900 încolo numerele sunt aceleași. Numele zilelor și lunilor (TEXT cu `dddd`, `mmmm`) sunt românești: „miercuri”, „decembrie”.
**Afișarea rezultatului:** numărul se rotunjește la 15 cifre semnificative (`=0.1+0.2` = 0,3) și arată cel mult 10 zecimale (`=1/3` = 0,3333333333; `=1E-20` arată 0), cu virgulă, fără puncte de mii; apoi se aplică formatul celulei (`sheets.md` §5). Valoarea păstrată pentru calcule e cea întreagă.

## 6. Rezultatele care se varsă
- Se varsă doar formulele care conțin una din funcțiile: SORT, SORTBY, UNIQUE, FILTER, SEQUENCE, TRANSPOSE, FREQUENCY, MODE.MULT, TAKE, DROP, CHOOSECOLS, CHOOSEROWS, VSTACK, HSTACK, TOCOL, TOROW, MMULT, MUNIT, MINVERSE, TEXTSPLIT, REGEXEXTRACT, MAP, SCAN, BYROW, BYCOL, MAKEARRAY, GROUPBY, PIVOTBY, EXPAND, WRAPROWS, WRAPCOLS, TREND, GROWTH, LINEST, LOGEST, RANDARRAY, TRIMRANGE, FILTERXML.
- Rezultatul ocupă celula formulei și celulele de sub ea / din dreapta ei; acelea **sunt goale în fișier**, iar formulele altor celule le citesc (`=A3` pe foaia Vărsare dă 100, din rezultatul SORT din A1). Coloanele întregi (`A:A`) se lungesc până la capătul rezultatului.
- Dacă vreuna din celulele de care are nevoie nu e goală: **#SPILL!** în celula formulei (`=SEQUENCE(3)` cu „ocupat” dedesubt).
- Celelalte formule care dau un tabel arată doar primul element (`={1;2;3}` arată 1).

## 7. Erorile și calculul
| Eroarea | Când |
|---|---|
| `#DIV/0!` | împărțire la zero sau la gol; media fără numere |
| `#VALUE!` | text acolo unde trebuie număr; argument de alt fel |
| `#NAME?` | funcție sau nume necunoscut |
| `#REF!` | celulă sau foaie care nu există; nume care trimite la ceva greșit; index în afara zonei |
| `#NUM!` | rezultat imposibil (radical din negativ, prea mare, an în afara limitelor) |
| `#N/A` | valoarea căutată nu e găsită; **numărul de argumente nu e cel bun** |
| `#CIRC!` | referință circulară — **eroarea suitei**: formula depinde de propria celulă; toate celulele din cerc și cele care le citesc o arată |
| `#EROARE!` | formula e scrisă greșit (paranteze, ghilimele, semne) — **eroarea suitei** |
| `#SPILL!` | rezultatul nu are loc să se verse (§6) |
| `#CALC!` | rezultat gol (FILTER care nu găsește nimic) |
| `#BUSY!` | WEBSERVICE încă aduce datele |
- **Ordinea calculului** nu contează pentru rezultat: fiecare celulă se calculează când e nevoie de ea, o singură dată. Lanțurile lungi merg (50.000 de celule legate una de alta s-au calculat corect).
- **Calculul iterativ** (`iter` în registru): la o referință circulară se ia valoarea de la trecerea de dinainte (la început 0) și se repetă până nu se mai schimbă nimic cu mai mult de `delta` sau până la `max` treceri (A1 = B1+1, B1 = A1, cu 100 de treceri: A1 = 100, B1 = 99).
- **`calc: "manual"`**: în suită formulele se refac doar la F9; fișierul nu ține rezultate, deci un cititor calculează oricum la deschidere.
- **Valori care se schimbă singure:** TODAY, NOW, RAND, RANDBETWEEN, RANDARRAY (la fiecare recalculare), WEBSERVICE (aduce de pe internet).
- **Rânduri ascunse:** SUBTOTAL și AGGREGATE nu iau în calcul rândurile ascunse de filtru; cu codurile 101–111 nu le iau nici pe cele ascunse de mână. Restul funcțiilor le iau pe toate.
- **IMAGE** pune o poză în celulă (adresă http / https sau `data:`); mărimea: 0 încape în celulă, 1 o umple, 2 mărimea ei, 3 înălțimea și lățimea date. Fără internet, cititorul din OS poate arăta textul alternativ.

## 8. Proba `formule.ssheet` și ordinea de lucru pentru laborator
- `probe/sheets/formule.ssheet`: foaia **Date** (6 rânduri inventate: nume, zonă, sumă, dată, plus câteva texte de probă), foaia **Calcule** (184 de formule, câte una pe rând: în A ce se probează, în B formula ca text, în C formula), foaia **Foaie nouă** (un număr, pentru numele cu spațiu și zona pe mai multe foi), foaia **Vărsare** (5 formule cu rezultate care se varsă și o probă #SPILL!). Două nume definite: `TVA` = 0.19 și `Sume` = Date!$C$2:$C$7.
- `probe/sheets/formule.asteptat.json`: pentru fiecare celulă cu formulă și fiecare celulă umplută de o vărsare (`"varsat": true`), `text` = ce arată celula, `value` = numărul, `err` = eroarea, `spill` = cât ocupă rezultatul. **Regula de judecată: `text` trebuie să fie identic**, semn cu semn.
- Ordinea propusă (fiecare treaptă face să treacă tot mai multe rânduri din probă): **(1)** citirea celulelor (`sheets.md` §4), operatorii, referințele simple, erorile, afișarea numerelor — rândurile 3–37; **(2)** criteriile și funcțiile de bază SUM, AVERAGE, COUNT, MIN, MAX, ROUND, IF, AND, OR, IFERROR, VLOOKUP, INDEX, MATCH, numele românești — cam jumătate din probă; **(3)** text și dată (LEFT, MID, FIND, TEXT, DATE, WEEKDAY, EDATE, NETWORKDAYS); **(4)** căutarea modernă, LET, LAMBDA și vărsarea (XLOOKUP, FILTER, SORT, UNIQUE, SEQUENCE); **(5)** statistică, financiare, inginerie. Funcțiile de bază din §9.1 și §9.3–9.6 (matematică, text, dată, logice, căutare) acoperă cea mai mare parte din ce scrie un om obișnuit; multe din restul vin din fișierele importate.
- Lista de verificare:
  1. Regula despărțitorului (§2): `=ROUND(2,5;0)` și `=ROUND(2.5,0)` dau 3; `=INT(-2,5)` dă #N/A.
  2. Numele românești și diacriticele: `=SUMĂ(1;2)` = 3, `=CAUTAREV(…)` = VLOOKUP.
  3. Ordinea operatorilor: `-2^2` = 4, `2^3^2` = 64, `1+2&3` = „33”.
  4. Celula goală: arată gol, în calcul 0.
  5. Comparațiile după alfabetul românesc, fără litere mari / mici.
  6. Criteriile cu `>`, `<>`, `*`, `?`.
  7. Numerele de zi: 23.12.2026 = 46379, `DATE(1900;1;1)` = 2.
  8. Afișarea: 15 cifre semnificative, cel mult 10 zecimale, virgulă.
  9. Referințele: altă foaie, apostrofuri, coloane întregi, mai multe foi, nume definite, unire de zone, intersecția implicită.
  10. Vărsarea, cu celulele acoperite citite de alte formule, și #SPILL!.
  11. Referința circulară → #CIRC!; cu `iter`, calculul pe treceri.
  12. Numărul greșit de argumente → #N/A (coloana „Argumente” din §9).
  13. `formule.ssheet` → `formule.asteptat.json`, toate cele 197 de celule.

## 9. Funcțiile (527)
Coloana „Argumente”: câte argumente primește motorul suitei (`1–3` = de la unu la trei; `2+` = cel puțin două; „număr impar / par” = perechi, ca la SUMIFS); un număr greșit dă #N/A. Am măsurat-o chemând fiecare funcție cu 0–12 argumente. „Nume românesc”: celălalt nume pe care îl primește motorul (cu sau fără diacritice). „(se varsă)” = rezultatul ocupă mai multe celule (§6). Descrierile sunt ale noastre, scurte; ce face fiecare funcție, în amănunt, e obiceiul general al foilor de calcul, cu abaterile din §2–§7.
ERROR.TYPE nu apare în lista ferestrei de funcții a suitei, dar merge; e trecută aici în plus (528 de rânduri de nume).

### 9.1 Matematică și trigonometrie
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| SUM | SUMĂ | 1+ | suma numerelor |
| SUMIF | SUMĂDACĂ | 2–3 | suma celor care îndeplinesc un criteriu |
| SUMIFS |  | 3+ (număr impar) | suma cu mai multe criterii (zona sumei întâi) |
| SUMPRODUCT |  | 1+ | înmulțește zonele element cu element și adună |
| SUMSQ |  | 1+ | suma pătratelor |
| SUMX2MY2, SUMX2PY2, SUMXMY2 |  | 2 | sume din două zone: x²−y², x²+y², (x−y)² |
| PRODUCT | PRODUS | 1+ | produsul numerelor (fără niciun număr: 0) |
| PERCENTOF |  | 2 | cât la sută din total e partea (ca fracție) |
| ROUND, ROUNDUP, ROUNDDOWN | ROTUNJIRE | 1–2 | rotunjire la N zecimale: la cel mai apropiat, în sus (dinspre zero), în jos (spre zero); N negativ = la zeci, sute… |
| INT |  | 1 | partea întreagă, în jos (−2,5 → −3) |
| TRUNC | TRUNCHIERE | 1–2 | taie zecimalele (−2,5 → −2), opțional la N zecimale |
| MROUND |  | 2 | rotunjire la cel mai apropiat multiplu |
| CEILING, CEILING.MATH, CEILING.PRECISE, ISO.CEILING |  | CEILING: 1–3; CEILING.MATH: 1–3; CEILING.PRECISE: 1–2; ISO.CEILING: 1–2 | rotunjire în sus la un multiplu (felurile diferă la numere negative) |
| FLOOR, FLOOR.MATH, FLOOR.PRECISE |  | FLOOR: 1–3; FLOOR.MATH: 1–3; FLOOR.PRECISE: 1–2 | rotunjire în jos la un multiplu |
| EVEN, ODD |  | 1 | rotunjire dinspre zero la următorul număr par / impar |
| ABS | ABSOLUT | 1 | valoarea fără semn |
| SIGN |  | 1 | semnul: −1, 0 sau 1 |
| MOD |  | 2 | restul împărțirii, cu semnul împărțitorului |
| QUOTIENT |  | 2 | partea întreagă a împărțirii |
| POWER |  | 2 | ridicare la putere |
| SQRT | RADICAL | 1 | radicalul (din negativ: #NUM!) |
| SQRTPI |  | 1 | radical din (număr × π) |
| EXP |  | 1 | e la puterea dată |
| LN, LOG10 |  | 1 | logaritmul natural / zecimal |
| LOG |  | 1–2 | logaritmul în baza dată (implicit 10) |
| PI |  | 0 | numărul π |
| RAND | ALEATOR | 0 | număr la întâmplare între 0 și 1 (se schimbă la fiecare calcul) |
| RANDBETWEEN | ALEATORINTRE | 2 | întreg la întâmplare între două valori |
| RANDARRAY |  | 0–5 | tabel de numere la întâmplare (se varsă) |
| FACT, FACTDOUBLE |  | 1 | factorialul n! și factorialul dublu n!! |
| COMBIN, COMBINA |  | 2 | combinări fără / cu repetiție |
| PERMUT, PERMUTATIONA |  | 2 | aranjamente fără / cu repetiție |
| MULTINOMIAL |  | 1+ | coeficientul multinomial |
| GCD, LCM |  | 1+ | cel mai mare divizor comun / cel mai mic multiplu comun |
| ROMAN, ARABIC |  | ROMAN: 1–2; ARABIC: 1 | număr → cifre romane și invers |
| BASE, DECIMAL |  | BASE: 2–3; DECIMAL: 2 | număr → text în baza 2–36 și invers |
| SERIESSUM |  | 4 | suma unei serii de puteri |
| SIN, COS, TAN, COT, SEC, CSC |  | 1 | funcțiile trigonometrice (unghiul în radiani) |
| ASIN, ACOS, ATAN, ACOT |  | 1 | funcțiile inverse |
| ATAN2 |  | 2 | unghiul punctului (x; y) |
| SINH, COSH, TANH, COTH, SECH, CSCH |  | 1 | funcțiile hiperbolice |
| ASINH, ACOSH, ATANH, ACOTH |  | 1 | inversele hiperbolice |
| DEGREES, RADIANS |  | 1 | radiani → grade și invers |
| SUBTOTAL |  | 2+ | calcul pe zonă cu funcția aleasă prin număr (1–11, sau 101–111 = fără rândurile ascunse de mână); rândurile ascunse de filtru nu intră niciodată |
| AGGREGATE |  | 3+ | ca SUBTOTAL, cu 19 funcții și opțiuni de sărit peste erori și rânduri ascunse |
| MDETERM, MINVERSE, MMULT, MUNIT |  | MDETERM: 1; MINVERSE: 1; MMULT: 2; MUNIT: 1 | matrice: determinantul, inversa, produsul, matricea unitate |

### 9.2 Statistică
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| AVERAGE | MEDIE | 1+ | media numerelor (fără niciun număr: #DIV/0!) |
| AVERAGEA |  | 1+ | media, cu textul = 0 și ADEVĂRAT = 1 |
| AVERAGEIF, AVERAGEIFS | MEDIEDACĂ | AVERAGEIF: 2–3; AVERAGEIFS: 3+ (număr impar) | media cu unul / mai multe criterii |
| MEDIAN | MEDIANA | 1+ | valoarea din mijloc |
| MODE, MODE.SNGL |  | 1+ | valoarea care apare cel mai des |
| MODE.MULT |  | 1+ | toate valorile cele mai dese (se varsă) |
| GEOMEAN, HARMEAN |  | 1+ | media geometrică / armonică |
| TRIMMEAN |  | 2 | media fără un procent din capete |
| COUNT | CONTOR | 1+ | câte numere |
| COUNTA |  | 1+ | câte celule nu sunt goale (și textul gol "" dintr-o formulă) |
| COUNTBLANK |  | 1+ | câte celule sunt goale (și cele cu "") |
| COUNTIF, COUNTIFS | CONTORDACĂ | COUNTIF: 2; COUNTIFS: 2+ (număr par) | câte îndeplinesc unul / mai multe criterii |
| MAX, MIN |  | 1+ | cel mai mare / mic număr (fără niciun număr: 0) |
| MAXA, MINA |  | 1+ | la fel, cu textul = 0 și valorile logice |
| MAXIFS, MINIFS |  | 3+ (număr impar) | maxim / minim cu criterii |
| LARGE, SMALL |  | 2 | al k-lea cel mai mare / mic |
| RANK, RANK.EQ, RANK.AVG |  | 2–3 | locul unei valori în listă (la egalitate: același loc / media locurilor) |
| PERCENTILE, PERCENTILE.INC, PERCENTILE.EXC |  | 2 | percentila (cu / fără capetele 0 și 1) |
| QUARTILE, QUARTILE.INC, QUARTILE.EXC |  | 2 | quartila |
| PERCENTRANK, PERCENTRANK.INC, PERCENTRANK.EXC |  | 2–3 | rangul procentual al unei valori |
| STDEV, STDEV.S, STDEVA |  | 1+ | abaterea standard a unui eșantion (STDEVA: cu textul și valorile logice) |
| STDEVP, STDEV.P, STDEVPA |  | 1+ | abaterea standard a întregii populații |
| VAR, VAR.S, VARA |  | 1+ | dispersia unui eșantion |
| VARP, VAR.P, VARPA |  | 1+ | dispersia populației |
| AVEDEV, DEVSQ |  | 1+ | abaterea medie absolută; suma pătratelor abaterilor |
| KURT, SKEW, SKEW.P |  | 1+ | aplatizarea; asimetria (eșantion / populație) |
| CORREL, PEARSON |  | 2 | coeficientul de corelație |
| RSQ |  | 2 | pătratul coeficientului de corelație |
| COVAR, COVARIANCE.P, COVARIANCE.S |  | 2 | covarianța (populație / eșantion) |
| SLOPE, INTERCEPT, STEYX |  | 2 | dreapta de regresie: panta, tăietura, eroarea standard |
| FORECAST, FORECAST.LINEAR |  | 3 | valoarea prezisă pe dreapta de regresie |
| TREND, GROWTH |  | 1–4 | valori pe dreapta / curba exponențială potrivită (se varsă) |
| LINEST, LOGEST |  | 1–4 | coeficienții regresiei liniare / exponențiale (se varsă) |
| FORECAST.ETS, FORECAST.ETS.CONFINT, FORECAST.ETS.SEASONALITY, FORECAST.ETS.STAT |  | FORECAST.ETS: 3–6; FORECAST.ETS.CONFINT: 4–7; FORECAST.ETS.SEASONALITY: 2–4; FORECAST.ETS.STAT: 3–6 | prognoză cu netezire exponențială (cu sezon): valoarea, intervalul de încredere, lungimea sezonului, parametrii |
| FREQUENCY |  | 2 | câte valori cad în fiecare interval (se varsă) |
| PROB |  | 3–4 | probabilitatea ca o valoare să cadă într-un interval |
| STANDARDIZE |  | 3 | valoarea standardizată (x − medie) / abatere |
| FISHER, FISHERINV |  | 1 | transformarea Fisher și inversa ei |
| NORM.DIST, NORMDIST, NORM.INV, NORMINV |  | NORM.DIST: 4; NORMDIST: 4; NORM.INV: 3; NORMINV: 3 | distribuția normală și inversa ei |
| NORM.S.DIST, NORMSDIST, NORM.S.INV, NORMSINV |  | NORM.S.DIST: 2; NORMSDIST: 1; NORM.S.INV: 1; NORMSINV: 1 | distribuția normală standard și inversa |
| PHI, GAUSS |  | 1 | densitatea normală standard; probabilitatea între medie și z |
| LOGNORM.DIST, LOGNORMDIST, LOGNORM.INV, LOGINV |  | LOGNORM.DIST: 3–4; LOGNORMDIST: 3–4; LOGNORM.INV: 3; LOGINV: 3 | distribuția lognormală și inversa |
| BINOM.DIST, BINOMDIST, BINOM.DIST.RANGE, BINOM.INV, CRITBINOM |  | BINOM.DIST: 4; BINOMDIST: 4; BINOM.DIST.RANGE: 3–4; BINOM.INV: 3; CRITBINOM: 3 | distribuția binomială, pe un interval, inversa |
| NEGBINOM.DIST, NEGBINOMDIST |  | 3–4 | distribuția binomială negativă |
| HYPGEOM.DIST, HYPGEOMDIST |  | 4–5 | distribuția hipergeometrică |
| POISSON, POISSON.DIST |  | 3 | distribuția Poisson |
| EXPON.DIST, EXPONDIST |  | 3 | distribuția exponențială |
| GAMMA, GAMMALN, GAMMALN.PRECISE |  | 1 | funcția gamma și logaritmul ei |
| GAMMA.DIST, GAMMADIST, GAMMA.INV, GAMMAINV |  | GAMMA.DIST: 4; GAMMADIST: 4; GAMMA.INV: 3; GAMMAINV: 3 | distribuția gamma și inversa |
| BETA.DIST, BETADIST, BETA.INV, BETAINV |  | BETA.DIST: 4–6; BETADIST: 3–5; BETA.INV: 3–5; BETAINV: 3–5 | distribuția beta și inversa |
| WEIBULL, WEIBULL.DIST |  | 4 | distribuția Weibull |
| CHISQ.DIST, CHISQ.DIST.RT, CHISQDIST, CHIDIST |  | CHISQ.DIST: 3; CHISQ.DIST.RT: 2; CHISQDIST: 2–3; CHIDIST: 2 | distribuția hi-pătrat (stânga / coada dreaptă) |
| CHISQ.INV, CHISQ.INV.RT, CHISQINV, CHIINV |  | 2 | inversa hi-pătrat |
| CHISQ.TEST, CHITEST |  | 2 | testul hi-pătrat |
| T.DIST, T.DIST.2T, T.DIST.RT, TDIST |  | T.DIST: 3; T.DIST.2T: 2; T.DIST.RT: 2; TDIST: 3 | distribuția Student |
| T.INV, T.INV.2T, TINV |  | 2 | inversa Student |
| T.TEST, TTEST |  | 4 | testul Student |
| F.DIST, F.DIST.RT, FDIST |  | F.DIST: 4; F.DIST.RT: 3; FDIST: 3–4 | distribuția F |
| F.INV, F.INV.RT, FINV |  | 3 | inversa F |
| F.TEST, FTEST |  | 2 | testul F |
| Z.TEST, ZTEST |  | 2–3 | testul z |
| CONFIDENCE, CONFIDENCE.NORM, CONFIDENCE.T |  | 3 | marja intervalului de încredere (normal / Student) |
| ERF, ERF.PRECISE, ERFC, ERFC.PRECISE |  | ERF: 1–2; ERF.PRECISE: 1; ERFC: 1; ERFC.PRECISE: 1 | funcția de eroare și complementara ei |

### 9.3 Text
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| LEN | LUNGIME | 1 | câte litere are textul |
| LEFT, RIGHT |  | 1–2 | primele / ultimele N litere (implicit 1) |
| MID |  | 3 | N litere de la poziția dată |
| LENB, LEFTB, RIGHTB, MIDB, FINDB, SEARCHB, REPLACEB |  | LENB: 1; LEFTB: 1–2; RIGHTB: 1–2; MIDB: 3; FINDB: 2–3; SEARCHB: 2–3; REPLACEB: 4 | la fel, numărând octeți (pentru scrieri cu litere duble) |
| UPPER, LOWER, PROPER | MAJUSCULE, MINUSCULE | 1 | MAJUSCULE, minuscule, Prima Literă Mare (cu diacriticele românești) |
| TRIM |  | 1 | scoate spațiile de la capete și pe cele duble |
| CLEAN |  | 1 | scoate semnele care nu se tipăresc |
| FIND |  | 2–3 | poziția unui text (ține cont de litere mari / mici) |
| SEARCH |  | 2–3 | poziția unui text (nu ține cont; primește * și ?) |
| SUBSTITUTE | SUBSTITUIRE | 3–4 | înlocuiește un text cu altul (toate aparițiile sau a N-a) |
| REPLACE |  | 4 | înlocuiește N litere de la o poziție |
| REPT |  | 2 | repetă textul de N ori |
| CONCAT, CONCATENATE | CONCATENARE | 1+ | lipește textele (CONCAT primește și zone) |
| TEXTJOIN |  | 3+ | lipește cu un despărțitor, opțional sărind golurile |
| TEXT |  | 2 | număr → text după un cod de format („#,##0.00”, „dd.mm.yyyy”), afișat românește (1.234,50) |
| FIXED |  | 1–3 | număr → text cu N zecimale și puncte de mii |
| DOLLAR |  | 1–2 | număr → text ca sumă de bani |
| VALUE | VALOARE | 1 | text → număr (primește și virgula zecimală, datele, procentele) |
| NUMBERVALUE |  | 1–3 | text → număr cu despărțitorii aleși |
| T |  | 1 | textul, sau "" dacă nu e text |
| EXACT |  | 2 | două texte identice, cu litere mari / mici |
| CHAR, CODE | CAR, COD | 1 | codul semnului → semnul și invers |
| UNICHAR, UNICODE |  | 1 | la fel, pentru tot Unicode |
| TEXTBEFORE, TEXTAFTER |  | 2–6 | textul dinainte / de după un despărțitor |
| TEXTSPLIT |  | 2–6 | taie textul pe coloane și rânduri (se varsă) |
| ARRAYTOTEXT, VALUETOTEXT |  | 1–2 | tabel / valoare → text |
| REGEXTEST, REGEXEXTRACT, REGEXREPLACE |  | REGEXTEST: 2–3; REGEXEXTRACT: 2–4; REGEXREPLACE: 3–5 | expresii regulate: se potrivește?, scoate bucata, înlocuiește |
| ASC, JIS, DBCS |  | 1 | semne late ↔ înguste (scrieri asiatice) |
| PHONETIC |  | 1 | textul de pronunție (aici: textul însuși) |
| BAHTTEXT |  | 1 | numărul în cuvinte, în limba thai |
| ROT13 |  | 1 | codul ROT13 (literele mutate cu 13) |
| DETECTLANGUAGE |  | 1 | limba textului, cod de două litere, ghicită fără internet |

### 9.4 Dată și oră
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| TODAY, NOW | AZI, ACUM | 0 | data de azi; data și ora de acum (se schimbă singure) |
| DATE | DATA | 3 | numărul zilei din an, lună, zi (luna 13 = ianuarie anul următor) |
| TIME | TIMP | 3 | fracția de zi din oră, minut, secundă (12:00 = 0,5) |
| DATEVALUE, TIMEVALUE |  | 1 | text → numărul zilei / fracția de zi |
| YEAR, MONTH, DAY | AN, LUNA, ZI | 1 | anul, luna, ziua |
| HOUR, MINUTE, SECOND | ORA, SECUNDĂ | 1 | ora, minutul, secunda |
| WEEKDAY | ZIUASĂPTĂMÂNII | 1–2 | ziua săptămânii (felul 1: duminică = 1; felul 2: luni = 1; …) |
| WEEKNUM, ISOWEEKNUM, ISO.WEEKNUM |  | 1–2 | numărul săptămânii (ISO: săptămâna începe luni) |
| EDATE, EOMONTH |  | 2 | data peste N luni; ultima zi a lunii de peste N luni |
| DATEDIF |  | 3 | diferența dintre două date în zile, luni sau ani ("d", "m", "y", "md", "ym", "yd") |
| DAYS, DAYS360 | ZILE, ZILE360 | DAYS: 2; DAYS360: 2–3 | zile între două date (DAYS360: anul de 360 de zile) |
| YEARFRAC |  | 2–3 | partea de an dintre două date, după baza aleasă |
| NETWORKDAYS, NETWORKDAYS.INTL |  | NETWORKDAYS: 2–3; NETWORKDAYS.INTL: 2–4 | zile lucrătoare între două date (cu sărbători; .INTL: alt weekend) |
| WORKDAY, WORKDAY.INTL |  | WORKDAY: 2–3; WORKDAY.INTL: 2–4 | data după N zile lucrătoare |
| DAYSINMONTH, DAYSINYEAR, WEEKSINYEAR, ISLEAPYEAR |  | 1 | zilele lunii / anului, săptămânile anului, an bisect |
| MONTHS, WEEKS, YEARS |  | 3 | luni / săptămâni / ani întregi între două date |
| EASTERSUNDAY |  | 1 | data Paștelui catolic în anul dat |
| PASTE |  | 1 | data Paștelui ortodox (anii 1900–2099) |

### 9.5 Logice și funcții proprii (LAMBDA)
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| IF | DACĂ | 1–3 | alege după o condiție (fără al treilea argument și condiția falsă: FALS) |
| IFS |  | 2+ (număr par) | prima condiție adevărată |
| SWITCH |  | 3+ | alege după valoare, cu rezervă la sfârșit |
| AND, OR, XOR, NOT | ȘI, SAU, NU | AND: 1+; OR: 1+; XOR: 1+; NOT: 1 | și, sau, sau-exclusiv, nu |
| TRUE, FALSE |  | 0 | valorile logice |
| IFERROR, IFNA | DACĂEROARE | 2 | altă valoare în loc de orice eroare / doar de #N/A |
| LET |  | 3+ (număr impar) | nume pentru rezultate intermediare: LET(nume; valoare; …; calcul) |
| LAMBDA |  | 1+ | funcție proprie; se folosește în LET și în MAP, REDUCE…; apelul direct LAMBDA(…)(…) dă #EROARE! |
| ISOMITTED |  | 1 | parametrul unui LAMBDA n-a primit valoare |
| MAP |  | 2+ | LAMBDA pe fiecare celulă (se varsă) |
| REDUCE |  | 3 | strânge zona într-o valoare |
| SCAN |  | 3 | ca REDUCE, cu totalul după fiecare pas (se varsă) |
| BYROW, BYCOL |  | 2 | câte un rezultat pe rând / coloană (se varsă) |
| MAKEARRAY |  | 3 | tabel calculat din rând și coloană (se varsă) |

### 9.6 Căutare și referințe
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| VLOOKUP, HLOOKUP | CĂUTAREV, CĂUTAREH | 3–4 | caută în prima coloană / primul rând și întoarce de pe aceeași linie (al 4-lea argument FALS = potrivire exactă) |
| XLOOKUP | CĂUTAREX | 3–6 | căutare în orice direcție, cu valoare de rezervă și feluri de potrivire |
| LOOKUP | CĂUTARE | 2–3 | căutare aproximativă într-o listă crescătoare |
| MATCH | POTRIVIRE | 2–3 | poziția valorii (0 = exact, 1 / −1 = listă ordonată) |
| XMATCH |  | 2–4 | poziția, cu felurile din XLOOKUP |
| INDEX |  | 2–3 | valoarea de la rândul și coloana date |
| CHOOSE | ALEGE | 2+ | a N-a valoare din listă |
| OFFSET | DEPLASARE | 3–5 | zona mutată cu N rânduri și coloane, cu mărimea dată |
| INDIRECT |  | 1–2 | referința scrisă ca text („Date!C5”, și felul R1C1) |
| ADDRESS | ADRESĂ | 2–5 | adresa ca text ($B$3) |
| ROW, COLUMN | RÂND, COLOANĂ | 0–1 | numărul rândului / coloanei (fără argument: al celulei formulei) |
| ROWS, COLUMNS | RÂNDURI, COLOANE | 0–1 | câte rânduri / coloane are zona |
| AREAS |  | 1 | câte zone are o unire de zone |
| FORMULA |  | 1 | textul formulei din celula dată |
| HYPERLINK |  | 1–2 | legătură: arată textul, ține adresa |
| GETPIVOTDATA |  | 2+ | o valoare dintr-un tabel pivot (vezi `pivots`) |
| IMAGE | IMAGINE | 1–5 | poză în celulă de la o adresă web (vezi §7) |

### 9.7 Matrice dinamice (rezultatul se varsă în celulele vecine)
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| SORT, SORTBY |  | SORT: 1–4; SORTBY: 2+ | zona sortată (după coloana / altă zonă dată) |
| UNIQUE |  | 1–3 | valorile fără repetări (sau doar cele care apar o dată) |
| FILTER |  | 2–3 | rândurile care îndeplinesc condiția (nimic găsit: #CALC! sau al treilea argument) |
| SEQUENCE |  | 1–4 | șir de numere pe rânduri și coloane |
| TRANSPOSE |  | 1 | rândurile devin coloane |
| TAKE, DROP |  | 2–3 | primele / ultimele N rânduri / coloane păstrate sau scoase |
| CHOOSECOLS, CHOOSEROWS |  | 2+ | coloanele / rândurile alese |
| VSTACK, HSTACK |  | 1+ | zone puse una sub alta / una lângă alta |
| TOCOL, TOROW |  | 1–3 | zona întinsă pe o coloană / un rând |
| WRAPROWS, WRAPCOLS |  | 2–3 | o listă așezată pe rânduri / coloane de câte N |
| EXPAND |  | 2–4 | zona mărită, cu umplere |
| TRIMRANGE |  | 1–3 | zona fără rândurile și coloanele goale de la margini |
| GROUPBY, PIVOTBY |  | GROUPBY: 3–8; PIVOTBY: 4–11 | rezumat pe grupuri (pe rânduri; pe rânduri și coloane), ca un tabel pivot într-o formulă |

### 9.8 Baze de date (tabel cu cap + zonă de criterii)
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| DSUM, DAVERAGE, DCOUNT, DCOUNTA, DMAX, DMIN, DPRODUCT |  | 3 | suma, media, numărul, maximul… pe rândurile care îndeplinesc criteriile |
| DSTDEV, DSTDEVP, DVAR, DVARP |  | 3 | abaterea și dispersia pe rândurile alese |
| DGET |  | 3 | singura valoare care îndeplinește criteriile |

### 9.9 Financiare
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| PMT | PLATĂ | 3–5 | rata (plata pe perioadă) a unui împrumut |
| IPMT, PPMT |  | 4–6 | partea de dobândă / de principal dintr-o rată |
| CUMIPMT, CUMPRINC |  | 6 | dobânda / principalul plătite între două perioade |
| ISPMT |  | 4 | dobânda dintr-o perioadă, cu principal egal |
| FV, PV |  | 3–5 | valoarea viitoare / actuală |
| NPER |  | 3–5 | numărul de perioade |
| RATE |  | 3–6 | dobânda pe perioadă |
| NPV, XNPV |  | NPV: 2+; XNPV: 3 | valoarea actuală netă (la intervale egale / la datele date) |
| IRR, XIRR, MIRR |  | IRR: 1–2; XIRR: 2–3; MIRR: 3 | rata internă de rentabilitate (simplă, la date, modificată) |
| FVSCHEDULE |  | 2 | valoarea viitoare cu dobânzi diferite pe perioade |
| EFFECT, NOMINAL |  | 2 | dobânda efectivă ↔ nominală |
| RRI, PDURATION |  | 3 | rata echivalentă; câte perioade până la o valoare |
| SLN, SYD, DB, DDB, VDB |  | SLN: 3; SYD: 4; DB: 4–5; DDB: 4–5; VDB: 5–7 | amortizarea: liniară, după suma anilor, degresivă (fixă, dublă, pe perioadă variabilă) |
| AMORLINC, AMORDEGRC |  | 6–7 | amortizarea pe perioade contabile |
| ACCRINT, ACCRINTM |  | ACCRINT: 6–8; ACCRINTM: 3–5 | dobânda acumulată a unei obligațiuni |
| PRICE, PRICEDISC, PRICEMAT |  | PRICE: 6–7; PRICEDISC: 4–5; PRICEMAT: 5–6 | prețul obligațiunii (cu cupon, cu discount, cu dobânda la scadență) |
| YIELD, YIELDDISC, YIELDMAT |  | YIELD: 6–7; YIELDDISC: 4–5; YIELDMAT: 5–6 | randamentul obligațiunii |
| DURATION, MDURATION |  | 5–6 | durata (Macaulay / modificată) |
| COUPDAYBS, COUPDAYS, COUPDAYSNC, COUPNCD, COUPNUM, COUPPCD |  | 3–4 | zilele și datele cupoanelor |
| ODDFPRICE, ODDFYIELD, ODDLPRICE, ODDLYIELD |  | ODDFPRICE: 8–9; ODDFYIELD: 8–9; ODDLPRICE: 7–8; ODDLYIELD: 7–8 | preț și randament cu prima / ultima perioadă neregulată |
| DISC, INTRATE, RECEIVED |  | 4–5 | rata de discount, dobânda, suma primită la scadență |
| TBILLEQ, TBILLPRICE, TBILLYIELD |  | 3 | bonuri de trezorerie |
| DOLLARDE, DOLLARFR |  | 2 | preț în fracție ↔ zecimal |
| EUROCONVERT |  | 3–5 | conversie între monedele înlocuite de euro, la cursurile fixe |

### 9.10 Inginerie
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| BIN2DEC, BIN2HEX, BIN2OCT, DEC2BIN, DEC2HEX, DEC2OCT, HEX2BIN, HEX2DEC, HEX2OCT, OCT2BIN, OCT2DEC, OCT2HEX |  | 1–2 | conversii între bazele 2, 8, 10 și 16 (cu numere negative în complement, cum e obiceiul) |
| BITAND, BITOR, BITXOR, BITLSHIFT, BITRSHIFT |  | 2 | operații pe biți |
| DELTA, GESTEP |  | 1–2 | egalitate de numere; pragul |
| CONVERT |  | 3 | conversie de unități de măsură („km” → „m”, grade C → F…) |
| COMPLEX |  | 2–3 | numărul complex din partea reală și imaginară, ca text („1+2i”) |
| IMREAL, IMAGINARY, IMABS, IMARGUMENT, IMCONJUGATE |  | 1 | părțile, modulul, argumentul, conjugatul |
| IMSUM, IMSUB, IMPRODUCT, IMDIV, IMPOWER, IMSQRT |  | IMSUM: 1+; IMSUB: 2; IMPRODUCT: 1+; IMDIV: 2; IMPOWER: 2; IMSQRT: 1 | operațiile cu numere complexe |
| IMEXP, IMLN, IMLOG10, IMLOG2 |  | 1 | exponențiala și logaritmii complecși |
| IMSIN, IMCOS, IMTAN, IMCOT, IMSEC, IMCSC, IMSINH, IMCOSH, IMSECH, IMCSCH |  | 1 | trigonometria complexă |
| BESSELI, BESSELJ, BESSELK, BESSELY |  | 2 | funcțiile Bessel |

### 9.11 Informații
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| ISBLANK |  | 1 | celula e goală |
| ISNUMBER, ISTEXT, ISNONTEXT, ISLOGICAL |  | 1 | felul valorii |
| ISERROR, ISERR, ISNA | ESTEEROARE | 1 | e eroare (orice / în afară de #N/A / doar #N/A) |
| ISEVEN, ISODD |  | 1 | par / impar |
| ISREF, ISFORMULA |  | 1 | e referință; celula are formulă |
| N |  | 1 | valoarea ca număr (text = 0) |
| NA |  | 0 | eroarea #N/A |
| TYPE |  | 1 | felul: 1 număr, 2 text, 4 logic, 16 eroare, 64 tabel |
| ERROR.TYPE |  | 1 | numărul erorii (1 #NULL!, 2 #DIV/0!, 3 #VALUE!, 4 #REF!, 5 #NAME?, 6 #NUM!, 7 #N/A…); nu e în lista ferestrei, dar merge |
| ERRORTYPE |  | 1 | numărul erorii după codurile altei aplicații (#DIV/0! = 532, #N/A = 32767…) |
| CELL |  | 1–2 | informații despre o celulă (adresa, rândul, coloana, conținutul…) |
| INFO |  | 1 | informații despre mediu |
| SHEET, SHEETS |  | 0–1 | al câtelea e foaia; câte foi are registrul |

### 9.12 Web
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| WEBSERVICE |  | 1 | textul de la o adresă http / https (până vine: #BUSY!) |
| FILTERXML |  | 2 | scoate valori dintr-un text XML |
| ENCODEURL |  | 1 | textul pregătit pentru o adresă web |

### 9.13 Funcții pentru România (proprii suitei)
| Funcția | Nume românesc | Argumente | Ce face |
|---|---|---|---|
| VALIDCNP |  | 1 | codul numeric personal are cifra de control corectă |
| VALIDCUI |  | 1 | codul fiscal al unei firme are cifra de control corectă |
| VALIDIBAN |  | 1 | codul IBAN e corect (verificarea mod 97) |
| SUMAINLITERE |  | 1–2 | suma scrisă în cuvinte, în lei și bani (ca pe chitanțe) |
| LITERE |  | 1 | numărul scris în cuvinte, românește |

