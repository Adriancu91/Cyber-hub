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

Greșeli de fapt: n-am văzut. **Învechit:** cărțile Rust sunt la ediția 2021 a limbajului (dec. 2022); documentația Go descrie limbajul până la versiunea 1.19 (2022) și are note de
versiune vechi (Go 1.1–1.19) — corecte pentru anul lor; anul fiecărei pagini se păstrează în manifest. SICP folosește
Scheme din 1996 — limbaj vechi, idei de bază. **Îndreptări cu mâna: 0** (n-a fost nevoie).

## 4. Date despre oameni și subiecte delicate
- Numele autorilor blogului Go (`by:`) stau doar în câmpul `autori` (atribuire). În texte apar nume publice de autori și
  ingineri (de ex. mulțumiri, istoria limbajului); nimic privat, nicio adresă. Personajele din exercițiile SICP
  (Ben Bitdiddle, Alyssa P. Hacker) sunt inventate de autori.
- Subiecte delicate (punctul 3): niciunul în probe. Blogul Go are o postare despre pandemie (2020) — fără sfaturi medicale.

## 5. Ordinea de citire pentru cititori
Amândouă sunt mici și dense: **se citesc întregi**, SICP întâi (178 de mii de cuvinte, 30 de pagini), apoi Go în ordinea:
`ref/` (specificația și modulele), `doc/` (ghiduri, tutoriale, Effective Go), `blog/`, apoi notele de versiune `doc/go1.*`.
Coduri de urmărit: `GOL` (trimiteri la figuri scoase), `GRESIT`. Codul din ele s-ar putea verifica și prin compilare — mai târziu.

## 6. Ce urmează pe raft
Cărțile Rust: rețetă gata (`RETETA-RUST.md`). Urmează documentațiile Python 3.11 (PSF v2, exemplele 0BSD) și
PostgreSQL 15 (licența PostgreSQL), apoi MDN (întâi măsurat). ArchWiki doar catalogat (GFDL).
