# Formatul Sheets: `.ssheet` (registrul de calcul)

Scris de agentul `suita-os`, 23 dec 2026 (pasul 3b din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026).
Descriere scrisă de noi, din citirea modulului Sheets; niciun rând de cod din suită. Fișierele de probă din `suita-os/formate/probe/sheets/` sunt inventate de noi și au fost trecute prin cititorul și motorul de formule ale suitei (rezultatele în §9).
**Formulele și funcțiile de calcul au fișierul lor:** `suita-os/formate/sheets-formule.md` (regulile de calcul și toate cele 527 de funcții).

## 1. Pe scurt
- Un registru = **un fișier text JSON în UTF-8**, extensia `.ssheet`, `format: "suite-sheet"`, `version: 1`. Suita îl scrie **frumos așezat, cu 2 spații** (spre deosebire de `.sdoc`, scris pe un rând); orice JSON valid e primit.
- Registrul are **foi** (`sheets`), în ordinea filelor. Fiecare foaie ține **doar celulele completate**: `"B4": "1200"`, `"D4": "=B4-C4"`. **Rezultatele formulelor nu stau în fișier**: un cititor din OS trebuie să le calculeze singur (de aceea motorul de formule e jumătate din treabă).
- Formatarea stă separat de valori, tot pe celule (`styles`), apoi obiectele foii (filtru, grafice, poze, tipărire, validări, formatare condiționată…) și ale registrului (nume definite, temă, stiluri, macrocomenzi…).
- Toate numerele din celule sunt **text**, scris românește, cu **virgulă zecimală** și fără puncte de mii: `"950,5"`. Datele sunt **numărul zilei** (`"46379"` = 23.12.2026) cu formatul „dată” pus pe celulă.
- Pozele stau **în fișier**, ca `data:image/…;base64`.
- Foaia are cel mult 1.048.576 de rânduri și 16.384 de coloane (A … XFD).

## 2. Câmpurile de sus
| Câmp | Tip | Obligatoriu | Ce ține |
|---|---|---|---|
| `format` | text | **da**, exact `"suite-sheet"` | altceva sau lipsă → refuz („Fișierul nu este un tabel…”) |
| `version` | număr | se scrie mereu `1` | **nu se verifică** (un 7 e primit și rescris 1) |
| `title` | text | se scrie mereu (poate fi `""`) | titlul registrului; un număr e transformat în text |
| `sheets` | listă de foi (§3) | nu | lipsă sau listă goală → o foaie goală „Foaia 1” |
| `updatedAt` | text, dată ISO 8601 cu `Z` | se scrie mereu | momentul salvării; la citire nu contează |
| `names` | listă | nu | numele definite (§7.1) |
| `pivots` | listă | nu | tabelele pivot, pentru funcția GETPIVOTDATA (§7.2) |
| `calc` | `"manual"` | nu | formulele se recalculează doar la cerere (F9); lipsă = automat |
| `iter` | `{max, delta}` | nu | calculul iterativ pornit: referințele circulare se calculează pe rând, de cel mult `max` ori (1–32.767, implicit 100), până nu se mai schimbă nimic cu mai mult de `delta` (0–1.000, implicit 0,001) |
| `match` | `"regex"` | nu | criteriile din căutări (COUNTIF, MATCH, VLOOKUP…) sunt expresii regulate; vine din fișierele `.ods` importate |
| `lockBook` | `{pw?}` | nu | structura registrului e blocată (foile nu se adaugă, șterg, redenumesc, mută, ascund); `pw` ca la §7.4 |
| `props` | obiect | nu | proprietățile: `subject`, `author`, `keywords` (text, cel mult 200 de semne) și `label` (`public`, `general`, `confidential`, `strict`); titlul e `title` |
| `cellStyles` | listă | nu | stilurile de celulă ale omului (§7.5) |
| `theme` | obiect | nu | tema registrului (§7.5) |
| `tableStyles` | listă | nu | stilurile de tabel ale omului (§7.5) |
| `links` | listă | nu | registrele externe din formule, cu valorile lor de la ultima citire (§7.3) |
| `changes` | listă | nu | „Afișare modificări”: celulele schimbate, cele mai noi întâi (§7.6) |
| `rels` | listă | nu | relațiile dintre tabele (§7.6) |
| `macros` | listă | nu | macrocomenzile înregistrate (§7.7) |

Orice alt câmp de sus **se pierde** la citire. Câmpurile opționale lipsesc când sunt goale (suita nu scrie liste goale).
Exemplu minim (`probe/sheets/minim.ssheet`, aici pe un rând):
```json
{"format":"suite-sheet","version":1,"title":"","sheets":[{"name":"Foaia 1","cells":{"A1":"Bună ziua!","A2":"2","A3":"3","A4":"=A2+A3"},"styles":{},"colW":{}}],"updatedAt":"2026-12-23T18:00:00.000Z"}
```
Registrul nou, gol: o foaie `{"name":"Foaia 1","cells":{},"styles":{},"colW":{}}` și `title: ""`. În A4 motorul trebuie să arate **5**.

## 3. Foaia
| Câmp | Tip | Ce ține (limitele sunt cele ale cititorului suitei) |
|---|---|---|
| `name` | text | numele filei; lipsă → „Foaia N” (N = al câtelea e). Numele se compară fără litere mari / mici |
| `cells` | obiect | celulele completate (§4) — **se scrie mereu** |
| `styles` | obiect | formatarea, pe celule (§5) — **se scrie mereu** |
| `colW` | obiect | lățimile schimbate, în pixeli: `"B": 160` (30–600; implicit 100) — **se scrie mereu** |
| `rowH` | obiect | înălțimile schimbate, în pixeli: `"5": 60` = rândul 5 (24–400) |
| `hideRows`, `hideCols` | liste de numere | rândurile / coloanele ascunse de mână, numărate de la **1** (A = 1) |
| `rowLvl`, `colLvl` | obiect | gruparea (schița): `"5": 2` = rândul 5 e pe nivelul 2 (1–7); strângerea unui grup ascunde rândurile lui în `hideRows` |
| `freeze`, `freezeCol` | număr | câte rânduri de sus (cel mult 100) / coloane din stânga (cel mult 30) stau pe loc; mai mare → tăiat la limită |
| `merges` | listă de zone | celulele îmbinate (`"A1:D1"`); conținutul stă în colțul stânga-sus; zonele care se suprapun cu una de dinainte se scot; cel mult 1.000 |
| `tab` | `#rrggbb` | culoarea filei |
| `hidden` | `true` | foaia e ascunsă (formulele o folosesc mai departe). Dacă toate sunt ascunse, prima se arată |
| `noGrid`, `noHead`, `noZero` | `true` | fără liniile grilei / fără literele și numerele de pe margini / zerourile nu se arată |
| `protect` | `true` | foaia e protejată: celulele fără `unlock` nu se pot schimba |
| `protectPw` | obiect | parola protecției, ca hash (§7.4); se păstrează doar lângă `protect: true` |
| `filter` | obiect | filtrul pe coloane (§6.1) |
| `charts`, `pics` | liste | graficele (cel mult 20) și pozele (cel mult 50) de pe foaie (§6.2, §6.3) |
| `print` | obiect | tipărirea (§6.4) |
| `lists` | listă | validarea datelor: liste derulante și reguli (§6.5), cel mult 100 |
| `rules` | listă | formatarea condiționată (§6.6), cel mult 50 |
| `sparks` | listă | minigraficele din celule (§6.7) |
| `scenarios`, `dataTables`, `solver` | | scenariile, tabelele „ce-ar fi dacă” și modelul de optimizare (§6.7) |
| `tables` | listă | tabelele cu nume (§6.8) |
| `slicers`, `timelines`, `pvSlicer`, `pvTimeline` | | butoanele de filtrare și cronologiile (§6.8) |
| `query` | obiect | foaia e rezultatul unei interogări (§6.9) |

## 4. Celulele (`cells`)
- **Cheia** e adresa celulei, cu litere mari: `A1`, `XFD1048576` (tiparul: 1–3 litere A–Z, apoi un număr de la 1). `a2`, `A0`, `ZZZZ1` → celula se pierde.
- **Valoarea** e un **text**. Un număr sau `true` din JSON e transformat în text (`5` → `"5"`, `true` → `"true"`); textul gol și `null` → celula se scoate. Suita scrie mereu text.
- Cum se înțelege textul unei celule (aceeași regulă la afișare și în calcul):
  1. începe cu `=` → **formulă** (`sheets-formule.md`); celula arată rezultatul;
  2. începe cu `'` → **text**, fără apostrof (`"'00123"` arată `00123`, cu zerourile din față);
  3. cifre cu cel mult un `,` sau `.` zecimal, cu semn în față, spații la capete permise (`"950,5"`, `"-5"`, `"+3"`, `"0.5"`) → **număr**. **Nu** sunt numere: `"1.234,5"`, `"12%"`, `"1E5"`, `"100 lei"` — rămân text (la tastare suita le transformă singură în număr + format, deci în fișierele ei nu apar);
  4. `ADEVĂRAT`, `ADEVARAT`, `FALS`, `TRUE`, `FALSE` (orice litere) → **valoare logică**;
  5. exact o eroare (`#N/A`, `#DIV/0!`, `#VALUE!`, `#REF!`, `#NAME?`, `#NUM!`, `#NULL!`, `#SPILL!`, `#CALC!`) → **eroare**;
  6. altfel → text.
- **Data și ora** sunt numere: ziua 1 = 31.12.1899, 23.12.2026 = 46379, ora = partea zecimală (0,5 = 12:00). Formatul („dată”, „oră”) stă în `styles`.
- Celulele acoperite de rezultatul unei formule care „se varsă” (SORT, FILTER…) **nu apar** în fișier: le umple motorul (`sheets-formule.md` §6).

## 5. Formatarea (`styles`)
`"B4": {"fmt":"lei","dec":2}`. Cheia e ca la celule (o celulă poate avea format fără valoare). Fiecare câmp lipsă = obișnuitul. Un stil care rămâne gol se scoate. Valorile greșite **se scot pe rând**, fără mesaj.
| Câmp | Valori | Ce înseamnă |
|---|---|---|
| `b`, `i`, `u`, `s` | `true` | aldin, cursiv, subliniat, tăiat |
| `pos` | `sup`, `sub` | exponent / indice (text mai mic, sus / jos) |
| `font` | nume de font (litere, cifre, spații, `.` `-`, ≤ 48) | lipsă = fontul obișnuit (al temei, §7.5) |
| `sz` | 6–72 (din jumătate în jumătate) | mărimea textului, în puncte |
| `color`, `bg` | `#rrggbb` | culoarea textului / a fundalului |
| `align` | `left`, `center`, `right`, `across` | `across` = centrat peste celulele vecine care au și ele `across` (fără îmbinare). Lipsă: numerele la dreapta, textul la stânga |
| `va` | `top`, `middle`, `bottom` | alinierea pe verticală |
| `ind` | 1–15 | retragerea de la margine, în trepte |
| `rot` | −90…90 sau 255 | rotirea textului în grade; 255 = literă sub literă |
| `wrap` | `true` | textul lung se rupe pe rânduri |
| `fmt` | vezi mai jos | formatul numărului |
| `dec` | 0–10 | zecimalele arătate (pentru număr, lei, procent…) |
| `code` | text (≤ 200), nu „General” | format scris cu cod (`#,##0.00 "lei";[Red]-#,##0.00 "lei"`, `mmmm yyyy`); are întâietate față de `fmt` |
| `bd` | literele `t` `b` `l` `r` | laturile chenarului (sus, jos, stânga, dreapta), de exemplu `"tblr"` |
| `bdStyle`, `bdColor` | `medium`, `thick`, `double`, `dashed`, `dotted` / `#rrggbb` | felul și culoarea liniei, pe toate laturile; doar lângă `bd`; lipsă = linie subțire, culoarea textului |
| `note` | text (≤ 2.000) | nota simplă (apare la trecerea mouse-ului) |
| `cmt`, `cdone` | listă de `{a, t, x}` (≤ 50), `true` | comentariul cu fir de discuție: autor (≤ 80), ora ISO, textul (≤ 2.000); `cdone` = rezolvat |
| `unlock` | `true` | celula se poate schimba și pe foaia protejată |
| `chk` | `true` | casetă de bifat: valoarea celulei e ADEVĂRAT / FALS |
| `spin` | `{min, max, step, bar?}` | buton rotativ (sau bară, cu `bar: true`): valoarea crește / scade cu `step`, între `min` < `max` |
| `opt` | `{items: [...], combo?}` | butoane de opțiune (sau listă combo): valoarea celulei e numărul variantei (1, 2, …); ≤ 50 de variante a ≤ 100 de semne |
| `btn` | `{macro, label?}` | buton care rulează macrocomanda cu numele dat (§7.7) |
| `link` | adresă | legătura celulei: `https://…`, `mailto:…`, sau un loc din registru `#Foaia 2!A1`; `www.…` primește `https://`, o adresă de e-mail primește `mailto:` |
| `ign` | `true` | fără semnul de avertizare „număr scris ca text” |
| `sty` | nume (≤ 60) | stilul de celulă al omului aplicat (§7.5): când stilul se schimbă, celula îl urmează |

**`fmt`** (cum arată un număr; exemplele cu `dec` implicit):
`general` (cât e nevoie, cel mult 10 zecimale) · `number` 1.234,56 · `lei` 1.234,56 lei · `eur` 1.234,56 € · `percent` 12% (0 zecimale) · `date` 31.12.2026 · `datelong` 31 decembrie 2026 · `time` 13:30 · `datetime` 31.12.2026 13:30 · `sci` 1,23E+04 · `fraction` 1 1/4 (numitor de o cifră).
Suita mai are în meniu `acct` (contabil: 1.234,56 lei, zeroul scris „- lei”) și `text` (exact cum e scris), **dar cititorul ei le scoate** (§11, punctul 1).

## 6. Obiectele foii
### 6.1 Filtrul (`filter`)
`{r, c0, c1, hidden, cond?, color?}`: capul de tabel e pe rândul `r`, între coloanele `c0`…`c1` (**numărate de la 0**, A = 0). `hidden`: valorile debifate pe coloane, după literă (`{"E":["FALS"]}`). `cond`: condiții pe coloane `{op, v1, v2?}` cu `op` din `gt lt ge le between eq ne text top bottom above below` (`v2` doar la `between`). `color`: `{kind: "bg"|"fg", color: "#rrggbb"|"none"}`. Rândurile filtrate **nu se scriu** în `hideRows`: le calculează cititorul.

### 6.2 Graficele (`charts`)
`{id, type, range, title, …}`. `range` e zona datelor (`"A3:C6"`, cu capul de tabel; o zonă scrisă altfel scoate graficul). `type` (necunoscut → `col`): `col`, `stack`, `stack100` (coloane, stivuite, stivuite 100%), `bar`, `barStack`, `barStack100` (bare orizontale), `line`, `area`, `pie`, `doughnut`, `scatter`, `bubble`, `combo`, `combo2` (coloane + linie, linia pe axa din dreapta), `hist`, `pareto`, `box`, `waterfall`, `funnel`, `treemap`, `sunburst`, `stock`, `radar`, `radarFill`.
Opționale: `src` (foaia datelor, dacă e alta), `xTitle`, `yTitle`, `palette` (1–5: albastru, verde, cald, gri, pastel; lipsă = colorat), `labels` (valorile pe grafic), `legend` (`t` sus, `r` dreapta, `none`; lipsă = jos), `at` (graficul stă pe foaie: `{r, c, dx, dy, w, h}` — celula colțului de la 0, depărtarea în pixeli, mărimea 120–3.000; lipsă = în panoul din dreapta), `bg`, `line`, `ink` (culori), `font`, `noGrid`, `axMin`, `axMax`, `axStep` (axa valorilor), `fx` (`shadow`, `grad`), `hide` (coloanele de la 0 ascunse ca serii), `byRow` (seriile pe rânduri). Graficul se desenează din date la fiecare deschidere: în fișier nu e nicio imagine.

### 6.3 Pozele (`pics`)
`{id, src, r, c, dx, dy, w, h, alt?, cell?}`: `src` = `data:image/png|jpeg|gif|webp|bmp|svg+xml;base64,…` (altceva → poza se scoate); prinsă de celula `r`, `c` (de la 0), mutată cu `dx`, `dy` pixeli, mărimea `w` × `h` (8–4.000). `cell: true` = poza umple celula și se mută cu ea. Ca la Docs, o poză poate ține „rețeta” ei: `wa` (text artistic), `sh` (formă / casetă de text), `eq` (ecuație, ca text), `dg` (schemă), `m3d` (model 3D), `ic` (pictogramă). **Cititorul din OS arată poza din `src`** și păstrează rețeta neatinsă.

### 6.4 Tipărirea (`print`)
`area` (zona), `landscape`, `fit` (încape pe lățime), `onePage` (și pe înălțime), `head` + `headRows` (1–20 rânduri repetate sus), `leftCols` (1–10 coloane repetate), `scale` (10–400 %, fără 100), `grid`, `headings`, `charts` (graficele după tabel), `paper` (`A4` implicit, `A3`, `A5`, `Letter`, `Legal`), `margin` (`narrow` 6 mm, `normal` 12 mm, `wide` 25 mm), `header`, `footer` (≤ 200; câmpurile `[Data]`, `[Ora]`, `[Fișier]`, `[Foaie]` se completează la tipărire), `numbers` („Pagina 1 din 3” jos), `breaks`, `colBreaks` (rândurile / coloanele de la 0 cu care începe o pagină nouă).

### 6.5 Validarea datelor (`lists`)
`{range, values, kind?, rule?, prompt?, error?}`. Trei feluri: **listă derulantă** (`values`: variantele), **cod românesc** (`kind`: `cnp`, `cui`, `iban` — doar coduri cu cifra de control bună; `values` gol), **regulă** (`rule`: `{type, op, a, b?}` cu `type` din `whole` întreg, `decimal` număr, `date` dată — `a`, `b` ca număr de zi, `length` lungimea textului, `custom` formulă (`f`, fără `=`, ≤ 255); `op` din `between notBetween eq ne gt lt ge le`). `prompt`: mesajul la selectare (`title` ≤ 32, `text` ≤ 255). `error`: `style` = `stop` (nu primește), `warning` (întreabă), `info` (primește cu mesaj), plus `title`, `text`. Celula goală e mereu permisă.

### 6.6 Formatarea condiționată (`rules`)
`{range, op, v1, v2?, look}`. `op`: comparații `gt lt ge le eq ne between` (cu `v1`, `v2`), `text` (conține), `empty`, `filled`, coduri românești greșite `badcnp badcui badiban`, față de restul zonei `top bottom` (primele N, implicit 10), `above below` (față de medie), `dup unique`, apoi `databar` (bară după mărime), `scale` (scală de culori), `icons` (pictograme pe treimi), `formula` (`v1` = formula, cu `$` ca de obicei: `=$C4>1000`).
`look` (lipsă → galben) înseamnă, la comparații: `red` fundal #ffc7ce text #9c0006, `yellow` #ffeb9c / #9c5700, `green` #c6efce / #006100, `blue` #ddebf7 / #1f4e78, `bold` aldin roșu #c00000; la `scale`: `green` roșu→galben→verde, `red` invers, `yellow` alb→verde, `blue` alb→albastru, `bold` roșu→alb→albastru; la `databar` culoarea barei; la `icons` setul (săgeți, semafoare, bifă/!/✕, triunghiuri, stele).

### 6.7 Minigrafice, scenarii, „ce-ar fi dacă”, optimizare
- `sparks`: `{at, range, kind, color?}` — minigraficul din celula `at` pentru zona `range` (cel mult 1.000 de celule); `kind`: `line`, `col`, `winloss`; cel mult 200.
- `scenarios`: `{name, cells, note?}` — seturi de valori cu nume pentru aceleași celule (cel mult 32 de celule, 100 de scenarii).
- `dataTables`: `{zone, row?, col?}` — tabelul de date: valorile pe marginea zonei, formula în colț / pe primul rând, `row` / `col` = celula de intrare; cel mult 20. **Rezultatele lui nu stau în fișier.**
- `solver`: `{obj, goal, target, vars, cons, nonneg, method?}` — celula obiectiv, `max` / `min` / `value` (cu `target`), celulele schimbate (`"G4"`, `"A1:A2, C1"`), condițiile `{l, op, r}` cu `op` din `<= >= = int bin`, valori nenegative (implicit da), `method: "evo"` pentru formule cu salturi.

### 6.8 Tabele cu nume, butoane de filtrare, cronologii
- `tables`: `{name, r0, c0, r1, c1, theme, opts, style?}` — zona de la 0 (cu capul și totalul), numele (literă sau `_` la început, fără spații, să nu arate ca o celulă), `theme` din cele 58 de stiluri (`blue`, `greenDark`, `blueNight`, `grayLine`… sau `u_…` pentru un stil al omului; necunoscut → `blue`), `opts`: `head`, `bandRows`, `total`, `filter` (implicit da), `bandCols`, `firstCol`, `lastCol` (implicit nu). În formulele din fișier **nu apar** referințe de tipul `Tabel1[Sumă]`: la import devin zone obișnuite.
- `slicers`: literele coloanelor filtrului care au panou cu butoane (cel mult 12). `timelines`: `{col, level}` cu `level` `y` `q` `m` `d` (an, trimestru, lună, zi), cel mult 6. `pvSlicer`, `pvTimeline`: aceleași, pe foaia unui rezumat pivot.

### 6.9 Interogarea (`query`)
`{src, table?, file?, fsheet?, range, steps}`: foaia e făcută din altă zonă (sau alt fișier) prin cel mult 30 de pași (`steps`, fiecare `{k: …}`: păstrează / scoate coloane, filtrează, sortează, scoate dublurile, redenumește, grupează, calculează o coloană, unește cu alt tabel, adaugă, înlocuiește, taie, schimbă literele, completează, despivotează, pivotează, transpune, rotunjește, operații cu date și numere…; 37 de feluri). Rezultatul **stă în celulele foii**: un cititor care nu știe pașii arată celulele și păstrează `query` neatins.

## 7. Obiectele registrului
### 7.1 Numele definite (`names`)
`{name, ref, sheet?}`: `ref` e ce înseamnă numele, **fără `=`**: o celulă sau zonă (`Buget!$B$4:$B$6`) sau o valoare. Numărul se scrie **cu punct** (`"0.5"`); scris cu virgulă (`"0,19"`) dă #REF! în formule (§11, punctul 2). `sheet` = numele merge doar pe foaia aceea. Numele se compară fără litere mari / mici și **fără diacritice** (`Cotă` = `COTA`). Un nume care arată ca o celulă (`N1`, `TVA1`) e citit ca celula. Fără `name` sau `ref` → se scoate; cel mult 5.000.

### 7.2 Tabelele pivot (`pivots`)
`{sheet, target, source, rows, cols, data, hide?, page?, make?}`: foaia și zona pe care stă rezumatul, datele sursă (cu capul pe primul rând), câmpurile pe rânduri / coloane, câmpurile de date `{field, fn, name?}` cu `fn` din `sum count counta countnums average max min product stdev stdevp var varp`, elementele ascunse, filtrele de pagină. `make` = ce a ales omul în fereastra suitei, ca rezumatul să se poată reface. Rezultatul **stă în celulele foii**; `pivots` servește funcției GETPIVOTDATA.

### 7.3 Registrele externe (`links`)
`{name, path?, sheets: [{name, cells}]}`: pentru formulele `[Buget.xlsx]Foaie1!A1`, valorile acelui fișier de la ultima citire (doar valori, fără formule; cel mult 50 de registre și 200.000 de celule). Numele fără `[` `]`.

### 7.4 Parola protecției (`protectPw`, `lockBook.pw`)
Nu se ține parola, ci un hash, ca în fișierele `.xlsx`: `{alg, hash, salt, spin}`. Verificarea: H₀ = hash(sare + parola în UTF-16LE), apoi de `spin` ori Hᵢ = hash(Hᵢ₋₁ + i pe 4 octeți little-endian), comparat în base64 cu `hash`. `alg`: `SHA-512` (cel pe care îl face suita, cu 100.000 de repetări și 16 octeți de sare), `SHA-384`, `SHA-256`, `SHA-1`. Fără `alg`: felul vechi, un cod de 4 cifre hexazecimale (16 biți), calculat din literele parolei. În `bogat.ssheet` parola inventată e **`proba-123`** (SHA-512, 1.000 de repetări, sarea = 16 octeți de 7).

### 7.5 Stiluri și temă
- `cellStyles`: `{name, st}` (≤ 100, nume unice ≤ 60): `st` ține doar câmpurile `fmt dec code align va wrap ind rot font sz b i u s pos color bg unlock`.
- `theme`: `{name, colors, fonts?}` — **12 culori fără `#`** (`"1f497d"`), în ordinea: fundal 1, text 1, fundal 2, text 2, accent 1–6, legătură, legătură vizitată; `fonts`: `{major, minor}` (titluri, corp; corpul e fontul obișnuit al celulelor). Tema egală cu cea obișnuită (paleta `ffffff 000000 e7e6e6 44546a 4472c4 ed7d31 a5a5a5 ffc000 5b9bd5 70ad47 0563c1 954f72`, fonturile „Calibri Light” / „Calibri”) nu se scrie. Culorile cu `#` scot toată tema.
- `tableStyles`: `{id, label, head, band, total, ink?, body?, line?, grid?}` — culorile unui stil de tabel făcut de om (≤ 50).

### 7.6 Modificări și relații
- `changes`: `{t, who, sheet, id, o, n, more?}` — ora în milisecunde, autorul, foaia, celula, textul de dinainte și cel nou (cu formula); cel mult 1.000.
- `rels`: `{from, col, to, col2}` — tabelul cu multe rânduri și coloana cheii → tabelul de căutare și coloana lui; cel mult 40.

### 7.7 Macrocomenzile (`macros`)
`{name, rel, from, steps, note?}`: pașii înregistrați, repetați la cerere. `rel` (implicit da) = referințe relative: cheile din pași sunt `"rânduri,coloane"` față de celula de pornire `from`; altfel adrese. Un pas e unul din: `cells` (valori noi; `""` = golire), `styles` (proprietăți schimbate; `null` = scoasă), `ins` (`{axis: "r"|"c", at, n}`: rânduri / coloane inserate sau, cu `n` negativ, șterse), `sort`, `filt`, `lay` (lățimi, înălțimi, ascunderi). Cel mult 100 de macrocomenzi. **Nu e cod**: doar date care se aplică foii.

## 8. Câmpurile necunoscute și valorile greșite
- Cititorul suitei **nu refuză** decât: textul care nu e JSON și `format` diferit de `"suite-sheet"` (sau lipsă).
- Tot restul se **curăță în tăcere**: câmpurile necunoscute (sus, pe foaie, în stiluri) se pierd; o valoare greșită dispare singură (de exemplu `sz: 200`, `color: "rosu"`, `colW: 5`), iar obiectul rămâne; numerele prea mari se taie la limită (`freeze: 500` → 100); o foaie care nu e obiect devine o foaie goală; un grafic de tip necunoscut devine grafic cu coloane.
- **La următoarea salvare, ce s-a pierdut nu mai revine.** Pentru OS recomandăm: cititorul păstrează câmpurile pe care nu le știe și le scrie înapoi neatinse, ca un registru făcut de o suită mai nouă să nu piardă nimic.

## 9. Fișierele de probă (`probe/sheets/`) și ce face suita cu ele
Toate inventate de noi. Verificate cu cititorul (citit + scris înapoi) și motorul de formule ale suitei, la `56cb20f`.
| Fișier | Ce probează | Rezultatul în suită |
|---|---|---|
| `minim.ssheet` | o foaie, un text, două numere, o formulă | primit; A4 = 5 |
| `gol.ssheet` | registrul nou, gol | primit |
| `fara-foi.ssheet` | doar `format` și `version` | primit, cu o foaie goală „Foaia 1” și `title: ""` (`fara-foi.salvat-de-suita.ssheet`) |
| `bogat.ssheet` | aproape tot din §2–§7, pe 3 foi (una ascunsă): formate, chenare, comentarii, casete de bifat, butoane, îmbinare, filtru, grafic, poză, tipărire, validări, formatare condiționată, minigrafic, scenariu, optimizare, protecție cu parolă, tabel cu nume, nume definite, temă, macrocomandă | primit și scris înapoi **identic** (în afară de `updatedAt`): `bogat.salvat-de-suita.ssheet`; formulele dau D4 = 249,5, D6 = −40, B7 = 3530, C7 = 3070,5, D7 = 459,5, I4 = 300, Membri!C5 = 140; parola `proba-123` se potrivește |
| `ciudat.ssheet` | câmpuri necunoscute, chei greșite, valori în afara limitelor, o foaie fără nume, una care nu e obiect, două foi ascunse, `calc: "manual"` | primit; ce rămâne e în `ciudat.salvat-de-suita.ssheet` (fiecare schimbare e una din regulile din §4, §5, §8) |
| `pierdut-format-contabil-si-text.ssheet` | formatele `acct` și `text` | primit, dar **formatele se pierd** (`…salvat-de-suita.ssheet` nu le mai are) — §11 |
| `formule.ssheet` + `formule.asteptat.json` | 189 de formule: 184 pe foaia Calcule, câte una pe rând, cu ce probează fiecare, și 5 pe foaia Vărsare, cu rezultate care se varsă | rezultatele motorului suitei, celulă cu celulă (197 de rezultate) — vezi `sheets-formule.md` §8 |
| `refuzat-alt-format.ssheet` | `format: "suite-doc"` | refuzat |
| `refuzat-fara-format.ssheet` | fără `format` | refuzat |
| `refuzat-nu-e-json.ssheet` | un text cu `;` (ca un `.csv`) | refuzat (nu e JSON) |

## 10. Lista de verificare pentru cititorul din OS
1. Refuză doar ce nu e JSON sau nu are `format: "suite-sheet"`; nu cere `version`.
2. Fără `sheets` (sau cu lista goală) deschide o foaie goală „Foaia 1”.
3. Citește celulele după regula din §4 (formulă, apostrof, număr cu virgulă sau punct, logic, eroare, text); nu ia `"1.234,5"` sau `"12%"` drept număr.
4. Arată datele din numărul zilei (46379 = 23.12.2026) când celula are `fmt` de dată.
5. Calculează formulele la deschidere: `formule.ssheet` dă exact `formule.asteptat.json` (câmpul `text` al fiecărei celule).
6. Arată numerele românește: virgulă zecimală, cel mult 10 zecimale la `general`, puncte de mii la `number` / `lei` / `eur`.
7. Respectă `colW`, `rowH`, `hideRows` / `hideCols` (numărate de la 1), `freeze`, `merges`.
8. Aplică stilurile din §5 (aldin, culori, chenare, aliniere, rotire, încadrare).
9. Ignoră fără să cadă orice câmp necunoscut sau greșit (`ciudat.ssheet` se deschide).
10. Arată pozele din `src`; desenează graficele din zona `range` (cel puțin `col`, `line`, `pie`).
11. Ascunde foile cu `hidden`, dar formulele le citesc mai departe (în `bogat.ssheet`, numele `Cotă` = 0,19 vine de pe foaia ascunsă).
12. Pe foaia cu `protect`, nu lasă schimbate celulele fără `unlock`; parola `proba-123` deblochează `bogat.ssheet` (§7.4).
13. Folosește numele definite (§7.1), cu cele pe o singură foaie (`sheet`).
14. La salvare scrie `format`, `version: 1`, `title`, `sheets` cu `name`, `cells`, `styles`, `colW` mereu; celelalte doar când au ceva.
15. **Păstrează** câmpurile necunoscute (§8) — aici putem fi mai buni decât suita.
16. `bogat.ssheet` citit și scris înapoi dă același conținut JSON ca `bogat.salvat-de-suita.ssheet` (fără `updatedAt`).

## 11. Ce am observat în suita de azi (pentru centru; nu blochează)
1. **Formatele „Contabil” (`acct`) și „Text” (`text`) se pierd la redeschiderea unui `.ssheet`**: meniul le pune, salvarea le scrie, dar cititorul suitei nu le are pe lista lui de formate și le scoate (proba `pierdut-format-contabil-si-text.ssheet`). La un `"0"` cu format contabil, omul vedea „- lei” și după redeschidere vede „0”. Formatul `text` pierdut schimbă și ce se întâmplă la următoarea tastare în celulă (00123 tastat din nou devine 123).
2. **Un nume definit cu valoare zecimală scrisă cu virgulă** (`0,19`, cum scrie un om român în fereastra de nume) dă #REF! în formule; cu punct (`0.19`) merge.
3. În formule fără `;`, virgula desparte argumentele: `=INT(-2,5)` dă #N/A (INT primește două argumente), iar `=0,1+0,2` dă #EROARE!. E regula motorului (descrisă în `sheets-formule.md` §2), dar un om care scrie românește o poate lua drept greșeală.
4. `=LAMBDA(x;x*2)(21)` (apelul direct) dă #EROARE!; prin LET merge.
