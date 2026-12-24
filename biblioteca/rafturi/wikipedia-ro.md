# Fișa raftului „Wikipedia RO pe domenii” (pasul B2) — sesiunea `biblioteca`, 24 dec 2026

**Starea: rețetă gata de rulat pe TUF (doar împărțirea pe rafturi). Niciun raft nu e „gata”**: proba de 30 de texte citite
pe fiecare raft și citirea cuvânt cu cuvânt (`CITITOR.md`) vin după rularea de pe TUF, unde stau textele.

## 1. Sursa și licența
- Copia `rowiki-20261201-pages-articles-multistream.xml.bz2` — **e deja pe TUF** (859.470.269 octeți, SHA-1 `6382c911…`,
  SHA-256 `5294ee26…`, după `echipa-25/e25-pachete/CATEGORII.md` §4; 551.002 articole, MĂSURAT de `e25-pachete`).
- Licența: text CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit de mine 24 dec 17:35). Cere: „contribuitorii
  Wikipediei în limba română”, adresa `ro.wikipedia.org`, aceeași licență mai departe. Fără aducere nouă: nimic de descărcat.

## 2. Regula de împărțire (scrisă înainte de rularea mare)
- **Programul:** `pachet_kronos::categorii` + `pachet_kronos::raft` (ale lui `e25-pachete`, neschimbate; regulile lor în
  `CATEGORII.md`). **Fișierul meu de potrivire:** `biblioteca/potrivire/wikipedia_ro.tsv` — 2.387 de reguli, SHA-256
  `0be6a547b7bfcfc98137bb8e66d4fa9232b4a7c1e98f4b14b8bb6ce59e2a05db`. Toate rădăcinile (`arbore`, `exact`) le-am găsit în
  tabelul `category` al aceleiași copii (`rowiki-20261201-category.sql.gz`, 2.917.725 o., SHA-1 `ba28fa7d…` = cel publicat).
- **Rafturile** = treptele din `HARTA.md`: `t1-limba`, `t1-povesti-folclor`, `t3-geografie`, `t3-locuri`, `t3-istorie`,
  `t3-ani`, `t3-natura`, `t3-oameni`, `t3-societate`, `t3-religii-mitologii`, `t3-sport`, `t3-timp-masuri`, `t3-inventii`,
  `t4-matematica`, `t5-logica-rationament`, `t6-fizica`, `t6-chimie`, `t6-biologie`, `t6-anatomie-fiziologie`,
  `t6-pamant-clima`, `t6-astronomie`, `t6-stiinta-generala`, `t8-informatica`, `t9-drept`, `t9-economie-business`,
  `t9-politica-administratie`, `t9-psihologie-sociologie`, `t9-filosofie-etica`, `t10-medicina`, `t10-inginerie`,
  `t10-transport-auto`, `t10-agricultura-hrana`, `t10-militar`, `t11-literatura`, `t11-muzica`, `t11-film`,
  `t11-arta-arhitectura`, `t11-lingvistica`, `t11-religie-teologie`, `t11-jocuri-umor` (40).
- **Criteriile (aceleași la fiecare rulare):** (1) un articol stă pe reuniunea rafturilor categoriilor lui (poate sta pe mai
  multe); (2) categoriile de întreținere (`Articole cu…`, `Pagini cu…`, `Cioturi…`, identificatori, „fondări în …”,
  „eponime …” ș.a., lista întreagă în fișier) nu pun pe niciun raft; (3) arborii coboară **cel mult 4 trepte**, cei largi
  doar 1–2 (`Știință` 1, `Societate` 2, `Tehnologie` 2), după recomandarea `e25-pachete` (adânc = totul se amestecă);
  (4) multe reguli pe nume („sate din…”, „nașteri în…”, „orașe din…”, anii), fiindcă nu depind de arbore;
  (5) articolele-an („1721”) au raftul lor, `t3-ani` (sunt liste de evenimente, nu explicații).
- **Trei semne, nu rafturi de text** (se numără; hotărăște centrul): `AFARA-automat` (categoriile „… create automat”:
  articole făcute de programe din tabele → **Î13**); `SEMN-tradus` („Pagini traduse de la Wikipedia în …” → **Î14**);
  `SEMN-in-viata` (categoriile „… în viață”: biografii de oameni în viață — punctul 2, de știut la seturi).
- **Ce rămâne fără raft, cinstit:** articolele fără nicio categorie (1,65 %, MĂSURAT de `e25-pachete`) și cele ale căror
  categorii nu ajung la nicio rădăcină în 4 trepte. Programul le numără și arată categoriile care lasă cele mai multe
  articole fără raft; cu lista aceea îndrept fișierul după rularea de pe TUF (regulă nouă = rulare nouă, cu numărătorile vechi
  păstrate lângă).

## 3. Proba mică (MĂSURAT, aici, în afara hub-ului; nimic din ea nu e în hub)
- **Proba:** primii 26.164.012 octeți ai arhivei (adusă cu o cerere de interval, tăiată la granița unui flux bz2 + un flux
  de închidere scris de mine): 12.200 de pagini, **10.100 de articole**, 211 pagini de categorie (arbore de doar 411 perechi);
  SHA-256 `8c45e763…`. **Ce nu arată:** articolele vechi (primele id-uri) sunt mai ales localități și ani; arborele e foarte
  incomplet, deci regulile `arbore` lucrează aici mult sub cât vor lucra pe arhiva întreagă.
- **Trei treceri ale regulilor:** 4.753 fără raft (prima listă) → 3.109 (reguli pe nume) → **970 fără raft (9,6 %)**,
  345 pe 2+ rafturi, la fișierul final. Cele mai mari: `t3-locuri` 4.501, `t3-ani` 2.478, `t3-oameni` 679,
  `t3-geografie` 624, `t3-timp-masuri` 377 (MĂSURAT).
- **Proba citită de mine (30 de articole luate la întâmplare, după ultima schimbare, regulile neatinse după ea; m-am uitat la
  titlu, categorii și raft):** **26 pe raftul potrivit, 2 parțial** (raftul bun, dar lipsește informatica — „Programatori …”
  e sub `Informatică` doar în arborele întreg), **2 fără raft** (tot din arborele incomplet: „Etimologie”, „Legea romană”),
  **0 pe raft greșit.** Cele două probe dinainte (folosite la îndreptat regulile, deci nu se numără ca dovadă) au prins 3
  greșeli, toate îndreptate: „Eponime ale asteroizilor” trimitea orașe la astronomie; „Specii literare” trimitea sonetul la
  natură; „Fondări în …” trimitea o enciclopedie la istorie.
- **Testul pe articole inventate** (`biblioteca/potrivire/test/`, 12 articole cu titluri „T01…”, nume de categorii reale,
  fără text din surse; așteptatul scris înainte): **12/12 la prima rulare cu formatul corect** (prima încercare a refuzat
  fișierul, fiindcă scrisesem `id` ca număr în loc de text; așteptatul n-a fost schimbat). Prinde: întâietatea lui „-”,
  semnele, adâncimea de 3 (a patra treaptă nu mai intră), anii, reuniunea rafturilor.

## 4. Predicția pentru arhiva întreagă (551.002 articole), scrisă înainte de rularea de pe TUF
Din numărătorile tabelului `category` (pagini direct în categorii, cu dubluri) și din probă; SOCOTIT, cu intervale largi.
**Regula de judecată:** o cifră din afara intervalului nu schimbă intervalul; scriu doar de ce a ieșit altfel.
| raft | interval | de unde |
|---|---|---|
| `t3-locuri` | 150.000 – 230.000 | „sate / comune / orașe / localități / municipii din …” ≈ 212.000 de intrări directe (cu dubluri) |
| `t3-oameni` | 95.000 – 140.000 | „Nașteri în …” 101.290 de intrări directe, plus „oameni din / actori / politicieni …” |
| `t11-film` | 25.000 – 50.000 | „Filme …” 145.586 de intrări, ~3–5 categorii pe film |
| `t6-astronomie` | 25.000 – 40.000 | „Centura de asteroizi” 24.227 + stele, galaxii |
| `AFARA-automat` | 40.000 – 46.000 | 7 categorii „… create automat”, 45.961 de intrări (`e25-pachete` le-a văzut pe articole) |
| `SEMN-in-viata` | 15.000 – 35.000 | „Oameni în viață” 5.734 + „<popor> în viață” |
| `SEMN-tradus` | 0 – 28.000 | 28.473 de intrări, dar multe pot fi pe paginile de discuție (n-am cum ști din tabel) |
| `t3-sport` | 30.000 – 70.000 | „Fotbaliști …” 27.025 + arborele `Sport` |
| `t3-ani` | 3.000 – 6.000 | anii 1–2030, anii î.Hr., deceniile și secolele |
| `t3-geografie`, `t3-istorie` | 10.000 – 50.000 fiecare | arbori adânci și largi |
| fiecare raft de științe, drept, economie, medicină, inginerie, informatică | 1.000 – 15.000 | rădăcini cu 30–220 de pagini directe și 10–60 de subcategorii |
| **fără raft** | **8 % – 25 %** | proba: 9,6 % (cu arbore incomplet, dar pe articolele cele mai „ușoare”) |
| pe 2+ rafturi | 15 % – 40 % | proba: 3,4 % (arborele lipsă taie tocmai suprapunerile) |

## 5. Rețeta pentru TUF (`PREDARE → centru`)
- **Intrarea:** arhiva de la §1 (deja pe TUF) și fișierul de potrivire (SHA-256 de la §2, verificat înainte de rulare).
- **Pașii:** (1) `categorii --arhiva rowiki-20261201-pages-articles-multistream.xml.bz2 --iesire biblioteca-kronos/wikipedia-ro/categorii`
  (`e25-pachete` a măsurat pe toată arhiva: 158 s pe un fir, 268 MB RAM); (2) `raft --categorii …/categorii.jsonl
  --arbore …/arbore.tsv --potrivire wikipedia_ro.tsv --iesire biblioteca-kronos/wikipedia-ro/rafturi` (~2 s);
  (3) `sh biblioteca/potrivire/test/ruleaza.sh <raft>` trebuie să scrie „PROBA TRECE (12/12)”.
- **Prioritate mică**, un fir, fără rețea. Ieșirea rămâne pe TUF. **În hub vine doar** `rafturi/numaratori.json` (numere,
  categorii, fără text), pus de Laborator în `laborator-tuf/biblioteca/` (sau unde hotărăște centrul).
- **Cum se verifică:** `potrivire_sha256` din `numaratori.json` = cel de la §2; `articole` = 551.002; cifrele puse lângă
  predicția de la §4.

## 6. Ordinea de citire pentru cititori (`CITITOR.md`), după rulare
1. Întâi rafturile mici și importante pentru bază: `t1-limba`, `t1-povesti-folclor`, `t4-matematica`,
   `t5-logica-rationament` — **citite întregi**.
2. Apoi științele, dreptul, medicina, informatica (treptele 6–10) — întregi; medicina și dreptul cu codurile `GRESIT` /
   `VECHI` / `DELICAT` urmărite anume.
3. Rafturile mari și repetitive (`t3-locuri`, `t3-ani`, `t11-film`, `t6-astronomie`, `t3-sport`) — **doar pe probă** de
   câte 30, până hotărăsc centrul și Adrian dacă intră în vreun set (sunt multe cioturi de câteva rânduri).
4. `AFARA-automat` și `SEMN-tradus` — nu se citesc până la răspunsul la Î13 și Î14.

## 7. Ce cer centrului (pe larg în `INTREBARI.md`)
- **Î13** — articolele „create automat” (`AFARA-automat`): le scot din bibliotecă?
- **Î14** — paginile „traduse de la Wikipedia în …” (`SEMN-tradus`): traducerea poate porni de la o traducere automată.

## 8. Rularea de pe TUF, 24 dec 2026 (`laborator-tuf/biblioteca/b2b3-20261224/rafturi_numaratori.json`) față de predicția din §4
Potrivirea SHA-256 `0be6a547…` (aceeași), 551.002 articole, proba `potrivire/test` 12/12 pe TUF. MĂSURAT de Laborator.
| raft | predicția | pe TUF | în interval? |
|---|---|---|---|
| `t3-locuri` | 150.000 – 230.000 | 159.036 | da |
| `t3-oameni` | 95.000 – 140.000 | 101.497 | da |
| `t11-film` | 25.000 – 50.000 | 16.108 | **nu** (sub) — filmele au multe categorii, dar arborele „Filme” n-a ajuns la toate |
| `t6-astronomie` | 25.000 – 40.000 | 36.541 | da |
| `AFARA-automat` | 40.000 – 46.000 | 45.954 | da |
| `SEMN-in-viata` | 15.000 – 35.000 | 24.795 | da |
| `SEMN-tradus` | 0 – 28.000 | **1** | da — semnul stă pe paginile de discuție, nu pe articole: raftul „traduse de voluntari” (Î14) se poate face doar din discuții (Î2, ianuarie) |
| `t3-sport` | 30.000 – 70.000 | 29.994 | **nu** (sub, cu 6) |
| `t3-ani` | 3.000 – 6.000 | 7.475 | **nu** (peste) — intră și listele de evenimente pe ani |
| `t3-geografie` / `t3-istorie` | 10.000 – 50.000 | 56.387 / 31.099 | **nu** / da |
| științe, drept, economie, medicină, inginerie, informatică (1.000 – 15.000 fiecare) | | chimie 8.377, fizică 8.310, matematică 8.391, medicină 10.381, inginerie 11.929, informatică 5.084, drept 2.811, economie 12.183; **biologie 44.392** | toate da, **afară de biologie** (peste: cioturile de insecte și păianjeni, câte un articol pe specie) |
| fără raft | 8 % – 25 % | 82.514 (15,0 %) | da |
| pe 2+ rafturi | 15 % – 40 % | 199.696 (36,2 %) | da |
**Judecata:** 16 din 21 de rânduri în interval. Intervalele nu se schimbă (regula din §4). Ce fac mai departe: cele mai
dese categorii fără raft (`rafturi_numaratori.json`: cioturi de muște, păianjeni, geografia Franței, așezări din Ucraina)
— adaug reguli pentru ele în `potrivire/wikipedia_ro.tsv` (biologie / locuri) și o etichetă „ciot pe specie” pe care
setul poate să o lase afară; apoi proba de 30 pe rafturile mici, din ieșirea de pe TUF.
