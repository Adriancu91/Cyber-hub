# SEMNE.md — stricăciunile noi ale desfacerii pline: ce s-a reparat în `plin v3` și ce a rămas (e25-pachete, 25 dec 2026)

Nota centrului (25 dec 10:06) după Laboratorul (M-57: 1.110 rânduri STRICAT în 4.969 de texte recitite). Exemplele
cititorilor nu sunt în hub, așa că am găsit felurile singur, pe arhiva `rowiki-20261201` (SHA-256 `94929cf0…`), și le-am
citit sursa. SIMULARE pe procesor. Cifrele: `semne_plin_v3_20261201.json`; predicția: `PREDICTIE.md` (11:21).

## 1. Ce repară v3 (`pachet_kronos::plin v3`, câte un test pentru fiecare în `tests/plin.rs`, `v3_*`)
| felul (Laboratorul) | pricina găsită în sursă | reparația |
|---|---|---|
| dublare „în în latină” | `în {{langx\|hu\|…}}`: v2 punea și el „în”; pagina modulului șablonului scrie doar „<limba> <text>” (ca `{{hu\|…}}`) | `langx` fără „în”; al 3-lea parametru → „, transliterat: …” |
| valoare de două ori („Palestina Palestina”, „GLOBAL GLOBAL”) | `{{sort\|Palestina\|}}`: al doilea parametru scris dar gol afișează nimic; v2 scria cheia | `sort` cu text gol → nimic; `{{Flag\|X\|name=Y}}` → Y |
| coloană goală / steag pierdut; infocasetă ca tabel cu coloana din mijloc goală; tabelele de ieșiri (rute) care încep cu o celulă goală | coloana steagului / stemei / semnului era socotită „plină” din pricina unui al doilea rând de titlu `colspan` sau de cap: v2 sărea doar primul rând | o coloană e plină doar dacă are text într-o celulă de date a ei (nu în rânduri de cap, nu în celule `colspan`, nu în copii `rowspan` din cap) |

## 2. Cât a rămas (MĂSURAT, `semne_stricaciuni`; semnele numără și greșelile / golurile din sursă)
| semn | arhiva întreagă v2 → v3 | bucata W2 reparată (B, 194.514 texte) v2 → v3 |
|---|---|---|
| „în în” | 1.765 → **174** (−90,1 %; desfacerea de azi are 405, din sursă) | 961 → **22** (−97,7 %) |
| dublări noi față de desfacerea de azi | 7.819 → **5.173** (−33,8 %), 3.171 → 1.887 articole | — |
| toate dublările „X X” | 75.462 → 72.810 | 15.262 → 14.156 (−7,2 %) |
| rânduri care încep cu o celulă goală | 35.224 → **25.408** (−27,9 %) | 10.756 → **7.361** (−31,6 %) |
| rânduri cu o celulă goală în mijloc | 189.477 → 179.716 (−5,2 %) | 29.032 → 25.464 (−12,3 %) |
| articole schimbate | 4.649 (0,84 %) | — |
Ce înseamnă: dublarea prepoziției e practic închisă. Restul dublărilor noi sunt mai ales nume adevărate din tabelele care
acum apar („Bang Bang”, „Go Go”, „La La Land”) — semnul mecanic nu le poate despărți de stricăciuni. Celulele goale din mijloc
sunt aproape toate goale și în sursă (de ex. coloana „Ocupație” necompletată din listele de oameni): le lăsăm, nu ghicim.

## 3. Ce NU repară v3 (găsite, nefăcute — următorul pas)
- **Tabele deschise de un șablon** (`{{S-start}}`, „Début tableau des communes…” — acesta din urmă în ~1.480 de locuri): rândurile
  `| align=… |` scapă ca text („rest de marcaj”). Trebuie ca șablonul de deschidere / închidere să fie citit ca `{|` / `|}`.
- **Codurile de drum din imagini** (`[[File:DJ601-RO.svg|26px|DJ601]]`): codul e doar în textul imaginii; v3 îl pierde ca v2.
  Luarea textului imaginii ar aduce și etichete fără rost („Exit”, „Service area”): de hotărât de centru / Kronos.
- **Steagul ca singură țară** (`{{flagicon|ROU}}` lângă un nume): țara se pierde. Numele țării e în paginile
  „Country data …” ale arhivei — ar cere o a doua trecere prin arhivă. Neînceput.
- Rânduri de tabel cu `nowrap|`, legături `[url text]` tăiate („Forsa Forsa]”): puține, necercetate.
Fără cititorii M-57 nu pot spune ce parte din cele 1.110 rânduri STRICAT acoperă v3; de măsurat de Laborator cu
`fraze_noi` pe v3 față de v2 (doar textele schimbate: 0,84 %).

## 4. Comenzile
```sh
desface --plin rowiki-20261201-pages-articles.xml.bz2 > articole_plin_v3.jsonl       # „desfacere”: pachet_kronos::plin v3
semne_stricaciuni articole_azi.jsonl articole_plin_v2.jsonl articole_plin_v3.jsonl > semne.json   # .jsonl sau antrenare.txt
cargo test --release --offline --test plin                                            # 20 verzi (7 noi)
```
