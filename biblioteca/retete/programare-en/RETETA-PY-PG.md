# Rețeta `programare-en` C: documentația Python 3.11.1 și PostgreSQL 15.1 (B7, după Î31)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 00:40–01:00. În hub nu e niciun text din surse: doar adrese, sume, liste
de fișiere și numărători. Copiile de probă au stat doar în afara hub-ului. Aducerea pe TUF: **Laboratorul**, după
aprobare (**a lui Adrian**: împuternicirea centrului s-a terminat la 24 dec 23:59).

## A. Documentația Python 3.11.1 (`docs.python.org`, copia din 6 dec 2022)
- **Adresa:** `https://www.python.org/ftp/python/doc/3.11.1/python-3.11.1-docs-html.tar.bz2`, **7.701.638 o.**,
  data din listarea directorului **06-Dec-2022 19:26**, **SHA-256 `32949cefd4125a7db02c6ee3a2bc8ea624e971ab2a39d74d3389826927168468`**
  (MĂSURAT, 25 dec 00:41). Python 3.11.1 a ieșit pe 6 dec 2022: textul e dinainte de 2023.
- **Licența (citită de mine azi, în copia însăși: `copyright.html` și `license.html`, ca text în
  `python-3.11.1-docs-text.tar.bz2`, SHA-256 `ad67c599…aed2`):** „Python software and documentation are licensed under
  the PSF License Agreement”; din 3.8.6 „examples, recipes, and other code in the documentation are dual licensed under the
  PSF License Agreement and the Zero-Clause BSD license”. **PSF License v2 cere:** păstrarea acordului de licență și a
  mențiunii „Copyright © 2001-2022 Python Software Foundation; All Rights Reserved” în orice lucrare derivată, și **un
  scurt rezumat al schimbărilor** făcute. → Lângă date se țin `license.html` și `copyright.html` întregi, iar manifestul
  are câmpul `schimbari`: „marcajul HTML scos după regulile D0–D9 ale `doc_text` (lista în `rafturi/programare.md` §2); nimic
  rescris; paginile S1 lăsate afară”. Licența e primită la **Î31** (PSF v2, cu textul ținut lângă sursă).
- **Regulile site-ului:** `www.python.org/robots.txt` (citit azi) oprește pentru toți doar `/~guido/orlijn/` și
  `/webstats/`; `/ftp/` e liber. (`docs.python.org/robots.txt` oprește versiunile vechi, până la 3.10; nu-l folosim.)
- **Ce se ia (regula S1, scrisă înainte de rulare):** cele **478 de pagini** din `python-fisiere.tsv` (cu octeții și
  SHA-256 fiecăreia; 38.836.807 o.). **Afară:** indicii (`genindex*`, `py-modindex`, `search`, `contents`), paginile de
  licență și drepturi (`license`, `copyright`: licențe ale altor programe), `download`, `bugs`, dosarele `_sources`
  (aceleași texte în reST), `_static`, `_images`, `_downloads`, `includes`; **`distutils/` și `install/`** (pagini
  „legacy”, unealta scoasă din Python 3.12 — scrie chiar pagina) și **`whatsnew/changelog.html`** (o listă de mii de
  rânduri scurte, cu nume de oameni pe fiecare).
- **Curățarea:** `doc_text --fara-sabloane --iesire <dosar>/python --sursa python-3.11.1-docs --licenta "PSF-2.0 (textul); PSF-2.0 sau 0BSD (codul exemplelor)" <cele 478 de căi>`
  (din rădăcina arhivei desfăcute). `--fara-sabloane`: paginile n-au șabloane, iar `{{` e text (de ex. la `str.format`).
- **Ce iese (MĂSURAT pe copia de probă, `asteptat-python.json`):** **409 pagini, 1.276.241 de cuvinte**, 5.154 de blocuri
  de cod; 69 de pagini sub 200 de cuvinte afară (5.768 de cuvinte: pagini-cuprins); 303 tabele scoase; D5 scoate 232 de
  paragrafe care trimiteau la un tabel sau o imagine scoasă (3.823 de cuvinte, 0,3 %).

## B. Documentația PostgreSQL 15.1 (copia din 7 nov 2022)
- **Adresa:** `https://ftp.postgresql.org/pub/source/v15.1/postgresql-15.1.tar.bz2`, **22.666.134 o.**, data
  **07-Nov-2022 21:57**, **SHA-256 `64fdf23d734afad0dfe4077daca96ac51dcd697e68ae2d3d4ca6c45cb14e21ae`** (MĂSURAT, și egal
  cu fișierul `.sha256` de lângă el). Din arhivă se desfac doar `postgresql-15.1/doc/src/sgml/html/` (paginile gata
  făcute) și `COPYRIGHT`. Versiunea următoare (15.2) a ieșit abia în februarie 2023.
- **Licența (citită azi în `COPYRIGHT`, în `legalnotice.html` din aceeași arhivă și pe `postgresql.org/about/licence/`):**
  „Permission to use, copy, modify, and distribute this software **and its documentation** for any purpose, without fee
  … provided that the above copyright notice and this paragraph and the following two paragraphs appear in all copies.”
  → `COPYRIGHT` se ține întreg lângă date; atribuirea: „PostgreSQL Global Development Group; Regents of the University of
  California”. Primită la **Î31**.
- **Regulile site-ului:** `ftp.postgresql.org/robots.txt` lipsește (404, citit azi); `www.postgresql.org/robots.txt`
  oprește doar `/docs/devel/`, listele de e-mail, căutarea și contul — nu folosim niciunul.
- **Ce se ia (regula S1):** cele **1.142 de pagini** din `postgresql-fisiere.tsv` (14.843.281 o.). **Afară:**
  `release*.html` (notele de versiune: liste, cu numele celor care au lucrat la fiecare rând), `bookindex`, `legalnotice`,
  `biblio` (bibliografia), `index`.
- **Curățarea:** `doc_text --fara-sabloane --iesire <dosar>/postgresql --sursa postgresql-15.1-docs --licenta "PostgreSQL License, PostgreSQL Global Development Group" <cele 1.142 de căi>`
- **Ce iese (MĂSURAT, `asteptat-postgresql.json`):** **684 de pagini, 811.829 de cuvinte**, 3.623 de blocuri de cod;
  458 de pagini sub 200 de cuvinte afară (40.987 de cuvinte: pagini-cuprins și secțiuni foarte scurte); **483 de tabele
  scoase** — la PostgreSQL tabelele țin multe descrieri de funcții: cam **10 % din cuvintele paginilor** (SOCOTIT, cuvintele
  dintre `<table>` și `</table>`), pierdute până avem un cititor de tabele; D5 scoate 222 de paragrafe care le anunțau
  (8.408 cuvinte).

## Unealta
`biblioteca/unelte/doc_text` **din commitul hub-ului `61dfab345ad025d666055db5b828a16d8398a079`** (25 dec; 26 de teste trec) — are
regulile noi D2c, D2d, D5c, D6b, D6c, D8b și `--fara-sabloane` (`rafturi/programare.md` §2). Rețetele A și B (SICP, Go,
Rust) rămân pe commitul `0433e529`.

## Cum se verifică pe TUF
1. SHA-256 al celor două arhive = cele de mai sus; apoi fiecare pagină din cele două liste `.tsv` (octeți + SHA-256).
2. `numaratori.json` ieșit = `asteptat-python.json` / `asteptat-postgresql.json`, cifră cu cifră.
3. În hub: `biblioteca/manifeste/programare-en-c.json` (adresele, licențele, data, octeții, sumele, numărătorile).
   Textele rămân pe TUF.

## Mărimea și viteza
~30 MB de adus (cele două arhive), **câte o cerere la 2 secunde**, o singură dată; desfacerea și curățarea: sub un minut.
Prioritate mică.

## C. Regula P3 (Î33, „mers pe recomandare”, 25 dec 2026 16:58) — de rulat din nou pe TUF, fără descărcare
**PREDARE → centru:** paginile Python sunt deja pe TUF (M-59). Se rulează **doar** curățarea de la A, cu un semn în plus,
din commitul hub-ului care are această secțiune (`doc_text` cu P3; 27 de teste trec):
`doc_text --fara-sabloane --fara-atribuiri --iesire <dosar>/python-p3 --sursa python-3.11.1-docs --licenta "PSF-2.0 (textul); PSF-2.0 sau 0BSD (codul exemplelor)" <cele 478 de căi>`
- **P3:** în afara codului, paranteza care începe cu `Contributed / Patch / Written / Implemented / Suggested / Fixed /
  Reported / Original patch` (literă mare sau mică) și are în ea cuvântul `by` iese întreagă, cu spațiul dinainte; un
  paragraf care era doar paranteza iese și el. Textul dinainte rămâne neatins.
- **Așteptat (MĂSURAT aici, 25 dec, pe aceeași arhivă, SHA-256 `32949cef…8468`):** 409 pagini intră (ca înainte),
  **1.261.113 cuvinte** (înainte 1.276.241: −15.128), `p3_atribuiri_scoase` **2.278**, `p3_cuvinte_scoase` 15.132,
  `p3_paragrafe_ramase_goale` 312; doar cele 18 pagini `whatsnew/` se schimbă; `texte.jsonl` SHA-256
  `0ce4b16056d93f551609f5b2d97ce8fd375e54b8d7d719784b1d5c2bd43e7b45`. Fără `--fara-atribuiri`, ieșirea e la octet cea de
  la M-59 (`52aff93c…c37d`, MĂSURAT aici). Martorul Python (în afara hub-ului) numără tot 2.278.
- **Ce rămâne cu nume, numărat:** 8 propoziții „Contributed by …” fără paranteză, 2 paranteze fără „by” („Patch from …”,
  „Contributed <nume> in …”) și ~15 paranteze cu alte cuvinte („Proposed by”, „based on”, „initial patch”, „fix by”). Sunt
  puține; cititorii le văd cu codul `NUME`.
- PostgreSQL nu se schimbă (n-are asemenea paranteze).
