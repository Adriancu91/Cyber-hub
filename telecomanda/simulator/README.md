# simulator — „OS-ul de probă” și proba paginii (T0-d)

**Ce e:** un program (Rust, fără dependențe) care joacă rolul OS-ului: sună releul, face salutul și criptarea de azi, apoi trimite prin `../PROTOCOL.md` un ecran făcut de program (`codec/examples/ecrane`), mișcat la fel la fiecare rulare. **Nu e OS-ul**: nimic de aici nu spune că telecomanda merge în OS.
**Drumul:** pagina `../pagina/telecomanda.html` (Chromium) ↔ releul Laboratorului (`laborator-tuf/releu/releu.py`, neschimbat) ↔ OS-ul de probă. Totul pe 127.0.0.1; cheia se face la rulare și se aruncă.

| Fișierul | Ce face |
|---|---|
| `src/main.rs` | sesiunea din partea OS-ului: salut, `CEC3` sau `CEC2` (`--vechi`), frâna, controlul cu parolă, rândurile de mouse / taste / text; o legătură lentă de probă (`--kib`, `--ms`); stricăciuni la cerere (`--pica`, `--ingheata`, `--pierde`, `--tremur`) |
| `src/scena.rs` | ecranul mișcat de program; de la T2 și ce fac mouse-ul și tastele: fereastra se trage, textul se derulează, literele apar |
| `src/cripto.rs` | criptarea din partea OS-ului, **doar pentru probă** (cea adevărată e în OS și nu se schimbă) |
| `src/bin/vectori.rs`, `proba-decodor.mjs` | același șir de cadre, bune și stricate, prin decodorul din Rust și prin cel din pagină |
| `releu_proba.py` | releul Laboratorului + pagina nouă, cu antetul de care are nevoie |
| `proba.py` | proba T0-d, în navigator |
| `proba_t2.py` | proba T2: mouse, rotiță, taste; și într-o fereastră adevărată de navigator, cu taste apăsate la nivelul sistemului |
| `proba_t3.py` | proba T3: telefonul imitat (degete, tastatura telefonului, ecran culcat) |
| `proba_t1.py` | proba T1, partea paginii: reluarea, potrivirea la ecran, clicul la pixel |

**Cum se rulează** (cere `cargo`, `node`, Python cu `playwright` și Chromium):
```
cargo test --release                                             # criptarea, pe exemplele standardelor și ale paginii de azi
cargo run --release --bin vectori -- /tmp/v.bin && node proba-decodor.mjs /tmp/v.bin
cargo build --release && python3 proba.py                        # ~5 minute; „proba: OK”
python3 proba_t1.py                                              # ~2 minute
python3 proba_t2.py fara-ecran                                   # ~1 minut
python3 proba_t3.py                                              # ~3 minute; --doar <parte> pentru una singură
xvfb-run -a -s "-screen 0 1280x1024x24" python3 proba_t2.py navigator   # ~2 minute; cere și Xvfb, setxkbmap, libXtst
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

## T2, partea paginii (24 dec 2026) — SIMULARE în cloud
**Nu e tot T2:** etapa se închide abia cu proba din QEMU și cea de pe workstation. Predicțiile: `../predictii/T2.md`. Controlul: cu parola de azi.
**Ce e nou în pagină:** mouse-ul întreg (apăsat, tras, ridicat, trei butoane, rotița), tastatura întreagă, butoanele Ctrl / Alt / Shift / Meta pentru tastele pe care navigatorul nu le lasă, întrebarea dinainte de închidere cât ai control, `Ctrl + Alt + Home` = tastatura înapoi la pagină.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| M1 | clic cu 3 butoane, în 5 locuri | 15 din 15, abatere ≤ 1 pixel | DA |
| M2 | fereastră trasă; ridicat în afara imaginii | exact (0 pixeli abatere), nu rămâne ținută; 57–58 de mișcări pe secundă | DA |
| M3 | dublu clic | local 20 din 20; lentă + tremur 20 din 20 | DA |
| M4 | rotița | suma exactă, și cu o rotiță adevărată; pagina nu se mișcă și nu se mărește | DA |
| M5 | cele 95 de semne + 28 de taste cu nume | text identic; fiecare apăsată și ridicată o dată | DA |
| M6 | tastaturi: română (ă â î ș ț pe tastele lor), română de programator (cu AltGr), una cu Y / Z schimbate, Caps Lock | text identic cu ce scrie pe taste | DA |
| M7 | 25 de taste și combinații ale navigatorului, într-o fereastră adevărată | toate la OS, 0 în navigator. Aceleași taste pe o pagină goală: navigatorul face ceva la 20 din 25 | DA |
| M8 | Ctrl + T, N, W | le ia navigatorul; cu butonul „Ctrl” al paginii ajung la OS; la Ctrl + W pagina întreabă înainte | DA |
| M9 | taste și butoane ținute: altă fereastră, legătura tăiată, „Doar vedere” | 0 rămase, în toate trei | DA |
| M10 | fără control | nimic nu pleacă; clicul e refuzat, ca azi | DA |
| M11 | tasta → litera desenată; fereastră trasă cu mouse-ul | local: mediana 34 ms, p95 66; 15,1 cadre / s. Lentă: 121 ms, p95 150; 14,8 cadre / s | DA |
| M12 | 1 milion de rânduri, multe stricate | 319 137 făcute, 680 863 refuzate, nicio oprire, starea bună după fiecare | DA |
| M13 | OS-ul de dinainte; probele T0-d și T1 | rândurile de azi; toate trec (T0-d întreagă, nu doar `--scurt`) | DA |

**Judecata, după regula scrisă înainte:** partea paginii din T2 e gata pentru proba Laboratorului.
**În plus, fără predicție:** cu „Tot ecranul”, pe o adresă pe care navigatorul o socotește sigură (`https` sau chiar calculatorul acesta), ajung la OS și Ctrl + T, N, W și Esc. Pe o adresă `http` simplă nu: acolo rămân butoanele.

**Ce n-a ieșit din prima (toate în probă, niciuna în pagină):**
- M6: tastatura română obișnuită a sistemului e cea de programator (literele pe AltGr); așteptarea mea era pentru cealaltă. Acum se probează amândouă.
- M7: unealta de probă face fiecare pagină să creadă că are tastatura, deci prima trecere nu dovedea nimic. Am oprit asta și am adăugat proba pe pagina goală (20 din 25).
- M8: întrebarea de la Ctrl + W venea, dar proba nu o asculta. M9: proba ținea două lucruri apăsate, nu trei cum credea. M13: un clic poate cădea cu un pixel alături.
- M11: la primele rulări p95 local era 186–209 ms: aceeași literă scrisă peste aceeași literă nu schimbă niciun pixel, deci nu vine niciun cadru. Cu litere care nu sunt deja pe ecran: 66 ms. Aceeași pricină face cifra „clic … ms” din antetul paginii prea mare după un clic care nu schimbă nimic.

**T0-d, din nou, cu pagina de acum:** la fel, cu o excepție știută de la T1: text derulat pe legătura lentă, mediana clicului 208 ms (D5 cerea ≤ 200); 13,3 cadre / s.
**Neprobat aici:** Firefox și Safari, Windows și Mac (AltGr și Meta se poartă altfel acolo), accentele compuse din două taste, un mouse sau o tastatură adevărate, OS-ul.

## T3, partea paginii (24 dec 2026) — SIMULARE în cloud
**Nu e tot T3:** etapa se închide când Adrian deschide un program și scrie un rând de pe telefonul lui. „Telefonul” de aici e Chromium care se dă drept telefon, cu degete și tastatură făcute de probă. Predicțiile: `../predictii/T3.md`.
**Ce e nou în pagină:** gesturile, mărirea cu două degete, butonul „Tastatură”, rândul de taste mari (Esc, Tab, Ctrl, Alt, săgeți, F1–F12…), așezarea culcată (tastele la dreapta imaginii).

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| P1 | o atingere, în 5 locuri: în picioare, culcat, mărit | 15 din 15 | DA |
| P2 | ținut apăsat = clic dreapta | 5 din 5; niciun clic în plus | DA |
| P3 | dublă atingere, al doilea deget la 12 pixeli alături | local 20 din 20; lentă + tremur 20 din 20 | DA |
| P4 | fereastră trasă: direct; după ținut apăsat, în imaginea mărită; cu un al doilea deget pus pe drum | abatere sub 1 pixel | DA |
| P5 | două degete împreună, 20 de feluri | 20 din 20 rotiță, suma cerută la fiecare; 0 măriri din greșeală | DA |
| P6 | mărit de 5 ori, plimbat, apropiat la loc | locul de sub degete: abatere 0,5 pixeli; niciun rând la OS | DA |
| P7 | tastatura telefonului: compunere, corectură, propunere, ă â î ș ț, ștergere, Enter | text identic | DA |
| P8 | butoanele mari | toate ≥ 48 pixeli înălțime; Ctrl + c și Alt + săgeată întregi; tastatura rămâne deschisă | DA |
| P9 | săgeata ținută 1,5 s | de 12 ori, apoi se oprește | DA |
| P10 | culcat; tastatura deschisă în 4 feluri | imaginea = 96 % din cea mai mare posibilă; butoanele și locul atins se văd | DA |
| P11 | doar privit | mărirea și plimbarea merg; nimic nu pleacă | DA |
| P12 | tras, apoi: legătura tăiată, „Doar vedere”, gestul luat de telefon, pagina ascunsă | 0 butoane rămase | DA |
| P13 | atingere → imagine; fereastră trasă | local 39 ms (p95 71), 14,8 cadre / s; lentă 115 ms (p95 144), 14,6; procesor de 4 ori mai încet, local 57 ms (p95 72), 14,9 | DA |
| P14 | OS-ul de dinainte; probele T0-d (`--scurt`), T1, T2 (amândouă), decodorul | toate trec | DA |

**Judecata, după regula scrisă înainte:** partea paginii din T3 e gata pentru proba Laboratorului și pentru un telefon adevărat.

**Ce n-a ieșit din prima:**
- **P1, P2 și P4 au picat la prima rulare: o greșeală în pagină.** Antetul trecea pe două rânduri când apăreau cifrele, iar imaginea sărea cu 11 pixeli sub deget. Acum antetul și bara de jos au mereu aceeași înălțime pe telefon.
- P5 trecea și fără nicio rotiță (sumele cerute se anulau între ele). Proba compară acum fiecare gest în parte.
- Proba probei: am stricat pagina în 7 feluri; 6 au fost prinse. A șaptea (nu mai ridică butonul când telefonul ia gestul) nu se vede, pentru că butonul e ridicat și în alt loc din pagină; rămâne neprobată tragerea începută chiar pe marginea imaginii.

**Neprobat aici:** un telefon adevărat; Safari de pe iPhone și Firefox; tastaturile adevărate de telefon (fiecare compune textul în felul ei); vibrația; `P10` cu tastatura care acoperă pagina e o imitație a semnalului dat de navigator.
**Știut:** în „Tot ecranul” nu sunt butoanele mari; în imaginea mărită, o tragere merge doar până la marginea a ce se vede; primii 10 pixeli ai unei plimbări se pierd (deosebesc plimbarea de atingere).
