# simulator — „OS-ul de probă” și proba paginii (T0-d)

**Ce e:** un program (Rust, fără dependențe) care joacă rolul OS-ului: sună releul, face salutul și criptarea de azi, apoi trimite prin `../PROTOCOL.md` un ecran făcut de program (`codec/examples/ecrane`), mișcat la fel la fiecare rulare. **Nu e OS-ul**: nimic de aici nu spune că telecomanda merge în OS.
**Drumul:** pagina `../pagina/telecomanda.html` (Chromium) ↔ releul Laboratorului (`laborator-tuf/releu/releu.py`, neschimbat) ↔ OS-ul de probă. Totul pe 127.0.0.1; cheia se face la rulare și se aruncă.

| Fișierul | Ce face |
|---|---|
| `src/main.rs` | sesiunea din partea OS-ului: salut, `CEC3` sau `CEC2` (`--vechi`), frâna, controlul cu parolă, rândurile de mouse / taste / text; o legătură lentă de probă (`--kib`, `--ms`); stricăciuni la cerere (`--pica`, `--ingheata`, `--pierde`, `--tremur`); de la T4 legătura lentă în ambele sensuri, `--repede`, `--plafon`, `--stie`, `--dosar`, `--copie`; de la T5 `--jurnal` (lista legărilor, cu `../legari`), `--semn`, `--opreste`; de la T1-b `--marimi`, `--ia-taste`; de la T6 `--placa` (o „antrenare” pe procesor, cu `../plafon`) |
| `src/antrenare.rs` | „antrenarea” de probă: un fir care face pași adevărați pe procesor și spune cât a ținut fiecare; un fișier îi spune când începe, cât e un pas și cât să-l strice, anume, fiecare cadru |
| `src/bin/ab.rs` | cât costă codorul și criptarea o astfel de antrenare, pe calculatorul pe care rulează (blocuri A / B, ca la C-198 2.4) |
| `src/dosar.rs` | dosarul și memoria de copiere ale OS-ului de probă, pentru `../schimb` |
| `src/scena.rs` | ecranul mișcat de program; de la T2 și ce fac mouse-ul și tastele: fereastra se trage, textul se derulează, literele apar |
| `src/cripto.rs` | criptarea din partea OS-ului, **doar pentru probă** (cea adevărată e în OS și nu se schimbă) |
| `src/bin/vectori.rs`, `proba-decodor.mjs` | același șir de cadre, bune și stricate, prin decodorul din Rust și prin cel din pagină |
| `releu_proba.py` | releul Laboratorului + pagina nouă, cu antetul de care are nevoie; `TELECOMANDA_PAGINA` = altă pagină în locul ei, stricată anume |
| `proba.py` | proba T0-d, în navigator |
| `proba_t2.py` | proba T2: mouse, rotiță, taste; și într-o fereastră adevărată de navigator, cu taste apăsate la nivelul sistemului |
| `proba_t3.py` | proba T3: telefonul imitat (degete, tastatura telefonului, ecran culcat) |
| `proba_t4.py` | proba T4: text copiat, fișiere, cadre după legătură |
| `proba_t5.py` | proba T5: pagina pusă ca aplicație, „doar privesc”, lista legărilor, semnul |
| `proba_t6.py` | proba T6: pagina cât lucrează placa |
| `proba_t1b.py` | proba T1-b: fila ascunsă, într-o fereastră adevărată de Chromium; textul lung; ecranul care își schimbă mărimea |
| `proba_t1c.py` | proba T1-c: fila ascunsă nu trimite nicio intrare; la întoarcere pagina o spune înainte (`repede`, `fisier`, `fereastra`); cere `--spune` în OS-ul de probă |
| `proba_t1d.py` | proba T1-d: fișierul început se termină și cu fila ascunsă, fără control; nimic nou nu pornește (cu limitele scurtate; `fereastra` = cele 10 minute adevărate) |
| `proba_t1e.py` | proba T1-e: fișierele rămase la rând pornesc doar când omul apasă |
| `src/rulare.rs`, `proba_t2c.py` | lista care „lucrează” (`--rulare`, `--raport-lista`, `--avertizare`, cu `../avertizare`) și proba T2-c: controlul cu avertizare, cu pagina așa cum se predă (`--doar taste` pentru o singură parte; `--poze <dosar>`) |
| `proba_t2e.py` | proba T2-e: avertizarea și fila ascunsă, împreună (`fereastra` = 6 minute adevărate) |
| `src/cod.rs`, `proba_cod.py` | codul de control e parcat (`../cod/README.md`): `--cod` joacă un OS care l-ar cere totuși, iar proba arată că pagina nu-l mai are (`--dinainte <pagina>` = și că se vede la fel ca înainte) |
| `proba_azi.py` | proba T2-b: un OS care știe mai puțin (`--taste-azi`, `--memorie`, `--refuza`) și mărirea comodă pe telefon |
| `proba_t5b.py` | proba T5-b: butoanele grele deoparte, modul scris mereu, trasul dincolo de margine, harta mică |
| `src/perechi.rs`, `src/bin/patrat.rs` | aparatele și împerecherea OS-ului de probă, cu `../imperechere` (`--impereche`, `--aparate`, `--tastatura`, `--lucru`, `--grabit`); unealta care dă probelor cheile și pătratul |
| `proba_imperechere.py`, `proba_patrat.py` | împerecherea cap la cap, cu pagina aprinsă doar aici; pătratul citit de un cititor străin |
| `src/capturi.rs`, `src/bin/capturi.rs`, `proba_t1f.py` | proba T1-f: capturile adevărate ale OS-ului (`rezultate/2026-12-28-infatisare/`), mișcate de program: prin codor și în pagină (`--scena kronos:DIR`, `intuneric:DIR`, `lumina:DIR`) |
| `proba_t1g.py` | proba T1-g: pagina cu OS-ul adevărat, pornit în QEMU (`--os` = un `cyber-universe` construit cu `tools/build.sh`) |
| `proba_t3b.py` | proba T3-b: telefonul imitat, cu același OS adevărat în QEMU (`--minute 11` = fila cu adevărat ascunsă) |
| `proba_t2g.py` | proba T2-g: rotița, touchpadul și două degete, cu același OS adevărat în QEMU (`--azi` = un OS fără `../predare/T2g-rotita.diff`) |
| `proba_t1h.py` | proba T1-h: o fereastră trasă, octeții pe cadru, cu același OS adevărat în QEMU (`--mare` = 1920 × 1080, `--mutare` = un OS cu `../predare/T1h-mutare.diff`) |
| `proba_t1i.py` | proba T1-i: o fereastră trasă peste text care curge (`--scena trasa`), copia cerută din mers (`--dinainte` = un OS de probă cu codorul vechi) |
| `proba_t1.py` | proba T1, partea paginii: reluarea, potrivirea la ecran, clicul la pixel |

**Cum se rulează** (cere `cargo`, `node`, Python cu `playwright` și Chromium):
```
cargo test --release                                             # criptarea, pe exemplele standardelor și ale paginii de azi
cargo run --release --bin vectori -- /tmp/v.bin && node proba-decodor.mjs /tmp/v.bin
cargo build --release && python3 proba.py                        # ~5 minute; „proba: OK”
python3 proba_t1.py                                              # ~2 minute
python3 proba_t2.py fara-ecran                                   # ~1 minut
python3 proba_t3.py                                              # ~3 minute; --doar <parte> pentru una singură
python3 proba_t4.py                                              # ~4 minute; la fel
python3 proba_t6.py                                              # ~6 minute
python3 proba_azi.py                                             # ~1 minut
python3 proba_t5b.py                                             # ~1 minut
python3 proba_t1b.py                                             # ~2 minute
python3 proba_t1d.py                                             # ~6 minute; --doar q3 pentru una singură
python3 proba_t1e.py                                             # ~6 minute; --doar r5 pentru una singură; --poze <dosar>
python3 proba_imperechere.py                                     # ~2 minute
python3 proba_t2c.py                                             # ~4 minute
python3 proba_t2e.py                                             # ~4 minute; --doar s2 pentru una singură; --poze <dosar>
python3 proba_cod.py                                             # câteva secunde
python3 proba_t1f.py                                             # ~1 minut; cere și pillow; --dinainte <pagina>, --poze <dosar>
python3 proba_t1g.py --os DIR                                    # ~3 minute; cere și QEMU, OVMF, mtools; --doar "o3 o7", --poze <dosar>
python3 proba_t3b.py --os DIR                                    # ~2 minute; la fel; --doar "f3 f8"
xvfb-run -a python3 proba_t3b.py --os DIR --minute 11            # ~12 minute
python3 proba_t2g.py --os DIR                                    # ~2 minute; la fel; --azi, --doar calculator, --poze <dosar>
python3 proba_t1h.py --os DIR                                    # ~1 minut; la fel; --mare, --mutare, --poze <dosar>
python3 proba_t1i.py                                             # ~1 minut; --dinainte <program>, --poze <dosar>
pip install zxing-cpp numpy pillow && python3 proba_patrat.py    # câteva secunde; și proba dinainte îl cere
./target/release/ab                                              # ~30 de secunde, cu calculatorul liber
xvfb-run -a -s "-screen 0 1280x1024x24" python3 proba_t5.py     # ~2 minute; cere Xvfb și Chromium-ul întreg
xvfb-run -a python3 proba_t1b.py fundal --minute 8              # 8 minute; și 11; și fundal-fisiere --minute 13
xvfb-run -a python3 proba_t1d.py fereastra                       # ~15 minute
xvfb-run -a python3 proba_t2e.py fereastra                       # ~7 minute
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

## T4, partea paginii (24 dec 2026) — SIMULARE în cloud
**Nu e tot T4:** etapa se închide după proba fiecărei bucăți în QEMU. Predicțiile: `../predictii/T4.md`. Legătura „lentă” (320 KiB / s, 40 ms pe sens) e de acum lentă în ambele sensuri; „foarte lentă” = 100 KiB / s, 80 ms.
**Ce e nou în pagină:** Ctrl + C și Ctrl + V trec între calculatorul din față și OS; patru butoane pentru text (și pentru telefon); „Trimite fișiere”, „Fișiere din OS”, fișiere trase cu mouse-ul pe pagină; cadre mai mici când legătura se aglomerează.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| C1 | Ctrl + C în OS → copiat aici, 10 texte (diacritice, rânduri, emoji, 200 KB) | 10 din 10 identice; mediana local 10 ms, lentă 171 ms | DA |
| C2 | Ctrl + V → lipit în OS, cu litere tastate imediat după | 10 din 10 identice; literele vin după, de fiecare dată | DA |
| C3 | cine a copiat ultimul câștigă | 4 din 4 | DA |
| C4 | navigatorul nu lasă pagina să copieze singură | textul rămâne în câmp, butonul îl copiază | DA |
| C5 | 5 fișiere trimise, 0 octeți – 20 MB; nume nepermise; același nume | identice (SHA-256); al doilea devine „(2)” | DA |
| C6 | aceleași, luate | identice (SHA-256) | DA |
| C7 | fără control; oprit la mijloc în 4 feluri | oprit, pagina spune de ce; 0 fișiere începute rămase | DA |
| C8 | 1 milion de rânduri stricate prin `schimb/` | nicio cădere, niciun nume cu cale, nimic pierdut pe drum | DA |
| C9 | fișier pe drum + fereastră trasă, lentă | spre OS: urma clicului 212 ms (p95 300), 12,4 cadre / s, fișierul 239 KiB / s; din OS: 213 ms (p95 334), 12,6, 301 KiB / s | DA |
| C10 | poze noi una după alta, lentă | 10,3–11,3 cadre / s; urma clicului: mediana 246–261 ms, p95 325–391 ms (3 rulări) | DA |
| C11 | la fel, foarte lentă | **6,4–6,5 cadre / s** (cerut 7); mediana 404–431 ms | **NU** |
| C12 | legătura se face rapidă | cadre întregi din nou după cel mult 1 s | DA |
| C13 | plafonul OS-ului, legătura bună | cadrele rămân întregi | DA |
| C14 | OS-ul de dinainte; probele T0-d (`--scurt`), T1, T2 (amândouă), T3, decodorul | toate trec | DA |

**Judecata, după regula scrisă înainte:** partea paginii din T4 e gata pentru proba Laboratorului. **Poze cu pierderi nu intră în versiunea 1** (C10 = DA).

**De unde vine câștigul la C10**, aceeași scenă, câte o bucată scoasă:
| | cadre / s | urma clicului, mediana | cifra „clic” din pagină |
|---|---|---|---|
| fără nimic nou | 4,8 | 913 ms | 511 ms |
| doar cadre mai mici | 11,3 | 612 ms | 221 ms |
| doar bucățile de lângă mouse întâi | 4,8 | 544 ms | 524 ms |
| amândouă | 10,3–11,3 | 246–261 ms | 213–241 ms |

**Ce am aflat pe drum:**
- **Cifra „clic” de până acum era prea bună la poze.** Ea spune când a venit un cadru care știe de clic, nu când se vede urma lui: 511 ms față de 913 ms. Unde bugetul nu taie cadrul (mouse, scris, ferestre), cadrul are și urma, deci cifrele de la T0-d – T3 pentru scenele obișnuite rămân bune; rândul „poze” de la T0-d (522 ms) e prea optimist.
- La prima rulare C10 și C9 au picat (8,7 și 7,6 cadre / s): pagina lăsa un mesaj să stea la rând 100 ms. Am coborât la 60 ms și cer bucățile de fișier mai des, puține o dată.
- Două greșeli erau în probă, nu în pagină: OS-ul de probă muta singur mouse-ul între mișcare și apăsare, iar un clic cădea înainte ca imaginea să-și ia locul înapoi după închiderea panoului.
- Proba probei: am stricat pagina și OS-ul de probă în 6 feluri; toate au fost prinse.

**Neprobat aici:** Firefox și Safari (acolo copierea fără clic e refuzată des: cazul C4), un telefon adevărat, un disc plin sau încet, OS-ul.
**Știut:** un fișier oprit la mijloc se ia de la capăt („Din nou”), nu de unde a rămas; cel mult 64 MB, pentru că pagina îl ține în memorie; dosarele nu se trimit, doar fișiere.

## T5, partea paginii (24 dec 2026) — SIMULARE în cloud
**Nu e tot T5:** etapa se închide când Adrian o folosește o zi fără terminal; semnul și jurnalul adevărate le face OS-ul. Predicțiile: `../predictii/T5.md`.
**Ce e nou în pagină:** pictograma și punerea ca aplicație, legarea singură de acolo, „doar privesc” întreg, „Legările”, oprirea de la calculator, cele trei observații ale Laboratorului.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| F1 | descrierea aplicației, din pagină, sub antetul de siguranță | 0 piedici; fără ea, Chromium o spune | DA |
| F2 | pictograma, 180, 192 și 512 pixeli | desenul la cel mult 35 % din latură față de mijloc (limita 40 %) | DA |
| F3 | pusă ca aplicație în Chromium, pornită de acolo | fereastra ei: 32 de pixeli în jurul paginii, în navigator 87 | DA |
| F4 | deschisă de pe pictogramă, cu cheia ținută minte | prima imagine în 134–180 ms (local), nicio apăsare; „Închide” rămâne închis; fără cheie, o cere | DA |
| F5 | „doar privesc”: toate butoanele, și cele ascunse, taste, mouse, degete, text, lipire, fișier; OS nou și de dinainte | 0 rânduri în afara celor de privit, în toate 4; fără bifă, aceleași gesturi trimit 12 feluri de rânduri | DA |
| F6 | ținut minte, scris în antet; ieșirea | o apăsare, 1,0–1,1 s, apoi controlul se poate cere | DA |
| F7 | lista după 6 legări și 3 chei greșite | toate, în ordine, la ≤ 2 s; numele rămâne text | DA |
| F8 | `legari/`: 1 milion de rânduri stricate; fișierul tăiat la fiecare octet | nicio cădere, mărimea mărginită, 8 / 8 | DA |
| F9 | oprit de la calculator / legătura tăiată | nu mai sună / se leagă singură | DA |
| F10 | semnul OS-ului de probă | la control și înapoi: 0,03–0,10 s; apare odată cu prima imagine | DA |
| F11 | observațiile Laboratorului | reparate | DA |
| F12 | telefonul imitat, 3 mărimi, și ca aplicație | totul încape, butoane ≥ 44 pixeli | DA |
| F13 | probele T0-d (`--scurt`), T1, T2 (amândouă), T3, T4, decodorul; OS-ul de dinainte | trec; C11 rămâne NU (6,4 cadre / s), ca la T4 | DA |

**Judecata, după regula scrisă înainte:** partea paginii din T5 e gata pentru proba Laboratorului.

**Ce n-a ieșit din prima (toate în probă, niciuna în pagină):** F3 a dat NU de două ori: Chromium, pus să instaleze prin protocolul lui de depanare, deschide pagina ca filă până i se cere fereastră, iar mărimea ferestrei era una imitată. F7 aștepta 7 legări, erau 6. F12 imita greșit „aplicația”. În `legari/` au fost două greșeli adevărate, reparate înainte de predare: rândul scris după o pană se lipea de jumătatea rămasă (găsită la recitire); apoi jumătatea părea un rând întreg (găsită de proba cu fișierul tăiat).
**Proba probei:** am stricat pagina în 9 feluri; toate au fost prinse.
**O probă veche schimbată:** `proba.py` apăsa „Cere control” în „doar privesc”; butonul nu mai e acolo. Că OS-ul de probă refuză controlul și atunci se probează acum în F5, cu o pagină căreia i s-a scos paza.

**Neprobat aici:** un telefon adevărat; Safari și Firefox; dialogul navigatorului de la „Pune pictograma” (proba instalează prin protocolul de depanare); dispariția semnului e citită din jurnalul OS-ului de probă, nu de pe un ecran; ecranul care nu se stinge e probat doar cu un înlocuitor.
**Știut:** aplicația întreagă cere o adresă `https`; de la una `http` simplă telefonul pune cel mult o scurtătură. Când releul nu răspunde, aplicația deschisă arată pagina de eroare a navigatorului: un ecran propriu ar cere un al doilea fișier.

## T6, partea noastră (24 dec 2026) — SIMULARE în cloud
**Nu e tot T6:** cât costă telecomanda antrenarea adevărată spune doar proba centrului, pe workstation (`../predare/T6-centru.md`). Aici nu e nicio placă. Predicțiile: `../predictii/T6.md`.
**Ce e nou:** biblioteca `../plafon/`; în pagină: „placa lucrează, cel mult 10” în antet, mesajul de peste imagine când ecranul e oprit sau se măsoară, „O poză acum” cu ora pozei.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| G1 | 20 de nopți inventate, fără pagubă | 0 coborâri; pauzele cel mult 1,4 % din timp | DA |
| G2 | pagubă de 3 %, 10 %, 50 % | prima coborâre după cel mult 160 de pași; antrenarea pierde cel mult 0,48 % | DA |
| G3 | pagubă întreagă de 0,5 % / 2 % | coboară 0 din 10 / 10 din 10 | DA |
| G4 | 402 salturi de viteză ale antrenării însăși | 0 coborâri greșite | DA |
| G5 | zgomot mare, 20 de nopți | 1 noapte cu o coborâre greșită | DA, la limită |
| G6 | 1 milion de chemări la întâmplare | nicio cădere, niciodată peste treaptă | DA |
| G7 | în pagină: începe, lucrează, se termină | aflat în 0,03–0,07 s; 10,0 cadre / s cât lucrează, 15,0 înainte și după; clic, 2 rulări: mediana 54 și 69 ms, p95 100 și 652 ms (la a doua, clicuri căzute, cred, într-o pauză de măsurat) | DA |
| G8 | în pagină, cu pagubă făcută anume | 10 → 5 → 2 → oprit în ~50 s; „O poză acum” în 0,16–0,20 s, copia identică; imaginea oprită e stinsă sau are ora ei; la sfârșit ecranul merge singur | DA |
| G9 | blocuri A / B pe acest calculator | B / A = 994, 995, 997 ‰; fără limită de octeți, tot ecranul: 1 008 ‰ | DA pe hârtie, **dar nu dovedește nimic**: blocurile fără ecran diferă între ele cu până la 7 %, mult peste prag |
| G10 | un OS fără `placa`; probele T0-d (`--scurt`), T1–T5, decodorul | trec toate; C11 rămâne NU (6,4 cadre / s), ca la T4. Întâi F5 a picat: vezi mai jos | DA, după o reparație |

**Judecata, după regula scrisă înainte:** partea noastră din T6 e gata de predat.

**Ce n-a ieșit din prima:**
- Prima formă a regulii compara pașii cu cadru cu cei dintre două cadre. O pagubă care ține și între cadre ar fi scăpat. Acum un pas e „liniștit” abia la 200 ms după ultimul cadru, iar o probă în plus (3 % și între cadre) o păzește.
- Tot atunci, pașii de dinainte să se lege cineva intrau în socoteală și micșorau paguba primului bloc. Reparat.
- O probă număra greșit cadrele imediat după o coborâre de treaptă; greșeala era în probă.
- F5 (proba de la T5) a găsit că pagina trimitea `poza` și unui OS care nu știe de ea, dacă butonul ascuns era apăsat de program. Reparat: `poza` pleacă doar cât ecranul e oprit. După acest rând s-au rulat din nou T5 și T6 întregi; T0-d – T4 și decodorul sunt de dinaintea lui.

**Proba probei:** am stricat pagina în 4 feluri și OS-ul de probă într-unul (nu-l mai întreabă pe `plafon/`); toate au fost prinse.

**Neprobat aici:** placa, antrenarea adevărată, zgomotul ei peste o noapte (al nostru e luat din 11 pași scriși într-un raport), un telefon adevărat.
**Știut:** legat din nou cât ecranul e oprit, prima poză poate veni după până la 10 s; până atunci imaginea e neagră. O pauză de măsurat ține 25 de pași: ~2 s la pași de 70 ms, ~7 s la pași de 271 ms.

## T2-b, ce a scos proba de pe workstation și codul OS-ului (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/imperechere.md`.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| I1 | codul de împerechere, 10 000 de treceri HMAC în Chromium | 100 ms; cu procesorul încetinit de 4 ori: 418 ms (mediane din 7) | DA |
| Z1 | taste pe care OS-ul nu le știe | spuse o dată fiecare, în cel mult 16 ms; doar butoanele lor stinse; tastele știute merg toate | DA |
| Z2 | rotița și clicul dreapta fără sprijin în OS | spuse o dată; clicul din stânga merge | DA |
| Z3 | text de 64 KiB și 64 KiB + 1 | primul identic; al doilea refuzat, nimic tăiat, nimic lipit; a doua oară pagina nici nu-l mai trimite | DA |
| Z4 | „Citeț” pe telefonul imitat | un rând de 16 pixeli are 11,2; se plimbă cu degetul | DA |
| Z5 | doar vedere: două atingeri | mărește acolo, abatere 0,4 pixeli; cu control rămâne dublu clic | DA |
| Z6 | control refuzat | motivul peste imagine, urma în antet; privitul merge mai departe | DA |
| Z7 | `schimb/` 8 / 8; T0-d (`--scurt`), T1, T2 (amândouă), T3–T6, decodorul | trec; C11 rămâne NU (6,5 cadre / s), știut | DA |

**Ce n-a ieșit din prima:** „Pe lățime” rămânea în șirul de mărimi și când nu schimba nimic (reparat); așteptarea tastelor din Z1 era scrisă greșit în probă; proba citea uneori raportul OS-ului de probă înainte să fie scris până la capăt (reparat în `proba.py`).
**După probele T0-d – T6** pagina s-a mai schimbat într-un singur loc (motivul refuzului nu se mai scrie de două ori în jurnal); după aceea s-au rulat din nou T2-b, T2 în fereastră adevărată și decodorul.
**Proba probei:** pagina stricată în 6 feluri; niciunul n-a trecut.

## C11, încă o încercare (24 dec 2026) — SIMULARE: rămâne NU
Predicția: `../predictii/C11.md`. **Codorul rămâne neschimbat.** Încercat pe o copie: o placă mai mare decât bugetul se taie în felii. Câte 3 rulări, 100 KiB / s, 80 ms pe sens, poze una după alta:
| | cadre / s | urma clicului, mediana | octeți |
|---|---|---|---|
| codorul de azi | 6,3 – 6,5 | 397 – 402 ms | 78 – 81 KiB / s |
| cu plăci tăiate | 6,3 – 6,7 | 376 – 404 ms | 77 – 81 KiB / s |

K1 = NU (cerut 7), deci schimbarea nu intră. K3 și K4 = DA. K2: octeții aproape la fel. K5: probele codorului trec; decodorul din pagină nu s-a mai rulat pe copie, fiindcă K1 hotărâse deja.
**De ce greșea socoteala mea:** nu placa ține numărul de cadre jos, ci drumul. OS-ul ține cel mult 2 cadre neconfirmate, iar un dus-întors are 160 ms; pagina alege singură cadre de 10–12 KB, nu de 8. Și cu o coadă de două ori mai scurtă (30 ms în loc de 60, câte 2 rulări, doar de curiozitate) ies 6,7–7,2 cu plăci tăiate și 6,5–6,7 fără.
**Ce ar mai fi:** 3 cadre neconfirmate pe legături cu drum lung; e un număr fix al protocolului, deci hotărârea e a centrului. Părerea mea: nu merită; e vorba doar de poze schimbate fără oprire pe o legătură de 3 ori mai slabă decât cea măsurată pe TUF.

## T5-b: modul scris mereu, butoanele grele deoparte (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T5b.md`. Mărirea cu două degete și plimbarea erau deja (P6, Z4, Z5); aici e ce le lipsea.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| N1 | „Oprește antrenarea” și „Repornește” | într-un sertar închis, la capătul panoului; 28 de pixeli între ele și până la orice alt buton, 36 până la bară; 181–188 de atingeri la întâmplare pe restul panoului, cu 5 feluri de zaruri: niciun cod cerut | DA, după o reparație |
| N2 | ce mod e | în cuvinte și în „Tot ecranul”: „doar privești”, „doar vedere”, „ai controlul”, „fără legătură”; o atingere sau o literă fără control spune de ce nu se întâmplă nimic; două atingeri măresc, fără vorbă | DA |
| N3 | fereastră trasă dincolo de marginea imaginii mărite | dusă 914 de pixeli când se vedeau 384; abatere 0,5–0,7 pixeli ai OS-ului; nimic ținut | DA |
| N4 | harta mică | partea văzută exactă (0,0 pixeli); dispare singură; atingerea trece prin ea | DA |
| N5 | legătura tăiată cu ecranul mărit | același loc, 0,00 pixeli | DA |
| V | T0-d (`--scurt`), T1–T6, T2-b, decodorul | trec; C11 rămâne NU (6,1 cadre / s), știut | DA |

**Ce n-a ieșit din prima:** N1 a picat: navigatorul duce o atingere de lângă un buton pe butonul acela, iar sertarul rămas deschis era atunci la îndemână. Acum orice atingere în altă parte îl închide. „N-ai controlul” rămânea pe imagine și după ce controlul venea (reparat). La N3 și N1 au fost și trei greșeli ale probei (fereastra de probă nu coboară sub ecran; proba atingea chiar sertarul).
**Proba probei:** pagina stricată în 6 feluri; 5 prinse. A șasea (fereastra nu mai merge cât degetul stă la margine) scăpa: proba numără acum și mutările de atunci, și o prinde.

## Împerecherea, oprită (24 dec 2026) — SIMULARE în cloud
**În pagina predată e stinsă** (`IMPERECHERE = false`); proba o aprinde pe o copie. Hotărârea e a lui Adrian (`../IMPERECHERE.md` §6).
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| B1 | pătratul de scanat, citit de un cititor străin | drepte 300 din 300 (1–180 de octeți, toate mărimile 21–53); strâmbe, neclare și cu zgomot 120 din 120; cu o pată de 5 % 120 din 120. O adresă de 55–109 semne: 33–45 de pătrățele | DA |
| B2 | cheile și cele 4 cifre | Rust = pagina = Python; 0 diferențe în 220 de cazuri (Python doar pentru cheia din cod) | DA |
| B3 | de la codul scanat la imagine, fără timpul omului | 1,5–1,6 s; apoi cu cheia lui, și după reîncărcare; cheia veche merge mai departe | DA |
| B4 | codul moare | la 5 minute, la 3 greșeli, la Esc, la prima folosire, la legătura căzută; pagina spune de ce | DA |
| B5 | sesiunea de împerechere | niciun cadru; un singur rând plecat; nimic ținut minte înainte de Enter | DA |
| B6 | lista aparatelor | 1 milion de rânduri stricate, fișierul tăiat la fiecare octet: nicio cădere, niciun drept în plus | DA |
| B7 | regula controlului | toate cele 180 de stări, ca în tabel; cu placa ocupată, niciodată. Cap la cap: 6 refuzuri cu motivul lor; încheiat singur la 60 s când vine lucru și la 5 minute fără nicio tastă | DA |
| B8 | oprită | nimic în pagină, niciun rând nou | DA |
| B9 | codul din pătrat | scos din adresă și din istoric; nici codul, nici cheia la releu | DA |

**Judecata, după regula scrisă înainte:** e gata de legat. **Neprobat aici:** un iPhone adevărat (camera, pictograma, copiatul codului), monitorul și tastatura OS-ului, strâmbătura unei fotografii adevărate (cea din B1 e făcută de program).
**Proba probei:** pagina stricată în 5 feluri, biblioteca în 9: 13 prinse. Una scăpa (un număr scris „01” în fișier trecea drept 1; nu schimba niciun drept): proba o cere acum.
**Știut:** dacă aplicația se redeschide în mai puțin de ~0,5 s după închidere, OS-ul de probă încă nu așteaptă la releu și prima încercare dă „releul nu răspunde”; a doua merge.

## T1-b: fila ascunsă, textul lung, ecranul care își schimbă mărimea (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T1b.md`. Pornite de la observațiile reviziei OS-ului (`echipa-25/e25-revizie-os/LEGARI-CITITE.md`, TC-1 și IN-1).
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| H1 | pagina de dinainte, ascunsă în spatele altei file | sesiunea și controlul pierdute la **81 s** (două rulări la fel); navigatorul trezește fila o dată la 60 s | predicția a greșit: spunea ~5 minute |
| H7 | pagina nouă, ascunsă 8 minute | aceeași sesiune, controlul rămâne, imaginea imediat, copia identică | DA |
| H8 | ascunsă 11 minute | închisă de pagină la 600 s, curat (`gata`) | DA |
| H2 | întoarcerea după ce s-a închis | imaginea nouă în 0,2–0,3 s, copia identică; pagina spune mare că s-a încheiat controlul și de ce; nu-l reia singură | DA |
| H3 | un fișier de 30 MB în fiecare sens, cu fila ascunsă, 100 KiB / s | întregi amândouă, 402 s și 430 s. Pagina de dinainte: 40 MB spre OS întregi, în 536 s; celălalt sens nu se terminase la 9 minute | DA |
| H9 | releul fără `worker-src blob:` | ca înainte: pierdută la 81 s, apoi ca la H2; textul și mărimea merg la fel | DA |
| H4 | 3 000 de semne într-un program care nu mai ia taste | înainte: 2 763 de semne, cu găuri, iar Enter-ul de după trecea. Acum: primele 760, fără găuri, fără Enter; pagina scrie „au intrat primele 600, cel mult 800 din 3000 de semne” | DA |
| H5 | același text, într-un program care ia tot | întreg, în ordine: 0,15 s local, 1,3 s pe legătura lentă (înainte: sub 0,1 s) | DA |
| H6 | 1920 × 1080 → 1280 × 720 → 2560 × 1440 în aceeași sesiune | copia identică; 60 de clicuri din 60 la pixelul cerut | DA, după o reparație |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T5-b, împerecherea, decodorul | trec; C11 rămâne NU (6,4 cadre / s), știut | DA |

**Ce n-a ieșit din prima:** H6 a scos la iveală o greșeală veche a paginii. Într-o fereastră îngustă (390 de pixeli), cu imaginea mărită, primul clic cădea la ~20 de pixeli alături: clicul schimba vorbele din antet, antetul scădea cu un rând și muta imaginea sub mouse. Cât e legată, pagina ține acum antetul pe un singur rând. Tot la proba dintâi, proba număra greșit și cele trei taste apăsate după text.
**Proba probei:** pagina stricată în 6 feluri; toate prinse.
**Neprobat aici:** iPhone-ul (Safari oprește de tot o filă ascunsă; acolo rămâne reluarea de la L4), Firefox, un OS adevărat.

## T1-c: fila ascunsă nu trimite nicio intrare (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T1c.md`. Cele două condiții ale centrului din `../COADA.md` (24 dec, 13:32). Judecata se face la OS-ul de probă: el scrie fiecare rând primit, iar proba caută ce vine după `sus`.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| J1 | pagina de dinainte, cu ceva în curs la ascundere | textul de 3 000 de semne s-a scris **până la capăt** cu fila ascunsă (15 rânduri în fereastra adevărată), lipirea la fel; tastele și butonul ținute se ridicau deja | cum am prezis |
| J2 | pagina nouă, fereastră adevărată și imitată: taste, buton de mouse, text, lipire | după `sus`, **0 rânduri** de intrare; textul doar începutul, fără găuri; lipirea nu s-a făcut; nimic ținut | DA |
| J3 | telefon imitat: tras, buton mare ținut, două degete, cuvânt neterminat; lipire prinsă în aceeași clipă; peste ele taste, clicuri și butoane apăsate de un program | 0 rânduri | DA |
| J4 | OS-ul de dinainte | 0 rânduri; aceleași apăsări, la vedere, trimit zeci | DA |
| J5 | întoarcerea, cu taste apăsate la fiecare 5 ms | vorba cu durata, la ± 1 s; prima tastă ajunsă în OS e mereu de după desenarea ei; poarta se deschide la 9–26 ms, în fereastra adevărată la 67–74 ms | DA |
| J6 | clic, tras, taste, atingere după întoarcere | la pixelul cerut | DA |
| J7 | 8 minute / 11 minute adevărate | aceeași sesiune, imaginea în 26 ms / închisă la 600 s, iar pagina spune „a stat ascunsă 11 min, iar controlul s-a încheiat” | DA |
| J8 | un fișier încă în drum la limită (limita scurtată la 60 s, doar în probă) | închisă la 60 s; lista: „oprit: pagina a stat ascunsă prea mult”; „Din nou” îl trimite întreg | DA, după o reparație |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b (și H3, 13 minute), T5-b, T2-b, împerecherea, decodorul | trec; C11 rămâne NU (6,4 cadre / s), știut | DA |

**Ce n-a ieșit din prima:** la ascundere, un al doilea text copiat, care aștepta la rând, pornea exact când era oprit primul (găsit de J4; reparat). Lista fișierelor spunea „legătura a căzut” în loc de motivul adevărat (J8; reparat). Alte cinci NU-uri au fost ale probei, nu ale paginii: literele trimise la întoarcere confundate cu cele de dinainte, un total greșit, focusul rămas pe un buton, al doilea `sus` pe care îl aduce fereastra adevărată (unul când pierde tastele, unul când e ascunsă), lista citită prea devreme.
**Schimbat față de T1-b:** la 10 minute se închide și dacă merge un fișier. Cele de sub 10 minute ajung ca înainte (30 MB în fiecare sens, 402 s și 428 s).
**Proba probei:** pagina stricată în 5 feluri (fără poartă, poarta deschisă prea devreme, fără vorbă, coada păstrată, fără `sus`); toate prinse.
**Neprobat aici:** iPhone-ul (acolo fila ascunsă e oprită de tot; `sus` pleacă înainte, dar numai telefonul adevărat o poate arăta), un OS adevărat.

## T1-d: fișierul pornit se termină și cu fila ascunsă (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T1d.md`. Hotărârea centrului din `../COADA.md` (24 dec, 14:40). Q1–Q6 cu limitele scurtate pe o copie a paginii (20 s sau 30 s, și 50 s); Q7 cu cele 10 minute adevărate.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| Q1 | câte un fișier în fiecare sens, mai lung decât prima limită | controlul încheiat la 20,2 s; amândouă întregi la 35 s; sesiunea închisă în aceeași secundă; niciun rând de intrare | DA |
| Q2 | întoarcerea cu fișierul în drum | „„lung.bin” e încă în drum (36 %)”; merge mai departe la vedere și după ce se cere din nou controlul; cât n-a fost control, în OS nu s-a întâmplat nimic | DA |
| Q3 | mai multe fișiere alese deodată | ascunsă, al doilea nu pornește; la întoarcere pornesc singure; după limită apar ca nepornite, iar „Din nou” le trimite | DA |
| Q4 | a doua limită | închisă la 50,0 s, nimic rămas în dosar, pagina spune de ce | DA |
| Q5 | un OS fără `termina` | la prima limită se închide tot, ca la J8; rândul nou nu pleacă | DA |
| Q6 | omul apasă „Doar vedere”; OS-ul ia singur controlul; placa primește de lucru după `vedere termina` | fișierul oprit în amândouă părțile, nimic rămas în dosar | DA, după o reparație |
| Q7 | fereastră adevărată, 48 MB și 45 MB, 80 KiB / s | controlul încheiat la 600 s; fișierele întregi la 792 s și 809 s; sesiunea închisă la 810 s; copia identică la întoarcere | DA |
| Q8 | `schimb/`: 1 milion de rânduri după `vedere termina` | nimic nou început, textele oprite, nicio cădere (10 / 10 probe) | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b (și 8, 11 și 13 minute), T1-c, T2-b, T5-b, împerecherea, decodorul | trec; C11 rămâne NU (6,5 cadre / s), știut. J8 cere acum un OS fără `termina` și caută vorba nouă a paginii | DA |

**Ce n-a ieșit din prima:** în prima formă, dacă placa primea de lucru după `vedere termina`, fișierul mergea mai departe în timpul lucrului (Q6). Regula de azi îl oprește, deci acum îl oprește și aici. Restul NU-urilor au fost ale probei: ordinea în care navigatorul citește mai multe fișiere, un clic fără control care pleacă (ca înainte) și e refuzat de OS, o limită scurtată sub cele 25 s de la care pagina socotește că „a stat ascunsă”.
**Proba probei:** pagina stricată în 6 feluri (fără poartă la rând, fără `vedere termina`, fără a doua limită, fără vorba despre fișiere, `CONTROL OPRIT` neascultat, `termina` neîntrebat); toate prinse.
**Schimbat pe drum:** vorbele lungi de peste imagine stau mai mult de 6 s; pagina întreabă înainte să se închidă și când merge un fișier, nu doar când e control.
**Neprobat aici:** cele 60 de minute cu cifra lor adevărată, iPhone-ul, un OS adevărat.

## T1-e: fișierele rămase la rând pornesc doar la un semn al omului (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T1e.md`. Răspunsul centrului din `../COADA.md` (24 dec, 16:45). Trei fișiere de 500 KB, legătură de 100 KiB / s.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| R1 | trei fișiere alese deodată, fila ascunsă 8 s, întoarcere | ajunge doar primul; pagina spune „2 fișiere au rămas la rând”; 10 s fără nicio apăsare: 0 rânduri `pune` | DA |
| R2 | „Pornește” | amândouă întregi, rândul dispare | DA |
| R3 | „Renunță” | nu pleacă nimic; „Din nou” îl trimite doar pe cel apăsat | DA |
| R4 | primul încă în drum la întoarcere | se termină; la capătul lui al doilea tot nu pornește | DA |
| R5 | un fișier nou, ales după întoarcere sau dintr-o listă care a ascuns pagina | pornește singur; cele ținute stau pe loc | DA |
| R6 | două fișiere luate din OS | la fel ca la trimise | DA |
| R7 | ascunsă a doua oară; plecat și întors repede; legătura tăiată; prima limită trecută | același număr, nimic pornit; după tăiere și după limită rândul dispare, iar după limită „Din nou” trimite fișierul | DA |
| R8 | telefon în picioare și culcat, calculator, tot ecranul | întreg pe ecran, butoane de 44 pixeli, sub vorba de sus; apăsarea nu trimite nicio intrare, apoi tastele merg iar în OS | DA, după două reparații |
| R9 | fila ascunsă cât navigatorul încă citește fișierul | nici acesta nu pornește singur | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b, T1-c (și în fereastră), T1-d (și cele 10 minute adevărate), T2-b, T5-b, împerecherea, decodorul | trec; C11 rămâne NU (6,3 cadre / s), știut. Probele lungi din T1-b (8, 11 și 13 minute) nu s-au rulat din nou | DA |

**Ce n-a ieșit din prima:** R8 a scos la iveală o greșeală veche a paginii: pe telefonul culcat, cu control, „Tot ecranul” acoperea imaginea cu tastele (aceeași purtare și pe pagina dinainte). Reparată; proba o cere acum. A doua: rândul nou, în aceeași așezare, ieșea din ecran. Alte NU-uri au fost ale probei: căuta rândul într-o cutie de înălțime zero și credea alt nume pentru rândul unei taste.
**Proba probei:** pagina stricată în 7 feluri (fără poartă la rând, fără ținut la ascundere, fără rândul cu butoane, „Renunță” care pornește, citirea lentă neținută, ținut și ce e ales după, tastele peste imagine); toate prinse.
**Neprobat aici:** telefonul adevărat, mai ales lista din care se alege fișierul; un OS adevărat.

## T2-c: controlul cât lucrează placa, cu avertizare, oprit (24 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T2c.md`; propunerea: `../CONTROL-CU-AVERTIZARE.md`. Pagina e aprinsă doar în probă. Lista care „lucrează” e un fișier scris de probă: nu rulează nimic adevărat, deci **aici nu se vede ce pățește o antrenare**.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| W1 | biblioteca, un milion de lucruri în orice ordine | 0 rânduri făcute fără „știu” pentru chiar rândul care rulează, 0 Esc / Ctrl + C fără „da”; peste 10 000 de rânduri făcute cu placa ocupată | DA |
| W2 | oprită în pagină, în OS, în amândouă | refuzat, ca azi; nicio fereastră, niciun rând nou, nimic în raport | DA |
| W3 | avertizarea pe telefon (390 × 844, 360 × 640, culcat 844 × 390) și pe calculator | totul deodată, fără derulare; butoane de 52 pixeli; antetul roșu se citește întreg | DA, după o reparație |
| W4 | 200 de atingeri scurte, 20 de apăsări de 1 s; una mai lungă de 1,5 s; Enter din reflex | 0; una; renunț | DA |
| W5 | Esc și Ctrl + C: tastatură, butoane, tastatura telefonului | o dată, după „da”; niciodată cu „Renunț” sau fără răspuns (închis la 30 s); ce se scrie peste întrebare nu ajunge | DA |
| W6 | comanda de oprire scrisă în Terminal, „Oprește antrenarea” | la fel; `reporneste`: refuzat | DA |
| W7 | doar mișcări de mouse | anunțat la 271 s, încheiat la 300 s (ceasul grăbit de 20 de ori); cu câte o tastă la 200 s, controlul ține | DA |
| W8 | alt rând al listei, cu un buton al mouse-ului ținut | butonul s-a ridicat, nimic nu trece până la un nou „știu”; fără răspuns, 60 s; placa liberă: nu mai întreabă | DA |
| W9 | raportul listei | câte două rânduri pentru fiecare rând atins, și cu legătura tăiată; numai numere, nimic din ce s-a scris | DA |
| W10 | fișier cât lucrează placa; text copiat | refuzat cu motivul, merge când placa e liberă; textul merge | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b – T1-e, T2-b, T5-b, împerecherea, decodorul | trec; C11 rămâne NU (6,4 cadre / s), știut. T1-c în fereastră adevărată: un NU la prima rulare, vezi mai jos. Probele lungi din T1-b și T1-d (8–15 minute) nu s-au rulat din nou |

**Ce n-a ieșit din prima:** W3: pe telefonul culcat și pe cel mic antetul era tăiat înainte de cuvântul care contează („placa lucrează”); scurtat, iar pe telefonul culcat trece pe două rânduri. Un NU a fost al probei: căuta butonul „Ctrl” al telefonului în alt loc.
**Proba probei:** biblioteca stricată în 5 feluri (fără oprire la alt rând, parola fără „știu”, Esc fără întrebare, răspuns târziu la fiecare dintre cele două avertizări): toate prinse. Pagina stricată în 6 feluri (apăsare prea scurtă, „da” la primul Enter, „Renunț” care confirmă, întrebarea care nu se închide, antetul fără roșu, avertizarea cerută și cu pagina stinsă): toate prinse.
**NU-ul din T1-c (J5, fereastra adevărată):** la întoarcere poarta tastelor s-a deschis la 101 ms, iar limita e 100. Rulat apoi pe amândouă paginile: cea nouă, 4 din 27 peste limită, mediana 74 ms; cea de dinainte, 2 din 26, mediana 63 ms. Limita tremură și fără schimbarea de azi; o încetinire de ~10 ms nu pot s-o exclud. Ce apără proba (nicio tastă înainte să se vadă vorba) a ieșit bine în toate cele 9 rulări citite întreg; la celelalte am citit doar timpul porții
**Neprobat aici:** ce face OS-ul adevărat cu Esc și cu tastele în mijlocul unei antrenări; raportul și ceasul lui; telefonul adevărat.

## T2-d: avertizarea aprinsă; codul de control, pregătit și oprit (24–25 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T2d.md`. Avertizarea: „da” de la centru, 24 dec, 22:39; pagina probată e **chiar cea care se predă**. Codul de control: hotărârea e a lui Adrian; e aprins doar în probă și nu e legat nicăieri în OS.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| A1 | T2-c din nou, cu pagina aprinsă | W2–W10 trec, fără altă schimbare în avertizare | DA |
| A2 | pagina aprinsă cu un OS care nu știe avertizarea și cu OS-ul de azi (`CEC2`) | refuzat, ca azi; rândul trimis e tot `control`; nicio fereastră | DA |
| K1 | biblioteca, un milion de lucruri în orice ordine | 0 „da” fără codul pus; niciodată a șasea încercare; greșelile scrise rămân după o repornire (49 710 reporniri) | DA |
| K2 | o încercare de cod | 67–94 ms, patru rulări ale bibliotecii; 71–84 ms în OS-ul de probă | DA, la limită |
| K3 | codul oprit în pagină, în OS, în amândouă; niciun cod pus | nimic nou pe fir; OS cu cod și pagina stinsă: refuzat, cu motivul | DA |
| K4 | câmpul pe telefon (390 × 844, 360 × 640, culcat) și pe calculator | se vede fără derulare, 44 pixeli | DA |
| K5 | cod bun, greșit, 5 greșite, repornire, deschidere de la calculator, alt cod pus între timp, fișier stricat | parola ca azi; spune câte mai sunt; închis, cu motivul, și după repornire; merge din nou după deschidere; fișier stricat = închis | DA |
| K6 | cu avertizarea | avertizare → cod → parolă; parola nu apare pe monitor înainte de cod; rând nou al listei: „cere din nou” | DA |
| K7 | controlul cerut din nou | iar codul | DA |
| K8 | codul, căutat în pagină, în ce ține minte navigatorul, în tot ce scriu OS-ul de probă și releul | nicăieri | DA |
| V | T0-d (`--scurt`), T1, T1-b – T1-e, T2 (și în fereastră adevărată), T2-b, T3–T6, T5-b, împerecherea, decodorul | trec; C11 rămâne NU (6,5 cadre / s), știut. Probele lungi din T1-b și T1-d (8–15 minute) nu s-au rulat din nou |

**Proba probei:** biblioteca stricată în 9 feluri și pagina în 5: toate prinse.
**Neprobat aici:** OS-ul adevărat, QEMU; dacă tastatura telefonului adevărat propune să țină minte codul.

## T2-e: avertizarea și fila ascunsă, împreună; probele lungi din nou (25 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T2e.md`. Două goluri rămase după T2-d, nu un pas nou al cozii. S1 cu ceasul OS-ului de probă grăbit de 10 ori, restul cu cifrele adevărate; cifrele sunt de pe pagina care se predă.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| S1 | control cu placa ocupată, fila ascunsă 5 minute | OS-ul de probă îl încheie la 296 s (± 10 s, din cauza ceasului grăbit), sesiunea rămâne; nicio intrare; pagina spune cât și ce s-a întâmplat | DA |
| S2 | alt rând al listei cât e ascunsă, întoarcere după 27 s (calculator, telefon în picioare, mic, culcat) | **pagina de dinainte: vorba „a stat ascunsă” rămânea în spatele ferestrei, cum spunea predicția**; acum scrie în fereastră, totul încape fără derulare; nimic nu trece până la „știu” | DA, după reparație |
| S3 | la fel, întoarcere după 64 s | controlul încheiat, fereastra închisă, vorba se vede | DA |
| S4 | Esc întrebat, apoi fila ascunsă 8 s și 34 s | 8 s: la fel ca S2; 34 s: Esc n-a plecat, iar pagina de dinainte **nu o spunea**; acum „n-a plecat Esc: n-ai răspuns la timp” | DA, după reparație |
| S5 | „da” ținut apăsat la ascundere; butoane apăsate de un program | niciun răspuns plecat; pe pagina de dinainte întrebarea dispărea, acum rămâne | DA, după reparație |
| S6 | avertizarea cerută, încă fără control, ascunsă 10 s | se poate răspunde mai departe; niciun control de la sine | DA |
| S7 | placa se eliberează cât e ascunsă | controlul rămâne, nicio fereastră, Esc merge fără întrebare | DA |
| S8 | întrebarea vine la o clipă după întoarcere | vorba se citește și atunci; la o întrebare de mai târziu nu mai apare | DA |
| L1 | fereastră adevărată, ascunsă 8 minute | aceeași sesiune, controlul rămâne, imaginea în 11 ms, copia identică | DA |
| L2 | ascunsă 11 minute | închisă de pagină la 10 minute, legată din nou fără control | DA |
| L3 | 30 MB în fiecare sens, ascunsă 13 minute | întregi, 402 s și 429 s | DA |
| L4 | cele 10 minute adevărate, 48 MB și 45 MB | controlul încheiat la 600 s; fișierele întregi la 792 s și 808 s; sesiunea închisă la 810 s | DA |
| L5 | fereastră adevărată, placa ocupată, ascunsă 6 minute | controlul încheiat la 299 s, sesiunea ține, vorba o spune | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b – T1-e (T1-c și în fereastră), T2-b – T2-d, T5-b, împerecherea, decodorul | trec, unele cu probele lungi alături; C11 rămâne NU (6,3 cadre / s), știut | DA |

**Ce n-a ieșit din prima:** prima reparație scria în vorbă „Răspunde întâi la întrebare”, iar vorba rămânea pe ecran și după răspuns; scoasă, apoi toate probele, și cele lungi, luate de la capăt. Două NU-uri au fost ale probei: apăsa ea însăși taste cât ținea butonul, iar orice tastă ridicată oprește ținerea (0 din 8 cu tastele ei, 8 din 8 fără).
**Proba probei:** pagina stricată în 5 feluri (fără vorba în fereastră, deschisă deja sau venită după; răspunsuri lăsate să plece cât e ascunsă; Esc nespus; „ai în continuare controlul” peste o întrebare). Ultima a scăpat la început: proba nu se uita la vorba din spatele ferestrei; întărită, le prinde pe toate.
**Neprobat aici:** iPhone-ul, unde fila ascunsă e oprită de tot; un OS adevărat; QEMU.

## T2-f: codul de control scos din pagină (25 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T2f.md`. Hotărârea lui Adrian, 25 dec, 09:47: rămâne doar cheia de azi. Pagina are cu 45 de rânduri mai puțin; câmpul stătea acolo stins, deci pentru om nu se schimbă nimic.
| Nr. | Ce | A ieșit | |
|---|---|---|---|
| F1 | pagina, căutată după tot ce ținea de cod | nimic | DA |
| F2 | rândul de control: OS-ul de azi, cel nou, cel cu avertizare | `control`, `control`, `control avertizare`; controlul se dă cu parola de azi | DA |
| F3 | un OS care ar cere totuși un cod | refuzat, cu motivul; parola nu apare; privitul merge | DA |
| F4 | un mesaj `COD ` primit totuși | trecut cu vederea; aceeași legătură, copia identică | DA |
| F5 | „Comenzi” cu câmpul parolei deschis, înainte și după: telefon 390 × 844, 360 × 640, culcat, calculator | aceleași locuri și mărimi la toate cele 30–45 de lucruri văzute | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b – T1-e, T2-b, T2-c, T2-e, T5-b, împerecherea, pătratul, decodorul; în fereastră adevărată 11 minute (T1-b) și 6 minute (T2-e) | trec din prima; C11 rămâne NU (6,2 cadre / s), știut | DA |

**Proba probei:** pagina stricată în 4 feluri. La prima încercare F4 a lăsat să treacă o pagină care cădea la mesajul `COD ` și se lega singură la loc; acum cere aceeași legătură și le prinde pe toate patru.
**Nerulate din nou:** cele 8 minute din T1-b, fișierele de 30 MB (13 minute) și cele 10 minute adevărate din T1-d (~15 minute); ultima oară, la T2-e.
**Neprobat aici:** iPhone-ul, un OS adevărat, QEMU.

## T1-f: telecomanda pe înfățișarea nouă a OS-ului (28 dec 2026) — SIMULARE în cloud
Predicțiile: `../predictii/T1f.md`. Prima dată pe pixeli adevărați ai OS-ului: cele trei capturi din QEMU din `rezultate/2026-12-28-infatisare/` (ramura `wip/P6-660`, 1280 × 800). Mișcările sunt făcute de program; ecranul de 1920 × 1080 e compus din bucățile capturilor. Codorul e cel predat, neschimbat.

| Scena | `CEC3`, octeți pe cadru, 1280 × 800 | 1920 × 1080 | `CEC2` (azi), 1920 × 1080 | codor, 1920 × 1080, ms (mediana / cel mai rău, 2 rulări) |
|---|---|---|---|---|
| primul cadru: desktopul cu meniul | 16 922 | 25 789 | 613 952 | 4,1–4,2 |
| primul cadru: tema luminoasă | 15 918 | 25 562 | 575 792 | 5,3–5,5 |
| primul cadru: chatul cu Kronos | 12 715 | 26 641 | 544 220 | 4,3–4,5 |
| mouse, peste chat și grilă | 84 | 88 | 1 930 | 0,6–0,7 / 1,0 |
| meniu deschis / închis | 5 532 | 5 533 | 91 259 | 2,2–2,4 / 2,8 |
| răspunsul lui Kronos: o literă | 51 | 51 | 2 140 | 0,6–0,8 / 3,5 |
| răspunsul lui Kronos: conversația urcă un rând | 155 | 142 | 81 700 | 2,6–3,0 / 3,9 |
| fereastra trasă peste grilă, cu indiciu | 785 | 759 | 141 844 | 1,2–1,3 / 2,6 |
| fereastra trasă peste grilă, fără indiciu | 12 283 | 12 229 | 141 844 | 3,7–4,0 / 4,6 |
| tema schimbată, tot ecranul | 16 420 | 25 675 | 594 872 | 12,1–12,9 / 14,7 |

| Nr. | Ce | A ieșit | |
|---|---|---|---|
| N1 | dus-întors; ecranul compus față de captură | 0 pixeli diferiți | DA |
| N2 | primul cadru, 1280 × 800 | 12 715–16 922 de octeți; de 8,7–17,9 ori mai mic decât `CEC2` | DA |
| N3 | meniul | media 5 532, cel mai mare 8 336 | DA |
| N4 | o literă; un rând în sus | cel mult 85; cel mult 237 | DA |
| N5 | fereastra trasă, cu / fără indiciu | cu: cel mult 1 196; **fără: media 12 283, dar cel mai mare 12 941 (cerut ≤ 12 288)** | cu DA, fără **NU** |
| N6 | tema schimbată | cel mult 25 789: un singur cadru | DA |
| N7 | codorul: cadru obișnuit / cel mai rău | mediana 0,6–0,8 ms; **cel mai rău 13,1–14,7 ms (cerut ≤ 12), la schimbarea temei** | DA / **NU** |
| N8 | răspunsul lui Kronos în pagină, local / legătura lentă | 14,9 / 14,9–15,0 cadre / s; mediana clicului 50–51 / 115–120 ms; copia identică | DA |
| N9 | marginea ecranului pe tema întunecată | pagina dinainte: 1,13–1,18 la 1, **nu se vedea**; acum 8,5 la 1. Pe tema luminoasă se vedea și înainte | DA, după reparație |
| N10 | locul și mărimea imaginii, barele, derularea, la cele patru așezări | la fel, la pixel | DA |
| V | T0-d (`--scurt`), T1–T6, T2 în fereastră adevărată, T1-b – T1-e, T2-b, T2-c, T2-e, T2-f, T5-b, decodorul | trec din prima; C11 rămâne NU (6,4 cadre / s), știut | DA |

**Greșeala găsită:** locul din jurul imaginii e negru, iar fondul nou al OS-ului e aproape negru; pe telefon nu se mai vedea unde se termină ecranul OS-ului. Pagina are acum o linie subțire în jurul imaginii, care nu ocupă loc.
**Judecata, după regula scrisă înainte:** pagina se predă. Codorul rămâne cum e; cea mai grea scenă obișnuită are 12 941 de octeți, sub pragul de 32 KiB, deci DEFLATE rămâne afară.
**De ținut minte la legarea în OS:** indiciul „fereastra s-a mutat” face trasul de ~16 ori mai mic (785 față de 12 283 de octeți).
**Ce n-a ieșit din prima (în probă):** N10 compara și lățimea textului din antet, care se schimbă cu milisecundele legăturii, deci pagina dinainte ieșea diferită și de ea însăși; textul acela e scos. Apoi o pagină stricată anume (chenar în loc de linie, cu imaginea strânsă cu 2 pixeli) trecea; proba măsoară acum și interiorul, și prinde toate cele trei pagini stricate.
**Nerulate din nou:** împerecherea și pătratul (oprite), probele lungi în fereastră (T1-b, T1-d, T2-e); schimbarea e o singură linie de înfățișare, scriptul paginii e același la octet.
**Neprobat aici:** OS-ul adevărat, QEMU, iPhone-ul. Literele mărunte ale ferestrei Kronos pe un telefon adevărat rămân de văzut cu ochiul.

## T1-g, pagina cu telecomanda din OS (30 dec 2026) — SIMULARE în cloud, cu OS-ul adevărat în QEMU
`cyber-universe`, `main` la `72f9ec5`, varianta obișnuită, QEMU fără KVM pe 2 procesoare virtuale, 1280 × 800; pagina predată la T1-f, **neschimbată**; releul de probă; parola unică citită din poza ecranului. **Nu ține locul probei Laboratorului.** Predicțiile: `../predictii/T1g.md`. Partea A: rulată întreagă de două ori la rând, la fel.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| O1 | legarea | `CEC3`; niciun „REFUZAT” | DA |
| O2 | copia, după schimbări | identică, 3 din 3 | DA |
| O3 | parola de pe ecran, clic, text cu ă â î ș ț, Enter | textul întreg, citit înapoi din editorul OS-ului | DA |
| O4 | rotița, F2, Page Up, Alt + X | pagina o spune la fiecare; controlul rămâne | DA |
| O5 | text copiat, în ambele sensuri | identic | DA |
| O6 | fișier de 300 KB | SHA-256 la fel; 0,5 s dus, 1,1 s întors | DA |
| O7 | fila ascunsă cu fișiere în drum | sub limită: cel început ajunge, al doilea așteaptă omul; peste limită (scurtată la 4 s): OS-ul șterge fișierul început, pagina spune | DA |
| O8 | „doar privesc” | niciun buton, nimic cerut OS-ului | DA |
| O9 | QEMU oprit și pornit | legată singură în 2,2 și 10,6 s, fără control | DA |
| O10 | mouse-ul mișcat 10 s; de la tastă la imagine | 11,8–12,1 cadre / s, ~100 de octeți pe cadru; mediana 105–114 ms, p95 188–210 | DA |
| O11 | 700 ms pe sens | vine întâi un cadru vechi (271 KB), apoi pagina trece singură pe `CEC3`; copia identică | DA |
| R1 | scenariul `telecomanda` al OS-ului | cu procesorul încărcat cade 5 din 5, cu rândul care lipsește și pe TUF; reparat, 5 din 5 trec | DA |
| R2 | `telecomanda-cec3`: „gata” pierdut la închidere | nevăzut în 13 rulări bune (o a 14-a s-a oprit la pornire, la ceasul mașinii) | **NU** |
| R3 | `telecomanda-cec3`: `salut` întârziat peste 1 s | aceleași rânduri lipsă ca pe TUF, 11 din 15; reparat, 3 din 3 cu întârzierea și 3 din 3 fără | DA |

**Judecata, după regula scrisă înainte:** nimic de reparat în pagină, deci ea nu se schimbă și probele vecine nu s-au rulat din nou. Pentru OS: `../predare/T1g-cyber-universe.md`, cu `T1g-scenarii.diff`.
**Greșeli ale probei, găsite la primele rulări:** la O3 literele românești nu plecau (Playwright nu apasă nicio tastă pentru ele; acum pleacă taste ca de la o tastatură română); la O4 tastele mergeau la butonul „Verifică”, apăsat înainte; la O7 căutam greșit bara „a rămas la rând”, iar fișierul de 32 MB nu încăpea pe stick (OS-ul l-a refuzat corect, pagina a spus de ce).
**Mic, nereparat:** două fișiere alese deodată pot pleca în altă ordine decât cea din listă (pleacă întâi cel citit mai repede de navigator). De îndreptat la următoarea schimbare a paginii.
**Neprobat aici:** Firefox, telefonul, viteza adevărată (KVM, workstation), cele 10 minute adevărate cu acest OS, controlul refuzat cât lucrează lista.

## T3-b, telefonul cu OS-ul adevărat (30 dec 2026) — SIMULARE în cloud, cu OS-ul în QEMU
`cyber-universe`, `main` la `48e9b5b` (cu reparația T1-g, P6-693), QEMU fără KVM pe 2 procesoare virtuale, 1280 × 800; telefonul imitat de Chromium (390 × 844, doar degete). **Nu e un telefon adevărat și nu ține locul probei Laboratorului.** Predicțiile: `../predictii/T3b.md`. F1–F11 și F13: două rulări întregi cu pagina care se predă (12:54 și 14:10).

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| F1 | legarea, „Verifică” | `CEC3`, niciun „REFUZAT”, copia identică | DA |
| F2 | controlul cu parola de pe ecran, cu degetul | „conectat, cu control” | DA |
| F3 | editorul deschis din căutare, două rânduri scrise cu tastatura telefonului (ă â î ș ț, un cuvânt corectat, unul șters), citite înapoi cu Ctrl + A, Ctrl + C | textul întreg | DA |
| F4 | mărit × 4, plimbat, atins „×”-ul ferestrei | nimic schimbat în OS; fereastra se închide | DA |
| F5 | ținut apăsat = meniu de clic dreapta | meniul nu există: OS-ul nu dă programelor clicul dreapta; pagina o spune | **NU**, predicție greșită |
| F6 | fereastra trasă de titlu | abatere 0,5 puncte din 4 | DA |
| F7 | două degete împreună | pagina spune că OS-ul nu știe rotița; controlul rămâne | DA |
| F8 | Kronos (model mic de probă, cuvinte fără înțeles): întrebarea scrisă de pe telefon | bula crește, 7–8 imagini diferite; copia identică | DA |
| F9 | „Încape” apăsat o dată; culcat; „Tot ecranul” | literele Kronos de la 6 la 14 pixeli; culcat 624 × 390; pe tot ecranul doar imaginea și „✕” | DA |
| F10 | oprirea și repornirea | cer 4 cifre; cu cod greșit nu pleacă nimic | DA |
| F11 | `auto/teste.txt` apare pe stick cât am controlul | luat în 0,3–0,6 s, cu motivul; „Cere control”: refuzat, cu motivul, fără câmp de parolă; privitul merge | DA |
| F12 | 11 minute adevărate în spatele altei file | închisă de pagină la 601 s; legată singură, fără control; „a stat ascunsă 11 min” | DA |
| F13 | de la atingere la imagine | mediana 86–87 ms, p95 122–141 (procesor emulat) | DA |
| F14 | `proba_t1g.py` pe `main` de acum, cu pagina nouă | O1–O11 trec din prima; 12,0 cadre / s; reluare în 5,0 s | DA |
| F15 | tastatura deschisă, o atingere pe „Comenzi” | pagina dinainte: pierdută, în picioare și culcat; acum din prima | DA, după reparație |
| F16 | cinci fișiere alese deodată | pagina dinainte: în ordine 0 din 10; acum 10 din 10 | DA, după reparație |
| V | probele vecine: decodorul, T0-d (`--scurt`), T1, T1-b – T1-f, T2 (amândouă), T2-b, T2-c, T2-e, T2-f, T3, T4, T5, T5-b, T6 | trec, în afară de două cifre: C11 rămâne NU (6,4 cadre / s), știut; la T6, G7 „9–10,5 cadre / s cât lucrează placa” stă la limită pe mașina de azi | DA, cu G7 de mai jos |

**Greșeala găsită:** cu tastatura telefonului deschisă bara de jos are trei butoane. Apăsarea pe „Comenzi” închidea tastatura, bara se umplea la loc cu cinci butoane sub deget, iar ridicarea cădea pe alt buton: nu se întâmpla nimic și omul trebuia să mai atingă o dată. N-o prindea proba T3, pentru că nu trecea niciodată de la tastatură direct la „Comenzi”; acum are partea `bar`.
**Ce n-a ieșit din prima (în probă):** căutarea „kronos” deschide unealta de consolă, nu fereastra („vorbeste” o deschide); un avertisment al navigatorului venea din citirea imaginii de către probă; „privitul merge” se uita la un ecran nemișcat (acum cineva apasă taste la tastatura OS-ului).
**G7, cinstit:** o rulare întreagă a dat 8,9 cadre / s (sub 9), alta 9,2. Am pus pagina dinainte și pe cea nouă alternativ, de 13 ori fiecare: sub prag veche de 3 ori, nouă de 2. Deci nu vine din schimbare: „antrenarea” de probă e tulburată de procesorul împărțit al mașinii din cloud și regula coboară la treapta de 5 cadre. Pragul nu l-am mutat. Tot acolo proba citea antetul și în pauza de o clipă în care se măsoară antrenarea; acum așteaptă vorba „placa lucrează”.
**De spus sesiunii OS, fără grabă:** căutarea „kronos” din bară pornește cu Enter programul de consolă, care iese pe loc cu codul 2, nu „Vorbeste cu Kronos”; de pe telefon pare că nu se întâmplă nimic.
**Neprobat aici:** iPhone-ul (Safari), degetele și tastatura adevărate, Firefox, viteza adevărată, un model Kronos adevărat.

## T3-c, telefonul și desktopul nou al OS-ului (30 dec 2026, seara) — SIMULARE în cloud, cu OS-ul în QEMU
`cyber-universe`, `main` la `13efb1b`, QEMU fără KVM pe 2 procesoare virtuale; telefonul imitat de Chromium (390 × 844, doar degete); pagina predată la T3-b, **neschimbată**. **Nu e un telefon adevărat și nu ține locul probei Laboratorului.** Predicțiile: `../predictii/T3c.md`. Programul: `proba_t3c.py`.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| S1 | `proba_t1g.py`, neschimbată, pe `main` de azi | O1–O11 trec; 11,7 cadre / s | DA |
| S2 | `proba_t3b.py`, neschimbată | F1–F11, F13 trec; mediana 90 ms | DA |
| S3 | „kronos” + Enter | se deschide „Vorbeste cu Kronos” | DA |
| S4 | atinsă eticheta ferestrei din spate | vine în față, controlul rămâne | DA |
| S5 | 20 de atingeri cu până la ± 6 pixeli pe lângă (presupunerea mea, nu o măsurătoare pe degete) | ecranul întreg (eticheta 7,3 pixeli): 12 din 20; „Citeț” (16,8): 20 din 20 | DA |
| S6 | marginea de jos și puțin sub ea | „Start”, „Cauta”, etichetele: niciun răspuns, 0 din 9 | DA (e o greșeală a OS-ului) |
| S7 | fereastra micșorată din colț cu degetul | abatere 0,5 puncte din 4 | DA, după ce am reparat proba |
| S8 | OS-ul la 1920 × 1080: legarea, copia, un rând scris | `CEC3`, identică, textul întreg | DA |
| S9 | la 1920 × 1080, de la atingere la imagine | mediana 126 ms, p95 239 ms (procesor emulat) | DA |
| S10 | la 1920 × 1080, eticheta | ecranul întreg 4,9 pixeli, „Citeț” 16,8, nimerită din prima | DA |
| S11 | „Start”, apoi Esc, cu o fereastră deschisă | se închide fereastra, nu meniul | DA (greșeală a OS-ului) |
| S12 | „Start” cu fereastra Kronos pe tot ecranul | meniul e deschis, dar nu se vede | DA (greșeală a OS-ului) |
| S13 | OS-ul cu `../predare/T3c-meniu.diff` | S6 9 din 9, S5 16 din 20, S11 și S12 se întorc; `proba_t3b.py` trece; 7 scenarii ale OS-ului trec | DA, a doua oară |

**Judecata, după regula scrisă înainte:** nimic de reparat în pagină, deci ea nu se schimbă și probele vecine nu s-au rulat din nou. Pentru OS: `../predare/T3c-cyber-universe.md`.
**Greșeli ale probei, găsite la primele rulări:** la S7 săgeata mouse-ului intra în măsurătoarea ferestrei (abatere 9,6, apoi 208,5, amândouă false); la S6 Esc-ul probei închidea fereastra Kronos (așa am găsit S11); la S12 poza dinainte era luată cât fereastra încă se desena. La S13 pasul nou din scenariul `desktop` punea fereastra peste bară și a picat o dată; reparat pasul, nu OS-ul.
**La 1920 × 1080** VGA-ul obișnuit din QEMU nu dă ecran OS-ului; merge cu `bochs-display`.
**Neprobat aici:** iPhone-ul, degetele adevărate, meniul reparat la 1920 × 1080 (acolo cu diff-ul au trecut doar S8–S10), cele 11 minute (F12) pe `main` de seara, releul adevărat, placa.

## T2-g, rotița și două degete cu OS-ul adevărat (31 dec 2026) — SIMULARE în cloud, cu OS-ul în QEMU
`cyber-universe`, `main` la `7c21077`, QEMU fără KVM pe 2 procesoare virtuale, 1280 × 800; „reparat” = același, cu `../predare/T2g-rotita.diff` și `T2g-asteptare.diff`. Mouse-ul, touchpadul și telefonul sunt imitate de Chromium. Predicțiile: `../predictii/T2g.md`. Programul: `proba_t2g.py`.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| W1 | OS-ul de azi | nimic nu se mișcă; pagina o spune o dată, și pe telefon | DA |
| W2 | OS-ul reparat | pagina folosește rotița, fără mesaj | DA |
| W3 | o treaptă în sus, una în jos, peste discuția cu Kronos | o bulă mai sus, apoi înapoi | DA |
| W4 | 5 trepte repede | 5 bule | DA |
| W5 | touchpad: 12 mișcări de câte o șesime de treaptă | 2 bule | DA, după ce am reparat proba |
| W6 | rotița peste fereastra din spate | derulează ea; cea din față rămâne în față și primește tastele | **NU** de 2 ori, apoi DA (W16) |
| W7 | rotița și, lipit de ea, un clic în altă fereastră | fiecare la fereastra lui (scenariul OS-ului) | DA |
| W8 | telefon: două degete, 90 de pixeli în jos, apoi în sus | 3 bule, apoi înapoi; un deget singur: nimic | DA |
| W9 | telefon, la „Citeț” | două degete derulează, unul plimbă, depărtate măresc | DA |
| W10 | fără control; rânduri greșite | refuzat; nimic nu se mișcă | DA |
| W11 | scenariile OS-ului, reparat | `telecomanda` 32, `telecomanda-cec3` 15, `telecomanda-intrari` 14, `usb-mouse` 7, `windows` 6, `desktop` 19, `kronos-fereastra` 66: trec; pașii noi pică pe nucleul nereparat | DA |
| W12 | probele vechi pe `main` de azi | T1-g trece; T3-b și T3-c au picat câte o dată | **NU** |
| W13 | probele vechi pe OS-ul reparat | T1-g (11,8 cadre / s), T3-b, T3-c, T3-c la 1920 × 1080: trec | DA |
| W14 | fereastra Kronos mărită / micșorată: nedesenată după 8 s | OS-ul de azi 5 din 30; reparat 0 din 60 | DA |
| W15 | `proba_t3c.py` întreagă pe OS-ul reparat | 3 din 3 (pe cel de azi: S12 NU în 3 din 7) | DA |
| W16 | după un touchpad, prima treaptă înapoi | se pierdea; acum nu | DA, după reparație |
| V | probele vecine, după schimbarea paginii: decodorul, T0-d (`--scurt`), T1, T1-b – T1-f, T2 (amândouă), T2-b, T2-c, T2-e, T2-f, T3, T4, T5, T5-b, T6 | trec; C11 rămâne NU (6,2 cadre / s), știut | DA |
| VV | pagina dinainte, cu OS-ul reparat | W6 pică, deci proba prinde greșeala paginii | DA |

**Greșeala din pagină (mică):** după un touchpad pagina tăia zecimalele, deci o treaptă pleca drept 119 în loc de 120 și OS-ul o socotea abia la următoarea. Acum rotunjește: un singur rând schimbat.
**Greșeala OS-ului, găsită pe drum:** un program trezit exact când alt fir ține lacătul ferestrelor adoarme la loc cu evenimentul în coadă, până la următoarea mișcare. Nota și reparația: `../predare/T2g-cyber-universe.md`.
**Greșeli ale probelor:** W5: navigatorul comandat din program spune „o treaptă” la orice mișcare de rotiță, oricât de mică. T3-b, F4: compara două poze între care se schimbase minutul la ceasul mare de pe desktop; acum nu se mai uită la el.
**Neprobat aici:** un mouse, un touchpad și un telefon adevărate (cât de repede derulează la un touchpad e o socoteală, nu o măsurătoare), Firefox, workstation-ul, probele lungi în fereastră (T1-b, T1-d, T2-e, T3-b cu 11 minute).

## T1-h, probele pe OS-ul cu predările legate; fereastra trasă (31 dec 2026) — SIMULARE în cloud, cu OS-ul în QEMU
`cyber-universe`, `main` la `027f6cf8` (cu P6-722, P6-723, P6-724: cele trei `diff`-uri ale mele, legate neschimbate), QEMU fără KVM pe 2 procesoare virtuale; pagina din 31 dec, **neschimbată**. „Cu `diff`-ul” = același OS și `../predare/T1h-mutare.diff`. **Nu ține locul probei Laboratorului.** Predicțiile: `../predictii/T1h.md`.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| X1 | `proba_t1g.py --rotita` | trece din prima; 11,2 cadre / s | DA |
| X2 | `proba_t2g.py` | trece din prima | DA |
| X3 | `proba_t3b.py --rotita` | trece din prima; de la atingere la imagine 79 ms (mediana) | DA |
| X4 | `proba_t3c.py --meniu`, de 3 ori la rând | 3 din 3 (înainte S12 pica în 3 din 7) | DA |
| X5 | `proba_t3c.py --mare --meniu` | trece; 105 ms | DA |
| X6 | meniul Start peste Kronos mărit, la 1920 × 1080 | se vede; un clic alături îl închide | DA, după ce am reparat proba |
| X7 | 11 minute adevărate în spatele altei file, de pe telefon | închisă de pagină la 601 s; legată singură, fără control; „a stat ascunsă 11 min” | DA |
| X8 | scenariile `telecomanda`, `telecomanda-cec3`, `telecomanda-intrari` pe `main` | 3 din 3 | DA |
| Y1 | OS-ul de azi, Kronos tras, 1280 × 800 | mediana 9 606 și 9 627 de octeți pe cadru (două rulări) | DA |
| Y2 | cu `diff`-ul | 888: de 10,8 ori mai puțin | DA |
| Y3 | copia după tras | identică, la fiecare rulare | DA |
| Y4 | editorul tras peste Kronos și dincolo de margini | copia identică, nimic refuzat; 2 315 → 468 | DA, după ce am reparat proba |
| Y5 | la 1920 × 1080 | 9 569 → 786: de 12,2 ori mai puțin | DA |
| Y6 | cadre pe secundă la tras | 11,1 → 11,2; la 1920 × 1080 11,6 → 11,9 | DA |
| Y7 | mouse-ul mișcat, scrisul | mouse 111 → 112; scris 58 → 53 | DA |
| Y8 | pasul nou din `telecomanda-intrari` | pică pe `main`, trece cu `diff`-ul | DA |
| Y9 | cele 7 scenarii ale OS-ului, cu `diff`-ul | trec | DA |
| V | T1-g, T2-g, T3-b, T3-c (`--meniu`) pe OS-ul cu `diff`-ul | trec | DA |

**Judecata, după regula scrisă înainte:** Y2, Y3, Y4 și Y9 sunt DA, deci `diff`-ul se predă. Pagina nu se schimbă, deci probele fără OS adevărat nu s-au rulat din nou.
**Greșeli ale probei (`proba_t1h.py`), găsite la prima rulare:** Y4 compara lista de mesaje cu ea însăși, deși „Verifică” scrie un mesaj nou; X6 apăsa pe marginea de jos a imaginii micșorate, adică pe lângă ea. Reparate în probă; pragurile neschimbate.
**Ce nu spune cifra:** cadrele pe secundă nu cresc aici, fiindcă limita e procesorul emulat. Pe o legătură slabă ar trebui să se simtă, dar asta n-am măsurat-o.
**Neprobat aici:** telefonul și mouse-ul adevărate, Firefox, KVM, workstation-ul, releul adevărat, costul pe antrenare.

## T1-i, textul derulat lângă și sub o fereastră trasă (31 dec 2026) — SIMULARE în cloud, fără OS-ul adevărat
Codorul din hub, OS-ul de probă și pagina (**neschimbată**), 2 procesoare virtuale. „Azi” = codorul de dinainte, din hub; „A” = ce face OS-ul de la P6-730, **refăcut din descriere** (codul lui nu l-am citit); „B” = codorul nou. Predicțiile: `../predictii/T1i.md`.

| Nr. | Ce | Cifra | Verdict |
|---|---|---|---|
| Z1 | lângă, azi, 1280 × 720 / 1920 × 1080 | 16 070 / 33 370 de octeți pe cadru | DA |
| Z2 | lângă, A și B | amândouă 2 117 / 2 786 | DA |
| Z3 | peste, azi | 9 644 / 21 927 | NU la 1280 × 720 (am zis cel puțin 10 000); DA la 1920 × 1080 |
| Z4 | peste, A | 7 617 / 15 091: de 1,3 / 1,5 ori mai puțin | DA |
| Z5 | peste, B | 2 593 / 3 239: de 3,7 / 6,8 ori mai puțin | DA |
| Z6 | scenele vechi din `masura`, cu B | la octet ca înainte | DA |
| Z7 | timpul codorului, peste, 1920 × 1080 | 2,9 ms (median), cel mult 3,4 (A: 4,6) | DA |
| Z8 | `cargo test` | 11 / 11; cele 9 vechi trec | NU întreg: din cele două probe noi, una pică pe codorul de azi și pe A; cealaltă (indicii mincinoase) e pază și trece și pe el |
| Z9 | decodorul din pagină față de cel din Rust | 4 826 de cadre bune (48 cu mutare și derulare), 1 373 refuzate, 0 diferențe | DA |
| Z10 | `proba_t1i.py`: copia, cerută de 5 ori din mers, pe legătura locală și pe cea lentă | identică de fiecare dată | DA |
| Z11 | `proba.py`, `proba_t1.py`, `proba_t2.py fara-ecran`, `proba_t3.py`, `proba_t6.py`; și `proba_t1f.py` (`codor`, `curge`) | trec din prima | DA |

**În pagină, la 1920 × 1080:** pe legătura lentă 11,5 → 13,7 cadre / s (15 718 → 2 088 de octeți pe cadru); pe cea locală 13,7 → 14,0. Câte o rulare.
**A față de B în 192 de locuri ale ferestrei** (două mărimi de ecran, două ferestre): 9 701 → 3 638 de octeți pe cadru în medie, nicăieri mai mult.
**Prima formă a lui B n-a trecut regula:** în 4 locuri din 192 era mai slabă decât A cu 5–16 %. O bucată cu doar capetele rândurilor nu-și găsea pasul. Acum îl ia de la vecina ei, și n-a mai rămas niciun loc.
**Paza imaginii:** cu ocolirea ferestrei scoasă anume din codor, două probe pică („ecranul refacut difera”).
**Judecata, după regula scrisă înainte:** regula cerea ca Z5, Z6, Z8, Z9 și Z10 să fie toate DA, iar B nicăieri mai slab decât A. Z8 nu e DA întreg, deci **după litera regulii B nu se predă singur**. Cauza e vorba prea largă din predicție, nu codorul: proba care păzește câștigul pică pe codorul vechi, cum trebuie. Nu schimb eu regula după cifre: predarea e scrisă, dar stă până la cuvântul centrului. B rămâne în `codec/` din hub (de acolo îl ia doar OS-ul de probă); dacă centrul spune nu, se pune A.
**Neprobat aici:** OS-ul adevărat. Depozitul lui n-a fost între drepturile acestei rulări, deci T1-g, T1-h, T2-g, T3-b și T3-c pe `main`-ul de azi n-au fost rulate. C11 și probele lungi: nerulate azi.
