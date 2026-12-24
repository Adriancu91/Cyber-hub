# PLAN-OS — drumul până la OS-ul nostru, fără Windows

**Scris de:** centrul de comandă, 13 dec 2026, la cererea lui Adrian (chat, 07:59). **Stăpân:** centrul (doar el schimbă acest fișier).
Sesiunile își iau pașii de aici, în ordinea de la „Pe sesiuni”, și îi trec în coada lor. Starea unui pas o scrie centrul, după ce vede dovada.
Regulile rămân cele din `REGULI.md` (un singur lucru nou pe probă, „da” separat la §7, clean-room). Duratele sunt estimări, nu promisiuni.

## Țintele lui Adrian (13 dec 2026)
| Țintă | Ce înseamnă „gata” |
|---|---|
| **Ț1** Kronos se antrenează în OS | nopțile lui Kronos rulează în OS, cu nota cel puțin cât în Windows, pornite și citite fără Windows |
| **Ț2** Control total de la distanță, cu ecran live | Adrian vede și conduce OS-ul de pe telefon, din orice loc, și cât antrenează placa |
| **Ț3** Navigator complet | site-urile de pe lista lui Adrian merg ca într-un navigator obișnuit |
| **Ț4** Spațiu de lucru pentru cod | din OS: schimbi codul, îl trimiți, testele rulează, versiunea nouă vine înapoi |
| **Ț5** Actualizare direct din OS | versiunile noi ajung pe workstation fără Windows și fără stick scris de mână |
| **Ț6** OS-ul propriu, lucrat din interior | 30 de zile fără Windows; uneltele proiectului și lucrurile de zi cu zi (documente, imprimare) merg în OS |

## Ordinea de lucru (de ce așa)
1. **Etapa 1 — Kronos învață în OS ca în Windows** (Ț1, prima parte). Fără asta, mutarea nu are rost.
2. **Etapa 2 — Telecomanda completă** (Ț2). Înainte să renunțăm la Windows, Adrian trebuie să poată conduce OS-ul de departe.
3. **Etapa 3 — OS-ul stă singur pe workstation** (Ț5 + a doua parte din Ț1). Ț5 vine înaintea Ț4: tot ce urmează se sprijină pe un OS care se actualizează singur.
4. **Etapa 4 — Spațiul de lucru pentru cod** (Ț4).
5. **Etapa 5 — Lucrurile de zi cu zi** (Ț6, prima parte).
6. **Etapa 6 — Fără Windows** (Ț6, finalul).
7. **Linia N — Navigatorul complet** (Ț3) merge **în paralel, de acum**, la laborator și la agentul Navigator (C-199): e cel mai lung drum și nu blochează etapele 1–4.

## Unde suntem azi (13 dec)
- **Există și merg:** antrenarea lungă în OS (400 000 de pași, o noapte), punctele de control, paznicul pe nucleu, regula de căldură, agentul de veghe care scrie în hub; ecranul la distanță (vedere + control, doar în aceeași rețea, cu un client Python); actualizarea de pe GitHub cu revenire automată (de pe stick); desktopul cu zeci de unelte; Git local; aplicația Claude cu unelte; navigatorul fără JavaScript (bara 32 %).
- **Lipsesc:** poarta K1 (nota egală cu Windows); partea „pe bucăți” în OS; drumul de la telefon la workstation din altă locație; pagina de telefon; coada din hub; pornirea implicită în OS; cheia reală de semnare; OS-ul pe SSD; Git cu rețea; motorul JavaScript; `std` pașii 2–4; documentele bogate și foile de calcul; imprimarea; e-mailul.
- **Atenție:** aproape toate uneltele desktopului sunt probate doar în QEMU, nu pe workstation.

---

## Etapa 1 — Kronos învață în OS ca în Windows (zile)
| Nr. | Cine | Pasul | Depinde de | Gata când |
|---|---|---|---|---|
| 1.1 | laborator | publică candidatul `61c14bd` (`cand-673a`; publicarea a picat) | — | apare verde în `teste-os.md` |
| 1.2 | centrul | noaptea repetată, cu reparația P6-444 | 1.1 + „da” Adrian | raport final `TRECE`, 400 000 / 400 000, 20 de rânduri „pe parcurs” |
| 1.3 | Kronos + centrul | pachetul S181 pe `CYBERDATE` și cele 3 texte de validare pe stick | „da” Adrian (scriere pe disc) | sumele se potrivesc cu `PACHET_OS.md` |
| 1.4 | OS + Cyber-GPU | lotul: 12 nu încape în memoria plăcii (lipsesc ~665 MiB) → lot 6 × adunare 4 sau memorie mai puțină | — | proba scurtă: 200 de pași în forma lui Kronos (24 de ferestre pe pas) |
| 1.5 | OS | examenul în OS: notele (română, cod, numere, fabule) calculate pe modelul antrenat, în raport | 1.3 | aceeași notă ca Kronos pe același model (o dată verificat și în Windows) |
| 1.6 | centrul | **K1 la 2 ore** cu pachetul S181 | 1.3–1.5 | română ≤ 1,3503 (marja: decizia lui Adrian) |
| 1.7 | centrul | **K1 de noapte** | 1.6 | română ≤ 1,2818 |
| 1.8 | Kronos | verdictul K1, scris după regula pre-înregistrată | 1.6, 1.7 | raport în `cyberspace` + un rând în hub |
| 1.9 | OS + Kronos + Cyber-GPU | **partea „pe bucăți”** în OS (aduce ~0,02 la notă; e în rețeta de azi a lui Kronos), apoi L3 ca variantă | 1.6 | noapte în OS ≤ 1,2601 (pragul cu bucăți) |

Poarta etapei: 1.7 trecut. 1.9 poate merge în paralel cu Etapa 2, dar trebuie trecut înainte de pasul 3.10.

## Etapa 2 — Telecomanda completă (~1 săptămână)
Workstation-ul și TUF sunt în locuri diferite, iar azi ecranul se vede doar din aceeași rețea. Întâi se alege drumul (decizia D1).
| Nr. | Cine | Pasul | Depinde de | Gata când |
|---|---|---|---|---|
| 2.1 | Adrian | **D1:** drumul de la telefon la workstation — **ales 13 dec: A (releu prin TUF, Tailscale Funnel)** | — | ✓ ales |
| 2.2 | OS + laborator | planul scurt al drumului ales (cine pornește legătura, ce chei, ce se vede în jurnal) | 2.1 | plan în repo, citit de centru |
| 2.3 | OS | telecomanda pornește singură la pornirea OS-ului; legătura o pornește OS-ul spre afară | 2.2 | probă QEMU + pe workstation |
| 2.4 | OS + Cyber-GPU | ecranul rămâne viu **cât antrenează placa**: vedere mereu, control cu gardurile de azi; viteza antrenării scade cel mult 1 % | — | probă pe placă, cu cifra |
| 2.5 | OS | parola unică de control într-o fereastră a desktopului (azi apare doar în consola text) | — | probă QEMU |
| 2.6 | laborator | **pagina de telefon** (în navigatorul telefonului, nimic de instalat): ecranul, atingere = clic, tastatură; butoane cu cod de confirmare: stare, oprește antrenarea, repornește | 2.2 | merge pe telefonul lui Adrian |
| 2.7 | OS | fișiere și text copiat prin telecomandă; 10–15 cadre pe secundă | 2.3 | probă |
| 2.8 | centrul + Adrian | proba: Adrian conduce OS-ul 30 de minute de pe telefon, din alt loc | 2.3–2.6 | deschide o unealtă, scrie un text, vede antrenarea |
| 2.9 | Adrian (la vizită) | urgențe: BIOS „pornește singur după pană de curent”; opțional priza comandată | vizita | notat în `RESURSE.md` |

## Etapa 3 — OS-ul stă singur pe workstation (1–2 săptămâni + o vizită)
Se sprijină pe planul existent `docs/plans/P6-349.md` (C-179), deblocat de proba paznicului pe nucleu din 11 dec.
| Nr. | Cine | Pasul | Depinde de | Gata când |
|---|---|---|---|---|
| 3.0 | OS + laborator + centrul | **puntea Claude ↔ OS** (C-202, Adrian 17 dec 10:10): conector MCP propriu în OS, scos prin releul TUF; Claude din claude.ai (telefon, chat, navigatorul nostru) lucrează direct în OS, fără API | — | centrul citește un fișier și pornește o probă în OS doar prin conector |
| 3.1 | OS | **coada din hub** (P6-351): OS-ul ia singur versiunea (verificată) și rândurile, rulează, scrie rezultatul în hub, ia următorul; după 2 eșecuri se oprește și anunță | — | scenariu QEMU, apoi o zi pe workstation |
| 3.2 | OS | rămâne pornit după listă; după pană sau repornire **reia antrenarea** de la ultimul punct; ține spațiul pe disc (rotește punctele și modelele) | 3.1 | pană simulată în QEMU și o dată pe placă |
| 3.3 | OS | „pleacă în Windows o dată și întoarce-te” (rezerva) | 3.1 | probă pe workstation |
| 3.4 | Adrian (vizită) + centrul | BIOS: OS-ul pornește primul; cheile; **ziua de probă** cu centrul urmărind | 2.8, 3.1–3.3 | o zi întreagă fără Windows |
| 3.5 | OS + laborator + Adrian | **actualizarea din OS** pe workstation: semnată cu cheia reală (cheia: doar Adrian), revenire automată, doar între antrenări, cu „ce s-a schimbat” | 3.1 | o actualizare și o revenire făcute de la distanță |
| 3.6 | OS | **OS-ul pe SSD** (două copii, A și B); stick-ul rămâne de salvare | 3.5 + „da” Adrian | pornește de pe disc; o copie stricată → pornește cealaltă |
| 3.7 | Kronos + OS | **executantul fără Windows:** Kronos scrie antrenările în coadă, OS-ul le rulează și trimite notele; pre-înregistrarea rămâne | 1.7, 3.1 | o antrenare cerută de Kronos, făcută fără Windows |
| 3.8 | Cyber-GPU | verdict după fiecare noapte (căldură, memorie, erori ale plăcii); reîncercarea E10; apoi vitezele | — | 7 nopți cu verdict |
| 3.9 | centrul | procedurile noi: ghidul probelor fără Windows, `RESURSE.md`, alarma la tăcere de peste 30 de minute, copii ale modelelor în afara workstation-ului | 3.1 | scrise și folosite |
| 3.10 | centrul + Adrian | **poarta: 7 zile la rând fără Windows** (antrenări, probe, o actualizare, o pană). Apoi Adrian hotărăște: nopțile sunt ale OS-ului | 1.9, 3.1–3.9 | Ț1 și Ț5 atinse |

## Etapa 4 — Spațiul de lucru pentru cod (1–2 săptămâni)
| Nr. | Cine | Pasul | Depinde de | Gata când |
|---|---|---|---|---|
| 4.1 | OS | **Git cu rețea:** clone, pull, push pe ramuri (niciodată `main`), tokenul din seif; proiectele pe disc (`/disk`) | — | un commit făcut în OS apare pe GitHub |
| 4.2 | laborator | editorul pentru cod: culori pe limbaj, căutare în tot proiectul, arbore de fișiere, diferențe; terminal cu file | — | teste QEMU |
| 4.3 | laborator | `std` pașii 2–4 (ceas, intrare, fișiere, fire) | — | programele Rust obișnuite se construiesc pentru OS |
| 4.4 | OS | **Claude în OS ca agent de lucru:** citește, scrie, face commit și push pe ramură, cu „Da” la fiecare scriere; costul la vedere | 4.1 | o sarcină mică făcută cap-coadă din OS |
| 4.5 | OS + laborator | „construiește și testează” din OS: pornește bancul de pe TUF / GitHub, arată verde sau roșu cu motivul, ia versiunea nouă (3.5) | 4.1, 3.5 | cap-coadă fără Windows |
| 4.6 | OS | hub-ul din OS: stările, deciziile, o notă scrisă din OS | 4.1 | folosit de Adrian |

Limită spusă cinstit: construirea și testele rulează pe GitHub și pe TUF (Linux), nu pe Windows. Construirea **în** OS (compilatorul și testele în OS) e decizia D3, mult mai târziu.

## Linia N — Navigatorul complet (în paralel, de acum; luni)
Laboratorul și agentul Navigator scriu, sesiunea OS unește. Bara măsurată: 32 % (`laborator-tuf/navigator-progres.md`). **N3a și N3b sunt ale agentului Navigator** (C-199, 13 dec; treptele lui: `navigator/COADA.md`); restul liniei e al laboratorului.
| Nr. | Pasul | Gata când |
|---|---|---|
| N3a | motorul JavaScript propriu | testele standardului (test262) |
| N3b | pagina condusă din JavaScript: DOM, evenimente, cereri de rețea, cookie-uri, stocare locală | pagini interactive simple; autentificare pe un site |
| N-rețea | TLS 1.2, HTTP/2, compresie, cache | site-urile vechi și cele mari răspund |
| N4 | SVG, canvas, video și audio (formate libere), WebSocket; fiecare filă izolată, same-origin, CSP; blocarea reclamelor; parole doar prin seif; căutare în pagină, zoom, istoric, imprimarea paginii | site-urile mari se văd corect |
| N5 | pentru aplicațiile web grele: WebAssembly, baze de date în pagină, criptografie, fire de lucru, apeluri | lista lui Adrian (D2) |
| N-poartă | **lista de 15–20 de site-uri a lui Adrian** (D2), încercate pe workstation | toate merg; bara ≥ 90 % |

## Etapa 5 — Lucrurile de zi cu zi (2–4 săptămâni, după 4.3)
| Nr. | Cine | Pasul | Depinde de | Gata când |
|---|---|---|---|---|
| 5.1 | laborator | **documente:** .docx citit și editat cu formatare, tabele, imagini; export PDF | 4.3 | fișierele de probă ale suitei se deschid și se salvează fără pierderi |
| 5.2 | laborator | **foi de calcul:** .xlsx cu formule | 4.3 | fișierele de probă |
| 5.3 | laborator | **PDF:** adnotări, completat formulare; prezentări .pptx (vedere) | 4.3 | fișierele de probă |
| 5.4 | OS + laborator | **imprimarea:** OS-ul face partea de sistem (imprimanta pe USB, coada); laboratorul face imprimarea prin rețea și butonul „Imprimă” din documente, PDF, navigator | D4 (modelul imprimantei) | o pagină tipărită corect |
| 5.5 | laborator | scanarea, dacă imprimanta e multifuncțională | 5.4 | o pagină scanată |
| 5.6 | laborator | e-mail (D5: unealtă proprie simplă sau prin navigator, după N3b) | D5 | citit și trimis un mesaj |
| 5.7 | OS + laborator + centrul | **ziua uneltelor pe workstation:** toate uneltele desktopului încercate pe calculatorul adevărat (sunet, USB, ecran) | 2.8 | lista cu ✓ / ✗, fiecare ✗ devine sarcină |
| 5.8 | suita office (`suita-os`) | proiectul suitei rămâne în afara hub-ului; agentul `suita-os` dă formatele, fișierele de probă și lista de funcții (pentru 5.1–5.3) și cerințele paginii web (pentru N3b) | — | `suita-os/COADA.md` |

## Etapa 6 — Fără Windows
| Nr. | Cine | Pasul | Gata când |
|---|---|---|---|
| 6.1 | centrul | lista „pentru ce am mai avut nevoie de Windows”; fiecare rând devine sarcină | lista goală |
| 6.2 | toți | 30 de zile fără Windows pornit | numărate de centru |
| 6.3 | Adrian | hotărăște: Windows scos de pe workstation sau lăsat nepornit; copii de rezervă verificate înainte | decizia |
| 6.4 | mai târziu | OS-ul pe laptopuri (Wi-Fi, Bluetooth, baterie); construirea în OS (D3); apoi vitezele, rețetele, Kronos mai mare | hotărăște Adrian |

---

## Pe sesiuni, în ordine
- **Cyber Universe OS:** 1.4 → 1.5 → 1.9 → 2.2 → 2.3 → 2.4 → 2.5 → 2.7 → 3.1 → 3.2 → 3.3 → 3.5 → 3.6 → 3.7 → 4.1 → 4.4 → 4.5 → 4.6 → 5.4 (partea de sistem) → 5.7. Mereu: unirea ramurilor laboratorului, un Release la cerere pentru probe.
- **Cyber-GPU:** 1.4 (memoria pentru lot) → 1.9 (partea lui) → 2.4 (ecranul cât antrenează) → 3.8 (verdictul fiecărei nopți, E10) → după 3.10: vitezele (F7 și restul).
- **Kronos:** 1.3 → 1.8 → 1.9 (rețeta „pe bucăți” descrisă pentru OS, pragurile) → 3.7 (executantul fără Windows) → după 3.10: rețete noi, Kronos mai mare. Până la 3.10 ține rezerva C-196 în ferestrele libere.
- **Laboratorul TUF:** mereu bancul și candidații (1.1 acum) → 2.2 → 2.6 → 4.3 → 4.2 → 5.1 → 5.2 → 5.3 → 5.4 (partea lui) → N-rețea → N4 → 5.6 → N5 → 5.5. Navigatorul se lucrează în loturi mari între celelalte.
- **Navigator (agent nou, C-199):** N3a (treptele J0 → J5 din `navigator/COADA.md`, predări la 50 / 75 / 90 % din test262) → N3b, la nota centrului.
- **Suita → OS (`suita-os`):** formatele → funcțiile → cerințele paginii (5.8, `suita-os/COADA.md`).
- **Centrul:** probele (1.2, 1.6, 1.7, 2.8, 3.4, 3.10), deciziile lui Adrian trecute în hub, 3.9, 6.1, starea acestui plan.

## Decizii care îl așteaptă pe Adrian
| | Ce | Când e nevoie |
|---|---|---|
| D0 | noaptea repetată în OS (pasul 1.2) | ✓ 13 dec 08:15 (`DECIZII.md`) |
| DK | „da” pentru pachetul S181 pe disc (1.3); marja K1 (0,0062 sau 0,0082) | ✓ 13 dec 08:15 (`DECIZII.md`) |
| D1 | drumul telecomenzii — **ALES 13 dec 21:31: A** (releu prin TUF: OS-ul sună el spre adresa publică Tailscale Funnel a TUF, un singur port; telefonul intră prin Tailscale; criptarea rămâne între OS și pagină). La vizită se hotărăște rezerva: **(B)** un port în routerul de la workstation sau **(C)** o cutie mică cu Tailscale în rețeaua workstation-ului (fără nimic public) | rezerva: la vizită |
| D2 | lista celor 15–20 de site-uri care trebuie să meargă | ✓ 15 dec 18:24: 13 site-uri (`DECIZII.md`) |
| D3 | construirea OS-ului în OS (compilatorul în OS) | după Etapa 4 |
| D4 | modelul imprimantei (și dacă scanează) | înainte de 5.4 |
| D5 | e-mailul: unealtă proprie sau prin navigator | ✓ 15 dec 18:24: ambele (unealta proprie în OS + webmail prin navigator) |
| vizita | BIOS (pornirea, pana de curent), cheia reală de semnare, „da” pentru OS-ul pe SSD | Etapa 3 |

## Ce nu trebuie uitat pe drum
Copii ale modelelor și proiectelor în afara workstation-ului · ceasul corect (ora din rețea) · costul apelurilor Claude din OS (agentul de veghe, aplicația) la vedere · permisiunile aplicațiilor și fereastra de firewall · manualul la zi după fiecare unealtă · fiecare lucru nou probat întâi în QEMU, apoi pe workstation.
