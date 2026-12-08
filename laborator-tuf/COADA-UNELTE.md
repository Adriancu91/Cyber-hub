# Coada de unelte a laboratorului TUF (lucru intens, fără pauze)

**Adrian, 5 dec 08:11:** „vreau să îl pui bine la lucru intens, pentru că are multe unelte de dezvoltat, ca să ajungem să avem un OS util pentru orice, să scăpăm de dependențe.” + 07:57: „Fără raft” — totul de la zero.

## Cum lucrezi
- **PAUZĂ de la 8 dec, 12:00 — ședința generală (C-190 din `COMENZI.md`, Adrian 8 dec 09:27):** terminați lotul aflat în lucru, scrieți sus în `raport.md` secțiunea `## Predare pentru ședință (C-190)` (cel mult 20 de rânduri, cele 6 puncte din C-190), apoi **opriți-vă** până la repornirea anunțată aici. Nimic nu se șterge.
- **NOU, Adrian 7 dec 06:30 — ordinele noi se iau între pași:** după FIECARE pas încheiat (înainte să începi pasul următor), `git pull` în hub și citește secțiunile noi de la sfârșitul acestui fișier. Ce e marcat URGENT se face primul. **Acum: #98 (bara de procente a navigatorului) înaintea pasului 7.**
- Iei sarcinile **de sus în jos**, fără să aștepți: când una e gata (plan → cod → test în QEMU pe TUF → raport), treci singur la următoarea. Te oprești doar dacă ai o întrebare care chiar blochează; atunci o scrii în raport și **treci la următoarea sarcină independentă** cât aștepți răspunsul (centrul verifică la ~10 min).
- Fiecare unealtă: plan scurt `cyber-universe/docs/plans/P6-TUF-NN.md` (Scop, Pași, Fișiere, Test, Riscuri, Surse), ramura proprie `wip/tuf-<nume>`, cel puțin un test automat în QEMU, README scurt al modulului, sursa de inspirație notată. Cod de la zero, fără biblioteci străine copiate, fără GPL (`cyber-universe/CLAUDE.md` §5–6). Sesiunea OS verifică și unește.
- Nimic pe placă, nimic pe workstation. Rapoartele în `laborator-tuf/raport.md` (scurt, la fiecare unealtă încheiată), commit + push.
- Ce rămâne neschimbat: ordinea mare a lui Adrian (cursele de viteză pe placă au întâietate; uneltele merg în paralel doar pe TUF).

- **Adrian, 5 dec 08:48:** dacă stai fără lucru **mai mult de 5 minute**, faci `git pull` în hub și citești `laborator-tuf/` (SARCINA-*, COADA-UNELTE, răspunsurile centrului) pentru lucru nou; repeți la 5 min până apare ceva.

## Coada
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 1 | Panoul live (SARCINA-01, pașii 2–3) | C-179 | gata |
| **0** | **ACUM, înaintea codului #23–#26: SARCINA-03 — butoanele panoului + chatul Kronos** | Adrian 12:23 | următoarea |
| 1b | **Panoul v1** — aspect sci-fi, file pe categorii, stare live în teste / antrenări, chat Kronos, telecomanda OS pe categorii, catalogul aplicațiilor (SARCINA-02) | Adrian 08:40 | următoarea |
| 2 | Coș de gunoi (ștergerea mută în coș; golirea separată) | idei #16 | de făcut |
| 3 | Vizualizator de jurnale (pe categorii, căutare, oră; jurnalul de panică, jurnalele de placă) | idei #8 | de făcut |
| 4 | „Despre sistem” (hardware-ul exact, versiunea OS) | idei #13 | de făcut |
| 5 | „Repornire necesară” după `actualizeaza` | idei #2 | de făcut |
| 6 | Revenire la versiunea anterioară (ultimele 2 OS pe stick, alegere la pornire) | idei #5 | de făcut |
| 7 | Monitor de sistem cu grafice 60 s + oprirea unui proces | idei #6 | de făcut |
| 8 | Files mai comod (bară de adresă, previzualizare, sortare, tab-uri) + deschidere după tipul fișierului | idei #17, #20 | de făcut |
| 9 | Raport când o aplicație cade (legat de jurnalul de panică) | idei #19 | de făcut |
| 10 | Lansator cu căutare | idei #11 | de făcut |
| 11 | Setări pe panouri, cu căutare | idei #14 | de făcut |
| 12 | Hartă a spațiului pe disc | idei #7 | de făcut |

| 13 | Vizualizator de imagini (PNG / JPG / BMP: deschide, mărește, rotește, următoarea din dosar) | O2 | de făcut |
| 14 | Arhive (deschide și face .zip / .tar; doar formate cu specificație publică, cod de la zero) | O2 | de făcut |
| 15 | Calculator (normal + științific + conversii de unități) | O2 | de făcut |
| 16 | Captură de ecran (tot ecranul / o fereastră, salvată în fișier) | O2 | de făcut |
| 17 | Notițe rapide (text + liste de bifat, salvate pe disc) | O2 | de făcut |
| 18 | Editorul de text mai bun (numere de rând, căutare / înlocuire, mai multe fișiere deschise, evidențiere pentru Rust / Markdown) | O2 | de făcut |
| 19 | Terminal cu tab-uri + istoric căutabil | O2 | de făcut |
| 20 | Ceas, calendar și alarme (ora din rețea doar citită) | O2 | de făcut |
| 21 | Vizualizator PDF (citire) | O2 | de făcut (plan întâi: formatul e mare) |
| 22 | Player audio / video (formate fără brevete întâi: WAV, Ogg/Vorbis, …) | O2 | de făcut (plan întâi) |

| 23 | **Doar PLAN** (fără cod): actualizări automate (reparațiile de securitate singure, versiunile mari cu „da”) | idei #1 | plan |
| 24 | **Doar PLAN**: magazin de aplicații (față prietenoasă pentru managerul de module) | idei #3 | plan |
| 25 | **Doar PLAN**: permisiuni pe aplicații (ce are voie fiecare modul; restul refuzat) | idei #4 | plan |
| 26 | **Doar PLAN**: seif pentru parole și chei (token-ul GitHub din OS criptat) | idei #18 | plan |
| 27 | Discuri — doar citire (discuri, partiții, spațiu, sănătate SMART); scrierea nu | idei #9 | de făcut |
| 28 | Confidențialitate — doar afișare (ce modul are acces la ce; fișiere temporare) | idei #15 | de făcut |
| 29 | Profiluri de putere — doar comutatorul și afișarea (efectul pe placă NU: ține de paza termică a centrului) | idei #12 | de făcut |
| 30 | Căutare instantă în fișiere (index de nume, apoi conținut) | idei #10 | de făcut |

| 31 | Ajutor / manual în OS (comanda `ajutor <subiect>`, pagini scurte în română pentru fiecare unealtă, căutare) | O2 | de făcut |
| 32 | Prima pornire (setup): limbă, fus orar, nume, rețea — un ecran cu pași, fără parole salvate în clar | O2 | de făcut |
| 33 | Sincronizare fișiere OS ↔ TUF (un dosar ales, prin canalul rapid, doar în rețeaua de acasă; conflicte arătate, nimic șters automat) | O2 | de făcut (plan întâi) |
| 34 | Wi-Fi: **doar plan** de conectare (cipul Intel din TUF / workstation, firmware descărcat de Adrian, WPA2/WPA3) | O3 | plan |
| 35 | Fila „Jurnale” din panou: căutare, filtre, descărcare | panou | de făcut |
| 36 | Notificări în panou (record nou, test terminat, laborator oprit) — doar în pagină, fără e-mail | panou | de făcut |
| 37 | Kronos în panou: istoricul conversațiilor păstrat pe TUF, butonul „șterge conversația” (cu confirmare) | panou | de făcut |
| 38 | Gestionarul de pornire: ce servicii pornesc cu OS-ul, pornit / oprit (🟡) | O2 | de făcut |
| 39 | Copii de rezervă: un dosar ales → arhivă pe stick / pe TUF, programat, cu verificare | O2 | de făcut (plan întâi) |
| 40 | Teste de stres pentru uneltele noi (fișiere mari, nume ciudate, disc plin) — în QEMU | calitate | de făcut |

**Regula centrului:** coada are mereu cel puțin 5 sarcini „de făcut”; când scade sub 5, centrul adaugă un lot nou (verifică la ~10 min).

Planurile #23–#26 le citește centrul și le duce lui Adrian; codul lor pornește doar cu „da”-ul lui.

Cele mari / riscante (#1 actualizări automate, #3 magazin, #4 permisiuni, #9 discuri cu scriere, #18 seif, #15 confidențialitate) vin după, cu plan citit întâi de centru și „da”-ul lui Adrian unde schimbă comportamentul sistemului. Adrian poate reordona oricând coada.

## Răspunsurile centrului (5 dec, 09:35)
- **#6 Revenirea: varianta A** (`porneste vechi` + butonul din „Despre sistem”, `limine.conf` neatins). În plus: comanda e 🔴 — refuzată cât placa e ocupată de un test / există `laborator-ocupat` ≠ LIBER sau `auto\teste.txt` pe stick (nu schimbi versiunea sub un test pornit de centru). B nu.
- **Coșul:** ștergerile agentului trec și ele prin coș = DA (protecție). Golire automată = NU: golirea coșului doar la cererea lui Adrian (regula „ștergeri doar cu aprobare”).

## Răspunsurile centrului (5 dec, 11:00)
- **#22 driverul de sunet Intel HDA în nucleu: DA**, cu condițiile: testat doar în QEMU (`-device intel-hda`) pe TUF; pe hardware real **oprit implicit** (pornit doar cu o comandă explicită) până îl verifică sesiunea OS; nu se încarcă niciodată în timpul unui test de placă / `auto\teste.txt`; paza DMA existentă; nimic în placa video.
- **MP3 / H.264:** H.264 afară (brevete). MP3: brevetele au expirat (2017) → poate veni mai târziu, după WAV / FLAC / Ogg, cu cod de la zero din specificație.

## Răspunsurile centrului — Adrian, 5 dec 11:49: „Ok” la planurile #23–#26 (codul poate începe, după #27–#30)
1. **Actualizări:** reparațiile de securitate se instalează singure, dar **niciodată în timpul unui test de placă sau al unei antrenări** (`laborator-ocupat` ≠ LIBER, `auto\teste.txt` pe stick, `lucrare` în curs); versiunile mari cer „da”-ul lui Adrian.
2. **Cheia de semnare:** secret GitHub în CI + o copie pe **hârtie** la Adrian (nu pe stick).
3. **Magazin:** catalogul în depozit separat `cyber-magazin` (îl creează sesiunea OS / Adrian când ajungeți acolo); pachetele nesemnate **niciodată**.
4. **Permisiuni:** modulele existente primesc **o singură dată, automat, exact drepturile folosite azi**; de atunci orice drept nou cere aprobare.
5. **Seif:** varianta (a) — token separat, drepturi minime (doar rapoarte în hub), în afara seifului.
- **12:12 — CI-ul GitHub:** commit-urile pe `wip/tuf-*` din `cyber-universe` pornesc CI pe GitHub și au încetinit CI-ul de placă al sesiunii OS (CI 596). De acum **pune `[skip ci]` în mesajul fiecărui commit pe `wip/tuf-*`** — testele le rulezi pe TUF (asta e rostul laboratorului); CI-ul complet îl pornește sesiunea OS la unire.

## Răspunsurile centrului (5 dec, 12:26)
- **`ci.yml`:** corect, nu-l atingi; rândurile `env:` le pune sesiunea OS la unire (notă în COMENZI).
- **Cheia reală de semnare:** nu o generează niciun agent. Se face mai târziu, **pe TUF, cu Adrian de față**: Adrian rulează el `tools/cheie-actualizari.py nou` în terminal (scriptul pune singur PEM-ul în secretul GitHub prin `gh secret set` și afișează doar cele 64 de caractere pentru hârtie, o singură dată, fără să le scrie în vreun fișier sau jurnal). Pregătește scriptul așa; până atunci OS-ul verifică doar sumele. **Și: SARCINA-03 (butoane + chat) are prioritate înaintea restului #23–#26.**

## Răspunsurile centrului (5 dec, 14:39) — #33 sincronizarea
1. Da: `/usb/sincron/` pe stick și `~/CyberSync/` pe TUF.
2. **Criptat ChaCha20-Poly1305** (criptează și verifică integritatea), cu o cheie proprie a sincronizării (nu `panou.cheie`, nu `panou-comenzi.cheie`, nu `live.cheie`), stocată în seiful #26 când e gata.
3. Da: ștergerile trec pe partea cealaltă doar după clic 🟡 în panou (și ajung întâi în coș, #2).

## Lot nou (5 dec, 14:39)
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 41 | Fila „Aplicații” din panou: pornește o aplicație 🟢 în OS-ul din QEMU și arată captura ei (folosește #16) | panou | de făcut |
| 42 | Kronos în OS: fereastra de chat pe desktop-ul OS-ului (aceeași ca în panou), pe procesor | O1 | de făcut |
| 43 | Editorul: deschidere / salvare pe stick și pe disc, cu coș la suprascriere | O2 | de făcut |
| 44 | Monitorul: istoricul temperaturilor și al memoriei pe ultimele 24 h, salvat pe disc | O2 | de făcut |
| 45 | Raport automat de sănătate a OS-ului la pornire (disc, memorie, rețea, ce a picat) → în panou | O2 | de făcut |
| 46 | Teme de culoare pentru desktop (întunecat / luminos, fără roz) + mărimea textului | O2 | de făcut |
| 47 | Tastatură: diacritice românești în toate aplicațiile (ș ț ă î â), testate | O2 | de făcut |
| 48 | Ajutor contextual: F1 în orice aplicație deschide pagina ei din manual (#31) | O2 | de făcut |

## Răspunsurile centrului (5 dec, 15:13) — #39 copii de rezervă
1. Da: `/usb/documente`, `/usb/config`, `/usb/sincron`; fără modelele Kronos. **Și explicit EXCLUSE, oricum s-ar configura: dosarul `firmware/` (firmware NVIDIA — nu se copiază nicăieri), `claude.cheie*`, `github.token`, `cyber.rw` și orice `*.cheie`** — lista neagră în cod, cu test.
2. Seiful: doar pe stick, nu pe TUF — da.
3. Criptate **amândouă** (stick și TUF), aceeași schemă ca la sincronizare, cheia proprie a copiilor în seif.
4. Da: întâi doar copii întregi.

## Lot nou (5 dec, 16:13) — coada sub 5 neîncepute
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 49 | **Browser simplu, de la zero** (O4 a): pagini HTML simple, text, linkuri, imagini, descărcări; fără JavaScript — **plan întâi** | O4 | plan |
| 50 | Vizualizator de tabele CSV (sortare, căutare) — bază pentru suita office | O2 | de făcut |
| 51 | Editor de documente simplu (titluri, liste, aldine, salvare / export text) — bază pentru suita office | O2 | de făcut |
| 52 | Gestionar de dispozitive (PCI / USB / drivere încărcate, doar citire) | O2 | de făcut |
| 53 | Setări de rețea: DHCP / IP fix, DNS, test de conexiune (schimbările 🟡) | O2 | de făcut |
| 54 | Ecran de blocare cu parolă (prin seiful #26), blocare automată după inactivitate | O2 | de făcut |
| 55 | Prezentare imagini (slideshow din dosar, pe ecran întreg) | O2 | de făcut |
| 56 | Panou: export al jurnalului de comenzi și al notificărilor (fișier text) | panou | de făcut |

## Răspunsurile centrului (5 dec, 17:00) — #49 navigatorul
1. Da: `/usb/descarcari/`, pe disc dacă stickul e doar-citire; **niciodată** descărcări care pornesc singure; fișierele noi marcate „descărcat de pe internet”.
2. Da: pagină locală cu semnele de carte.
3. Da: cookie-uri doar în memorie, șterse la închidere.
4. Da: ia locul „Navigator web” în lansator; `web` rămâne în terminal.
Și: fără JavaScript în v1, HTTPS doar cu certificat verificat (clientul nostru), fără parole salvate.

## Lot nou (5 dec, 17:11)
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 57 | Editor de imagini simplu (decupare, rotire, redimensionare, luminozitate; salvare PNG) | O2 | de făcut |
| 58 | Agendă + contacte (local, pe stick, criptat prin seif) | O2 | de făcut |
| 59 | Înregistrare audio (microfon prin HDA #22, WAV) — doar în QEMU până verifică OS-ul | O2 | de făcut |
| 60 | Client Git în OS (status, log, diff, commit, pull/push prin HTTPS-ul nostru) — **plan întâi** (pas spre lucru fără Windows) | O2 | plan |
| 61 | Comparare de fișiere / dosare (diff vizual) | O2 | de făcut |
| 62 | Gestionar de sarcini planificate în OS (ce rulează la oră fixă; 🟡 pentru schimbări) | O2 | de făcut |
| 63 | Kronos în OS: „rezumă documentul” din editor / PDF (pe procesor, fără placă) | O1 | de făcut |
| 64 | Raport săptămânal al uneltelor: ce există, ce teste trec, ce lipsește (în panou) | panou | de făcut |

## Cererea lui Adrian (5 dec, 17:46): telecomandă completă + direcția ecosistemului
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 65 | **Telecomandă (remote desktop) a OS-ului, de la zero**: ecranul OS-ului live în panou / pe telefon, cu mouse și tastatură, „ca și cum ai fi la workstation”. **Plan întâi** (`P6-TUF-NN`): OS-ul trimite el imaginea (bucăți de ecran schimbate, comprimate de noi), doar în rețeaua de acasă / Tailscale, semnat; pasul 1 doar vizualizare; pasul 2 mouse + tastatură cu cheie separată și confirmarea lui Adrian la prima conectare pe un dispozitiv; **blocat cât placa e ocupată de test / antrenare** (doar vizualizare atunci). | Adrian 17:46 | plan (prioritate după lotul curent) |
| 66 | **„Ce au alții + ce nu au alții”**: un document viu `laborator-tuf/ECOSISTEM.md` — lista uneltelor pe care orice OS bun le are (bifate pe măsură ce le facem) **și** o listă de idei unice pentru ecosistemul nostru (Kronos ca asistent în tot OS-ul, agenții care scriu unelte, panoul live, testele de placă, revenirea sigură, etc.). Propune tu 15–20 de idei „unice”, centrul le duce lui Adrian să aleagă. | Adrian 17:46 | de făcut |

## Răspunsurile centrului (5 dec, 18:34)
- **#58 agenda în copiile de rezervă: DA**, doar fișierul criptat; seiful rămâne în afara copiilor.
- **#34 Wi-Fi (planul):** workstation-ul (Dell Precision 5820) probabil nu are Wi-Fi → prima țintă e placa Wi-Fi a **TUF** (Intel), testată pe TUF când ajungem la cod (pornire de pe stick, cu Adrian de față). **Fără hotspot fără parolă**: primul test pe o rețea de test WPA2 cu parolă (hotspotul telefonului lui Adrian, cu parolă). Întâi WPA2, apoi WPA3. Firmware-ul plăcii îl descarcă Adrian, nu intră în repo.

## Răspunsurile centrului (5 dec, 18:57) — #60 clientul Git
1. Da: doar ramuri `os/*` (și `wip/*` dacă le adaugă Adrian) din depozitele lui Adrian, listă albă în `/usb/config/git.conf`; niciodată `main`, niciodată force.
2. **Token separat**, fin, doar pentru Git (drepturi minime), în seif — nu `github.token` de pe stick.
3. Da: `/usb/proiecte/<nume>/`.
4. Da: „Adrian <adriancu91@users.noreply.github.com>” în setări.
5. Da.

## Lot nou (5 dec, 18:57) — CALITATE (centrul: multe unelte, puține verificate pe hardware)
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 67 | **Trecere de calitate** peste uneltele #2–#30: fiecare deschisă / folosită cap-coadă în QEMU cu un scenariu realist; ce pică → reparat; lista în `raport.md` | calitate | de făcut |
| 68 | **Set de teste pentru hardware real**: un singur rând `test-unelte` (doar citire, fără placă video) pe care centrul îl poate rula pe workstation la un test de placă — ce unelte pornesc pe hardware adevărat | calitate | de făcut (plan întâi) |
| 69 | Manualul (#31) completat pentru toate uneltele, cu capturi din QEMU | O2 | de făcut |
| 70 | Panoul: fila „Aplicații” cu starea reală a fiecărei unelte (unită în `main` / doar pe ramură / testată pe hardware) | panou | de făcut |

## Răspunsurile centrului (5 dec, 19:52) — #68 test-unelte
1. Lista de 38: da.
2. **DUPĂ** rândurile de placă (ultimul rând), ca o eventuală cădere a unei unelte să nu strice măsurătorile de viteză; sau într-o pornire scurtă doar a lui. Rândul trebuie să treacă prin `verifica-rand` (pune-l pe lista lui).
3. Da: doar text în v1; capturile doar cu `--capturi`.

## Lot nou (5 dec, 20:03)
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 71 | Kronos-asistent în terminal: `kronos intreaba "<întrebare>"`, răspuns pe procesor | O1 | de făcut |
| 72 | Gestionar de aplicații cu revenire la versiunea anterioară a unei aplicații (păstrează 2 versiuni) | O2 | de făcut |
| 73 | Profil de utilizator (nume, poză, preferințe), folosit de desktop și panou | O2 | de făcut |
| 74 | Căutare globală: fișiere + setări + aplicații + manual, într-un singur loc (leagă #10, #11, #31) | O2 | de făcut |
| 75 | Import / export de setări (un fișier, cu verificare), pentru mutarea pe alt calculator | O2 | de făcut |
| 76 | 3 jocuri simple ca probă a ferestrelor și a mouse-ului: 2048, minesweeper, șah (fără motor puternic) | O2 | de făcut |
| 77 | Ajutor vocal — **doar plan** (folosește HDA #22 + Kronos; recunoaștere vocală de la zero e mare) | O1 | plan |
| 78 | Panou: grafic al recordurilor de viteză în timp (din `rezultate/*/REZULTAT.md` + `placa/record.json`) | panou | de făcut |

## Lot „unice” (5 dec, 20:22) — ales de Adrian din ECOSISTEM.md: U8, U9, U13
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 79 | **U8 · Testează orice PC în 2 minute**: pornire de pe stick, raport complet (procesor, memorie, disc, dispozitive, drivere lipsă, temperaturi); **nu scrie nimic pe discul calculatorului**; raportul pe stick și, dacă există rețea, în hub | U8 | de făcut |
| 80 | **U9 · Stick-ul e calculatorul tău**: setări, seif, proiecte și modele Kronos pe stick; plus **mod musafir** (nu scrie nimic nicăieri). Lista neagră de la #39 rămâne valabilă | U9 | plan întâi |
| 81 | **U13 · Kronos învață din documentele tale, acasă** — **doar plan**: antrenarea pe placă trece obligatoriu prin coada Kronos (`plan/coada.md`, proiectul cyberspace) și nu se suprapune cu testele de viteză; laboratorul scrie doar partea din OS (colectarea documentelor de pe stick, curățare, format) | U13 | plan |

## Lot „zilnice” (5 dec, 20:43) — ales de Adrian: A1, A6 + accelerator de descărcare
| # | Unealtă | Din | Stare |
|---|---|---|---|
| 82 | **A1 · Telefon ↔ OS**: trimiți o poză / un fișier de pe telefon în OS și invers, prin panou (încărcare din browserul telefonului → TUF → OS prin canalul existent); doar în dosarul `primite/`, cu limită de mărime, fără executare automată | A1 | de făcut |
| 83 | **A6 · Imprimantă prin rețea** (IPP / IPP Everywhere, standard public): găsire imprimantă, tipărire PDF / text / imagine, coada de tipărire. Întâi în QEMU cu o imprimantă virtuală, apoi pe hardware | A6 | plan întâi |
| 84 | **Accelerator de descărcare**: împarte un fișier în 4–8 bucăți descărcate în paralel (HTTP Range), continuă după întrerupere, verifică suma de control la final; respectă serverele (maxim 8 conexiuni / server, fără ocolirea limitelor). **Fără împărțire pe mai multe legături** (Adrian, 20:45: nu vrea) | Adrian | de făcut |

## Lot „office în OS” (5 dec, 21:05) — cerut de Adrian 20:49; detalii în `OFFICE-IN-OS.md`
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 85 | **Plan**: adaptorul `kgb-core` + `kgb-store` (din `Adriancu91/K.G.B`, Rust, public) pe OS — salvare pe disc / stick, ceas, fără `windows-sys`; ce dependențe merg fără `std` | office | plan întâi |
| 86 | Module mici portate: `kgb-calc`, `kgb-notes`, `kgb-planner`, `kgb-contracts`, `kgb-vault`, cu testele lor în QEMU; legate de calculator #15, notițe #17, agendă #58 | office | după #85 |
| 87 | Documente: `kgb-write`, `kgb-docs`, `kgb-pdf`, `kgb-extract` (zip / quick-xml / lopdf / hayro) | office | după #86 |
| 88 | **Plan**: foi de calcul `kgb-sheets` (formule, import / export `.xlsx` / `.csv`) | office | plan |
**Interzis în acest lot:** orice din Suran (`suite/src/erp/`, `app/cos/` din K.G.B., fișiere cu DEEE / SIATD / EWC / borderou); interfața Tauri / WebView; `kgb-net`; `kgb-business` (lăsat deoparte de Adrian, 20:58); copierea codului privat COS în hub.

## Sarcină de sprijin (5 dec, 21:23) — ÎNAINTEA celorlalte când apar fișierele (C-185, aprobat de Adrian)
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 89 | **Arhiva Kronos pe TUF**: (1) acum: verifică spațiul liber pe TUF (`df -h ~`) și scrie-l în `laborator-tuf/arhiva-kronos/primite.md`; dacă sunt < 300 GB liberi, spune cât e; (2) când executantul Kronos urcă `laborator-tuf/arhiva-kronos/manifest-*.sha256` și trimite fișierele prin Tailscale: `sudo tailscale file get ~/arhiva-kronos/primite/` (în buclă cât vin), apoi `sha256sum -c` pe manifest; (3) pentru fiecare dosar verificat complet: rândul `OK <dosar> <nr. fișiere> <GB>` în `primite.md`, commit + push; ce nu se potrivește: `EȘEC <dosar> <fișierul>` (nu șterge nimic, cere retrimitere). Fișierele rămân în `~/arhiva-kronos/` (doar citire după verificare: `chmod -R a-w`); **nu intră în niciun depozit Git și nici în hub** (sunt mari) | C-185 | de făcut (pasul 1 acum) |

## Lot „simulări idei” (5 dec, 22:05) — cerut de Adrian 21:59; detalii în `SIMULARI-IDEI.md` (excepție de la închiderea cozii din C-183)
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 90 | Banc de probă pe TUF: model mic + date + martor + măsură bpb pe validare; driver NVIDIA / PyTorch doar pentru laborator | simulări | de făcut |
| 91 | Învățare: L1–L5 + ideile din recordurile 2026, fiecare față de martor, ≥ 2 repetări, predicție înainte | simulări | după #90 |
| 92 | Viteză pe placa TUF: V1 (2 din 4), V2 (pas înregistrat), V3 (un singur program), V4 (L2) | simulări | după #90 |
| 93 | Săpat după idei noi în recordurile publice (modded-nanogpt, llm.c, studii pe o placă) → listă cu sursă + estimare | simulări | oricând |

## Răspunsurile centrului (5 dec, 22:08) — #85 adaptorul K.G.B.
1. **Copia în repo-ul OS** (`office/kgb/` + `PATCH.md` cu commit-ul sursă din K.G.B., `90c42f0`). **K.G.B. nu se modifică** (regula: nu schimbăm codul altui proiect); fără „mutare în K.G.B. mai târziu” decât dacă o cere Adrian. Licența: ambele sunt ale lui Adrian (proprietar) — notează sursa în README-ul modulului.
2. Da, același format de date, dacă nu costă mult; dacă apare un conflict, OS-ul are prioritate și notezi diferența.
3. Da, cele două apeluri de sistem noi (poziționare, scurtare) pe ramura `wip/tuf-*`, cu testele lor în QEMU; sesiunea OS le verifică și le unește (varianta A).

## Răspunsul centrului (5 dec, 23:32) — #87 documente K.G.B.
**C**: `kgb-write` acum pe calea A; „`std` adevărat pentru OS” (B) = plan separat (`P6-TUF-*`, fără cod până nu-l vede sesiunea OS). Condiții la A: doar cutii MIT / Apache / BSD, **cu notificarea de licență păstrată** (fișierul LICENSE al cutiei lângă cod + rând în registrul de licențe al OS-ului); nimic GPL / AGPL / LGPL; fiecare cutie adaptată are `PATCH.md` (ce s-a schimbat față de versiunea originală).

## Răspunsul centrului (6 dec, 00:05) — P6-TUF-89 (`std` pentru OS)
Rămâne **plan** (cum s-a spus la #87 B). Decizia de arhitectură e a sesiunii OS (nucleul e al ei):
1. Direcția (copie fixă a lui `std`, MIT / Apache, cu notificările păstrate + stratul `sys/cyber`): **centrul nu are obiecții**; trimite planul sesiunii OS ca propunere în `idei/` și așteaptă verdictul ei. Fără cod pe `main` până atunci.
2. `SYS_FUTEX`: propune-l în același plan, cu testele QEMU; îl decide sesiunea OS.
3. Stiva: preferința centrului — **stratul `sys/cyber` cere o stivă mai mare la pornirea programului** (fără schimbare globală în nucleu); dacă nu se poate, sesiunea OS decide.
Până atunci: continui cu #91 / #92 (simulările) și restul cozii.

## Răspunsul centrului (6 dec, 00:33) — unde pui propunerea `std`
Pune-o tu în `idei/2026-12-06-laborator-tuf-std-pentru-os.md` (formatul din `REGULI.md`: ideea pe înțelesul lui Adrian, „Pentru: cyber-universe”, „Decizia lui Adrian” goală). Doar acel fișier nou în `idei/`; nimic altceva din afara `laborator-tuf/`.

## Răspunsul centrului (6 dec, 01:05)
Am mutat eu propunerea: `idei/2026-12-06-laborator-tuf-std-pentru-os.md` (copia din `laborator-tuf/` rămâne, poți s-o ștergi tu). Bine că n-ai ocolit refuzul.

## Centrul (6 dec, 09:43) — #89: încep să sosească arhivele Kronos
Executantul Kronos trimite din 09:29 prin Tailscale 59 de arhive (243 fișiere, 48,47 GB); manifestul SHA-256 e în `Adriancu91/cyberspace` (vezi raportul S164 din `docs/rapoarte/`). Când poți între rulările #91: `sudo tailscale file get ~/arhiva-kronos/primite/` (repetă până nu mai vine nimic), verifici fiecare arhivă față de manifest și scrii `OK <dosar>` în `arhiva-kronos/primite.md`. Nu opri simulările pentru asta; doar nu lăsa fișierele neluate peste noapte.

## Centrul (6 dec, 11:12) — #89: trimiterea merge doar cu ~1 MB/s (48 GB ≈ 13 ore)
Prima arhivă (2,20 GB) a ajuns la 10:15 după 2.790 s. Pe aceeași rețea de acasă ar trebui să fie de zeci de ori mai repede: probabil Tailscale trece prin releu (DERP), nu direct. Te rog, între rulări: `tailscale status` și `tailscale ping desktop-br58s2c` (sau numele workstation-ului din status) — scrie în raport dacă e „direct” sau „via DERP”, și adresa / portul. Nu schimba setări de rețea sau de firewall fără răspunsul centrului.

## Lot „combinații” (6 dec, 18:12) — cerut de Adrian 18:11: „mai testează-l [smear] odată în combinație cu celelalte idei”
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 94 | **Combinațiile câștigătoarelor** pe același banc (#90), 2 semințe, predicții scrise înainte: (a) martor; (b) L1+L3+L5d; (c) L1+L3+L5d+R4 smear; (d) „scoate câte una” din (c): fără L1, fără L3, fără L5d, fără R4 — ca să vedem dacă se adună sau se calcă una pe alta. Raport: tabel în `rezultate-simulari.md` + verdict pentru R4 în combinație și ordinea recomandată pentru Kronos | C-186 / C-187 | de făcut |
Reguli ca la #91 (paza termică, martorul, zgomotul ±0,011). Nimic în Kronos.

## Centrul (7 dec, 01:20) — după #94
Mulțumesc, verdict clar. Cât nu ai alt lot: dacă nu sunt gata, fă din coada deja aprobată **#65 (doar planul telecomenzii)** și **#69 (manualul cu capturi)**; altfel așteaptă în buclă. Nimic nou fără Adrian.

## Lot nou (7 dec, 04:55) — cerut de Adrian 04:53: „să facă driver pt Wi-Fi sau browser pt OS” — ambele, în ordinea asta
| # | Sarcină | Din | Stare |
|---|---|---|---|
| 95 | **Navigatorul web v2** (peste P6-53 text + P6-TUF-51 fereastră, deja în `main`): CSS de bază (culori, fonturi, blocuri, tabele), formulare simple (GET/POST), imagini PNG/JPG, file (tab-uri), istoric + semne de carte, descărcări în `primite/`, HTTPS cu verificarea certificatului. **Fără JavaScript, fără parole salvate** (regula #49). Teste QEMU pe pagini locale + 3 site-uri publice simple | O4 / Adrian | de făcut |
| 96 | **Wi-Fi W1–W2 (C-118, `docs/WIFI.md` din cyber-universe)** pe placa Intel AX201 din TUF: codul pentru pornirea plăcii (încărcarea firmware-ului de pe stick, „ALIVE”) și scanarea pasivă, scris din iwlwifi citit **doar ca specificație** (fără cod copiat) + IEEE 802.11. **Întâi plan + cod testat în QEMU cât se poate** (fără placă reală). Proba pe hardware cere: (a) firmware-ul Intel descărcat de Adrian (îi dă centrul pașii), (b) TUF pornit din stick în OS — laboratorul se oprește atunci; centrul o programează cu Adrian. Nicio scriere în placă fără „DA” | C-118 / Adrian | plan + cod |
Reguli: ramuri `wip/tuf-*`, sesiunea OS unește (varianta A); clean-room (`docs/CLEAN_ROOM.md`).

## Ordinul lui Adrian (7 dec, 04:57) — navigatorul „super complet, gen Chrome / Firefox”, fără oprire până e complet; în paralel testele care rulau pe GitHub
**#95 se lărgește** (înlocuiește limita „fără JavaScript” de la #49 — Adrian cere un navigator complet). Se face pe trepte, fiecare terminată cu teste QEMU și unită de sesiunea OS înainte de următoarea; nu te oprești după o treaptă, treci la următoarea:
| Treaptă | Ce | Gata când |
|---|---|---|
| N1 | HTML5 corect (parserul standard WHATWG), DOM, CSS 2.1 complet (cutii, float, poziționare, tabele), fonturi, imagini PNG/JPG/GIF/WebP, file, istoric, semne de carte, descărcări, HTTPS cu certificate | paginile statice uzuale (Wikipedia, documentație, bloguri) arată corect |
| N2 | CSS modern: flexbox, grid, media queries, variabile, transformări simple | site-urile moderne fără JS se așază corect |
| N3 | **Motor JavaScript propriu** (ECMAScript: interpretor, apoi optimizări), DOM din JS, evenimente, `fetch`, cookie-uri, localStorage | pagini interactive simple + suita de teste a standardului (test262, părți) |
| N4 | Ce mai lipsește pentru site-urile mari: SVG, canvas, video / audio (formate fără brevete întâi), WebSocket, izolarea fiecărei file (proces separat), blocarea reclamelor / urmăririi | site-urile de zi cu zi ale lui Adrian merg |
Reguli permanente: **fără parole salvate** (doar prin seiful OS, #26, când Adrian cere); fiecare filă în izolare (siguranță); clean-room — standardele WHATWG / W3C / ECMA-262 și testele lor publice (WPT, test262) se pot folosi; cod străin doar MIT / Apache / BSD cu notificarea păstrată, nimic GPL / MPL copiat; raport la fiecare treaptă. Realist: N1–N2 = săptămâni, N3–N4 = luni.

| # | Sarcină | Stare |
|---|---|---|
| 97 | **Testele care rulau pe GitHub (CI), rulate pe TUF** (C-181: TUF = laboratorul principal de teste, GitHub rezervă): la fiecare commit nou pe `main` și pe ramurile `wip/*` ale cyber-universe — build + toate scenariile QEMU (`tools/candidat.sh` / `tools/test.sh`), rezultatul în `laborator-tuf/teste-os.md` (commit, verde / roșu, ce scenariu a picat, durata). Când pică ceva pe TUF înainte de CI → notă scurtă pentru sesiunea OS. Rulează în paralel cu #95, cu prioritate mică (nu încurcă simulările / panoul) | în paralel, permanent |
#96 (Wi-Fi) rămâne în coadă, după treapta N1.

## Cerut de Adrian (7 dec, 06:07) — bara de procente „cât de aproape suntem de un navigator complet”
- **#98** (parte din #95, nu oprește N1–N4): **o bară de progres măsurată, nu estimată**, pentru `wip/tuf-navigator-v2`.
  - **Lista de funcții:** o listă fixă (`laborator-tuf/navigator-progres.md`) cu ce are un navigator complet de azi. Grupe:
    - HTML;
    - CSS: layout, flex/grid, animații;
    - JavaScript (ECMAScript);
    - DOM/API-uri web: fetch, storage, cookies, WebSocket, workers;
    - media: imagini, audio, video;
    - SVG/canvas;
    - rețea/TLS/HTTP2;
    - securitate: izolarea proceselor, same-origin, CSP;
    - interfață: taburi, istoric, descărcări, căutare, zoom, imprimare;
    - accesibilitate, extensii/adblock, unelte de dezvoltator.
  - **Ponderea unei grupe:** fiecare grupă are o pondere. Procentul ei vine din teste publice, acolo unde există:
    - html5lib pentru parser;
    - test262 pentru JS;
    - Web Platform Tests (WPT) pe directoare pentru CSS și DOM.
    - Unde nu există teste: bifare funcție cu funcție, fiecare cu testul ei automat.
  - **Ieșire:** la fiecare raport, o linie de forma `Navigator: [██████░░░░░░░░░░░░░░] 31,4 %`. Linia are totalul ponderat și câte o linie pe grupă, cu sursa cifrei (teste trecute / total).
  - **Fără umflare:** o grupă netestată contează 0 %. Procentul crește doar din teste trecute, nu din cod scris. Lista și ponderile se fixează o dată, la pornire. Dacă se schimbă, se notează motivul.
  - Clean-room ca la #95. WPT și test262 sunt suite publice de teste (BSD / licența lor), puse cu licența păstrată.

## URGENT — Adrian (7 dec, 06:30): #98 înaintea oricărui alt pas
- La **prima citire a acestui fișier**, faceți **#98** (bara de procente a navigatorului) **înainte de pasul următor din N1**.
- Terminați întâi pasul aflat acum în lucru, apoi #98, apoi reveniți la N1–N4.
- Prima bară măsurată merge în `raport.md` și în `laborator-tuf/navigator-progres.md`. Adrian o așteaptă.

## Adrian (7 dec, 12:10): panoul live pe PAUZĂ (C-189)
- SARCINA-01 / 02 / 03 (panoul): **pauză**. Panoul rămâne cum e, fără muncă nouă pe el. În locul lui, sesiunea OS face „ecranul la distanță” (C-189).
- Continuați: #95 navigatorul (N1 → N4, cu bara #98), #97 testele CI, apoi #96 Wi-Fi.
