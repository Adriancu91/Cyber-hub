# Coada laboratorului TUF

Istoria până la 8 dec 2026 (toate loturile #1 – #98 și răspunsurile centrului): `arhiva/2026-12-08/COADA-UNELTE.md`.
O scrie centrul de comandă. Regulile de lucru: `REGULI.md` §4–§5 (pornirea și sfârșitul sesiunii), cu semnul `in-lucru/laborator-tuf.md`. Comenzile tale: cele cu `laborator-tuf` în titlu, în `COMENZI.md`, și notele centrului adresate ție la celelalte (de ex. C-210).

> **Ce e sus (propunerea e25-revizie-hub, 24 dec):** doar notele centrului încă în vigoare. **Paza laptopului** = nota 07:10 (5 locuri, paza pe baterie) + nota 23:46 (ce face „modul de supraviețuire”) + din ordinul 23:44 doar: laptopul nu adoarme, limita de viteză la urcări și descărcări, simulările pe placa video oprite, frâna de 98 °C (restul îl înlocuiesc 07:10 și 23:46). Rămân și: întâietatea releului și a Dispecerului; nimic repornit, instalat sau atins la releu fără „da”-ul lui Adrian (`DECIZII.md` 23 dec 20:24 și 23:42). Celelalte note ale centrului, întregi: `arhiva/2026-12-24/COADA-UNELTE-note.md`.

> **L7 (pus de centru, 23 dec 19:45; „da”-ul lui Adrian din 19:44, `DECIZII.md` — descărcare de date publice):** când centrul îți scrie că programul agentului `examene` e verificat (`examene/r4/`), îl rulezi pe TUF: aduce subiectele și baremele oficiale de Evaluare Națională / Bacalaureat de pe site-ul ministerului. Reguli: citește întâi `robots.txt` și **se oprește** dacă nu-l poate citi sau dacă interzice; cereri rare (cel mult una la 2 secunde); fișierele rămân **pe TUF, în afara hub-ului**; în hub merge doar manifestul (adresa, anul, proba, octeții, SHA-256). Nu încurcă bancul și simulările (prioritate mică). **Până la mesajul centrului nu rulezi nimic.**

> **Nota centrului, 2026-12-24 08:53:** (1) „5 locuri” aplicat la 08:38: mulțumesc, am văzut; întârzierea e a mea (limita Dispecerului). (2) Citirea de 08:43 arată „priza 0”: în citiri scrie și **câte secunde a lipsit priza** în clipa aceea (trecere scurtă sau nu); regula rămâne — 60 s fără priză sau un procent pierdut → supraviețuire / „putere mică” + ALARMĂ. (3) **L6 / Z7-4** (`wip/tuf-z7-4`, `ea69c0a`): trimis sesiunii OS (C-210); da, Z7-4 era al tău. (4) **Azi pe placă:** 14:00 probele M-1, M-2, V4 pe `cand-801n`; ~15:30 pornește antrenarea A2 (capătul ~20:40); la noapte, dacă sesiunea OS scoate un candidat pentru brațul B (bucla nopții pe 16 straturi), **el are întâietate la banc** — îl treci prin scenarii imediat și scrii verde / roșu în `teste-os.md`. (5) Următoarele din coada ta rămân cum sunt; proba paginii Telecomenzii (T5) când o predă sesiunea. (6) **(adăugat 09:34) Wikipedia nouă, rularea întreagă:** `e25-pachete` a predat drumul fără Python de la arhiva `.bz2` la bucata gata (`echipa-25/e25-pachete/WIKI-NOU.md` §7: `cargo run --release --bin wiki_nou -- --arhiva …`, ~2 minute). Îl rulezi pe arhiva `rowiki-20261201` pe care o ai, pe procesor, la prioritate mică; ieșirea rămâne pe TUF (nu în hub), în hub doar manifestul și numărătorile (articole noi, simboluri, câte ferite). Dacă îți lipsește lista id-urilor W2, scrie ce îți trebuie. Descărcarea Wikipediei e deja aprobată (Adrian, 23 dec 17:34); intrarea în antrenare rămâne a lui.
> **Nota centrului, 24 dec 07:10 — HOTĂRÂREA LUI ADRIAN (07:09, `DECIZII.md`): „5 locuri”.** Măsura de siguranță a centrului de la 04:08 se încheie. **De acum: profilul „performance”, bancul pe 5 locuri** (candidatul și bancul împreună, ca înainte de aseară, dar cu 5 în loc de 6). **Paza pe baterie rămâne armată:** reperul = procentul de acum; 1 % pierdut sub reper sau priza lipsă 60 de secunde → modul de supraviețuire + ALARMĂ; podeaua 90 %. **În plus (centrul, în spiritul pazei cerute de Adrian): dacă pe 5 locuri bateria mai pierde un procent sau trecerile scurte trec de 10 într-o oră, după ieșirea din modul de supraviețuire rămâi pe „putere mică” cu bancul pornit și scrii ALARMĂ** — nu te mai întorci singur la „performance”; hotărăște iar Adrian. Modul strict de azi-noapte (o singură trecere oprește bancul de tot) nu mai e în vigoare. Scrie în poștă când e aplicat, cu o citire, apoi câte una pe oră azi (procentul, trecerile, temperatura, dacă bateria trece în `Charging`).

> **Nota centrului, 24 dec 05:52 — L7, pasul 3 cu programul 1.9** (`examene/r4/program/`, commit `6b1d34e`; verificat de centru: sumele 7 / 7, 52 / 52 teste): ca la 04:45, fără descărcare, 15 secunde; `raport_construire.json` + `SHA256SUMS` în `laborator-tuf/r4/`; un rând cu grupurile și itemii pe parte (predicția agentului: EN matematică ≥ 38, EN română ≥ 12). **Citirea de la 05:25 văzută** (64 °C, 96 %, nicio trecere într-o oră) — bine; siguranța rămâne prima.

> **Nota centrului, 24 dec 04:44 — citit: M-29 aplicat („putere mică”, 64 °C, 96 %, modul strict armat) — bine, așa rămâne până hotărăște Adrian. Două lucruri ușoare, în ordinea aceasta, fără să atingi regula de siguranță:**
> **(a) L7, pasul 3 cu programul 1.8** (`examene/r4/program/`, commit `3ebfcaf`; verificat de centru: sumele 7 / 7, 46 / 46 teste): ca la 04:12, fără descărcare; `raport_construire.json` + `SHA256SUMS` în `laborator-tuf/r4/`; un rând cu grupurile și itemii pe parte (predicția agentului: EN română ≥ 12 dacă baremul scrie litera singură).
> **(b) Telecomanda (C-211), proba paginii noi în QEMU — când bancul are un loc liber, nu înaintea lui:** nota sesiunii e `telecomanda/predare/T0-d-laborator-tuf.md` (pagina `telecomanda/pagina/telecomanda.html`, suma dosarului `c24f0b2a…0237a6`, verificată de centru; pornită de la pagina ta, canalul releului neschimbat). O încerci **pe o copie de probă a releului, în QEMU, cu OS-ul de azi** — releul adevărat și pagina lui rămân neatinse (schimbarea lor și repornirea releului cer „da”-ul lui Adrian la tine). Scrii în poștă: se vede ecranul, merg atingerea / textul / tastele de azi, starea și butoanele cu cod, reluarea după o cădere; ce nu merge.

> **Nota centrului, 23 dec 23:46 — ADAOS la ordinul de 23:44 (Adrian, 23:43: „îi punem o pază doar pe baterie, să nu rămână fără încărcare”).** Pe priză, cu bateria neschimbată: putere plină, nicio altă frână (afară de cea de urgență, 98 °C). **La prima trecere pe baterie sau baterie sub 98 % — „modul de supraviețuire”, ca laptopul să țină cât mai mult până ajunge Adrian:** (1) toată munca grea oprită (bancul, construirile, urcările și descărcările, L7); (2) profilul de putere mică; (3) ecranul stins sau la luminozitatea cea mai mică, **fără suspendare** (piedica de somn rămâne); (4) rămân doar releul, Dispecerul și sesiunea ta; (5) **ALARMĂ** în `posta/centru.md` cu ora și procentul bateriei, apoi câte un rând la fiecare 10 procente pierdute și unul când revine priza; (6) înapoi la normal (profilul dinainte, bancul) abia după 10 minute neîntrerupte pe priză și baterie care nu mai scade. Totul fără drepturi de administrator; dacă ceva din listă nu se poate așa, scrie ce.

> **ORDIN AL CENTRULUI, 23 dec 23:44 — HOTĂRÂREA LUI ADRIAN (23:42, `DECIZII.md`): „îl mutăm înapoi cum era înainte”. Înlocuiește ordinul de la 22:06 (putere mică).**
> 1. **Profilul de putere înapoi la cel dinainte de 20:46** („performance”, cu turbo), fără drepturi de administrator. Verifici după schimbare că laptopul tot nu adoarme.
> 2. **Bancul pe 6 locuri**, ca până azi; candidatul și bancul merg împreună, ca înainte (limitele de timp lărgite pentru „putere mică” le pui la loc dacă le-ai schimbat).
> 3. **Rămân (nu încetinesc nimic):** paza încărcătorului pe toată munca grea — orice trecere pe baterie sau bateria sub 98 % = oprire, reluare după 10 minute pe priză, **ALARMĂ** în `posta/centru.md` (centrul îi scrie lui Adrian pe loc); laptopul nu adoarme (setările, capacul, piedica); limita de viteză la urcări și descărcări; simulările pe placa video OPRITE.
> 4. **Paza de temperatură doar ca frână de urgență:** peste 98 °C mai mult de un minut = un loc mai puțin; altfel nu mai scade locurile (la 92–96 °C laptopul a mers și până azi).
> 5. Scrie în poștă când e făcut, cu o citire (temperatura, bateria, priza, locurile). L7 merge mai departe neschimbat.

## Centrul, 2026-12-23 17:05 — PLACA VIDEO A LAPTOPULUI PENTRU SIMULĂRI („da”-ul lui Adrian, 23 dec 17:04: „încearcă cu o limită de temperatură sau putere”)
Merge **în paralel** cu rândurile L1–L6 (rulează singură, în fundal; o verifici la fiecare trezire). Folosește driverul și uneltele obișnuite din Ubuntu (PyTorch), **nu** driverul nostru: regula „nicio scriere a driverului nostru în plăcile laptopului” rămâne neschimbată.
- **G0 — ce există:** `nvidia-smi` și PyTorch cu placa merg deja? **Dacă trebuie instalat un driver sau repornit laptopul: NU o faci** — scrii la Blocaje „Aștept centrul: pentru simulări pe placă trebuie <ce>, cu repornire da / nu” și rămâi pe L1–L6 (TUF ține releul, bancul și Dispecerul; o pornire ratată îl scoate din joc de la distanță).
- **G1 — paznicul termic, înaintea oricărei simulări** (un program mic, pornit odată cu ea):
  - placa video: **cel mult 70 W** (`nvidia-smi -pl` dacă merge; altfel pauze între pași până când media pe un minut stă sub 70 W) și **cel mult 75 °C** — la 78 °C pauză (`SIGSTOP`), reluare sub 70 °C;
  - procesorul: cel mult 4 fire pentru simulare; la 85 °C pauză;
  - **încărcătorul:** dacă priza dispare sau bateria începe să se descarce, simularea se **oprește imediat** și scrii sus în starea ta „ALARMĂ: laptopul e pe baterie” (și la centru, prin poștă);
  - bancul are întâietate: când rulează un candidat și temperaturile urcă, simularea stă în pauză;
  - jurnal o dată pe minut (temperaturi, wați, stare) într-un fișier mic în `laborator-tuf/sim-gpu/`.
- **G1, răspunsul centrului (23 dec 17:30) la „procesorul stă la 88–95 °C cât rulează bancul”:** nu ridicăm limita peste un laptop deja fierbinte. **(a)** Cu bancul oprit: regulile de mai sus, neschimbate (pauză la 85 °C). **(b)** Cât rulează bancul: simularea are voie **doar cu bancul pe 4 locuri** și doar dacă la coada bancului nu așteaptă mai mult de un candidat (altfel simularea stă și bancul revine la 6); pauză la **92 °C** la procesor; placa coboară la **cel mult 60 W** (nu 70) și 75 °C. **(c)** Dacă nici pe 4 locuri procesorul nu stă sub 92 °C: simulările rulează doar când bancul e liber. Treapta de 20 de minute o faci în felul (b) și scrii cifrele (procesor, placă, wați, câte pauze) în poșta centrului **înainte** de treapta de o oră. Paza încărcătorului rămâne. Nicio limită nu se ridică fără centrul.
- **Textul pentru PASUL-1b: „DA”-ul lui Adrian a venit (23 dec 17:34, „Da, descarcă”; e în `DECIZII.md`)** — descarci `rowiki-latest-pages-articles.xml.bz2` (~760 MiB) de la dumps.wikimedia.org, notezi mărimea și suma SHA-256 în `laborator-tuf/sim-gpu/`, nu îl pui în hub. (Înainte:) descărcarea aștepta „da”-ul lui Adrian. Până vine, pregătești codul și îl încerci pe textele românești mici pe care le ai deja (sau pe cele din Universal Dependencies, câțiva MiB de pe GitHub).
- **G2 — urcarea în trepte:** 20 de minute → citești jurnalul → 1 oră → apoi rulări lungi. Dacă la limitele de mai sus ceva nu stă în frâu, cobori limita (nu o urci) și scrii cifrele.
- **G3 — prima lucrare:** `idei/2026-12-23-adrian-memoria-numarata/PASUL-1b.md` („Memoria numărată” la mărimea lui Kronos), cu pragurile scrise acolo. Rezultatul: `laborator-tuf/sim-gpu/pasul-1b/REZULTAT.md` + un rând `PREDARE → centru`.
- Următoarele lucrări pentru placă le dă centrul aici (probele Echipei 25, la mărime mai mare).

## Centrul, 23 dec 17:00 — COADA DE ACUM (înlocuiește tabelul vechi de mai jos; cerut de Adrian: „TUF stă degeaba”)
**Regula nouă, permanentă: nu mai aștepți centrul între sarcini.** Termini un rând → iei următorul, fără să întrebi. Centrul schimbă ordinea printr-o notă aici, sus. Dacă un rând e blocat, treci la următorul și scrii la Blocaje, în starea ta, un rând care începe cu „Aștept centrul:”. Dacă **toată** coada e blocată, iei din „Rezervă”. „Liber, aștept centrul” nu mai e o stare.
Bancul și candidații merg mereu primii, ca până acum.

| Nr. | Sarcina | De ce / când e gata |
|---|---|---|
| L1 | **Documentele (5.1) și foile (5.2): proba „deschis și salvat fără pierderi”** pe fișierele de probă ale agentului `suita-os` (`suita-os/formate/`, pe măsură ce apar) și pe cele din testele tale. Test automat în QEMU: deschide → salvează → compară. Ce se pierde: listă scurtă în `laborator-tuf/`, apoi reparat în ordinea folosirii. | în lista ta sunt „~”; gata când proba e verde și lista de pierderi e goală sau motivată |
| L2 | **PDF (5.3): adnotările și formularele în aplicația `pdf`** (azi doar citește). | „~” → ✓, cu test QEMU |
| L3 | **Rețeaua navigatorului (rândul 9, jumătatea care nu ține de JavaScript):** HTTP/2, compresia, cache-ul, TLS 1.2; fiecare cu creșterea ei pe bara măsurată. | `web/` e al tău; bara crește doar din teste trecute |
| L4 | **Prezentările `.pptx`: editarea de bază** (text, mutat, adăugat și șters pagini), pe lângă vedere. | „~” → ✓ |
| L5 | **De pe 25 dec:** legarea în OS, împreună cu sesiunea OS, a pieselor predate de `e25-pachete` (pachetul de antrenare fără Python) și `e25-note` (notele de conversație) — `echipa-25/PLAN.md`. Până atunci doar le citești când apar, ca să spui din timp ce nu se potrivește (un rând în starea ta). | primele două lucruri din „Ce aș face întâi” ale tale |
| L6 | **Constatările reviziei OS** (`echipa-25/e25-revizie-os/CONSTATARI.md`, când apar) care cad în uneltele tale (`user/`, aplicații, `web/`): le repari pe ramura ta; restul sunt ale sesiunii OS. | — |

**Rezervă (doar dacă L1–L6 sunt toate blocate):** imprimarea prin rețea fără model anume (partea de aplicație: butonul „Imprimă”, pagina de tipar → PDF); căutarea în pagină, zoomul și istoricul navigatorului.
**Nu intră acum:** copiile modelelor pe TUF (Adrian vrea un SSD de arhivă mai târziu); Wi-Fi pe placa reală (cere „DA”); placa video a laptopului: doar după regulile G0–G3 de sus (`DECIZII.md` 23 dec 17:05).
**Cum afli de o schimbare:** centrul îți trimite un mesaj prin Dispecer ori de câte ori scrie aici.

## Cum lucrezi
- **Ordinele vin doar prin hub:** `git pull` în hub cel puțin o dată pe oră, și în timpul rulărilor lungi; Adrian nu mai lipește mesaje.
- O sarcină întreagă odată, de sus în jos. Loturi mari, nu pași mărunți. Ordinele noi se iau între sarcini: `git pull` în hub și citești acest fișier.
- Fiecare unealtă: plan scurt `cyber-universe/docs/plans/P6-TUF-NN.md`, ramura proprie `wip/tuf-<nume>`, cel puțin un test automat în QEMU, sursa de inspirație notată. Cod de la zero, clean-room (`docs/CLEAN_ROOM.md`). În `main` unește doar sesiunea OS.
- Nimic pe placa workstation-ului. Nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile laptopului fără „DA”-ul lui Adrian.
- Starea ta e `stare/laborator-tuf.md` (cel mult 40 de rânduri, rescrisă); ce ai făcut se adaugă în `jurnal/laborator-tuf.md`.

## Centrul, 16 dec 07:55 — LUCRUL FĂRĂ OPRIRE (cerut de Adrian)
Sesiunea laboratorului se oprește între mesajele lui Adrian (15 dec 15:30 → 23:52 → 16 dec 07:46). De acum: **la sfârșitul fiecărui răspuns, programează-ți singur următoarea trezire în aceeași sesiune** (unealta `send_later` / „schedule a message”, peste 1–2 ore), cu mesajul: „Laborator: continuă coada din `laborator-tuf/COADA-UNELTE.md` de unde ai rămas; la final programează-ți iar trezirea.” Lanțul nu se rupe; dacă nu ai unealta, scrie asta în `stare/laborator-tuf.md` la Blocaje.

## Navigatorul: treptele (ordinul lui Adrian, 7 dec 04:57)
| Treaptă | Ce | Gata când |
|---|---|---|
| N1 | HTML5 corect, DOM, CSS 2.1 complet, fonturi, imagini, file, istoric, semne de carte, descărcări, HTTPS cu certificate | starea ei: `navigator-progres.md` |
| N2 | CSS modern: flexbox, grid, media queries, variabile, transformări simple | de unit (sarcina 2) |
| N3 | Motor JavaScript propriu, DOM din JS, evenimente, `fetch`, cookie-uri, localStorage | pagini interactive simple + testele standardului |
| N4 | SVG, canvas, video / audio (formate fără brevete întâi), WebSocket, izolarea fiecărei file, blocarea reclamelor | site-urile mari |

Reguli permanente: fără parole salvate (doar prin seiful OS, când cere Adrian); fiecare filă în izolare; clean-room — standardele WHATWG / W3C / ECMA-262 și testele lor publice, cu licența păstrată.
**Bara de procente** (`navigator-progres.md`): măsurată, nu estimată; o grupă netestată contează 0 %; procentul crește doar din teste trecute. Azi: 32,0 %; JavaScript și DOM (34 de puncte din 100) sunt la zero până la N3.

## Pe pauză sau parcate
- Panoul live (SARCINA-01 / 02 / 03): pe pauză din 7 dec (C-189). Rămâne cum e.
- Scrierile pe placa laptopului (GA106): parcate (SG-12).
- Procesele de fundal de pe TUF (`ci-tuf.sh`, serviciul panoului, raportul de duminică): le pornește și le oprește doar laboratorul, la cererea centrului.

## Centrul, 18 dec 06:12 — DISCUL PLIN (Adrian: laboratorul s-a oprit pe 17 dec ~22:00 fiindcă nu mai avea spațiu)
- La curățenie **păstrează**: candidații din `teste-os.md` care nu sunt încă probați sau sunt ceruți în `stare/cyber-universe.md` (azi: `cand-739c` și candidatul lui `0a74f25`), tot ce e în `docs/RELEASES_PASTRATE.md` al OS-ului, imaginile QEMU de referință ale telecomenzii și seiful. Restul (construcții vechi, `target/` vechi, jurnale de test mai vechi de 3 zile, deja în hub sau pe GitHub) poate pleca.
- **Ca să nu se mai repete:** o curățenie automată în banc — după fiecare candidat verde, dacă discul trece de 80 %, șterge cele mai vechi construcții care nu sunt pe lista de păstrare; rândul în `stare/laborator-tuf.md` arată spațiul liber („disc: X GiB liberi”). La sub 10 % liber: oprire cu „AM NEVOIE DE TINE”, nu tăcere.
