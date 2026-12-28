# Formatul Docs: `.sdoc` (documentul)

Scris de agentul `suita-os`, 23 dec 2026 (pasul 3a din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026).
Descriere scrisă de noi, din citirea modulului Docs; niciun rând de cod din suită. Fișierele de probă din `suita-os/formate/probe/docs/` sunt inventate de noi și au fost trecute prin cititorul suitei (rezultatele în §9).

## 1. Pe scurt
- Un document = **un fișier text JSON în UTF-8**, extensia `.sdoc`, `format: "suite-doc"`, `version: 1`. Suita îl scrie pe un singur rând, fără spații; orice JSON valid e primit.
- Conținutul e un **arbore de noduri** (§3): documentul are blocuri (paragrafe, titluri, liste, tabele, poze…), blocurile au text și noduri mici în rând (note de subsol, casete de bifat…). Peste text stau **semne** (§4): aldin, culoare, legătură, comentariu, modificare urmărită.
- Așezarea în pagină (hârtia, marginile, antetul, filigranul, proprietățile, protecția, stilurile, macrocomenzile) stă separat, în `page` (§5).
- Pozele stau **în fișier**, ca `data:image/…;base64`. Graficele, diagramele, ecuațiile, formele, pictogramele, textul artistic și modelele 3D sunt **tot poze**, cu „rețeta” lor alături (§3.5): un cititor din OS poate arăta poza fără să știe rețeta.
- Listele generate (cuprins, tabel de figuri, index, tabel de autorități, bibliografie) **nu au conținut în fișier**: sunt doar un semn „aici vine lista”; cititorul le face singur din document (§3.6).
- Forma arborelui e cea a bibliotecii de editare folosite de suită (licență MIT), dar descrierea de aici e completă: un cititor din OS nu are nevoie de bibliotecă.

## 2. Câmpurile de sus
| Câmp | Tip | Obligatoriu | Ce ține |
|---|---|---|---|
| `format` | text | **da**, exact `"suite-doc"` | altceva → refuz („Fișierul nu este un document…”) |
| `version` | număr | se scrie mereu `1` | **nu se verifică** la citire (§8) |
| `content` | obiect, nodul `doc` | **da**, cu `type: "doc"` | tot conținutul (§3) |
| `page` | obiect | nu | așezarea în pagină și restul (§5); lipsește când totul e implicit |
| `updatedAt` | text, dată ISO 8601 cu `Z` | se scrie mereu | momentul salvării; la citire nu contează |

Orice alt câmp de sus se pierde la citire.
Exemplu minim (`probe/docs/minim.sdoc`):
```json
{"format":"suite-doc","version":1,"content":{"type":"doc","content":[{"type":"paragraph","content":[{"type":"text","text":"Bună ziua!"}]}]},"updatedAt":"2026-12-23T09:00:00.000Z"}
```
Documentul nou, gol, e `{"type":"doc","content":[{"type":"paragraph"}]}`.

## 3. Nodurile
Un nod e un obiect `{"type": …, "attrs": {…}, "content": […]}`; `attrs` și `content` pot lipsi. Textul e nodul `{"type":"text","text":"…","marks":[…]}` (textul **nu** poate fi gol, §8).
**Atributele lipsă iau valoarea implicită** din tabelele de mai jos. Suita, la salvare, scrie **toate** atributele, și pe cele implicite (vezi `bogat.salvat-de-suita.sdoc`); un fișier scris de mână poate să le lase deoparte.

### 3.1 Ce poate sta în ce
| Nod | Ce conține |
|---|---|
| `doc` | unul sau mai multe blocuri |
| `paragraph`, `heading` | text și noduri în rând (poate fi gol) |
| `blockquote`, `textBox`, `tableCell`, `tableHeader` | unul sau mai multe blocuri |
| `bulletList`, `orderedList` | unul sau mai multe `listItem` |
| `listItem` | întâi un `paragraph`, apoi orice blocuri (de exemplu o listă mai adâncă) |
| `codeBlock` | doar text, **fără semne** (rândurile despărțite de `\n`) |
| `table` | unul sau mai multe `tableRow` |
| `tableRow` | celule `tableCell` / `tableHeader` |

**Blocuri:** `paragraph`, `heading`, `blockquote`, `bulletList`, `orderedList`, `codeBlock`, `horizontalRule`, `pageBreak`, `columnBreak`, `sectionBreak`, `table`, `image`, `textBox`, `tableOfContents`, `tableOfFigures`, `docIndex`, `docAuthorities`, `bibliography`.
**În rând:** `text`, `hardBreak`, `tabChar`, `footnote`, `bookmark`, `captionNum`, `formCheck`, `formDrop`, `formDate`, `indexEntry`, `authEntry`, `citation`. Toate în afară de `text` sunt „atomi”: un singur semn pe ecran, fără conținut propriu.
Atenție: `image` e **bloc**, nu stă în mijlocul unui rând.

### 3.2 Paragraful și titlul (`paragraph`, `heading`)
Amândouă au aceleași atribute de paragraf; `heading` mai are `level`, `paragraph` mai are `pstyle`.
| Atribut | Implicit | Ce înseamnă |
|---|---|---|
| `level` (doar titlu) | 1 | nivelul titlului; meniul dă 1–6 |
| `pstyle` (doar paragraf) | null | `"title"` = Titlu document, `"subtitle"` = Subtitlu, `"caption"` = Legendă; nu intră în cuprins |
| `cstyle` | null | stilul creat de om: id-ul lui din `page.styles.custom` (§5.3) |
| `textAlign` | null (= stânga) | `"left"`, `"center"`, `"right"`, `"justify"` |
| `lineHeight` | null | distanța dintre rânduri, ca text: `"1"`, `"1.15"`, `"1.5"`, `"2"`, `"2.5"`, `"3"`. Un rând „1” = 1,2 × mărimea literei |
| `indent` | 0 | retragerea la stânga, în **trepte de 1,25 cm** (0–8, poate avea zecimale) |
| `indentRight` | null | retragerea la dreapta, în cm (0–15) |
| `firstLine` | null | prima linie, în cm (−10…10); **negativ = rând agățat** |
| `spaceBefore`, `spaceAfter` | null | spațiul înainte / după, în **puncte** (0–1584) |
| `keepNext` | false | ține paragraful pe aceeași pagină cu următorul |
| `keepLines` | false | nu rupe paragraful între pagini |
| `noWidow` | false | **oprește** paza de rânduri singure (văduve / orfane) |
| `tabStops` | null | opririle de tabulator, text: bucăți despărțite de spațiu, fiecare `<cm><aliniere>[umplere]`; alinierea `l` stânga, `c` centru, `r` dreapta, `d` la virgulă; umplerea `.` puncte, `-` liniuțe, `_` linie. Exemplu: `"8c 15d."`. Fără opriri: din 1,25 în 1,25 cm |
| `box` | false | paragraful are chenar; paragrafele vecine cu chenar se văd ca o singură casetă |
| `boxLook` | null (= chenar complet, subțire, gri `#6b6b80`) | `laturi-linie-culoare`: laturi `all`/`top`/`bottom`/`tb`/`left`, linie `single`/`thick`/`double`/`dashed`/`dotted`, culoare 6 cifre hexa fără `#`. Exemplu `"tb-double-2563eb"` |
| `shade` | null | fundalul paragrafului, `#rrggbb` |
| `dropCap` | false | letrină: prima literă mare, pe 3 rânduri |
| `pchange` | `""` | schimbare urmărită a paragrafului, ca **text JSON**: `{"author","date","old":{…}}`, unde `old` spune cum era (`type`, `level`, `textAlign`, `indent`, `indentRight`, `firstLine`, `spaceBefore`, `spaceAfter`, `lineHeight`; câmpurile lipsă nu s-au schimbat). Respingerea readuce `old` |

Mărimea literei fără mărime scrisă: 11 pt în paragraf; titlurile 1, 2, 3: 21, 16,5, 13,5 pt; restul 11 pt.

### 3.3 Celelalte blocuri
| Nod | Atribute (implicit) | Ce e |
|---|---|---|
| `blockquote` | — | citat (blocuri retrase) |
| `bulletList` | `listStyle` (null = `disc` •) | buline: `disc`, `circle` ◦, `square` ▪, `check` ✓, `dash` –, `arrow` ➢ |
| `orderedList` | `start` (1), `listStyle` (null = `decimal`), `type` (null, nefolosit) | numerotare: `decimal` 1., `decimal-paren` 1), `lower-alpha` a., `upper-alpha` A., `lower-roman` i., `upper-roman` I., `outline` 1. / 1.1. / 1.1.1. |
| `listItem` | — | un element; listele adânci stau în el |
| `codeBlock` | `language` (null) | bloc de cod, scris cu litere de mașină |
| `horizontalRule` | — | linie orizontală |
| `pageBreak` | — | pagină nouă |
| `columnBreak` | — | coloană nouă (când pagina are coloane) |
| `sectionBreak` | `kind` (`"nextPage"`), `orient` (`""`), `margin` (0), `hdr` (null), `ftr` (null) | începe o secțiune nouă. `kind`: `nextPage`, `continuous` (pe aceeași pagină), `evenPage`, `oddPage`. `orient`: `""` = ca documentul, `portrait`, `landscape`. `margin`: mm (5–60), 0 = ca documentul. `hdr` / `ftr`: antetul / subsolul propriu al secțiunii de după; **null = la fel ca secțiunea dinainte** |
| `textBox` | `align` (`"wrapRight"`), `width` (240), `border` (`"#6b6b80"`), `fill` (`""`) | casetă de text cu blocuri; `align`: `wrapLeft` / `wrapRight` (textul curge pe lângă), `left` / `center` / `right` (pe rândul ei); `width` în pixeli (80–650); `border` `""` = fără chenar; `fill` `""` = fără fundal |

### 3.4 Tabelele
**`table`** (toate implicit null):
| Atribut | Ce înseamnă |
|---|---|
| `borders` | `"none"` = fără linii (pe ecran punctate, la tipărire nimic) |
| `bset` | ce linii se văd: null = toate, `outer` = doar conturul, `inner` = doar în interior, `horiz` = doar orizontale |
| `bstyle` | felul liniilor: null = subțire, `thick`, `double`, `dashed`, `dotted` |
| `bcolor` | culoarea liniilor, `#rrggbb` |
| `align` | tabelul mai îngust decât pagina: null = stânga, `center`, `right` |
| `fit` | `"content"` = cât textul, nu pe toată lățimea |
| `indent` | retragerea de la stânga, cm (0–10) |
| `pad` | spațiul din celule, cm, pe toate laturile |
| `wrap` | `"around"` = textul de după curge pe lângă tabel |
| `altTitle`, `altDesc` | textul alternativ (titlu, descriere), pentru cititoarele de ecran |
| `tableStyle`, `tableOpts` | stilul ales din galerie (`gri`, `albastru`, `verde`, `portocaliu`, `rosu`, `mov`, `turcoaz`, `galben`) și opțiunile lui, litere: `h` antet, `b` rânduri alternante, `f` prima coloană, `t` total, `l` ultima coloană, `c` coloane alternante. **Culorile sunt deja scrise pe celule** (`backgroundColor`): cititorul nu are nevoie de stil ca să le arate |
| `linkPath`, `linkSheet` | tabelul vine dintr-o foaie de calcul: calea fișierului și numele foii; suita poate aduce tabelul la zi. Valorile sunt deja în celule |

**`tableRow`**: `repeatHeader` (false; rândurile de sus marcate se repetă pe fiecare pagină), `rowHeight` (null; înălțimea minimă, cm), `noSplit` (false; rândul nu se rupe între pagini).
**`tableCell`** și **`tableHeader`** (antetul): `colspan` (1), `rowspan` (1), `colwidth` (null sau listă de lățimi în pixeli, câte una pe fiecare coloană acoperită), `backgroundColor` (null, `#rrggbb`), `verticalAlign` (null = sus, `middle`, `bottom`), `cellLines` (null sau patru laturi despărțite de `|`, în ordinea **sus | dreapta | jos | stânga**; o latură e `""` = ca tabelul, `none` = fără linie, sau `<fel> #rrggbb`, de exemplu `"single #c00000|||none"`).

### 3.5 Pozele (`image`)
| Atribut | Implicit | Ce înseamnă |
|---|---|---|
| `src` | null | poza, `data:image/…;base64,…` (PNG, JPEG…) |
| `alt`, `title` | null | textul alternativ și titlul |
| `width` | null (= mărimea pozei) | lățimea în pixeli pe pagină (cel puțin 40); înălțimea urmează proporția |
| `align` | `"center"` | `left`, `center`, `right`, `wrapLeft` / `wrapRight` (textul curge pe lângă), `front` (în fața textului), `behind` (în spatele textului) |
| `dx`, `dy`, `z` | 0 | pentru `front` / `behind`: mutarea față de locul ei (pixeli, ±4000) și ordinea între poze (0–9999) |
| `caption` | `""` | legenda de sub poză (cel mult 300 de semne); face corp comun cu poza |
| `chart`, `diagram`, `equation`, `shape`, `icon`, `wordart`, `model3d` | null | **rețeta**, ca text JSON, pentru poza făcută de suită: grafic (`t` felul, `title`, `cells` tabelul de valori, plus aspectul), diagramă (`k` felul, `items`, `color`), ecuație (`src` textul ei), formă, pictogramă, text artistic, model 3D. Doar pentru a o putea schimba; **poza din `src` e deja desenată** |

### 3.6 Listele generate (blocuri fără conținut)
| Nod | Atribute (implicit) | Ce face cititorul |
|---|---|---|
| `tableOfContents` | `levels` (3), `pages` (true) | cuprinsul: titlurile de nivel 1…`levels`, cu numerele paginilor dacă `pages` |
| `tableOfFigures` | `label` (`""`) | lista legendelor cu acea etichetă (`captionNum.label`, de exemplu „Figura”) |
| `docIndex` | — | indexul alfabetic din toate `indexEntry` |
| `docAuthorities` | `cat` (0 = toate), `passim` (true) | tabelul de autorități din `authEntry`; de la 5 pagini diferite se scrie „passim” |
| `bibliography` | `style` (`"apa"`) | lista surselor din toate `citation`, în stilul `apa` / `mla` / `iso` |

### 3.7 Nodurile în rând
| Nod | Atribute (implicit) | Ce e |
|---|---|---|
| `hardBreak` | — | rând nou în același paragraf |
| `tabChar` | — | un tabulator; lățimea vine din `tabStops` |
| `footnote` | `text` (`""`), `end` (false) | nota: în text un număr mic, numerotat singur în ordine; textul notei e **text simplu** în `text`. `end: true` = notă de final (numerotare separată i, ii, iii) |
| `bookmark` | `name` (`""`) | semn de carte, ținta legăturilor `#nume`; numele care încep cu `_` sunt ascunse (puse singure de suită) |
| `captionNum` | `label` (`"Figura"`), `n` (1) | numărul unei legende („Figura 1”); **`n` se renumerotează singur la deschidere**, în ordinea din document, separat pe fiecare etichetă |
| `formCheck` | `checked` (false) | casetă de bifat ☐ / ☒ |
| `formDrop` | `items` (`""`), `value` (`""`) | listă de ales: variantele despărțite de `\n`; `value` = varianta aleasă (gol → „Alegeți un element.”) |
| `formDate` | `value` (`""`) | o dată, păstrată `AAAA-LL-ZZ`, arătată `zz.LL.aaaa` (gol → „Alegeți o dată.”) |
| `indexEntry` | `term`, `sub` (`""`) | intrare de index (termenul și sub-termenul), nevăzută la tipărire |
| `authEntry` | `long`, `short` (`""`), `cat` (1) | citare de autoritate; `cat` 1–7: jurisprudență, legi, alte surse, reguli, doctrină, regulamente, prevederi constituționale |
| `citation` | `src` (`""`), `page` (`""`), `style` (`"apa"`) | citare; `src` = sursa ca **text JSON**: `id`, `kind` (`book` / `article` / `web`), `author` („Nume, Prenume” despărțiți de `;`), `title`, `year`, `publisher`, `city`, `journal`, `pages`, `url`. Pe ecran se scrie „(Popescu & Ionescu, 2024, p. 12)” |

## 4. Semnele de peste text (`marks`)
Un semn e `{"type": …, "attrs": {…}}`. La citire suita **le pune în ordinea de mai jos** (ordinea din fișier nu contează). Două semne de același fel pe același text nu se pot, cu excepția comentariilor și a câmpurilor.
| Semn | Atribute (implicit) | Ce e |
|---|---|---|
| `link` | `href` (null), `xref` (null) | legătură: `https://…`, `mailto:…` sau `#nume` (un semn de carte). `xref` = trimitere care ține minte ce arată: `text`, `label`, `page`, `pos` („mai sus / mai jos”) |
| `textStyle` | toate null: `fontFamily`, `fontSize`, `color`, `fontVariant`, `textTransform`, `letterSpacing`, `proofLang`, `ligatures`, `textEffect` | fontul (nume), mărimea (`"14pt"`; se primește și `px`), culoarea (`#rrggbb`), `small-caps` = majuscule mici, `uppercase` = afișat cu majuscule (textul rămâne cum e scris), spațierea literelor (`"-0.5pt"`, `"2pt"`), limba de verificare (`"en-US"`…, `"none"` = nu verifica), ligaturile (`none`, `standard`, `standardContextual`, `historicalDiscretional`, `all`), efectul (`outline`, `shadow`, `outline-shadow`, `emboss`, `imprint`, `glow`) |
| `bold`, `code`, `italic`, `strike` | — | aldin, cod (**exclude orice alt semn**), cursiv, tăiat |
| `underline` | `style` (null = simplă), `color` (null) | subliniere: `single`, `double`, `thick`, `dotted`, `dashed`, `wavy` |
| `docField` | `kind` (`"DATE"`) | câmp: textul de sub semn e ultima valoare. `DATE` (zz.LL.aaaa), `TIME`, `AUTHOR`, `TITLE`, `SUBJECT`, `KEYWORDS`, `FILENAME`, `PAGE`, `NUMPAGES`, `NUMWORDS`, `NUMCHARS` |
| `macroBtn` | `macro` (`""`) | buton în text care rulează macrocomanda cu acest nume (§5.4) |
| `highlight` | `color` (null) | marcaj de fundal, `#rrggbb` |
| `comment` | `id`, `text`, `author`, `date`, `replies`, `done` (toate `""`) | comentariu pe text; `replies` = **text JSON** cu listă de `{author, date, text}`; `done: "1"` = rezolvat (rămâne, dar nu mai colorează textul). Pot sta mai multe comentarii pe același text |
| `insertion`, `deletion` | `author`, `date` (`""`) | text adăugat / șters, urmărit; textul șters **rămâne în fișier** până la acceptare |
| `formatChange` | `author`, `date`, `ops` (`""`) | formatare schimbată, urmărită; `ops` = text JSON, listă de `{op: "add"/"remove", type: <semn>, attrs?}` |
| `superscript`, `subscript` | — | indice sus / jos (se exclud unul pe altul) |

## 5. `page` — pagina și restul documentului
Toate câmpurile, în afară de primele trei, lipsesc când au valoarea implicită. Valorile greșite se înlocuiesc cu cea implicită, fără mesaj.
### 5.1 Hârtia și marginile
| Câmp | Implicit | Ce ține și regula la citire |
|---|---|---|
| `header`, `footer` | `""` | textul antetului / subsolului, cel mult 200 de semne (§5.2) |
| `numbers` | false | numerele paginilor; doar `true` contează |
| `landscape` | false | pagina culcată |
| `paper` | A4 | `A4` 210×297, `A5` 148×210, `A3` 297×420, `Letter` 215,9×279,4, `Legal` 215,9×355,6, plicurile `DL` 110×220, `C6` 114×162, `C5` 162×229, `C4` 229×324 (mm) |
| `margin` | 20 | marginile, mm, aceeași pe toate laturile (5–50) |
| `margins` | — | `{top, bottom, left, right}` în mm (0–100); dacă una e greșită, se folosește `margin` peste tot |
| `columns`, `colLine` | 1, false | textul pe 2 sau 3 coloane; linie între coloane |
| `lineNums` | — | numerele rândurilor: `{by: 2/5/10, page: true = de la 1 pe fiecare pagină}`; `{}` = din 1 în 1, continuu |
| `hyphenate` | false | despărțirea în silabe la capăt de rând |
| `background` | albă | culoarea paginii, `#rrggbb` |
| `border` | — | chenarul paginii: `single`, `double`, `thick` |
| `watermark` | — | filigranul, text (cel mult 40 de semne); `watermarkColor` (`#c62828`, `#1565c0`, `#2e7d32`, `#ef6c00`; lipsă = gri), `watermarkFlat` (true = orizontal), `watermarkFont` (`Arial`, `Times New Roman`, `Georgia`, `Verdana`, `Courier New`) |
| `watermarkImage`, `headerImage` | — | filigran-poză și poza din antet (sigla): doar `data:image/png` sau `jpeg`, cel mult 3 MB; filigranul-poză bate filigranul-text |

### 5.2 Antetul, subsolul, numerele
- Textul poate avea **câmpuri**: `{data}` (data de azi, zz.LL.aaaa), `{fisier}`, `{autor}`, `{titlu}` (din `props`; fără titlu → numele fișierului fără extensie). Un câmp fără valoare dispare, cu „ · ” de lângă el.
- Cu **tabulatoare** (`\t`), textul se împarte în trei locuri: `stânga\tmijloc\tdreapta`. Fără tabulator: antetul stă **la mijloc**, subsolul **în stânga**.
- `numAt`: unde stă numărul — `br` (implicit, jos-dreapta), `bc`, `bl`, `tr`, `tc`, `tl`. `numStyle`: `full` „Pagina 1 din 3” (implicit), `page` „Pagina 1”, `num` „1”, `slash` „1 / 3”. Dacă locul are deja text, numărul vine după el.
- `firstPage`: `{header, footer, numbers}` = prima pagină diferită (de obicei goală, copertă). `evenPage`: `{header, footer}` = paginile pare diferite.

### 5.3 Proprietăți, protecție, stiluri
- `props`: `title`, `subject`, `author`, `keywords` (fiecare cel mult 200 de semne) și `label` = clasificarea: `public`, `general`, `confidential`, `strict`.
- `final: true` = marcat ca final: se deschide doar pentru citire, până la „Editează oricum”.
- `trackLock: true` = urmărirea modificărilor e pornită și blocată (nu se pot accepta / respinge).
- `restrict`: `{mode: "read" | "comments", pw?}` = doar citire sau doar comentarii. `pw` e **doar amprenta** parolei, nu parola: `{alg: "SHA-512", hash, salt, spin}` — amprenta se face din sare (16 octeți) + parola în UTF-16 (octetul mic întâi), apoi de `spin` ori (100.000) din amprenta de dinainte + numărul pasului pe 4 octeți (octetul mic întâi); `hash` și `salt` în base64. Fără `pw`, protecția se scoate fără parolă. **Textul nu e criptat**: protecția e doar a editorului.
- `styles`: stilurile schimbate de om, pentru `normal`, `title`, `h1`, `h2`, `h3`: `{font, size (6–96 pt, din jumătate în jumătate), color, bold, italic}`; plus `custom` = stilurile noi (cel mult 40): `{id (1–12 litere mici / cifre), name (1–40 semne), def}`, puse pe paragrafe prin `cstyle`.

### 5.4 Macrocomenzile (`macros`)
Listă (cel mult 200) de `{name (unic, ≤ 60), rel, steps, end?, note?, key?}`: pașii înregistrați ai editorului (`steps`, fiecare cu `stepType`, cel mult 2000), `rel` (implicit true) = de la cursor, `key` = scurtătura Ctrl+Shift+literă (A–Z). Pașii sunt în forma internă a bibliotecii de editare: **un cititor din OS îi păstrează neatinși**; nu e nevoie să-i ruleze. Nu e cod: o macrocomandă doar repetă schimbări de text.

## 6. Exemplul bogat
`probe/docs/bogat.sdoc` (22 KB) are aproape tot ce e mai sus: titlu și subtitlu de document, cuprins, titluri, toate semnele de text, legături (web, e-mail, trimitere spre semn de carte), câmpuri, buton de macrocomandă, note de subsol și de final, tabulatori cu opriri, paragraf cu chenar / fundal / retrageri, letrină, stil nou, schimbare urmărită de paragraf, text adăugat / șters / reformatat, comentariu cu răspuns, formular (bifă, listă, dată), index, autoritate, citare, semne de carte, citat, liste cu stil și imbricate, cod, linie, pagină nouă, tabel cu antet repetat, celule unite, culori, linii proprii, legendă numerotată, trei poze (una cu rețetă de grafic, una de ecuație), casetă de text, coloană nouă, secțiune culcată cu antet propriu, cele patru liste generate; în `page`: margini diferite, numerele rândurilor, filigran, sigla din antet, culoarea și chenarul paginii, proprietăți, prima pagină și paginile pare diferite, numărul jos la mijloc „1 / 3”, protecție „doar comentarii” cu parolă, stiluri, o macrocomandă.
Parola de probă, **inventată**: `parola-de-proba` (verificată cu suita: bună; altă parolă: respinsă).

## 7. Cum scrie suita (de știut la citire)
- Salvează tot documentul o dată, ca un singur rând JSON; toate atributele nodurilor apar, și cele implicite.
- `page` apare doar dacă ceva diferă de implicit; atunci apar și `header`, `footer`, `numbers`, `landscape`, `margin`.
- Alte module fac și ele documente `.sdoc` (din Notițe, Slides, PDF, Imagini), cu același format; acelea pot avea atributele lipsă.

## 8. Câmpurile necunoscute și valorile greșite (văzute la probă, cu cititorul suitei)
- **Un singur nod necunoscut, un semn necunoscut sau un text gol oriunde în document → suita deschide un document GOL** (un paragraf gol), fără niciun mesaj pe ecran. Dacă omul scrie ceva și se salvează, conținutul vechi se pierde din fișier. Probele `golit-*.sdoc` arată asta. **Cititorul din OS nu trebuie să facă la fel** (§10, punctul 3).
- Un **atribut necunoscut** se pierde la citire (restul nodului rămâne).
- **Valorile atributelor nu se verifică**: `textAlign: "diagonal"`, `indent: "mult"`, `fontSize: "999pt"`, `color: "verde"`, `level: 9` rămân în fișier așa cum sunt. Cititorul din OS trebuie să le primească fără să cadă și să folosească valoarea implicită pe ecran.
- Structura greșită se repară când se poate: un `listItem` pus direct în document e învelit într-o listă cu buline; un document fără blocuri primește un paragraf gol.
- **`version` nu se verifică**: un fișier cu `version: 2` se citește ca 1 și se salvează înapoi cu 1.
- Câmpurile de sus necunoscute se pierd. În `page`, câmpurile necunoscute se pierd, iar valorile greșite se înlocuiesc (marginea 99 → 20, 4 coloane → 1, hârtia `B5` → A4, `numbers: "da"` → false, chenarul necunoscut → fără, filigranul tăiat la 40 de semne).
- `captionNum.n` se renumerotează la deschidere; restul numerelor (note, liste) se calculează pe ecran și nu stau în fișier.

## 9. Fișierele de probă (`suita-os/formate/probe/docs/`, inventate de noi)
Toate au fost citite cu cititorul suitei (commitul `56cb20f`: citirea fișierului + editorul Docs cu toate extensiile lui + scrierea înapoi) pe 23 dec 2026.
| Fișier | Ce probează | Ce face suita |
|---|---|---|
| `minim.sdoc` | un paragraf | citește identic |
| `gol.sdoc` | documentul nou, gol | citește identic |
| `bogat.sdoc` | aproape tot (§6) | **același conținut**, după completarea atributelor lipsă cu valorile implicite; niciun avertisment |
| `bogat.salvat-de-suita.sdoc` | cum îl scrie suita înapoi (toate atributele) | citit și scris din nou rămâne la fel |
| `ciudat.sdoc` | `version: 2`, câmp de sus necunoscut, atribut necunoscut, valori greșite, `listItem` direct în document, titlu de nivel 9, `page` cu valori greșite | dă `ciudat.salvat-de-suita.sdoc` (care, citit din nou, rămâne la fel) |
| `golit-nod-necunoscut.sdoc` | un nod `nodViitor` între două paragrafe | **document gol** |
| `golit-semn-necunoscut.sdoc` | un semn `sclipire` | **document gol** |
| `golit-text-gol.sdoc` | un nod text cu `""` | **document gol** |
| `refuzat-alt-format.sdoc` | `format: "suite-notes"` | refuz |
| `refuzat-fara-doc.sdoc` | `content` nu e nod `doc` | refuz |
| `refuzat-nu-e-json.sdoc` | text simplu | refuz (JSON greșit) |
Comparați ca JSON, nu octet cu octet; `updatedAt` se schimbă la fiecare salvare (în fișierele „salvat-de-suita” e pus fix, 23 dec 2026 09:00 UTC).

## 10. Lista de verificare pentru cine scrie cititorul din OS
1. ☐ Refuză fișierul dacă nu e JSON, dacă `format` nu e `suite-doc` sau dacă `content.type` nu e `doc`; nu cere `version`.
2. ☐ Completează atributele lipsă cu valorile implicite din §3–§4 (fișierele scrise de alte module le lasă deoparte).
3. ☐ **Nu goli documentul** la un nod, un semn sau o valoare necunoscută: arată nodul necunoscut ca text (conținutul lui), ignoră semnul necunoscut, sari peste textul gol — și **păstrează-le pe toate la scriere**. Proba: cele trei `golit-*.sdoc` trebuie să-și arate textul.
4. ☐ Paragrafe, titluri 1–6, aldin, cursiv, subliniat, tăiat, culoare, font, mărime, aliniere, liste: minimul pentru un document citibil.
5. ☐ Tabelele: celule unite (`colspan`, `rowspan`), lățimi (`colwidth`), culori pe celule, antetul repetat la tipărire.
6. ☐ Pozele din `src` (`data:`), cu `width` și `align`; graficele, ecuațiile și restul se arată tot din `src`, fără rețetă.
7. ☐ Pagina: hârtia, orientarea, marginile, antetul și subsolul cu cele trei locuri și câmpurile din §5.2, numărul paginii după `numAt` / `numStyle`, prima pagină și paginile pare.
8. ☐ Secțiunile: o `sectionBreak` schimbă orientarea, marginea și antetul / subsolul de acolo înainte; `hdr` / `ftr` null = ca secțiunea dinainte.
9. ☐ Notele de subsol numerotate în ordine (cele de final separat, cu cifre romane mici); textul lor din `text`.
10. ☐ Listele generate (§3.6) făcute din document: măcar cuprinsul din titluri.
11. ☐ Modificările urmărite: arată textul adăugat subliniat, cel șters tăiat; nu le pierde la scriere.
12. ☐ Comentariile și răspunsurile lor (`replies` e text JSON); cele cu `done: "1"` fără culoare.
13. ☐ `final`, `restrict`: deschide doar pentru citire; deblocarea cu parola după §5.3. Proba: `bogat.sdoc` + `parola-de-proba`.
14. ☐ Căutarea prin tot textul, inclusiv notele de subsol, legendele pozelor și casetele de text.
15. ☐ La scriere: `format`, `version: 1`, `content`, `page` doar dacă are ceva, `updatedAt` cu `Z`; păstrează **tot** ce n-ai schimbat (atribute, rețete, macrocomenzi), chiar dacă nu le înțelegi.
16. ☐ Proba de nestricare: `bogat.sdoc` citit și scris înapoi fără schimbări → fie exact ce s-a citit, fie același conținut ca `bogat.salvat-de-suita.sdoc` (atributele implicite scrise, ca la suită); amândouă se citesc la fel în suită (fără `updatedAt`). Precizat pe 28 dec, după proba laboratorului, care păstrează fișierul exact.

## 11. Observații pentru suită (nu le reparăm noi; centrul decide dacă le duce sesiunii suitei)
- **Pierdere de date posibilă:** un `.sdoc` cu un singur nod sau semn necunoscut (de exemplu un fișier scris de o versiune mai nouă a suitei, sau de OS) se deschide gol, fără mesaj; după o editare și o salvare, fișierul pierde tot conținutul. Ar fi bine ca suita să spună că fișierul nu poate fi citit și să nu-l suprascrie.
- `version` nu se verifică, deci o versiune viitoare a formatului ar fi citită greșit, în tăcere.
- Valorile atributelor din fișier nu se curăță la deschidere (spre deosebire de `page`): un fișier stricat poate pune valori ciudate pe ecran și le scrie mai departe.
