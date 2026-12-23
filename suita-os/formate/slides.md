# Formatul Slides: `.sslides` (prezentarea)

Scris de agentul `suita-os`, 23 dec 2026 (pasul 3c din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026).
Descriere scrisă de noi, din citirea modulului Slides; niciun rând de cod din suită. Fișierele de probă din `suita-os/formate/probe/slides/` sunt inventate de noi și au fost trecute prin cititorul și scriitorul suitei (rezultatele în §9).
**Listele lungi de valori** (cele 90 de teme cu variantele lor, cele 175 de forme, animațiile, tranzițiile, graficele) au fișierul lor: `suita-os/formate/slides-liste.md`.

## 1. Pe scurt
- O prezentare = **un fișier text JSON în UTF-8**, extensia `.sslides`, `format: "suite-slides"`, `version: 1`. Suita îl scrie **pe un singur rând**, fără spații; orice JSON valid e primit.
- Prezentarea are o **temă** (culori + fonturi), o **mărime de slide** și o listă de **slide-uri**. Fiecare slide are un **aspect** (`layout`), **casete** (`els`) puse liber pe o pânză și **notițe** pentru cine prezintă.
- Pânza obișnuită are **1280 × 720 de puncte de slide** (16:9). Toate pozițiile și mărimile sunt în aceste puncte; pe ecran pânza doar se micșorează sau se mărește. **96 de puncte = 1 inci**, iar mărimea literelor în puncte tipografice = puncte de slide × 0,75.
- O casetă e un dreptunghi (`x`, `y`, `w`, `h`) cu un fel (`kind`): titlu, subtitlu, listă, text, poză, formă, tabel, grafic, clip. **Ordinea din listă e ordinea desenării**: ultima casetă stă deasupra tuturor.
- Pozele, clipurile și sunetele stau **în fișier**, ca `data:…;base64,…`. Nimic nu se ia de pe web.
- Formatul ține și: animațiile pe casete (cu pașii la click), tranzițiile dintre slide-uri, coordonatorul (casetele care apar pe fiecare slide), secțiunile, comentariile, prezentările personalizate, tipărirea pliantelor, proprietățile, macrocomenzile.

## 2. Câmpurile de sus
| Câmp | Tip | Obligatoriu | Ce ține |
|---|---|---|---|
| `format` | text | **da**, exact `"suite-slides"` | altceva sau lipsă → refuz („Fișierul nu este o prezentare…”) |
| `slides` | listă de slide-uri (§3) | **da**, să fie listă | lipsă sau altceva decât listă → **refuz** (spre deosebire de `.ssheet`). Lista goală → un slide de titlu nou |
| `version` | număr | se scrie mereu `1` | **nu se verifică** (un 7 e primit și rescris 1) |
| `theme` | text | se scrie mereu | id-ul temei (`slides-liste.md` §1); necunoscut → `"simplu"` |
| `size` | text | nu | mărimea slide-ului: `standard` 960 × 720, `a4` 1040 × 720, `square` 720 × 720, `portrait` 720 × 1280, `custom`; lipsă (sau `wide`) = 1280 × 720 |
| `custom` | `{w, h}` | doar cu `size: "custom"` | mărimea proprie, în puncte de slide, fiecare latură 96–5376 (1–56 de inci); în afara limitelor se taie; fără un `custom` bun, `custom` cade la 1280 × 720 |
| `variant` | 1, 2 sau 3 | nu | varianta de culori a temei (`slides-liste.md` §2) |
| `fonts` | text | nu | perechea de fonturi aleasă peste a temei (`slides-liste.md` §3) |
| `colors` | text | nu | setul de culori ales peste al temei (`slides-liste.md` §4); `"propriu"` = setul din `customColors` |
| `customColors` | `{name, bg, fg, title, accent}` | nu | setul de culori al omului: patru culori `#rrggbb` (scrise cu litere mici) și un nume ≤ 40 de semne (lipsă → „Setul meu”) |
| `numbers` | `true` | nu | numărul slide-ului în colțul din dreapta jos |
| `footer` | text ≤ 200 | nu | subsolul, jos la mijloc |
| `date` | text ≤ 60 | nu | data, jos în stânga; `"auto"` = data zilei în care se arată, scrisă `zz.ll.aaaa` |
| `loop` | `true` | nu | prezentarea o ia de la capăt după ultimul slide, până la Esc |
| `kiosk` | `true` | nu | chioșc: merge singură (după secundele slide-urilor), în buclă; clicurile și tastele nu o mută, doar legăturile merg |
| `noTimings` | `true` | nu | nu folosește secundele de avans automat ale slide-urilor (se scoate dacă e și `kiosk`) |
| `noNarr` | `true` | nu | nu redă narațiunile înregistrate |
| `range` | `{from, to}` | nu | prezintă doar slide-urile de la `from` la `to` (de la 1). Greșit (`from` > `to`, `from` peste numărul de slide-uri) sau cuprinzând tot → se scoate; `to` prea mare se taie |
| `guides` | `{v: [...], h: [...]}` | nu | ghidajele (linii de ajutor în editor, nu apar în prezentare): poziții întregi pe slide, fără dubluri, în ordine, cel mult 20 pe fiecare direcție |
| `shows` | listă de `{name, slides}` | nu | prezentările personalizate: un nume (≤ 80) și id-urile slide-urilor, în ordinea în care se arată (cel mult 50) |
| `master` | `{els: [...]}` | nu | coordonatorul: casete care apar **în spatele** fiecărui slide (§6) |
| `layoutMasters` | obiect pe aspecte | nu | casete care apar doar pe slide-urile cu un anumit aspect (§6) |
| `handoutMaster` | obiect | nu | pliantele tipărite (§6) |
| `notesMaster` | obiect | nu | paginile de notițe tipărite (§6) |
| `macros` | listă | nu | macrocomenzile înregistrate (§6) |
| `props` | obiect | nu | proprietățile: `title`, `subject`, `author`, `keywords` (text ≤ 200) și `label` (`public`, `general`, `confidential`, `strict`) |
| `updatedAt` | text, dată ISO 8601 | se scrie mereu | momentul salvării; la citire nu contează (lipsă → `""`) |

Orice alt câmp de sus **se pierde** la citire. Câmpurile opționale lipsesc când au valoarea obișnuită (suita nu scrie `false`, liste goale sau valori implicite).
Exemplu minim (`probe/slides/minim.sslides`):
```json
{"format":"suite-slides","version":1,"theme":"simplu","slides":[{"id":"s1","layout":"title","els":[{"id":"e1","kind":"title","x":100,"y":220,"w":1080,"h":170,"text":"Bună ziua!"},{"id":"e2","kind":"subtitle","x":100,"y":410,"w":1080,"h":90,"text":"Prima mea prezentare"}],"notes":""}],"updatedAt":"2026-12-23T19:00:00.000Z"}
```
Prezentarea nouă: tema `simplu`, un slide `title` cu titlul la (100, 220, 1080 × 170) și subtitlul la (100, 410, 1080 × 90), ambele goale.

## 3. Slide-ul
| Câmp | Tip | Ce ține |
|---|---|---|
| `id` | text | se scrie mereu; lipsă → unul nou, la întâmplare (8 litere mici și cifre) |
| `layout` | text | **se scrie mereu**: `title`, `content`, `two`, `section`, `blank`; necunoscut → `blank` |
| `els` | listă de casete (§4) | **se scrie mereu**; ce nu e obiect se scoate |
| `notes` | text | **se scrie mereu** (poate fi `""`): notițele celui care prezintă |
| `bg` | `#rrggbb` | fundalul slide-ului; lipsă = al temei |
| `bg2`, `bgDir` | `#rrggbb`, `right` / `diag` / `radial` | fundal în degrade de la `bg` la `bg2`; `bgDir` lipsă = de sus în jos |
| `bgImg` | `data:image/…;base64,…` | poză de fundal, întinsă pe tot slide-ul (acoperă, centrată); are întâietate față de culoare |
| `hidden` | `true` | slide ascuns: rămâne în editor, prezentarea trece peste el |
| `noMaster` | `true` | pe acest slide nu apar casetele coordonatorului |
| `section` | text ≤ 100 | aici începe o secțiune cu acest nume (ține până la următorul slide cu `section`) |
| `advance` | număr 0,5–3600 | după câte secunde trece singur mai departe (zecimi); lipsă = la click |
| `transition` | text | cum intră slide-ul (`slides-liste.md` §7); lipsă = estompare |
| `trDir`, `trSplit` | text | direcția tranziției (lipsă = `l`, din dreapta) și opțiunea Împărțirii (lipsă = `vo`) |
| `trSpeed` | `fast` / `slow` | 0,5 s / 1 s; lipsă = 0,75 s |
| `trDur` | număr 0,1–10 | durata în secunde, aleasă liber (sutimi); are întâietate față de `trSpeed` |
| `trSound` | text | sunetul tranziției (`slides-liste.md` §8) |
| `comments` | listă | comentariile (nu apar pe slide): `{id, author ≤ 60, text ≤ 4000, date (ISO), done?, replies?: [{author, text, date}]}`; cele cu textul gol se scot |

Aspectul spune unde stau casetele la început și cum arată textul (§5.3); după aceea casetele se pot muta liber. Pozițiile de început, pe 1280 × 720 (pe alte mărimi se întind la fel):
- `title`: titlu (100, 220, 1080 × 170) + subtitlu (100, 410, 1080 × 90);
- `content`: titlu (70, 40, 1140 × 110) + listă (70, 170, 1140 × 500);
- `two`: titlu (70, 40, 1140 × 110) + două liste (70, 170, 555 × 500) și (655, 170, 555 × 500);
- `section`: titlu (100, 280, 1080 × 170);
- `blank`: nimic.

## 4. Casetele (`els`)
### 4.1 Ce are orice casetă
| Câmp | Ce ține |
|---|---|
| `id` | text, se scrie mereu (lipsă → unul nou). Legăturile, conectorii, declanșatoarele și grupurile se fac prin id |
| `kind` | `title`, `subtitle`, `body` (listă cu buline), `text` (casetă de text), `image`, `shape`, `table`, `chart`, `media`; necunoscut → `body` |
| `x`, `y`, `w`, `h` | numere, în puncte de slide (pot fi negative sau cu zecimale); lipsă → 100, 100, 400, 100 |
| `text` | text, se scrie mereu (`""` la poze, tabele…). La grafice e titlul, la clipuri numele fișierului, la poze o descriere scurtă |
| `hide` | `true`: ascunsă (nu se vede nici pe slide, nici în prezentare), dar rămâne în fișier |
| `grp` | text (litere, cifre, `_`, `-`, ≤ 40): casetele cu același `grp` sunt grupate (se aleg și se mută împreună) |
| `rot`, `flipH`, `flipV` | rotirea în grade, în sensul acelor de ceas (0–359,9, la zecime; −90 devine 270) și oglindirile. **Întâi se oglindește, apoi se rotește.** Nu au tabelele, graficele și clipurile |
| `link` | legătura în prezentare: `https://…`, `http://…`, `mailto:…`, `#next`, `#prev`, `#first`, `#last` sau `#s:<id slide>`; orice altceva (de exemplu `javascript:`) se scoate |
| `linkSnd`, `linkHover` | sunetul la click (`slides-liste.md` §8); `linkHover: true` = legătura și sunetul pornesc la trecerea mouse-ului |
| `lang` | limba de verificare a ortografiei (`en-US`, `fr`…; `none` = fără); lipsă = română |
| animațiile | `anim` și restul, §4.10 |

### 4.2 Textul (titlu, subtitlu, listă, text și textul din forme)
- **Rândurile** se despart cu `\n`. La liste (`body`) fiecare rând nevid e un punct; **tab-urile de la începutul rândului dau nivelul** (0–4: `"\tsubpunct"` = nivelul 2). Rândurile goale din liste nu se arată.
- **Mărimea literelor** nu se scrie în puncte, ci ca **înmulțitor** `size` (0,25–5) față de mărimea felului de casetă: titlu 64 pe aspectul `title`, 56 pe `section`, 44 în rest; tabel și grafic 22; toate celelalte 28 (în puncte de slide). Exemplu: un titlu pe `content` cu `size: 0.5` are 22 de puncte de slide = 16,5 pt. Rândul are înălțimea 1,25 × mărimea literei.
- Pe toată caseta: `color` (`#rrggbb`), `bold` (`true` sau `false`: `false` scoate aldinul titlului), `italic`, `underline`, `strike`, `font` (nume curat: litere, cifre, spații, `.`, `_`, `-`, ≤ 40; lipsă = fontul temei), `align` (`left`, `center`, `right`, `justify`), `valign` (`top`, `middle`, `bottom`), `spacing` (spațierea rândurilor, 0,5–5; 1 = simplă, nu se scrie), `spb` / `spa` (spațiu înainte / după fiecare paragraf, în pt, 0,5–200, din jumătate în jumătate), `inset` (marginile interioare `[sus, dreapta, jos, stânga]`, 0–200 px).
- **Pe paragrafe**: `pfmt` = listă cu câte o intrare pe rândul din `text` (aceeași numerotare ca la `split('\n')`): `{a?, sp?, b?, af?}` = aliniere, spațiere, înainte, după; `null` = ca toată caseta. Coada de `null`-uri nu se scrie.
- **Pe bucăți de text** (`marks`): listă de `{s, e, …}` = bucata dintre pozițiile `s` (inclusiv) și `e` (exclusiv), cu: `b`, `i` (`true` / `false`), `u`, `k` (tăiat), `c` (culoare), `f` (font), `z` (mărime, înmulțitor 0,2–6 față de casetă), `h` (evidențiere, culoarea de fundal), `v` (`sup` / `sub`, cu 65 % din mărime). **Pozițiile se numără în unități UTF-16**, ca în JavaScript: o literă românească (ă, î, ș, ț) e o unitate, dar un emoji e două. Un cititor scris în Rust (unde textul e UTF-8) trebuie să convertească. Bucățile se pun în ordine, cele goale sau ieșite din text se taie, cele lipite cu același format se unesc.
- **Listele** (`body`): `list` = `number`, `paren`, `alpha`, `upper`, `roman`, `none` (lipsă = buline în culoarea accentului); `listStart` = numărul primului punct (2–9999; lipsă = 1). La numerotare, fiecare nivel numără de la 1, iar un punct de nivel mai mic o ia de la capăt pe cele de sub el; nivelurile mai adânci schimbă felul: `1.` → `a.` → `i.` (la `alpha`: `a.` → `i.` → `1.`).
- Efecte: `tfx` (`shadow`, `glow`, `outline`, `reflect`), `tgrad` (`["#sus", "#jos"]`: literele umplute în degrade), `warp` (`archUp`, `archDown`, `circle`, `wave`: textul pe o curbă). Nu le au pozele, tabelele, graficele și clipurile.

### 4.3 Formele (`kind: "shape"`)
- `shape` se scrie mereu: unul din cele 175 de nume din `slides-liste.md` §5 (necunoscut → `rect`); **numele sunt cele ale formelor predefinite din formatul .pptx**, deci geometria se poate lua din standardul public.
- `fill` se scrie mereu: `"accent"` (= culoarea accent a temei, se schimbă cu tema) sau `#rrggbb`; greșit → `"accent"`.
- `fill2` + `fillDir` (`right`, `diag`, `radial`; lipsă = de sus în jos): umplere în degrade. `fillImg` (`data:image/…`): poza ca umplere, întinsă pe toată forma; are întâietate față de degrade.
- `path`: forma liberă, un traseu de tip SVG doar cu comenzile `M L C Q Z` și coordonate **între 0 și 1** (întinse pe casetă); are întâietate față de `shape`.
- Conturul: `line` (`#rrggbb`; fără el nu e contur), `lineW` (0,5–20 px, lipsă = 2), `lineDash` (`dash`, `dot`, `dashDot`).
- `transp`: transparența umplerii, 1–100 % (textul rămâne opac). `fx`, `rot3d`: efecte (`slides-liste.md` §10).
- **Textul din formă** e centrat pe ambele direcții, cu marginile 12 px sus-jos și 18 px stânga-dreapta (0 la formele mai subțiri de 40 px), iar culoarea lui se alege după umplere: luminozitatea `0,299·R + 0,587·G + 0,114·B` peste 160 → text `#111827`, altfel alb. `color` o schimbă.
- `cam: true`: forma arată camera web (în OS poate rămâne doar umplerea). `dgm`, `dgmRole` (`main`, `sub`, `link`), `dgmKind`, `dgmLvl` (2–3): forma face parte dintr-o diagramă (ajută doar la reașezare în editor; desenul e cel al formelor).

### 4.4 Liniile și conectorii (`shape: "line"`)
- Linia merge din **colțul stânga-sus al casetei în cel dreapta-jos**; `flipH` / `flipV` o întorc. Caseta poate avea `w` sau `h` 0 (linie orizontală / verticală). Culoarea și grosimea sunt `line` și `lineW`; fără `line`, linia are culoarea umplerii (`fill`) și grosimea 3.
- `ends` (`end`, `start`, `both`): săgețile. `route` (`elbow` = frântă în unghi drept, `curve` = curbată în S); cu `route`: `axes` (`hv`, `vh`, `vv`: cum pleacă de la capete, întâi începutul; lipsă = `hh`) și `bend` (0–1, unde e segmentul din mijloc; lipsă = 0,5).
- `stCxn` / `endCxn` = `{id, idx}`: capătul e lipit de punctul `idx` (0–7) al formei `id`: 0 sus, 1 stânga, 2 jos, 3 dreapta (mijlocul laturilor); elipsa are în plus 4–7 la 45°. Când forma se mută, linia o urmează (în fișier stă poziția de la ultima salvare, deci un cititor simplu poate desena doar caseta liniei).

### 4.5 Pozele (`kind: "image"`)
- `src` = **obligatoriu** `data:image/…;base64,…`. **O poză fără `src` bun (sau cu o adresă web) se scoate cu totul, fără mesaj.** Poza se arată întreagă în casetă, cu proporțiile ei (`contain`).
- `crop` = `{l, t, r, b}`: cât se taie din fiecare latură a pozei întregi (fracții 0–0,95; stânga + dreapta ≤ 0,95). Caseta arată doar partea rămasă; poza din fișier rămâne întreagă.
- `clip`: forma în care se vede poza (`slides-liste.md` §10). `alt`: textul alternativ (≤ 500). `adj` = `{b, c, s, tone}`: luminozitate și contrast (−100…100), saturație (0–200 %, 100 nu se scrie), `gray` / `sepia`.
- `line`, `lineW`, `lineDash`, `fx`, `rot3d`, `transp` ca la forme (chenarul se desenează deasupra pozei).
- Câmpuri care țin **sursa** pozei, ca editorul s-o poată schimba din nou; un cititor din OS poate arăta doar `src`: `eq` (textul unei ecuații, ≤ 400), `icon` (`{id, c, s, t?}`: pictograma din biblioteca suitei, culoarea, grosimea 1–4; un id necunoscut se scoate), `ink` (desenul de mână: `{lines: [{p: [x, y, x, y…], c, w (0,5–80), o (0,05–1), q?}], x, y, w, h}`, cel mult 500 de linii), `m3d` (un model 3D în base64, ≤ 4 MiB, cu `yaw`, `pitch`, `color`), `art` + `orig` (efectul artistic și poza de dinainte), `nobg` (poza de dinainte de scoaterea fundalului).
- `szoom` (doar cu `link: "#s:…"`): „zoom de slide”, după slide-ul ales se revine aici; `szsec`: același lucru pentru o secțiune întreagă.

### 4.6 Tabelele (`kind: "table"`)
- `cells` se scrie mereu: rânduri de text (`[["Capitol","Pagini"],["Începutul","40"]]`). Cititorul îl face **dreptunghiular**: cel mult **30 de rânduri × 12 coloane**, lățimea = cel mai lung rând, ce lipsește sau nu e text devine `""`, rândurile care nu sunt liste se scot; fără niciun rând → 3 × 3 gol. Primul rând e capul de tabel.
- `tlook`: doar ce diferă de obișnuit: `head: false` (fără cap colorat), `band: false` (fără rânduri alternate), `first: true` (prima coloană aldină), `last: true` (rândul de total, aldin, cu linie deasupra).
- `colW` / `rowH`: lățimile coloanelor / înălțimile rândurilor ca **părți din tabel** (suma 1; cel puțin 2 coloane / rânduri, numărul exact); egale → nu se scriu.
- `merge`: celule îmbinate, `[rând, coloană, câte rânduri, câte coloane]` (de la 0); textul stă în colțul stânga-sus, celelalte celule acoperite rămân `""`. Se scot: cele de o singură celulă, cele în afara tabelului, cele care se suprapun cu una de dinainte.
- Stil: `tstyle`, `tcolor` (culoarea stilului, `#rrggbb`; lipsă = accentul temei), `tborder`, `tlineW` (2–8 px; lipsă = 1), `tlineC`, `tpad`, `tdir` (`slides-liste.md` §10); `valign` (lipsă = la mijloc).
- `cfmt`: formatul fiecărei celule, aceeași grilă ca `cells`: `0` = fără, sau `{bg, fg, b, i, u, al}` (`al` = `left`, `center`, `right`).
- `slink`: `{path, sheet}` = tabelul vine dintr-o foaie de calcul de pe disc (calea întreagă). Doar pentru actualizare în editor; datele sunt deja în `cells`.

### 4.7 Graficele (`kind: "chart"`)
- `chart` se scrie mereu (24 de tipuri, `slides-liste.md` §9; necunoscut → `col`), `cells` la fel ca la tabel: **primul rând = numele seriilor, prima coloană = etichetele de pe axă** (`[["","Ana","Ion"],["Începutul","9","8"]]`). Numerele sunt text. Titlul graficului e `text`. **În fișier nu e nicio imagine**: graficul se desenează din date.
- Opționale: `cpal` (paleta 1–5), `cxt` / `cyt` (titlurile axelor, ≤ 100), `clab` (valorile scrise pe grafic), `cleg` (`t` sus, `r` dreapta, `none`; lipsă = jos), `cng` (fără linii de grilă), `cbg` / `cln` (fundalul și conturul zonei), `cfont`, `cink` (fontul și culoarea textului), `choff` (seriile ascunse: numărul coloanei din `cells`, de la 1).

### 4.8 Clipurile și sunetele (`kind: "media"`)
- `src` = **obligatoriu** `data:video/…` sau `data:audio/…` (altfel caseta se scoate). Numele fișierului stă în `text`.
- `autoplay` (pornește singur), `loop`, `vol` (0 – sub 1; lipsă = tare), `full` (pe tot ecranul), `hideIdle` (nu se vede cât nu rulează), `fadeIn` / `fadeOut` (0–10 s), `trimA` / `trimB` (de unde pornește / unde se oprește, în zecimi de secundă; o valoare sub 0,05 s se rotunjește la 0 și dispare), `bmk` (semne de carte, în zecimi, cel mult 20).
- Doar la video: `poster` (`data:image/…`, poza de dinainte de pornire). Doar la sunete: `across` (muzica ține și pe slide-urile următoare), `narr` (narațiunea înregistrată: pornește singură, nu se vede).

### 4.9 Ordinea, grupurile și ce se vede
Casetele se desenează în ordinea din `els`. Pe slide se desenează, de jos în sus: fundalul, bara de accent a aspectului (§5.3), casetele coordonatorului (§6), casetele slide-ului, apoi numărul, subsolul și data. Casetele cu `hide` nu se desenează nicăieri.

### 4.10 Animațiile
Pe orice casetă: `anim` (28 de feluri, `slides-liste.md` §6), și opțional:
- `animStart`: lipsă = **la click**; `with` = odată cu precedenta; `after` = după precedenta;
- `animDur` (0,1–20 s; lipsă = durata obișnuită a felului), `animDelay` (0–60 s), `animDir` (`t`, `l`, `r`; lipsă = de jos / în jos), `animLen` la căi (`s` = jumătate, `l` = dublu);
- `animPts` la `pathFree`: punctele drumului desenat, în puncte de slide, față de locul casetei (fără `[0, 0]` de la început), cel mult 64;
- `animOrder` (0–9999): locul în ordinea slide-ului; `animBy: "p"` (doar la liste): punctele intră pe rând, câte unul la click;
- `animTrig`: id-ul altei casete de pe slide = **declanșator** (animația pornește la click pe acea casetă, nu în rândul slide-ului);
- `more`: încă cel mult 9 animații pe aceeași casetă (`{anim, animStart, animDur, animDelay, animDir, animLen, animPts, animOrder}`), de exemplu intră, se mișcă, apoi pleacă.

**Cum se fac pașii** (cum îi calculează suita; proba `animatii.sslides` + `animatii.asteptat.json`):
1. Se iau casetele cu `anim` și fără declanșator. Ordinea: întâi cele cu `animOrder` (după număr), **apoi** cele fără, în ordinea din `els`. O animație din `more` vine imediat după cea de dinaintea ei a aceleiași casete, dacă nu are `animOrder` propriu.
2. Fiecare animație „la click” deschide un **pas** nou. Una „with” sau „after” intră în pasul de dinainte; dacă e prima de pe slide, face un pas care **pornește singur** când apare slide-ul (nu cere click).
3. În pas, „with” pornește odată cu începutul grupului curent, „after” după ce s-a terminat tot ce a pornit până atunci; apoi se adaugă `animDelay`. Exemplu (slide-ul `n1`): `x1` la click (0 s, ține 0,5), `x2` odată cu ea (0 s, ține 1), `x3` după ele cu 0,5 s întârziere → pornește la 1,5 s.
4. Pe paragrafe (`animBy: "p"`, listă cu cel puțin două puncte de prim nivel): fiecare punct de prim nivel (cu subpunctele lui) e un pas; primul pornește cum ar porni caseta, următoarele la click.
5. Înaintea pasului ei, o casetă cu **intrare** e ascunsă; cu ieșire, accent, cale sau comandă de clip stă la vedere. După o ieșire, caseta nu se mai vede.
6. Animațiile cu același declanșator pornesc toate la un click pe el, una după alta (dacă nu sunt „with”).

## 5. Tema și ce culori, fonturi și mărimi se văd
### 5.1 Tema finală
Se pornește de la tema `theme` (`slides-liste.md` §1), apoi, pe rând: `variant` schimbă cele 4 culori; `fonts` schimbă cele două fonturi; `colors` (sau `customColors`, când `colors` e `"propriu"`) schimbă din nou cele 4 culori. Ce iese: **fundal, text, titluri, accent, font titluri, font text**.
### 5.2 Culorile implicite
- Fundalul slide-ului = fundalul temei (dacă slide-ul nu are `bg` / `bgImg`). Textul = culoarea „text” și fontul textului; **casetele `title`** = culoarea „titluri”, fontul titlurilor, seminegru.
- Accentul colorează: formele cu `fill: "accent"`, bulinele listelor, bara aspectului, capul tabelelor (după stil).
### 5.3 Ce face aspectul cu textul
- `title`: tot textul e centrat pe orizontală; titlul stă jos în caseta lui, subtitlul sus, ușor estompat (85 %).
- `content` și `two`: titlul stă jos în caseta lui; sub el, **bara de accent** la (70, 156), 90 × 6, colțuri rotunjite.
- `section`: textul aliniat la stânga; bara de accent la (100, 460), 160 × 10.
- Titlurile sunt centrate pe verticală pe celelalte aspecte; casetele de text și listele încep sus.
- Numărul slide-ului (36 px de la dreapta, 20 de jos), subsolul (jos la mijloc) și data (36 px de la stânga) au 20 de puncte, estompate, și **nu apar pe slide-urile cu aspectul `title`**.

## 6. Restul prezentării
- **Coordonatorul** (`master.els`): casete ca oricare altele (§4), desenate în spatele fiecărui slide, fără animații. `layoutMasters` = `{title?, content?, two?, section?, blank?}`, fiecare cu o listă de casete, desenate peste cele ale coordonatorului doar pe slide-urile cu acel aspect. `noMaster` pe un slide le ascunde pe toate.
- **Pliantele** (`handoutMaster`): `header`, `footer` (≤ 200), `date: true`, `noNum: true` (fără numărul paginii), `per` (slide-uri pe pagină: 2, 4, 6, 9; lipsă = 3). **Notițele** (`notesMaster`): aceleași patru, plus `noImage` (fără poza slide-ului) și `noBody` (fără notițe). Colțurile: antetul stânga sus, data dreapta sus, subsolul stânga jos, numărul dreapta jos.
- **Prezentări personalizate** (`shows`): id-urile care nu există se scot; una fără niciun slide bun se scoate. Arată și slide-urile ascunse, dacă au fost alese anume; numărul de pe slide rămâne cel real.
- **Macrocomenzile** (`macros`, cel mult 200): `{name ≤ 60 (unic), steps, note? ≤ 300, key? (o literă mare, unică)}`; pașii (cel mult 500): `sel` (schimbări pe casetele alese; `x`, `y`, `w`, `h` ca diferență), `add` (o casetă nouă, fără id, curățată ca la §4), `upd` (`{n, p}`: schimbări pe a `n`-a casetă pusă), `del: true`, `slide` (schimbări pe slide), `newSlide` (un slide nou cu casetele lui). Un cititor din OS le poate păstra fără să le ruleze.

## 7. Cum scrie suita (de știut la citire și la scriere)
- Pe un rând, cheile în ordinea: `format`, `version`, `theme`, opționalele de sus, `slides`, `updatedAt`. În slide: `id`, `layout`, opționalele de fundal, `els`, `notes`, restul. În casetă: `id`, `kind`, `x`, `y`, `w`, `h`, `text`, restul. **Ordinea nu contează la citire**: comparați fișierele ca JSON, nu octet cu octet.
- Id-urile noi sunt 8 semne din `a–z0–9`, la întâmplare; în fișier poate sta orice text.
- Titlul prezentării nu e un câmp: e primul rând al primei casete `title` nevide (lipsă → „Prezentare”); din el se propune numele fișierului.

## 8. Câmpurile necunoscute și valorile greșite (văzute la probă, cu cititorul suitei)
- Cititorul suitei **refuză** doar: textul care nu e JSON, `format` diferit de `"suite-slides"` și lipsa listei `slides`.
- Tot restul se **curăță în tăcere** (proba `ciudat.sslides` → `ciudat.salvat-de-suita.sslides`): câmpurile necunoscute se pierd (sus, pe slide, pe casetă); o valoare greșită dispare (`numbers: "da"`, `color: "#GGGGGG"`, `align: "diagonal"`, `link: "javascript:…"`, `size: 9`), cu excepția câtorva care primesc valoarea obișnuită (`theme` → `simplu`, `layout` → `blank`, `kind` → `body`, `shape` → `rect`, `fill` → `accent`, `chart` → `col`, `notes` care nu e text → `""`); numerele prea mari se taie (`transp: 250` → 100, `rot: 450` → 90, `custom` la 96–5376); un slide care nu e obiect devine un slide gol `blank`; o casetă care nu e obiect, o poză sau un clip fără `src` bun **se scot**.
- Doi pași care schimbă fișierul la fiecare deschidere: un comentariu fără `id` primește unul nou, iar unul cu o dată care nu se poate citi primește **data deschiderii**.
- **La următoarea salvare, ce s-a pierdut nu mai revine.** Pentru OS recomandăm: cititorul păstrează câmpurile pe care nu le știe și le scrie înapoi neatinse.

## 9. Fișierele de probă (`suita-os/formate/probe/slides/`, inventate de noi)
Verificate cu cititorul (`parseDeck`) și scriitorul suitei, la `56cb20f`. Poza (8 × 6 și 4 × 4 pixeli) și sunetul (0,5 s, un ton de 440 Hz) din probe sunt făcute de noi, din program.
| Fișier | Ce probează | Rezultatul în suită |
|---|---|---|
| `minim.sslides` | un slide de titlu cu titlu și subtitlu | primit, scris înapoi identic |
| `gol.sslides` | prezentarea nouă, goală (cu id-uri fixe) | primit, identic |
| `fara-slide-uri.sslides` | `slides: []`, fără temă | primit: tema `simplu` și un slide de titlu nou (`…salvat-de-suita.sslides`; id-urile acolo sunt cele trase la întâmplare la probă) |
| `bogat.sslides` | aproape tot din §2–§6, pe 6 slide-uri: mărimea 4:3, varianta, fonturile, culorile proprii, numere, subsol, data, buclă, interval, ghidaje, prezentare personalizată, coordonator + aspect, pliante, notițe, macrocomandă, proprietăți; bucăți de text formatate, comentarii cu răspuns, tranziții (cu durată, direcție, sunet), listă numerotată pe niveluri cu formatare pe paragrafe, intrare pe paragrafe, forme (rotunjită cu contur întrerupt, stea în degrade rotită și oglindită, formă liberă, nor cu text pe arc), grup, linie lipită cu săgeți, legătură, poză decupată în elipsă cu ajustări, tabel cu îmbinare și format pe celule, grafic cu o serie ascunsă, sunet cu decupare și semn de carte, fundal în degrade și cu poză, slide ascuns, declanșator, casetă cu trei animații | primit și scris înapoi **identic** (în afară de `updatedAt`) |
| `ciudat.sslides` | câmpuri necunoscute, valori greșite și în afara limitelor, casete și slide-uri care nu sunt obiecte, poze și clipuri fără `src` bun, text cu emoji și bucată prea lungă, tabel strâmb | primit; ce rămâne e în `ciudat.salvat-de-suita.sslides` (fiecare schimbare e una din regulile din §2–§4, §8; data comentariului e cea a probei) |
| `animatii.sslides` + `animatii.asteptat.json` | 4 slide-uri: „with” / „after” / întârziere, pas care pornește singur, `animOrder`, intrare pe paragrafe (cu un rând gol), casetă cu 3 animații, declanșator cu două animații | pașii calculați de suită (cheia casetei sau `id#paragraf` / `id~animație`, felul, `at`, `dur`, cum pornește) și ce e ascuns / plecat după fiecare click |
| `refuzat-alt-format.sslides` | `format: "suite-doc"` | refuzat |
| `refuzat-fara-slides.sslides` | `format` bun, fără `slides` | refuzat |
| `refuzat-nu-e-json.sslides` | un text simplu | refuzat (nu e JSON) |

## 10. Lista de verificare pentru cititorul din OS
1. Refuză doar ce nu e JSON, nu are `format: "suite-slides"` sau nu are lista `slides`; nu cere `version`.
2. Cu `slides: []` deschide un slide de titlu gol; fără `theme` folosește `simplu`.
3. Pune pânza la mărimea din `size` / `custom` (lipsă = 1280 × 720) și desenează casetele la `x`, `y`, `w`, `h`, **în ordinea din `els`** (ultima deasupra).
4. Calculează tema finală din `theme` → `variant` → `fonts` → `colors` / `customColors` (§5.1); fundalul, textul și titlurile iau culorile ei.
5. Mărimea literelor = mărimea felului (§4.2) × `size`; rândul = 1,25 × litera.
6. Liste: un punct pe rând nevid, nivelul din tab-urile de la început, buline sau numere după `list` / `listStart`.
7. `marks`: pozițiile în **unități UTF-16** (în `ciudat.sslides`, „Salut 👋 lume” are lungimea 13).
8. Formele: cel puțin `rect`, `round`, `ellipse`, `line` și poligoanele simple; `fill: "accent"` = accentul temei; textul din formă alb sau închis după §4.3.
9. Pozele din `src` (cu `crop`), tabelele din `cells` (cu `merge`, `colW`, capul și rândurile alternate), graficele desenate din `cells` (cel puțin `col`, `line`, `pie`).
10. Rotirea după oglindire; `hide` nu se desenează; slide-urile `hidden` se sar în prezentare.
11. Coordonatorul și aspectele lui în spatele slide-ului (fără `noMaster`); numărul, subsolul și data, dar nu pe slide-urile `title`.
12. În prezentare: tranziția slide-ului, `advance`, și pașii animațiilor exact ca în `animatii.asteptat.json` (câte click-uri, ce e ascuns după fiecare).
13. Ignoră fără să cadă orice câmp necunoscut sau greșit (`ciudat.sslides` se deschide).
14. La salvare scrie mereu: sus `format`, `version: 1`, `theme`, `slides`, `updatedAt`; pe slide `id`, `layout`, `els`, `notes`; pe casetă `id`, `kind`, `x`, `y`, `w`, `h`, `text` (+ `shape` și `fill` la forme, `cells` la tabele și grafice, `chart` la grafice); celelalte doar când au ceva.
15. **Păstrează** câmpurile necunoscute (§8) — aici putem fi mai buni decât suita.
16. `bogat.sslides` citit și scris înapoi dă același conținut JSON (fără `updatedAt`).

## 11. Ce am observat în suita de azi (pentru centru; nu blochează)
1. **Lipsa listei `slides` face fișierul refuzat**, pe când la `.ssheet` și `.sdoc` lipsa conținutului dă un document gol. Nu e greșit, dar e altfel decât la celelalte două; un cititor din OS ar putea fi mai îngăduitor (deschide un slide gol).
2. `animStart`, `animDur`, `animDelay`, `animOrder` și `animTrig` rămân în fișier când `anim` e un fel necunoscut (`ciudat.sslides`: `animStart: "with"` fără animație). Nu strică nimic, dar sunt resturi.
3. Un comentariu fără `id` sau cu o dată de necitit primește la **fiecare** deschidere alt id / data de atunci, deci fișierul se schimbă la salvare fără ca omul să fi atins ceva.
4. O poză sau un clip cu o adresă web în `src` (de exemplu dintr-un fișier făcut de alt program) **dispare cu totul la deschidere**, cu textul și descrierea ei, fără niciun mesaj. Probabil intenționat (nimic de pe web), dar omul n-ar ști de ce i-a dispărut poza.
5. Tabelele și graficele mai mari de 30 de rânduri sau 12 coloane se taie la deschidere, tot fără mesaj (graficele, care pot avea date mai multe, pierd seriile de după coloana 12).
