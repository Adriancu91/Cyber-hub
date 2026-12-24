# CATEGORII — categoriile articolelor și rafturile lor (runda a cincisprezecea; e25-pachete, 24 dec 2026)

Pentru `biblioteca` (B2, nota centrului 24 dec 16:22): pentru fiecare articol al enciclopediei, ce categorii are, și pe ce
rafturi cade după un fișier de potrivire dat de `biblioteca`. Codul: `pachet_kronos::categorii`, `pachet_kronos::raft`
(`no_std + alloc`, fără dependențe), programele `categorii` și `raft`. Totul e SIMULARE pe procesor; regulile sunt ale
noastre, după forma publică a wikitext-ului (documentația MediaWiki despre categorii, formate, `noinclude` / `onlyinclude`).

## 1. Regulile (`categorii`)
1. **Categoriile scrise în articol:** fiecare legătură `[[Categorie:X|cheie]]` sau `[[Category:X]]`, oriunde în text (și în
   parametrii unui format), după ce comentariile `<!-- -->` și `<nowiki>` / `<pre>` sunt scoase. `[[:Categorie:X]]` e o
   legătură obișnuită, nu o categorie. Un nume cu `{ } [ ]` sau rând nou (făcut de un parametru) nu se ia. Numele se scrie
   ca în MediaWiki: `_` → spațiu, spațiile strânse, prima literă mare. Fiecare o dată, în ordinea din text.
2. **Categoriile puse de formate („din formate”):** pentru fiecare format chemat în articol (`{{Nume|…}}`, la orice
   adâncime; nu `{{{parametru}}}`, nu funcțiile `{{#if:…}}`, nu cuvintele magice din lista publică — `PAGENAME`,
   `DEFAULTSORT:` …), categoriile pe care sursa formatului le pune **sigur**: cele scrise în afara oricărui `{{…}}` (deci
   nu cele din ramurile lui `{{#if:…}}` sau din parametri), după ce `<noinclude>…</noinclude>` e scos și, dacă există,
   doar din `<onlyinclude>`. Se urmează și formatele chemate sigur de format (format → format, cel mult 6 trepte, fără
   bucle) și redirecționările formatelor.
3. **Arborele:** din paginile de categorie (spațiul 14), perechile `categorie → părinte` (categoriile scrise în pagina
   categoriei, regula 1).
4. **Ce nu face (ales, notat):** nu rulează formatele (nu știe ce pune un `{{#if:…}}`, un modul Lua sau un parametru — de
   aceea „din formate” e o margine de jos); nu citește Wikidata; nu desparte categoriile ascunse (de întreținere) de cele
   de conținut — asta o face fișierul de potrivire, cu raftul `-`.

## 2. Ieșirea (`categorii --arhiva … --iesire <dosar>`)
- `categorii.jsonl`: `{"id", "title", "categorii": [scrise], "din_formate": [în plus, de la formate]}`, un rând pe articol
  (spațiul principal, fără redirecționări), în ordinea arhivei.
- `arbore.tsv`: `categorie<TAB>părinte`, sortat, fără dubluri.
- `numaratori.json`: articolele, câte au / n-au categorii, legăturile, categoriile cele mai dese, formatele care pun cele
  mai multe categorii, suma arhivei. Nu scrie peste un dosar care are deja aceste fișiere.

## 3. Formatul fișierului de potrivire (propus lui `biblioteca`; exemplul: `biblioteca/potrivire_exemplu.tsv`)
UTF-8, un rând pe regulă, câmpurile despărțite de TAB, `#` la început = comentariu:
```
<raft>  <fel>  <valoare>  [<adâncime>]
```
- `exact` — categoria cu numele dat; `arbore` — categoria și subcategoriile ei până la `<adâncime>` trepte (implicit 3);
  `incepe` / `contine` / `termina` — numele categoriei, cu litere mici, începe cu / conține / se termină cu valoarea.
- Raftul `-` = „categoria aceasta nu pune articolul pe niciun raft”; are întâietate (pentru întreținere: `Articole …`,
  `Pagini …`, `Cioturi …`, `… create automat`).
- Un articol cade pe **reuniunea** rafturilor categoriilor lui; poate fi pe mai multe rafturi sau pe niciunul.
- `raft --categorii categorii.jsonl --arbore arbore.tsv --potrivire potrivire.tsv --iesire <dosar> [--fara-din-formate]`
  scrie `rafturi.tsv` (`id<TAB>titlu<TAB>raft1,raft2`) și `numaratori.json` (pe raft, fără raft, pe 2+ rafturi, suma
  fișierului de potrivire, categoriile care lasă cele mai multe articole fără raft — ca `biblioteca` să-și îndrepte lista).

## 4. Proba
- **Mică** (`tests/categorii.rs`, arhiva `tests/aur/categorii/mica.xml.bz2` cu texte inventate de noi): categorii scrise
  (cu cheie, `_`, litere mici, `[[:Categorie:]]`, comentarii, `nowiki`, parametri), formate (redirecționare, buclă de
  formate, buclă de redirecționări, `noinclude`, `onlyinclude`, `#if`), potrivirea (arbore cu adâncime, bucle în arbore,
  `-`, rânduri greșite refuzate), programele cap-coadă și refuzul de a scrie peste. 5 teste; la prima rulare a picat 1
  (un format numit `X` luat drept cuvânt magic) — regula reparată cu lista publică a cuvintelor magice.
- **Arhiva întreagă** `rowiki-20261201-pages-articles-multistream.xml.bz2` (859.470.269 octeți, SHA-1 6382c911… ca în
  lista publică a arhivei; SHA-256 5294ee26…; adusă aici, în afara hub-ului), MĂSURAT:

| ce | cât |
|---|---|
| articole | **551.002** |
| cu cel puțin o categorie scrisă | 535.323 (97,2 %) |
| fără categorie scrisă, dar cu categorii din formate | 6.603 |
| **fără nicio categorie** | **9.076 (1,65 %)** |
| primesc categorii din formate | 362.865 (65,9 %; 220.079 doar `Control de autoritate`, o categorie de întreținere) |
| legături de categorie: scrise / din formate | 1.576.664 / 475.825 |
| categorii distincte pe articole · pagini de categorie · perechi în arbore | 124.875 · 225.304 · 381.531 |
| timp (un fir) · RAM de vârf | 158 s · 268 MB (VmHWM, citit la fiecare secundă); ieșirea identică la a doua și a treia rulare |

- **De știut pentru `biblioteca`** (din categoriile cele mai dese, `numaratori.json`): **„Articole … create automat”** —
  actori și regizori 20.493, sportivi 10.517, aeroporturi 7.330, asteroizi 7.196 (articole făcute de programe din date,
  nu scrise de oameni; legea lui Kronos: de hotărât la centru); „Centura de asteroizi” 24.200 și cioturile pe localități
  (Franța 20.512 …) sunt mii de articole de câteva rânduri; „Oameni în viață” 5.719 (+ „Americani în viață” 2.606 …) —
  pentru condiția (3) a lui Î2.
- **Exemplul de potrivire** (`biblioteca/potrivire_exemplu.tsv`, 19 reguli, doar ca să se vadă programul; 2,2 s pe tot):
  cu adâncimea 3, doar 36.877 de articole (6,7 %) ajung pe un raft; cu 5 — 152.187; cu 8 — 407.787, dar atunci „științe”
  are 365.566 și 365.301 de articole sunt pe 2+ rafturi: arborele categoriilor se amestecă repede (Fizică → … → aproape
  orice). **Recomandarea mea:** adâncime ≤ 4 și multe rădăcini exacte, nu puține și adânci; `numaratori.json` arată care
  categorii lasă cele mai multe articole fără raft.

## 5. `AFARA-automat` și `SEMN-in-viata` (runda a șaisprezecea; nota centrului 24 dec 18:01, punctul 4)
- `rafturi.tsv` are acum **a patra coloană, semnele**: `AFARA-automat` (o categorie a articolului conține „create automat” /
  „generat(e) automat”) și `SEMN-in-viata` (o categorie se termină în „în viață”). **Un articol cu `AFARA-automat` nu ajunge pe
  niciun raft**, oricâte alte categorii cu raft are; rândul lui rămâne în `rafturi.tsv` (lista păstrată, cum cere `COADA.md`
  Î13). `numaratori.json` are `semne` și `afara_automat_care_ar_fi_avut_raft`; `fara_raft` nu le mai numără pe ele.
- Pe arhiva întreagă, cu potrivirea lui `biblioteca` (`biblioteca/potrivire/wikipedia_ro.tsv`, 2.387 de reguli, SHA-256
  `0be6a547…`), MĂSURAT: **45.954 de articole `AFARA-automat`** (toate 45.954 ar fi avut altfel un raft), **24.798
  `SEMN-in-viata`**, 82.514 fără raft (în afara celor automate), 154.102 pe 2+ rafturi. Predicția: 40.000–50.000 ✓.
- Pentru `biblioteca`: potrivirea ei folosește `SEMN-in-viata` ca nume de raft (24.355 de articole); coloana a patra o dă
  acum direct, din toate categoriile (24.798), și `discutii --spatiu 1 --vii rafturi.tsv` o citește de acolo.
- Testul: `tests/categorii.rs`, `afara_automat_si_in_viata` (un asteroid „create automat” cu o categorie de fizică → pe niciun
  raft; un om în viață → raftul lui + semnul).
