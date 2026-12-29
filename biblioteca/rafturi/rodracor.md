# Fișa raftului „teatru românesc vechi” — RoDraCor (catalog 1.10)
Sesiunea `biblioteca`, tura a patruzeci și doua, 29 dec 2026. Rețeta: `retete/rodracor/RETETA.md`; martorul
`retete/rodracor/martor/dracor_martor.py`; anii morții `retete/rodracor/ani.tsv`; întrebarea Î76. **Nu e „gata”.**

## 1. Sursa și licența (citite de mine azi)
- Depozitul `github.com/dracor-org/rodracor`, commitul `973767c79485fc66d27c13cb0b87b798c6481dfc` (2 oct 2026); 93 de fișiere
  TEI în `tei/` (12 MB, MĂSURAT). Fișierul `LICENSE` al depozitului: **CC0 1.0 Universal** (citit). README: editat de
  echipa proiectului METRA (Universitatea „Lucian Blaga” din Sibiu), 93 de piese din 1849–1944. Fiecare fișier TEI are în
  antet `CC0 1.0` pentru transcriere; sursa digitală are licența ei scrisă: Wikisource, ori scanările bibliotecilor
  (BCU București, Biblioteca Metropolitană — **CC BY 3.0**, deci se numește biblioteca lângă date; BCU Iași, BCUB, Google
  Books — CC0); originalul e „public domain” (ediții tipărite 1840–1940).
- Operele: regula celor 70 de ani, **autor cu autor**, cu anul morții citit într-o pagină (`ani.tsv`, cu locul); patru ani
  sunt citiți pe o copie a Wikipediei (`wiki.riteme.site`) → **de recitit** pe Wikipedia înainte de „gata”.
- Rețeaua: doar `git clone` de pe GitHub (ca la ELTeC), fără alt site.

## 2. Regulile (martorul, scrise înaintea fiecărei probe; primul motiv câștigă)
DR0 `WIKISOURCE` (53 de piese, 404.362 de cuvinte: sunt deja pe raftul „literatură veche RO”) · `SURSA_NECLARA` (1, Scribd) ·
`FARA_AN` (6 piese, 105.584: Manio 1849, Pelimon ×2 1851–1852, Istrati 1850, Dumitrescu-Movileanu 1854, Ronetti Roman 1900 —
anul morții negăsit în paginile citite) · `DUPA_1955` (0) · `DUBLURA_TITLU` (pe TUF, față de titlurile raftului Wikisource) ·
`GOALA` (< 500 de cuvinte) · **DR3 `LIPSURI`** (după proba 1: > 15 % replici cu același vorbitor ca precedenta = replicile
celuilalt pierdute la transcriere; 4 piese, 31.111: Goga, Rebreanu, Slavici ×2). Textul: titlul, apoi `<head>`, `<stage>` și
replicile „VORBITORUL: …” câte un rând; fără lista personajelor și note; DR2 ş ţ → ș ț; **DR4** (după proba 2) resturile
„. ” / „· ” de la început de rând. Niciun cuvânt schimbat. Corecturi de mână: 0.

## 3. Ce rămâne (MĂSURAT aici, martorul, de două ori la fel)
**29 de piese, 321.875 de cuvinte** — Iorga 17 (181.111), ceilalți 12 (140.764: Alecsandri 3, Davila, Hașdeu 3, Herz 3 +
Ramură, Slavici 1). `texte.jsonl` `eb9bb546…3456`, `numaratori.json` `a786b17e…8097`, `piese.tsv` `da7a1395…99a5`.

## 4. Probele (câte 30 de bucăți de ~5 rânduri, sămânță nouă de fiecare dată, regulile înghețate înainte)
| proba | regulile | curate | ce am găsit |
|---|---|---|---|
| 1 | DR0–DR2 | 28 / 30 | 2 cu **replici lipsă** (Goga, Slavici): un singur vorbitor la rând, celălalt pierdut → DR3 |
| 2 | + DR3 | 22 / 30 | 4 cu resturi „. ” la început de rând (Herz) → DR4; 4 cu greșeli de citire (OCR): „nu-1”, „a 1e”, „Cc” |
| 3 | + DR4 | **24 / 30** | 6 cu **greșeli de literă ale citirii** („su pusă”, „spius”, „eștr”, „nu-1”, „INTENDE NTUL”); 5 din 6 la Iorga (Dacoromanica) |
Altă limbă 0 (franceza din replicile lui Hașdeu și Herz e a autorilor); text generat sau tradus automat: 0; dubluri 0;
date despre oameni: 0 (personaje). Pe grupe, în proba 3: Iorga 13 / 18, ceilalți 11 / 12. Cifra „1” lipită de litere (în loc
de „l”): 139 de locuri în tot raftul (0,04 % din cuvinte, MĂSURAT prin program) — doar un fel din greșelile citirii.
**Nu e gata (24 / 30 < 27).** Întrebarea: Î76.
