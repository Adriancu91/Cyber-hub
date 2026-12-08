# Ecosistemul Cyber Universe — ce au alții, ce avem, ce nu are nimeni

**Document viu** (coada #66). **Început: 2026-12-05 19:58 · adus la zi: 2026-12-08 12:45 (ora României)** · scris de sesiunea „Laborator TUF”.

**La 8 dec:** toate ramurile `wip/tuf-*` ale uneltelor sunt unite în `main`. Singura ramură neunită e `wip/tuf-navigator-n2` (172 de commit-uri, navigatorul N2), care așteaptă sesiunea OS după predarea laboratorului (C-193, pasul 2).
Se actualizează când se termină o unealtă. Starea vine din raportul săptămânal al uneltelor (#64, fila „Unelte” din panou).

**Semne:**
- ✅ = gata și unit în `main`;
- 🔵 = gata, dar doar pe ramura ei `wip/tuf-*` (așteaptă unirea de către sesiunea OS);
- 🟡 = parțial sau doar plan;
- ⬜ = lipsește.

„Testat pe hardware” e altceva: până acum aproape totul e testat **doar în QEMU** (vezi #67 și #68).

## Partea 1 — ce are orice sistem bun (Windows, macOS, Ubuntu) și cum stăm

### Fișiere și disc
| Unealtă | La noi | Unde |
|---|---|---|
| Gestionar de fișiere (adresă, previzualizare, sortare, tab-uri) | ✅ | `files` (#8) |
| Coș de gunoi | ✅ | #2 |
| Căutare în fișiere (nume + conținut) | ✅ | `cauta` (#30) |
| Hartă a spațiului pe disc | ✅ | `harta` (#12) |
| Discuri și partiții (doar citire) | ✅ | `discuri` (#27) |
| Arhive ZIP / TAR / GZ | ✅ | `arhive` (#14) |
| Comparare de fișiere și dosare | ✅ | `diferente` (#61) |
| Copii de rezervă | ✅ | `copii` (#39) |
| Sincronizare între calculatoare | ✅ | `sinc` (#33), OS ↔ TUF |
| Restaurare de probă a copiilor (verificare) | ⬜ | ideea 18 de mai jos |
| Formatare / scriere de imagini de disc | ⬜ | intenționat lăsat deoparte (riscant) |

### Aplicații de zi cu zi
| Unealtă | La noi | Unde |
|---|---|---|
| Editor de text (căutare, înlocuire, tab-uri) | ✅ | `editor` (#18, #43) |
| Editor de documente (titluri, liste, aldine) | ✅ | `documente` (#51) |
| Foi de calcul | 🟡 | `tabele` (#50), doar citire CSV, fără formule |
| Prezentări | 🟡 | `prezentare` (#55), doar imagini, nu diapozitive cu text |
| Cititor PDF | ✅ | `pdf` (#21) |
| Imagini: vizualizare și editare simplă | ✅ | `imagini` (#13), `foto` (#57) |
| Muzică și filme | ✅ | `player`, `video` (#22) |
| Înregistrare audio | ✅ | `inregistrare` (#59), doar în QEMU |
| Captură de ecran | ✅ | `captura` (#16) |
| Înregistrare video a ecranului | ⬜ | — |
| Calculator | ✅ | #15 (testele trec, vezi #64) |
| Notițe | ✅ | `notite` (#17) |
| Ceas, calendar, alarme | ✅ | `ceas` (#20) |
| Agendă și contacte | ✅ | `agenda` (#58), criptată prin seif |
| Navigator web | ✅ / 🔵 | `navigator` (#49), N1 în `main`; N2 (CSS: flex, grid, tabele, poziționare) pe `wip/tuf-navigator-n2`; bara navigatorului 32,0 % (`navigator-progres.md`); fără JavaScript până la N3 |
| E-mail | ⬜ | — |
| Apeluri video, cameră | ⬜ | lipsesc driverele de cameră |
| Imprimare | ⬜ | — |

### Sistem
| Unealtă | La noi | Unde |
|---|---|---|
| Lansator / meniu Start cu căutare | ✅ | `lansator` (#10) |
| Setări pe panouri, cu căutare | ✅ | `settings` (#11) |
| Monitor de sistem (+ oprirea unui proces) | ✅ | `monitor` (#7); istoricul pe 24 h ✅ (#44) |
| Jurnale | ✅ | `jurnale` (#3) |
| Rapoarte când o aplicație cade | ✅ | #9 |
| „Despre sistem” | ✅ | `despre` (#4) |
| Gestionar de dispozitive | ✅ | `dispozitive` (#52) |
| Servicii la pornire | ✅ | #38 |
| Sarcini planificate | ✅ | `planificate` (#62) |
| Actualizări + „repornire necesară” | ✅ | `actualizeaza` (#5) |
| Actualizări automate de securitate | 🟡 | plan (#23) |
| Revenire la versiunea anterioară | ✅ | #6 |
| Magazin de aplicații | 🟡 | `magazin` + plan (#24) |
| Permisiuni pe aplicații | 🟡 | plan (#25) + afișarea din `confidentialitate` (#28) |
| Seif pentru parole și chei | ✅ | `seif` (#26) |
| Ecran de blocare cu parolă | ✅ | `blocare` (#54) |
| Prima pornire (limbă, fus orar, rețea) | ✅ | #32 |
| Profiluri de putere | 🟡 | #29: doar comutatorul, efectul real așteaptă paza termică |
| Teme (întunecat / luminos) | ✅ | #46 |
| Tastatură românească (diacritice) | ✅ | #47 |
| Ajutor / manual, F1 în aplicații | ✅ | `ajutor` (#31), F1 (#48); manualul complet e #69 |
| Raport de sănătate la pornire | ✅ | #45 |
| Mai mulți utilizatori (conturi) | ⬜ | — |
| Accesibilitate (mărire, contrast mare, cititor de ecran) | ⬜ | — |
| Istoricul clipboard-ului | ⬜ | — |
| Desktop-uri virtuale, ferestre lipite pe jumătăți | ⬜ | — |
| Notificări în OS (centru de notificări) | 🟡 | există în panou (#36); în OS doar amintirile pe bară (#62) |
| Somn / hibernare, baterie | ⬜ | — |

### Rețea și la distanță
| Unealtă | La noi | Unde |
|---|---|---|
| Setări de rețea (DHCP / IP fix, DNS, test) | ✅ | #53 |
| Wi-Fi | 🟡 | plan (#34) + codul din `main`; al laboratorului de la C-193; pasul 6, pe placa Intel reală din TUF, doar cu „DA”-ul lui Adrian și firmware-ul descărcat de el |
| Bluetooth | ⬜ | — |
| Firewall (ce porturi ascultă, cine are voie) | 🟡 | listele albe ale consolei și ale panoului; fără o fereastră a lor |
| VPN | ⬜ | Tailscale doar pe TUF |
| Consolă text la distanță | ✅ | `remote` (P6-49 / P6-54), criptată |
| Telecomandă (ecran + mouse) | 🟡 | plan (#65, `P6-TUF-68`) |
| Client Git | ✅ | #60, partea locală; rețeaua urmează |

## Partea 2 — idei pe care nu le are nimeni (propuse de laborator, pentru Adrian să aleagă)

Fiecare pornește de la ce avem deja: Kronos în OS, panoul live, agenții, testele pe placă, hub-ul, stick-ul.
**Greutate:** mic (zile) · mediu (1–2 săptămâni) · mare (luni).

| # | Idee | Ce ar face | Pe ce se sprijină | Greutate |
|---|---|---|---|---|
| U1 | **„Întreabă Kronos” din orice fereastră** | O tastă (de ex. F2) trimite lui Kronos ce e în fereastra din față: textul din editor, pagina PDF, tabelul, jurnalul. Răspunsul vine într-un balon lângă fereastră. Totul local, pe modelul nostru, fără Internet. | Kronos în OS (#42), rezumatul (#63) | mediu |
| U2 | **„Explică-mi ecranul”, în română simplă** | Pentru cine nu programează: o descriere a ce e pe ecran și a ce poți face mai departe („ai un fișier nesalvat; Ctrl+S îl salvează”). | captura (#16), Kronos | mediu |
| U3 | **Fiecare eroare cu „ce faci acum”** | Niciun mesaj de eroare fără pasul următor, scris în română, cu butonul care îl face („stick-ul e plin → deschide Harta discului”). | ajutorul (#31), F1 (#48) | mic–mediu |
| U4 | **Uneltele scrise de agenți, primite doar cu testul trecut** | Descrii o unealtă în cuvinte. Agentul o scrie și o testează singur în QEMU, pe TUF. Ajunge în magazin **doar** cu scenariul ei trecut, iar magazinul arată „testat în QEMU / pe placă”. | laboratorul TUF, `test.sh`, raportul uneltelor (#64) | mare |
| U5 | **Jurnalul de decizii al sistemului, cu „Anulează”** | Fiecare schimbare de setare sau de fișier de sistem e notată: cine (Adrian, un agent, un program), ce și de ce. Lângă fiecare rând, un buton care o întoarce. | coșul (#2), copiile (#39), jurnalele (#3) | mediu |
| U6 | **Ce face agentul acum, la vedere** | O bară subțire arată ce fișier citește sau scrie agentul în clipa asta, cu butonul „Oprește” mereu acolo. | permisiunile (#25), confidențialitatea (#28) | mediu |
| U7 | **Cutia neagră și revenirea singură** | OS-ul ține mereu ultimele secunde de jurnal. Dacă o versiune nouă cade la pornire, următoarea pornire revine **singură** la cea bună și pune raportul în hub. | jurnalul de panică, revenirea (#6) | mediu |
| U8 | **Testează orice PC în 2 minute** | Pornești de pe stick pe un calculator străin. OS-ul face raportul complet: ce merge, ce driver lipsește, temperaturi, disc. Raportul ajunge în hub, fără să scrie nimic pe disc. | `despre` (#4), `dispozitive` (#52), sănătatea (#45) | mic–mediu |
| U9 | **Stick-ul e calculatorul tău** | Setări, seif, proiecte, modele Kronos, totul pe stick: pornești oriunde și ai mediul tău. Plus un **mod musafir** care nu scrie nimic nicăieri. | setările pe stick, seiful, Git (#60) | mediu |
| U10 | **OS-ul verificabil** | „Despre sistem” arată amprenta OS-ului de pe stick și commit-ul din care e făcut. Un clic verifică faptul că e exact cel din repo (construcție reproductibilă). | actualizările semnate | mediu–mare |
| U11 | **Panoul pe telefon ca telecomandă de încredere** | Telefonul (prin TUF) vede starea, testele și ecranul. Butoanele sunt cu „Sigur?” și jurnal, plus un **buton de oprire de urgență** al testelor de placă. | panoul (#1, #36), telecomanda (#65) | mic (urgența) – mare (ecranul) |
| U12 | **Teste de placă la un clic** | Din panou alegi un test de placă dintr-o listă albă și îl pornești. Rezultatul vine în panou, cu „merge mai repede / mai încet decât data trecută”. | ciclul automat, panoul | mediu |
| U13 | **Kronos învață din documentele tale, acasă** | O antrenare mică pe documentele de pe stick, pe placa noastră, fără cloud. Kronos ajunge să scrie în stilul și cu cuvintele tale. | antrenarea pe placă, Kronos | mare |
| U14 | **Rezumatul zilei** | Seara, OS-ul scrie singur ce s-a lucrat: documente, commit-uri, teste, ce a picat. Îl pune în notițe sau în hub. | planificate (#62), rezumatul (#63), Git (#60) | mic–mediu |
| U15 | **„Ce s-a schimbat” după fiecare actualizare** | Lista schimbărilor, în română simplă, scrisă din commit-uri, cu „ce înseamnă pentru tine”. | `actualizeaza` (#5), Kronos | mic–mediu |
| U16 | **Copii de rezervă verificate** | O dată pe lună OS-ul reface de probă o copie de rezervă într-un dosar separat și spune „copia de pe 3 dec se poate reface întreagă”. | copiile (#39), arhivele (#14) | mic |
| U17 | **Comenzi vocale în română, local** | Comenzi scurte („deschide notițele”, „cât e ceasul”) recunoscute pe calculator, fără Internet. | microfonul (#59), Kronos | mare |
| U18 | **Hub-ul ca memorie comună, din OS** | „Întreabă hub-ul” din OS: ce s-a decis, ce lucrează Kronos acum, ultimele teste. Plus scrierea unei note direct din OS. | `gh-ia` / `hub ruleaza`, Git (#60) | mic–mediu |
| U19 | **Sănătatea uneltelor, în OS** | Raportul săptămânal (#64) vizibil și în OS: fiecare unealtă din lansator are un semn mic, „testată azi / pică / netestată pe placă”. | raportul uneltelor (#64), #70 | mic |
| U20 | **Fără date care pleacă pe ascuns** | Un ecran simplu care arată **tot** ce a ieșit din calculator azi: unde, cât și de ce. Dacă nu e acolo, nu a plecat. | confidențialitatea (#28), rețeaua | mediu |

**Primele 5 propuse de laborator** (folos mare, efort mic sau mediu, sprijinite pe ce există):
1. **U3**, erori cu pasul următor: îl ajută pe Adrian zilnic.
2. **U7**, cutia neagră și revenirea singură: protejează testele pe placă.
3. **U8**, testează orice PC în 2 minute.
4. **U16**, copii de rezervă verificate.
5. **U1**, „Întreabă Kronos” din orice fereastră: arată ce face Kronos al nostru.
