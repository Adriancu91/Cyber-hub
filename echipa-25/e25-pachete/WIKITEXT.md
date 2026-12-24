# WIKITEXT — desfacerea wikitext-ului în text, scrisă de noi (runda a zecea; e25-pachete, 24 dec 2026)

Veriga 4 din `WIKI-NOU.md` §2, varianta (a) a lui Î17 (centrul, 24 dec 08:53: „o scriem noi, în Rust, cu reguli publice
scrise de noi”). Codul: `pachet_kronos::wikitext` (`no_std + alloc`, fără dependențe), funcția `desface(w) -> String`.
Nu e copia niciunei unelte: n-am citit codul celor care au făcut copia W2. Regulile de mai jos sunt ale noastre; unde am
ales o formă anume (titlurile, listele, categoriile), am ales-o **după ce am văzut forma publică a textului W2** (setul
`wikimedia/wikipedia` `20231101.ro`), ca textul nou să semene cu cel vechi. Totul e SIMULARE pe procesor.

## 1. Regulile, în ordinea în care se aplică
1. **Comentariile** `<!-- … -->` dispar (unul neînchis: până la sfârșit).
2. **`<nowiki>…</nowiki>` și `<pre>…</pre>`**: etichetele dispar, conținutul rămâne literă cu literă (ferit de toți pașii
   următori: semnele `[ ] { } ' < > = * # : ; | & _ - ~` se mută temporar în zona privată Unicode și se pun la loc la pasul
   12). `<nowiki/>` dispare.
3. **Etichetele scoase cu tot conținutul:** `ref`, `references`, `math`, `chem`, `ce`, `gallery`, `timeline`, `graph`,
   `mapframe`, `maplink`, `templatestyles`, `score`, `imagemap`, `inputbox`, `categorytree`, `syntaxhighlight`,
   `source`, `hiero`, `indicator`, `section`. Una închisă singură (`<ref name="a" />`) dispare; una neînchisă: doar
   eticheta; o închidere rămasă singură (`</ref>`) dispare.
4. **Șabloanele și tabelele**, cu imbricare (o stivă): `{{…}}`, parametrii `{{{…}}}`, tabelele `{| … |}` (amândouă
   semnele la început de rând, după spații sau `:`). Dispar întregi. Unul neînchis până la sfârșit: semnele lui rămân
   (ca la afișare) și citirea merge mai departe.
5. **Legăturile interne** `[[țintă|text]]`, cu imbricare: fișierele / imaginile (`Fișier:`, `Fişier:`, `File:`,
   `Imagine:`, `Image:`, `Media:`) și legăturile spre alte limbi (prefix de 2–3 litere mici, ca `en:`, `zh-yue:`) dispar
   cu tot conținutul; **categoriile** (`Categorie:`, `Category:`) → numele categoriei, fără cheia de ordonare (forma
   W2 le are pe rânduri la sfârșitul articolului); `[[:Categorie:X|y]]` e o legătură obișnuită. Altfel: textul de după
   primul `|` (desfăcut și el), sau ținta fără `:` de la început dacă nu e `|` ori textul e gol. Literele lipite după `]]`
   rămân lipite (`[[Scriitor]]i` → `Scriitori`). Una neînchisă rămâne cum e scrisă.
6. **Legăturile externe** `[url text]` → `text`; `[url]` → nimic (url = `http://`, `https://`, `//`, `ftp://`,
   `ftps://`, `mailto:`, `news:`, `irc://`, `ircs://`; totul pe un singur rând). Adresele scrise simplu rămân.
7. **Cuvintele magice** `__TOC__`, `__NOTOC__` … (litere mari între `__` și `__`) dispar.
8. **Rând cu rând:** titlul de secțiune `== X ==` (1–6 semne `=` la ambele capete) → `X ` — semnele `=` și spațiile de
   după cele de deschidere dispar, cele dinaintea celor de închidere rămân cum sunt scrise (`===Iunie===` → `Iunie`);
   semnele de listă `* # : ;` de la începutul rândului dispar, iar restul rândului rămâne (`* [[X]]` → ` X`, cu spațiul);
   linia `----` → rând gol.
9. **Apostrofurile de formatare:** orice șir de cel puțin două `'` dispare (`'''aldin'''`, `''cursiv''`).
10. **Etichetele HTML** (`sup`, `sub`, `span`, `small`, `big`, `center`, `div`, `br`, `blockquote`, `poem`, … lista
    `HTML` din cod) dispar; conținutul rămâne (`10<sup>18</sup>` → `1018`).
11. **Entitățile HTML**: cele cu nume din tabelul din cod (`&nbsp;` → spațiu de nedespărțire U+00A0, `&ndash;` → `–` …)
    și cele cu număr (`&#537;`, `&#x219;`); una necunoscută rămâne. (Entitățile XML ale arhivei sunt decodate înainte,
    de cititorul XML.)
12. **Rândurile goale și capetele:** un rând doar cu spații devine gol; mai multe rânduri goale la rând → unul; un titlu
    de secțiune își păstrează spațiile de la sfârșit doar dacă sub el, până la titlul următor, e text (o secțiune goală —
    doar `<references />` sau un șablon — rămâne doar cu titlul, fără spațiu); textul pierde spațiile și rândurile goale
    de la capete.

Ce **nu** face (ales, notat): nu afișează nimic din șabloane (nici date, nici conversii de unități, nici `{{lang|…}}`):
textul lor lipsește, ca în forma W2 (de aceea apar uneori goluri, ca „Karate-dō ()”); nu desface tabelele în text; nu
ține minte legăturile; nu știe de alte limbi decât prefixele scurte.

## 2. Proba (`tests/wikitext.rs`; predicția în `PREDICTIE.md`, runda a zecea)
- **36 de cazuri scrise de mână**, câte unul sau mai multe pentru fiecare regulă, cu textul așteptat scris înaintea
  rulării. La recitirea regulilor (înainte de rulare) am găsit 2 așteptări greșite ale mele (un spațiu de la sfârșitul
  textului, un titlu cu text sub el) și un caz pe care regula nu-l prindea (`{{{parametru}}}` lăsa un `}`): am reparat
  regula 4. La prima rulare a picat 1 caz din 36, tot o așteptare a mea (spațiul de la începutul textului, regula 12).
  Regulile nu s-au schimbat după rulare.
- **Articolele din fluxurile de probă** (cele 3 fluxuri ale rundei a noua, 1 dec 2026, CC BY-SA 4.0 + GFDL): pe toate
  cele **153** de articole, niciun rest de `{{ }} [[ ]] <ref {| ''' __TOC__ <!-- <br <math <gallery &nbsp;`; nicio cădere,
  nicio buclă; ieșirea e aceeași la fiecare rulare. Pentru cele 85 de articole din fluxurile aflate în hub, sumele textului
  desfăcut sunt fixate (`tests/aur/wikitext/desfacute_*.tsv`): orice schimbare de regulă se vede în test.

## 3. Cât de departe e stilul nostru de W2 (măsurat; `proba/masura_stil_w2.py`)
Pe cele **91** de articole din fluxuri care sunt și în W2 (după id), textul nostru față de textul W2 al aceluiași id:

| măsura | rezultat |
|---|---|
| rânduri nevide W2 regăsite **întocmai** în textul nostru | **6.042 / 7.210 = 83,8 %** |
| … **aproape** (fără spații, semne, litere mari) | 6.417 / 7.210 = 89,0 % |
| rândurile noastre regăsite întocmai în W2 | 6.047 / 7.625 = 79,3 % |
| lungimea noastră / lungimea W2 | 1,055 |
| mediana pe articol (rânduri W2 întocmai) | 91,0 %; 33 de articole ≥ 95 %, 15 de articole 100 % |
| paragrafele noastre ≥ 80 de litere regăsite în W2 | 2.796 / 3.674 = 76,1 % (extractorul simplu al rundei a noua: 74 %) |

- Cifrele **nu sunt doar stilul**: articolele au fost scrise mai departe între noiembrie 2023 și decembrie 2026 (de
  exemplu „Film” are alt început, „Frontul Democrat…” e rescris), iar asta trage cifrele în jos oricum. Pe articolele
  aproape neschimbate, ce rămâne diferit e mai ales: titluri de secțiune cu spațiu la început în W2 (` Materie `; o regulă
  pe care n-am înțeles-o, deci n-am copiat-o), liste scrise cu HTML, câte un șablon care în W2 lasă text.
- Cum s-a ajuns aici (cinstit): prima variantă a regulilor dădea 80,5 % întocmai; după ce am văzut că W2 păstrează
  categoriile și că titlurile își țin spațiile cum sunt scrise (iar secțiunile goale le pierd), am schimbat regulile 5, 8
  și 12 și a ieșit 83,8 %. N-a fost un prag: e doar măsura, scrisă cu ambele cifre.
- Predicția spunea ~75 % întocmai, ~85 % aproape, lungimea 0,95–1,10: a ieșit puțin mai bine la primele două, iar
  lungimea în interval.

## 4. Cum se folosește
- Din Rust: `pachet_kronos::wikitext::desface(&pagina.text)`; arhiva se citește cu `pachet_kronos::bz2::Decodor` (bloc cu
  bloc) și `pachet_kronos::xml_wiki::Pagini` (pagină cu pagină); `Pagina::e_articol()` = spațiul principal, fără
  redirecționare.
- Programe: `cargo run --release --bin desface -- arhiva.xml.bz2 > articole.jsonl` (verigile 1–4) și
  `cargo run --release --bin wiki_nou -- --arhiva arhiva.xml.bz2 …` (verigile 1–6 dintr-o dată, `WIKI-NOU.md` §7).
- Viteza (măsurată aici, un singur fir): 913 KB de arhivă (3,2 MB de XML, 100 de pagini) în 0,14 s cu tot cu desfacerea,
  față de 0,10 s doar pentru `bzcat`; arhiva întreagă (760 MiB) ar lua deci în jur de 2 minute (socoteală, nemăsurat pe ea).

## 5. Runda a șaptesprezecea: desfacerea plină
Ce „nu face” desfacerea de mai sus (tabelele, valorile din șabloane) face acum `pachet_kronos::plin` (`desface --plin`,
`wiki_nou --plin`), alături, fără să schimbe un octet din `desface`: regulile și măsura în `TABELE-SABLOANE.md`.
