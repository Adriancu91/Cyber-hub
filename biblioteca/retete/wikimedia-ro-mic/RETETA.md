# Rețeta „Wikimedia RO mic” (Î1) — sesiunea `biblioteca`, 24 dec 2026

Aprobarea: `HOTARARI.md` Î1 (16:22) — rețeta și proba de 30 făcute aici; **copia bibliotecii o aduce Laboratorul pe TUF**.
Fișa cu proba și cifrele: `rafturi/wikimedia-ro-mic.md`. Pe TUF sunt deja Wikisource și Wikicitat (B3, `laborator-tuf/biblioteca/b2b3-20261224/`).

## 1. Ce se aduce pe TUF (doar ce a trecut proba sau așteaptă o hotărâre îngustă)
| proiect | se aduce? | de ce |
|---|---|---|
| Wikisource | **deja pe TUF** | B3 |
| Wikicitat | **deja pe TUF** | raftul „proverbe românești” (28 / 30); „proverbe ale altor popoare” **afară** (23 / 30, regula Î3) |
| Wikționar | **NU** | proba Î4: 14 / 30 de intrări fără DEX au definiții identice cu dicționarul cu drepturi → `NU-SE-POATE.md` |
| Wikimanuale | da (2,2 MB) | după Î17 se alege ce rămâne; arhiva e mică, adusă o dată cu celelalte |
| Wikivoyage | da (1,2 MB) | după regula din fișă §7 |
| Wikiștiri | da (2,1 MB) | după Î16 se scot sau nu preluările |

## 2. Aducerea (Laboratorul, pe TUF)
- Fișierele (din `https://dumps.wikimedia.org/<proiect>/20261201/`), **unul câte unul** (politica Wikimedia: cel mult 3
  conexiuni pe adresă; noi 1), viteza limitată la 2 MB/s, User-Agent cu numele proiectului și o adresă de contact:
  - `rowikibooks-20261201-pages-articles-multistream.xml.bz2` — 2.169.579 o., SHA-1 `f9fa53b61a168f9da1a169fd3cc367dff61ed541`,
    SHA-256 `cd550c19e036f87d7786e21967fcc8b6519cb2214bb2855af428f5f421f71fae`
  - `rowikivoyage-20261201-pages-articles-multistream.xml.bz2` — 1.212.533 o., SHA-1 `c26a52f448e41f8e70455978470ddf9c9c6988d0`,
    SHA-256 `1e1410efee31eb5b21879d939614aada8a1cc266ca2057e1c85cfd6c2c4bd4ff`
  - `rowikinews-20261201-pages-articles-multistream.xml.bz2` — 2.135.168 o., SHA-1 `c4837a0e5ff701307cb86e7088796ba2a1358c11`,
    SHA-256 `c3a1629d203d38c2f4f5b4972100c77952d24c2e47a604ac1f324df67130930c`
- SHA-1 verificat față de `…-20261201-sha1sums.txt` de pe același server, SHA-256 față de cel de aici (MĂSURAT în
  sesiunea mea). Altă sumă → se oprește, nu se reia singur.
- Locul: dosarul `biblioteca-kronos` de pe TUF (arhivele, ~5,5 MB). Timp: sub un minut. Memorie: sub 50 MB.

## 3. Prelucrarea (Laboratorul, prioritate mică) — v2, 25 dec 2026 (tura a optsprezecea)
Arhivele sunt deja pe TUF (`laborator-tuf/biblioteca/wikimedia-mic-20261201/`): **nicio descărcare**. Programele:
`pachet_kronos` la `d3156d038` (`desface`) și `biblioteca/unelte/curata_mic` (`cargo build --release`; testele:
`cargo test --release` — 9 teste pe rânduri inventate). Pe fiecare proiect (`<p>` = `rowikibooks` / `rowikivoyage` /
`rowikinews`, `<r>` = `carti` / `calatorii` / `stiri`):
```
desface --plin --formule latex <p>-20261201-pages-articles-multistream.xml.bz2 > <p>.plin.jsonl
desface --wikitext            <p>-20261201-pages-articles-multistream.xml.bz2 > <p>.wt.jsonl
bzcat <p>-20261201-pages-articles-multistream.xml.bz2 | curata_mic <r> --xml - --plin <p>.plin.jsonl --wikitext <p>.wt.jsonl --iesire <p>-curat
```
Timp: sub 1 s pe proiect și pe program; memorie sub 20 MB (MĂSURAT aici: 0,25–0,48 s, cel mult 13,7 MB). Ieșirile rămân pe TUF; în hub vin doar cele trei
`numaratori.json` (în `laborator-tuf/biblioteca/wikimedia-mic-20261201/`).

## 4. Regulile de curățare (v2; aceleași la fiecare rulare; prin program — pe larg în capul `unelte/curata_mic/src/lib.rs`)
- **Pagini afară:** ultima revizie după 31 dec 2022 (Î17); la Wikimanuale grupul Î17 (numele cărții, categoriile, „vs.”
  în titlu, „custodi” / „alienare” / „alienării” / „cedo” în wikitext), paginile proiectului, cărțile de LaTeX (codul se
  pierde la desfacere), pagina cu date personale (lista din program), cele puse deoparte la Î45; la Wikiștiri preluările
  (`setimes`, Î16), știrile fără dată (Î5), cele cu elevi și concursuri (Î16), cele cu adresă de e-mail sau telefon; la
  toate: altă limbă (mai multe cuvinte mărunte englezești decât românești), 5 sau mai multe găuri `[…]`, sub 300 de litere
  în rânduri de cel puțin 6 cuvinte, dublurile.
- **Rânduri scoase:** ş ţ → ș ț; rândurile care sunt numele unei categorii a paginii (fără spațiu la început); adresele
  singure pe rând și legăturile între proiecte („shared:Category:…”); navigarea (← → << >> ↑, „…vezi toate …”);
  semnăturile („… 24 iun 2005 23:17 (UTC)”); `[…]` singur pe rând; resturile de imagine și de legătură („Carte]”);
  la Wikivoyage locurile goale de șablon (rânduri cu `<` `>`); secțiunile de trimiteri („Legături externe”, „Link-uri”,
  „Referințe”, „Sursă”, „Note”, „Bibliografie”, „Vezi și”, „Știri înrudite”, „A se vedea și” …) până la titlul următor de
  același nivel; titlurile fără text sub ele și etichetele goale („Tel.:”), de la coadă spre cap.
- **Puse la loc (nimic scris de noi):** numele paginii unde arhiva avea `{{PAGENAME}}` (primul `[…]` din primul rând);
  la Wikiștiri data din `{{byline|dată=…}}`, **așa cum e scrisă**, ca prim rând (în locul golului lăsat de `byline`).
- Formulele `<math>` rămân ca sursă LaTeX (`--formule latex`). Ortografia veche nu se atinge.

## 5. Ce trebuie scris de alții (prin centru)
- **`e25-pachete`:** `desface --plin` să păstreze codul (`<source>`, `<syntaxhighlight>`, `<code>`, `<pre>`) — ar aduce
  înapoi cele 39 de pagini de LaTeX și ar repara paginile de programare (Î45 c). Data din `byline` și formulele nu mai
  trebuie: le face `curata_mic` și `--formule latex`.
- **Cititorii (`CITITOR.md`):** când revin, Wikimanuale **întreg** (166 de pagini, 0,11 mil. cuvinte): din codurile lor
  fac regulile care lipsesc.

## 6. Judecata (scrisă înainte de rularea de pe TUF; nu se schimbă după cifre)
Pe TUF trebuie să iasă **la octet** ce a ieșit aici (aceleași arhive, aceleași programe):
| proiect | `<p>.plin.jsonl` SHA-256 | `curat.jsonl` SHA-256 | intră |
|---|---|---|---|
| Wikimanuale | `95a4a1ef…` | `380cf746b5a5513ca85e214da260bb2bfacef54271375341d2b32aebd8d7c12b` | 166 / 841 |
| Wikivoyage | `2015f223…` | `3e6b6da8de37ded74f966f50ce58315b852da10773eecbc5ffbdf7c7732aa8c9` | 241 / 939 |
| Wikiștiri | `537eb1d1…` | `cdd49335300a7d7aa901818d2274bc0c1ca221af91cd6e276218acb65d742bc4` | 544 / 1.710 |
Altă sumă la `plin.jsonl` → altă versiune a `desface` (se oprește și se spune). Altă sumă doar la `curat.jsonl` → greșeala
e la mine (se oprește). Probele de 30: `rafturi/wikimedia-ro-mic.md` §10 (Wikivoyage 28/30, Wikiștiri 28/30, Wikimanuale
23/30 — acesta nu e gata). Pragul rămâne 27/30.

## 7. Atribuirea (ce scrie pe raft)
„Text de la contribuitorii Wikimanuale / Wikivoyage în limba română (`ro.wikibooks.org`, `ro.wikivoyage.org`),
CC BY-SA 4.0, copia din 1 dec 2026”; „Text de la contribuitorii Wikiștiri în limba română (`ro.wikinews.org`), CC BY 2.5
(publicat înainte de 25 sep 2005: domeniu public), copia din 1 dec 2026”.
