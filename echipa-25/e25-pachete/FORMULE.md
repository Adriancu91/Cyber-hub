# FORMULE — formulele `<math>` la desfacerea plină (e25-pachete, 25 dec 2026)

Nota centrului din 25 dec 03:41 (Laboratorul, 03:37): la matematică și fizică, `--plin` scotea formulele fără urmă
(„se exprimă ca:” și apoi nimic), deci programul nu le vedea. Totul e SIMULARE pe procesor, pe aceeași arhivă publică
(`rowiki-20261201-pages-articles-multistream.xml.bz2`, 859.470.269 o., SHA-256 `5294ee26…a095d`, CC BY-SA 4.0 + GFDL),
adusă din nou în sesiune. În hub: doar numere și cele câteva exemple scurte de mai jos. Predicția: `PREDICTIE.md`,
„Runda 18, formulele”, scrisă înainte de rulări.

## 1. Cele două feluri (opțiunea `--formule`, doar cu `--plin`)
| felul | ce rămâne în locul formulei | în manifest (`desfacere`) |
|---|---|---|
| **(a) `--formule gol`** (implicit, până hotărăsc Kronos și Adrian) | `[…]`, numărat ca orice gol (`goluri` pe rând; numele golului `<math>` / `<chem>`) | `pachet_kronos::plin v2 (…; formule: gol)` |
| **(b) `--formule latex`** | sursa LaTeX, între `\(` … `\)` dacă e în frază, între `\[` … `\]` dacă stă pe rândul ei (sau `display="block"`); chimia `<chem>X</chem>` / `<ce>X</ce>` → `\(\ce{X}\)` | `pachet_kronos::plin v2 (…; formule: latex)` |

Regulile (scrise de noi, `src/plin.rs`, pasul 3a, înaintea pasului care scoate etichetele):
- formulă = `<math>…</math>`, `<chem>…</chem>`, `<ce>…</ce>` (chimia dispărea la fel, așa că am luat-o și pe ea; se numără separat);
- „pe rândul ei” = înainte doar spații / `:` de indentare, după doar spații și `.` `,` `;` `:`; altfel e „în frază”;
- (b): spațiile și rândurile noi din formulă devin câte un spațiu; semnele formulei (`{ } | [ ] ' < & …`) sunt ferite de
  pașii de după, deci ies literă cu literă; `\(`, `\)`, `\[`, `\]` sunt delimitatorii obișnuiți din LaTeX, rari în proza română;
- `<math/>` și formula goală dispar; una neînchisă: ca înainte (doar eticheta dispare);
- o formulă dintr-o casetă / un șablon care dispare întreg dispare cu el și **nu** e numărată;
- (a): un rând rămas doar cu `[…]` venit dintr-o formulă **rămâne** (se vede golul după „ca:”); rândurile rămase doar cu `[…]`
  dintr-un șablon se scot ca înainte;
- `desface` fără `--plin` (forma W2) e **neschimbat la octet** (verificat pe toată arhiva: `cmp` identic).

```sh
desface --plin [--formule gol|latex] <arhiva.xml.bz2> > articole.jsonl
wiki_nou --plin [--formule gol|latex] --arhiva <arhiva> …          # restul argumentelor ca în PENTRU-KRONOS-PLIN.md
formule_masura <arhiva.xml.bz2> [--exemple N] > formule.json       # numărătorile de mai jos (~5 min, un fir)
```

## 2. Câte formule are arhiva (MĂSURAT, `formule_masura`, 4 min 48 s; numerele în `formule_20261201.json`)
| | |
|---|---|
| articole (spațiul principal, fără redirecționări) | 551.002 |
| articole cu cel puțin o formulă în wikitext | **3.770** (0,68 %) |
| etichete `<math>` / `<chem>`+`<ce>` în wikitext | **66.465** / 431 |
| formule rămase în text după `--plin` (restul erau în casete scoase) | **64.605** / 427, în 3.672 de articole |
| dintre ele, pe rândul lor (`\[ … \]`) | 17.717 (27,2 %) |
| goluri `[…]` pe toată arhiva: fără formule → cu (a) | 865.754 → **930.786 (+7,5 %)** |
| texte cu cel puțin un gol: fără formule → cu (a) | 156.144 → 158.812 (+2.668: articole care nu aveau niciun gol) |
| litere / octeți ai textului: (a) → (b) | +0,13 % / +0,18 % |

Ce s-a schimbat față de `--plin` de ieri (v1), pe toată arhiva, rând cu rând: **3.672 de articole** (exact cele cu formule
rămase în text); celelalte 547.330 sunt **la octet aceleași**. La goluri, felul (b) dă 865.754 față de 865.749 la v1 (+5, în
2 texte mai puține): probabil șabloane lipite de o formulă, care la v1 rămâneau singure pe rând și dispăreau fără gol, iar
acum stau în frază (n-am urmărit drumul de două ori, deci „probabil”).

## 3. Exemple (cele mai scurte, din articole adevărate; fragmente sub 15 cuvinte; `⏎` = rând nou)
**(a) `gol`:**
1. „Z”: `În matematică, […] este mulțimea numerelor întregi.`
2. „Spirala lui Fermat”: `… este dată de ecuația ⏎ […]`
3. „Constantă fizică” (rând de tabel): `viteza luminii în vid | […] | m•s-1 | 299 792 458 (prin def.)`

**(b) `latex`:**
1. „Z”: `În matematică, \(\mathbb{Z}\) este mulțimea numerelor întregi.`
2. „Spirala lui Fermat”: `… este dată de ecuația ⏎ \[r=\pm a\sqrt{\varphi}\]`
3. „Propan” (chimie): `\[\ce{C3H8 + 5O2 -> 3CO2 + 4H2O + Q}\]`

Se vede și de ce hotărârea nu e simplă: (b) păstrează sensul („Z” e mulțimea numerelor întregi abia cu `\mathbb{Z}`), dar
aduce în pachet comenzi LaTeX (`\,`, `\!`, `\mathrm`) pe care tokenizatorul de azi nu le-a văzut în W2; (a) e curat, dar
fraza rămâne fără subiect. Ce intră în pachete hotărăsc Kronos și Adrian.

## 4. Testele (`tests/formule.rs`, 10, articole inventate, așteptările scrise înaintea rulării: 0 picate la prima rulare)
În rând și pe rândul ei la (a) și (b), `display="block"`, semnele ferite în LaTeX, chimia, `<math/>` / goală / neînchisă,
formula din caseta scoasă (nenumărată), formula din celula de tabel, articol fără formule (cele două feluri identice),
`desface` de azi neatins, numele desfacerii din manifest. Toată suita: `cargo test --release --offline` → **200 verzi** + 4 doar
la cerere.
