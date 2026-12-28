# FIȘE — surse de text în engleză pentru Kronos de 24 de straturi (`e25-surse-en`, comanda C-216)

Scris de sesiunea `e25-surse-en`, 28 dec 2026, de la 18:07. **Nimic adus:** am citit doar pagini, `robots.txt`, fișe de
catalog și mărimi. **MĂSURAT** = numărat de un program (aici: mărimi și sume luate din fișele serverului);
**SCRIS DE SURSĂ** = cifra o dă sursa; **SOCOTIT** = făcut de mine, grosier. Fiecare pagină de mai jos am deschis-o eu
azi, din terminal (adresa e lângă ea); ce n-am putut deschide scrie **DE RECITIT** și nu intră în niciun verdict „trece”.
Verdictul e doar despre licență, reguli de site și mărime: **niciun raft nu e „gata” fără proba de 30 și sumele
Laboratorului** (regulile bibliotecii). Numerele din paranteze (3.2, 12.1 …) sunt rândurile din `biblioteca/CATALOG.md`.

Cuprins: Fișa 2 (Wikimedia în engleză, copii din 2021) · Fișa 5 (Project Gutenberg, ce a rămas) · Fișa 1 (guvernul
federal al SUA) · Fișa 4 (PubMed Central și arXiv) · Fișa 3 (cărți și manuale deschise) · tabelele de la sfârșit.

---

## Fișa 2 — Wikimedia în engleză: copiile din 20 decembrie 2021 (3.2, 2.5 / 4.5, 6.2, 2.4, 7.1, 12.1)

**Ce e.** Arhivele lunare ale celor șase proiecte în engleză, în forma „pages-articles” (articolele și paginile
proiectului, fără discuții și fără istoric). Catalogul bibliotecii are copiile din 1 dec 2026; sarcina cere o copie
**dinainte de 2022**, ca să nu prindem text făcut de modele.

**Unde e copia veche.** Serverul Wikimedia ține doar ultimele luni. Copiile vechi sunt la **Internet Archive**, în
colecția `wikimediadownloads`: câte un „item” pe proiect și pe dată, de exemplu `archive.org/details/simplewiki-20211220`
(urcate de un voluntar al oglinzii, între 28 dec 2021 și 4 ian 2022 — data scrisă în fișa fiecărui item). Wikimedia
însăși o numește oglindă: pagina `dumps.wikimedia.org/mirrors.html` (citită azi) scrie că Internet Archive ține o oglindă
a arhivelor, **neîntreținută din 29 nov 2023** — pentru copia din 2021 nu contează. Am căutat itemii din 2021–2022 prin
căutarea Internet Archive: există câte două copii pe lună (1 și 20) din ian 2021 până în apr–mai 2022, la toate șase.
**Am ales 20 dec 2021**: ultima rulare întreagă din 2021 (cele din ziua de 20 nu au istoricul, deci itemul e mai mic).

**Suma, verificată.** Fiecare item are înăuntru fișierul `dumpstatus.json` scris de serverul Wikimedia la rulare, cu
mărimea și SHA-1 ale fiecărei arhive. Le-am comparat cu mărimea și SHA-1 socotite de Internet Archive pentru fișierul
pe care îl ține: **la fel la toate cele 12 arhive** (și la cele 61 de bucăți „multistream” ale Wikipediei EN) — MĂSURAT.
Adică fișierul de la Internet Archive e cel scos de Wikimedia, nu o prelucrare a altcuiva.

| # | proiectul | itemul (`archive.org/details/…`) | `pages-articles.xml.bz2`, octeți (MĂSURAT) | SHA-1 (din `dumpstatus.json` = cea a IA) | cuvinte (SOCOTIT) | sub 1 GB? |
|---|---|---|---|---|---|---|
| 3.2 | Simple English Wikipedia | `simplewiki-20211220` | **212.455.104** | `edfea30ec0b58993da550ec5ab19f87bc486b9f3` | ~42 mil. (32–53) | **da** |
| 2.5 / 4.5 | Wikibooks EN | `enwikibooks-20211220` | **180.832.038** | `54377cf1b3fe9c7ef92bf432e2f9f00e50e8e296` | ~36 mil. (27–45) | **da** |
| 6.2 | Wikiversity EN | `enwikiversity-20211220` | **105.645.292** | `ac3a75d026ffc3b41b6bfc17c2ca5b85eef13a7d` | ~21 mil. (16–26) | **da** |
| 2.4 | Wikivoyage EN | `enwikivoyage-20211220` | **107.056.265** | `5a64d1bfb80066820992f75576eafdae7f376878` | ~21 mil. (16–27) | **da** |
| 7.1 | Wikisource EN | `enwikisource-20211220` | **2.843.831.812** | `830b9524987573d5bd482d838d696f09f0b4738a` | ~570 mil. (430–710), **vezi riscul 3** | nu (2,84 GB) |
| 12.1 | Wikipedia EN | `enwiki-20211220` | **19.309.712.308** | `b2cf905646034594f2ace0381b8a0365bb3365fd` | ~3,9 mld. (2,9–4,8) | nu (19,3 GB) |

Numele fișierului: `<proiect>-20211220-pages-articles.xml.bz2`, la `archive.org/download/<item>/<fișier>`. Cele patru
mici împreună: **605.988.699 o. (0,61 GB)**. Toate șase: **22.759.532.819 o. (22,8 GB)** — încape în cei 40 GB îngăduiți de
Adrian la 18:06 (`DECIZII.md`). Wikipedia EN există și în 61 de bucăți „multistream” de 25–552 MB (20.353.177.114 o. cu
totul), dacă Laboratorul vrea să o aducă pe bucăți, cu suma fiecăreia.

**Cum am socotit cuvintele.** Nu am desfăcut nimic. Am luat raportul măsurat de bibliotecă pe Wikipedia RO (arhiva de
796.568.860 o. → 1,12 GB de text curat, `CATALOG.md` 3.1), adică ~1,4 octeți de text la un octet de arhivă, și ~6–7 octeți
pe cuvânt englezesc cu spațiul lui: **~0,2 cuvinte pe octet de arhivă**, cu plaja 0,15–0,25. E grosier: fiecare proiect
are altă parte de șabloane, tabele și pagini tehnice. Cifra adevărată o dă `pachet_kronos` după aducere.

**Licența (pagina citită: `dumps.wikimedia.org/legal.html`, azi).** Textul e sub GFDL și Creative Commons
Atribuire–Distribuire în condiții identice; pagina de azi scrie versiunea 4.0. **Copia din 2021 e de dinaintea trecerii
la 4.0:** fișa fiecărui item de la Internet Archive scrie **CC BY-SA 3.0** — atribuirea din `ATRIBUIRI.md` trebuie să
spună 3.0 pentru aceste copii (plus GFDL). Ce cere: numele sursei („contribuitorii Wikipedia / Wikibooks … în engleză”,
cu adresa) și aceeași licență mai departe. Aceeași pagină avertizează că unele texte sunt puse prin „fair use”.

**`robots.txt` și regulile.** `dumps.wikimedia.org`: fără `robots.txt` (404); cere User-Agent și cel mult 3 conexiuni —
dar copia veche nu se ia de acolo. `archive.org/robots.txt` (citit azi): pentru toți roboții oprește doar `/control/` și
`/report/`; niciun semn despre antrenare. **Condițiile de folosire ale Internet Archive: DE RECITIT** — pagina
`archive.org/about/terms.php` se încarcă doar cu JavaScript și n-am putut-o citi (nici prin unealta de citire). De aceea
verdictul de mai jos e „de întrebat”, nu „trece”.

**Forma.** XML comprimat bz2, aceeași ca la arhivele de azi: se citește cu `pachet_kronos` (`bz2`, `xml_wiki`,
`wikitext`), fără program nou.

**Riscuri.**
1. **Condițiile Internet Archive necitite** (mai sus). Licența textului îngăduie oricui să-l dea mai departe, iar suma
   arată că e fișierul Wikimedia; rămâne de citit doar dacă site-ul pune vreo condiție pe descărcarea în masă.
2. **„Fair use”** (scris pe pagina de licență): la Wikibooks și Wikiversity pot fi citate lungi din cărți cu drepturi —
   de prins la proba de 30.
3. **Wikisource EN:** arhiva are și spațiul „Page:” (pagini de carte transcrise una câte una, unele necorectate, text
   scos de programe de citit literele) care se repetă în textele întregi — cuvintele unice sunt mai puține decât cifra
   socotită, poate la jumătate (SOCOTIT, neverificat). Regula celor 70 de ani pentru autor **și** traducător se aplică
   text cu text, ca la Wikisource RO; multe opere sunt libere în SUA, dar nu și la noi.
4. **Wikiversity:** calitate inegală (lecții neterminate, pagini de curs ale studenților, cu nume) — proba hotărăște.
5. **Wikipedia EN:** articole făcute de roboți din tabele (localități, specii), biografii ale oamenilor în viață
   (regula bibliotecii pentru date despre oameni), articole despre politică și religie (semnul `DELICAT`).
6. **Simple English Wikipedia** se suprapune ca subiecte cu Wikipedia EN, dar textul e altul (scris din nou, simplu).

**Verdictul.**
- **3.2, 2.5, 6.2, 2.4 (cele patru mici, 0,61 GB): trec la licență și la sumă; „de întrebat” doar pentru condițiile
  Internet Archive** (de citit de centru sau de pe TUF, o pagină). Dacă pagina nu pune piedici: pot porni azi.
- **7.1 Wikisource EN (2,84 GB) și 12.1 Wikipedia EN (19,3 GB): la fel**, plus riscurile 3 și 5; sunt peste 1 GB →
  intră în tabelul de la sfârșit cu cifra. Se pot aduce și pune deoparte nedesfăcute (hotărârea de la 18:06).
- **De întrebat centrul (tăietura):** sarcina mea spune „dinainte de 2022”; biblioteca a tăiat până acum la 31 dec 2022.
  Am mers pe cea mai strictă (20 dec 2021). Cu tăietura bibliotecii s-ar putea lua și 20 apr 2022 (ultima copie de la
  Internet Archive, cu ~1–3 % mai mare) — câștig mic, nu recomand.
