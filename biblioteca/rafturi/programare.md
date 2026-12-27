# Fișa raftului „programare” (pasul B7; treapta 8 din `HARTA.md`)

Scris de sesiunea `biblioteca`, 24 dec 2026, 23:35–23:58. Pagina pentru Adrian e §1; restul e pentru centru.
În hub nu e niciun text din surse: doar nume de fișiere, sume, cifre. Textele scoase la probă au stat doar în afara hub-ului.

## 1. Pe scurt, pentru Adrian
- Azi Kronos are cod Python, dar **nicio carte sau documentație care să explice programarea** în cuvinte. Primele două
  surse sunt gata de adus: **cartea clasică SICP** („Structura și interpretarea programelor”, MIT, 1996; licență
  CC BY-SA 4.0) și **documentația limbajului Go** (ghiduri, specificația, blogul echipei, 2009–2022; CC BY 4.0).
- Împreună: **~605.000 de cuvinte** de engleză scrisă de oameni, cu ~2.700 de bucăți de cod explicate (MĂSURAT pe
  copia de probă). Toate sunt dinainte de 2023 (nu pot avea text de model).
- Proba citită de mine: **SICP 27 / 30 curate, Go 27 / 30 curate** (după îndreptarea programului; §3). Pragul e 9 din 10:
  trece la amândouă. Rețeta: `retete/programare-en/RETETA.md` (~12 MB de adus; aprobarea ține acum de Adrian).
- **Cărțile limbajului Rust** (patru cărți, licențe MIT / Apache-2.0, primite la Î31): **~353.000 de cuvinte** în plus,
  proba **30 / 30**; rețeta `retete/programare-en/RETETA-RUST.md` (~26 MB). Cu ele raftul ajunge la **~958.000 de cuvinte**.
- **Documentația Python 3.11.1** (dec. 2022, licența PSF v2, exemplele și sub 0BSD) și **documentația PostgreSQL 15.1**
  (nov. 2022, licența PostgreSQL), după Î31: **1.276.241 + 811.829 de cuvinte** (MĂSURAT), probele **30 / 30** și
  **29 / 30** pe programul îndreptat; rețeta `retete/programare-en/RETETA-PY-PG.md` (~30 MB de adus). Cu ele raftul
  ajunge la **~3,05 milioane de cuvinte**. O întrebare (**Î33**): cele 2.259 de paranteze „(Contributed by …)” din
  paginile „What's New” ale Python — le păstrăm sau le scoatem prin program.
- **Î32, răspunsul centrului (25 dec 00:15):** semnul `noindex,follow` al paginilor SICP e doar pentru motoarele de
  căutare, nu o oprire a cititului. Hotărăsc **licența** (CC BY-SA 4.0, scrisă pe pagina cărții de la MIT Press, citită
  24 dec) și **`robots.txt`** (lipsă pe `mitp-content-server.mit.edu`, 404, citit 24 dec): amândouă îngăduie aducerea.

## 2. Regulile de curățare (`unelte/doc_text`, aceleași la fiecare rulare)
Programul e al nostru (Rust fără dependențe, 20 de teste pe fragmente inventate). Regulile, pe scurt:
| regula | ce face | de ce |
|---|---|---|
| D0 | antetul paginii iese; titlul rămâne primul rând; autorii (`by:`) merg în câmpul `autori`, nu în text | atribuirea cerută de licență, fără nume în textul de antrenare |
| D1 | `{{…}}` (șabloanele site-ului Go) ies; cele care aduceau cod sau imagini din alt fișier lasă un „loc scos”; din `raw` rămâne textul (e al autorului) | 514 locuri scoase la Go; 85 de bucăți `raw` păstrate |
| D2 | ies întregi: meniuri, scripturi, tabele (figuri și tabele de cifre), epigrafele altor autori | nu sunt text curgător sau nu sunt sub licența cărții |
| D3 | marcajul HTML iese; entitățile (`&amp;` …) se decodează după tabelul nostru; una necunoscută rămâne și se numără | 0 necunoscute la SICP, 1 la Go |
| D4 | codul rămâne literă cu literă (`<pre>`, `<tt>` cu `<br>`, blocurile Markdown) | codul explicat e chiar ce vrem |
| D5 | literele desenate ca imagini (14 glife SICP: θ, λ, π, φ, ψ, √, ←, →, ↑, ↦, ⋮, ∫, ≈, Θ — tabel `retete/programare-en/glife-sicp.tsv`, văzute de mine) devin caractere; un paragraf cu altă imagine în mijloc iese; lângă o formulă sau un tabel scos, paragraful care trimite la el iese | o frază cu gaură e un text stricat |
| D6 | numerele notelor de subsol ies (notele rămân, la sfârșitul capitolului); `x<sup>2</sup>` → `x^2` | — |
| D7 | ghilimelele TeX (două accente, două apostrofuri) → `"` | marcaj, nu text |
| D8 | Markdown: legăturile rămân doar cu textul, imaginile ies, semnele de subliniere și de cod ies, rândurile unui paragraf se unesc; în liste, rândurile indentate continuă elementul | — |
| D9 | o pagină cu sub 200 de cuvinte iese (60 la *Rust by Example*, care are pagini scurte prin felul ei) | anunțuri scurte, pagini goale după D2 |
| D1b | cărțile Rust: `{{#include …}}` / `{{#rustdoc_include …}}` se desfac din fișierele depozitului (doar dinăuntrul lui); se ia partea arătată cititorului | altfel cartea și-ar pierde aproape tot codul (676 de incluziuni) |
| D4b | în blocurile `rust`, rândurile ascunse cititorului (`# …`) ies; comentariile HTML ies din Markdown | textul e cel pe care îl vede cititorul |

| D2c | (25 dec) ies întregi elementele cu `role` navigation / search / contentinfo și cele cu o clasă din listă: meniurile Sphinx (`sphinxsidebar`, `related`), subsolul (`footer`), ancorele „¶” (`headerlink`), sus/jos-ul DocBook (`navheader`, `navfooter`), cuprinsurile (`toc`, `toctree-wrapper`) | paginile Python și PostgreSQL sunt făcute de generatoare: meniul și subsolul se repetă pe fiecare pagină |
| D2d | (25 dec) tabelul DocBook vine învelit (`div.table`, cu titlul „Table F.16. …”); iese tot învelișul, ca un tabel (și figurile) | titlul unui tabel scos ar rămâne singur |
| D5c | (25 dec) paragraful de dinaintea unui tabel scos care îl numește („shown in Table 71.1”) iese și el | fraza ar trimite la ceva ce nu mai e |
| D6b / D6c | (25 dec) semnele de notă din Sphinx (`footnote-reference`, eticheta „1”) și din DocBook (`<sup>[2]</sup>`) ies; notele rămân | numere rămase în text |
| D8b | (25 dec) `<li><p>…` — paragraful dinăuntrul unui element de listă rămâne pe rândul „- ” | altfel „-” rămânea singur pe rând |
| `--fara-sabloane` | (25 dec) D1 se oprește pentru paginile fără șabloane | la Python `{{` e text și cod, nu șablon |

**Ce pierdem prin D5 (MĂSURAT):** SICP 131 de paragrafe, **5.186 de cuvinte (2,8 %)** — formulele cărții sunt imagini și
nu le putem scrie noi; Go 183 de paragrafe, 4.530 de cuvinte (1,1 %). Nimic nu e rescris.

## 3. Proba (30 de bucăți luate la întâmplare pe sursă, citite de mine; bucată = 600–1.300 de caractere de la un paragraf)
| sursa | proba | curate | cu resturi | altă limbă | text generat / tradus automat | dubluri | greșite / învechite |
|---|---|---|---|---|---|---|---|
| SICP, proba 1 (seed 2412) | 30 | 28 | 2 (fraze care trimiteau la un tabel scos) | 0 | 0 | 0 | 0 |
| → îndreptare: tabelul scos e și el „loc scos” (D2 + D5); `<tt>` cu rând nou în mijloc = spațiu | | | | | | | |
| SICP, proba 2 (seed 2415, pe programul îndreptat) | 30 | **27** | 3: 2 „Thus / this definition” care trimit la o formulă scoasă (nu se poate repara fără formulă), 1 spațiu lipsă (`definew` — îndreptat apoi în program) | 0 | 0 | 0 | 0 |
| Go, proba 1 (seed 2413) | 30 | 25 | 5: ancore `{#…}` în titluri (2), rânduri de listă luate drept cod (2), un titlu lipit de paragraf (`1<<24` din cod citit ca etichetă) | 0 | 0 | 0 | 0 |
| → îndreptare: ancorele ies (D8); listele (D8); o etichetă începe cu literă (D3) | | | | | | | |
| Go, proba 2 (seed 2414, pe programul îndreptat) | 30 | **27** | 3: un apostrof invers pierdut în textul despre apostrofuri, o legendă „Photos by …” rămasă fără poze, un discurs care arată spre diapozitive („obiectul verde”) | 0 | 0 | 0 | 0 |
| Rust, proba 1 (seed 2416; cele patru cărți la un loc) | 30 | 23 | 7: comentarii HTML rămase (`<!-- ignore … -->`, 5), `\` de rupere de rând în gramatica Reference (1), un `>` de citat rămas (1) | 0 | 0 | 0 | 0 |
| → îndreptare: comentariile HTML ies, `>` și `\` de la capăt de rând ies (D8); Go rulat din nou: 427.099 de cuvinte | | | | | | | |
| Rust, proba 2 (seed 2417, pe programul îndreptat) | 30 | **30** | 0 | 0 | 0 | 0 | 0 |
| Python 3.11.1, proba 1 (seed 2418) | 30 | 23 | 7: „-” singur pe rând în listele Sphinx (6), numerele notelor de subsol rămase (2; un fir are amândouă) | 0 | 0 | 0 | 0 |
| → îndreptare: D8b (listele), D6b (notele) | | | | | | | |
| Python 3.11.1, proba 2 (seed 2419, pe programul îndreptat) | 30 | **30** | 0 (o bucată pare tăiată, dar e capătul unei casete „See also”, întreagă în pagină) | 0 | 0 | 0 | 0 |
| PostgreSQL 15.1, proba 1 (seed 2420) | 30 | 29 | 1: „Table F.16 lists …” rămas fără tabel | 0 | 0 | 0 | 0 |
| → îndreptare: D2d (învelișul tabelului), D5c (paragraful care numește tabelul) | | | | | | | |
| PostgreSQL 15.1, proba 2 (seed 2421, pe programul îndreptat) | 30 | **29** | 1: semnele de notă DocBook „^[3]” (îndreptat apoi prin D6c; pe toată ieșirea au rămas 0) | 0 | 0 | 0 | 0 |

Greșeli scrise de autori, lăsate cum sunt: un spațiu înainte de punct („Section 25.1 .”) și unul înainte de un nume
(„BaseHTTPRequestHandler .log_message”) — așa sunt în paginile sursei. Greșeli de fapt: n-am văzut. **Învechit:** cărțile Rust sunt la ediția 2021 a limbajului (dec. 2022); documentația Go descrie limbajul până la versiunea 1.19 (2022) și are note de
versiune vechi (Go 1.1–1.19) — corecte pentru anul lor; anul fiecărei pagini se păstrează în manifest. SICP folosește
Scheme din 1996 — limbaj vechi, idei de bază. Python 3.11 și PostgreSQL 15 sunt versiunile de la sfârșitul lui 2022; paginile „What's New”
pentru Python 2.x–3.10 și funcțiile scrise „deprecated” descriu lucruri vechi, cu anul lor — corecte pentru versiunea lor. **Îndreptări cu mâna: 0** (n-a fost nevoie).

## 4. Date despre oameni și subiecte delicate
- Numele autorilor blogului Go (`by:`) stau doar în câmpul `autori` (atribuire). În texte apar nume publice de autori și
  ingineri (de ex. mulțumiri, istoria limbajului); nimic privat, nicio adresă. Personajele din exercițiile SICP
  (Ben Bitdiddle, Alyssa P. Hacker) sunt inventate de autori.
- **Python, paginile „What's New” (18 pagini):** **2.259 de paranteze „(Contributed by <nume> in bpo-…)”**, 15.007 cuvinte
  (1,2 % din documentația Python; MĂSURAT) — numele publice ale celor care au scris codul, ca mulțumire. Nu sunt date
  private, dar sunt nume de oameni (punctul 2) → **Î33**. Notele de versiune PostgreSQL (aceleași nume pe fiecare rând)
  sunt deja afară (regula S1).
  **25 dec 17:00 — Î33 (a), „mers pe recomandare”:** regula P3 (`doc_text --fara-atribuiri`) scoate **2.278** de paranteze
  (15.132 de cuvinte; măsurat pe HTML, de aici diferența față de 2.259 numărate pe text), rămân ~25 de nume în alte forme;
  rularea din nou pe TUF: `retete/programare-en/RETETA-PY-PG.md` §C.
- Subiecte delicate (punctul 3): niciunul în probe. PostgreSQL are capitole de securitate (parole, criptare) — tehnice. Blogul Go are o postare despre pandemie (2020) — fără sfaturi medicale.

## 5. Ordinea de citire pentru cititori
Amândouă sunt mici și dense: **se citesc întregi**, SICP întâi (178 de mii de cuvinte, 30 de pagini), apoi Go în ordinea:
`ref/` (specificația și modulele), `doc/` (ghiduri, tutoriale, Effective Go), `blog/`, apoi notele de versiune `doc/go1.*`.
Coduri de urmărit: `GOL` (trimiteri la figuri scoase), `GRESIT`. **Python și PostgreSQL** sunt mari (2,1 milioane de cuvinte): întâi probă de 40 de felii, apoi întregi, în ordinea
tutorial → ghiduri (`howto/`, „Tutorial” PostgreSQL) → referința limbajului → biblioteca / comenzile SQL → API-ul C;
„What's New” la urmă. Codul din ele s-ar putea verifica și prin compilare — mai târziu.

## 6. Ce urmează pe raft
Cărțile Rust: rețetă gata (`RETETA-RUST.md`). Python 3.11.1 și PostgreSQL 15.1: rețetă gata (`RETETA-PY-PG.md`).
Urmează MDN (întâi măsurat). ArchWiki doar catalogat (GFDL).

## 7. Programare EN: „gata” (tura a treizeci și una, 27 dec 2026, Î59 (2))
- **Î59 (2): da, după rularea pe TUF.** Laboratorul a rulat Python 3.11.1 cu P3 (M-73, 27 dec 16:20): `texte.jsonl`
  **`0ce4b160…7b45`, la octet cu rețeta** (`RETETA-PY-PG.md` §C), 409 pagini, 1.261.113 cuvinte, P3 a scos 2.278 de
  atribuiri (`laborator-tuf/biblioteca/programare-en-python-p3/`). Celelalte (SICP, Go, cele 4 cărți Rust, PostgreSQL 15.1)
  erau deja la octet (M-59; sumele în `manifeste/programare-en.json`, `programare-rust.json`, `programare-en-c.json`).
- **PREDARE → kronos: raftul „programare (en)”**: SICP, documentația Go, 4 cărți Rust, Python 3.11.1 (cu P3),
  PostgreSQL 15.1 — **~3.031.437 de cuvinte** (MĂSURAT pe bucăți, adunat de mine). Licențele permisive cu textul lor lângă
  sursă (Î31). Codul din pagini rămâne în blocurile lui.
