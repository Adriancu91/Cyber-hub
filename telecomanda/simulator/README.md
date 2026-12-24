# simulator — „OS-ul de probă” și proba paginii (T0-d)

**Ce e:** un program (Rust, fără dependențe) care joacă rolul OS-ului: sună releul, face salutul și criptarea de azi, apoi trimite prin `../PROTOCOL.md` un ecran făcut de program (`codec/examples/ecrane`), mișcat la fel la fiecare rulare. **Nu e OS-ul**: nimic de aici nu spune că telecomanda merge în OS.
**Drumul:** pagina `../pagina/telecomanda.html` (Chromium) ↔ releul Laboratorului (`laborator-tuf/releu/releu.py`, neschimbat) ↔ OS-ul de probă. Totul pe 127.0.0.1; cheia se face la rulare și se aruncă.

| Fișierul | Ce face |
|---|---|
| `src/main.rs` | sesiunea din partea OS-ului: salut, `CEC3` sau `CEC2` (`--vechi`), frâna, controlul cu parolă, rândurile de mouse / taste / text; o legătură lentă de probă (`--kib`, `--ms`); stricăciuni la cerere (`--pica`, `--ingheata`, `--pierde`) |
| `src/cripto.rs` | criptarea din partea OS-ului, **doar pentru probă** (cea adevărată e în OS și nu se schimbă) |
| `src/bin/vectori.rs`, `proba-decodor.mjs` | același șir de cadre, bune și stricate, prin decodorul din Rust și prin cel din pagină |
| `releu_proba.py` | releul Laboratorului + pagina nouă, cu antetul de care are nevoie |
| `proba.py` | proba T0-d, în navigator |
| `proba_t1.py` | proba T1, partea paginii: reluarea, potrivirea la ecran, clicul la pixel |

**Cum se rulează** (cere `cargo`, `node`, Python cu `playwright` și Chromium):
```
cargo test --release                                             # criptarea, pe exemplele standardelor și ale paginii de azi
cargo run --release --bin vectori -- /tmp/v.bin && node proba-decodor.mjs /tmp/v.bin
cargo build --release && python3 proba.py                        # ~5 minute; „proba: OK”
python3 proba_t1.py                                              # ~2 minute
```

## Rezultatele T0-d (24 dec 2026) — SIMULARE în cloud
2 procesoare virtuale, Chromium 159 fără ecran, ecran de 1920 × 1080, ritmul cerut 15 cadre / s. „Lentă” = 320 KiB / s și 40 ms pe sens, făcută de simulator. „Clic” = de la apăsare în pagină până când imaginea care îl arată e desenată.

| Scena | Legătura | Formatul | cadre / s | octeți pe cadru | clic, ms: mediana / p95 | munca paginii pe cadru, ms |
|---|---|---|---|---|---|---|
| mouse | locală | `CEC3` | 15,0 | 115 | 37 / 69 | 0,2 |
| scris | locală | `CEC3` | 14,9 | 81 | 49 / 70 | 0,2 |
| text derulat | locală | `CEC3` | 15,1 | 12 372 | 49 / 76 | 2,8 |
| fereastră trasă | locală | `CEC3` | 15,1 | 575 | 42 / 63 | 1,1 |
| mouse | lentă | `CEC3` | 15,1 | 114 | 120 / 152 | 0,2 |
| scris | lentă | `CEC3` | 15,0 | 79 | 127 / 153 | 0,2 |
| text derulat | lentă | `CEC3` | 14,0 | 12 206 | 169 / 250 | 3,1 |
| fereastră trasă | lentă | `CEC3` | 15,1 | 573 | 120 / 151 | 1,2 |
| poze noi, una după alta | lentă | `CEC3` | 4,8 | 67 830 | 522 / 621 | 7,3 |
| text derulat | lentă | `CEC2` (azi) | **1,4** | 232 099 | — | 26,6 |

## Față de predicții (`../predictii/T0-d.md`)
| Nr. | Cifra | Verdict |
|---|---|---|
| D1 decodorul din pagină = cel din Rust | 6 147 de cadre (1 373 stricate): 0 diferențe | DA |
| D2 `verifica` la capătul fiecărei scene | identic, 12 din 12 | DA |
| D3 cadre / s, locală | 14,9–15,1 | DA |
| D4 clic, locală | mediana 37–49, p95 63–76 ms | DA |
| D5 lentă, scenele obișnuite | 14,0–15,1 cadre / s; mediana 120–169, p95 151–250 ms | DA |
| D6 `CEC2`, derulare, lentă | 1,4 cadre / s | DA |
| D7 poze, lentă, clic | p95 621 ms | DA |
| D8 munca paginii | cadru obișnuit 0,2–3,1 ms; primul cadru, mediana scenelor 52 ms | DA |

**Judecata, după regula scrisă înainte:** T0-d e gata.

## Ce nu spun cifrele
- OS-ul adevărat mai plătește luarea imaginii și criptarea lui; un telefon e mai încet decât acest procesor. Cifrele adevărate vin din QEMU (Laboratorul) și de pe workstation (centrul).
- La prima încercare scenele se mișcau mai rar decât ritmul cerut (10 rânduri derulate pe secundă; litere scrise sub altă fereastră), deci numărul de cadre arăta scena, nu telecomanda. Le-am făcut de 30 de ori pe secundă înainte de rularea din tabel; pragurile au rămas cele scrise.
- „Primul cadru” e prima bucată de 64 KiB a ecranului (bugetul); restul vine în cadrele următoare.
- Pozele rămân sub 10 cadre / s pe legătura lentă: T4, „calitate după legătură”.

## T1, partea paginii (24 dec 2026) — SIMULARE în cloud
**Nu e tot T1:** etapa se închide abia cu proba din QEMU (Laboratorul) și cea de pe workstation (centrul). Predicțiile: `../predictii/T1.md`.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| L1 | legătura tăiată: imaginea nouă, fără nicio apăsare | 1,07 s; copia identică | DA |
| L2 | legătura înghețată | văzută în 25,9 s, imaginea nouă în 27,0 s | DA |
| L3 | un cadru pierdut | cadru întreg cerut, aceeași sesiune, copia identică | DA |
| L4 | pagina oprită peste 30 s (ca la telefonul blocat) | OS-ul de probă închide la 30 s; după trezire 1,08–1,14 s, de 6 ori | DA, după o reparație |
| L5 | cheie greșită; „Închide” | nicio reluare | DA |
| L6 | „Încape” pe 4 mărimi de ecran | tot ecranul, fără derulare, proporția la ≤ 1 pixel | DA |
| L7 | 60 de clicuri, 3 feluri de așezare, 4 mărimi | toate în limita scrisă | DA |
| L8 | cifrele T0-d, în ±15 % la mediana clicului | text derulat pe legătura lentă: 201–214 ms față de 163–184 (**~ +19 %**); cadre 13,0–13,2 față de 13,7–14,0 | **NU** |

**Greșeala găsită la L4:** dacă legătura cădea cu un cadru încă nedesenat, pagina arăta imaginea veche luminată, ca și cum ar fi vie. O rulare trecuse proba cu 0,02 s, prea repede ca să fie adevărat. Pagina e reparată, iar proba cere acum ca imaginea să vină dintr-o legătură nouă (pe pagina nereparată cade, pe cea reparată trece de 6 ori din 6).
**Despre L8:** la a doua rulare întreagă mediana aceleiași scene a fost 207 ms, deci atunci **D5 (≤ 200 ms) a picat** la text derulat. Cu panoul „Comenzi” închis: 174–187 ms. Bănuiala (nedovedită): imaginea micșorată mai mult costă desenarea într-un navigator fără placă video. Țintele din `PLAN.md` (≥ 10 cadre / s, ≤ 300 ms) rămân ținute; de văzut pe un telefon adevărat.
**După reparația de la L4** s-au rulat din nou `proba_t1.py` întreagă, `proba.py --scurt` și `proba-decodor.mjs`: toate trec. Tabelul T0-d de sus e de pe prima formă a paginii.
**Neprobat aici:** telefonul adevărat, Firefox și Safari, repornirea OS-ului.
