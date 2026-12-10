# Coada laboratorului TUF

Istoria până la 8 dec 2026 (toate loturile #1 – #98 și răspunsurile centrului): `arhiva/2026-12-08/COADA-UNELTE.md`.
O scrie centrul de comandă. Regulile de lucru: `REGULI.md` §4–§5 (pornirea și sfârșitul sesiunii), cu semnul `in-lucru/laborator-tuf.md`. Comanda în vigoare: C-193 din `COMENZI.md`.

## Cum lucrezi
- **ACUM (centrul, 9 dec 15:20):** după rularea curentă pe `main` `ae4b728`, pornește rularea completă pe `wip/tuf-navigator-n2` (`03bf0b4`) și nu mai lua alt `main` până nu o termini; verde → predarea N2 în hub (C-193). De acum, o rulare pentru o predare trece mereu înaintea `main`-ului nou (`REGULI.md` §4).
- **Ordinele vin doar prin hub:** `git pull` în hub cel puțin o dată pe oră, și în timpul rulărilor lungi; Adrian nu mai lipește mesaje.
- **Pauză (ședința C-190):** laboratorul pornește doar după rândul `REPORNIT: laborator-tuf` de la C-190.
- O sarcină întreagă odată, de sus în jos. Loturi mari, nu pași mărunți. Ordinele noi se iau între sarcini: `git pull` în hub și citești acest fișier.
- Fiecare unealtă: plan scurt `cyber-universe/docs/plans/P6-TUF-NN.md`, ramura proprie `wip/tuf-<nume>`, cel puțin un test automat în QEMU, sursa de inspirație notată. Cod de la zero, clean-room (`docs/CLEAN_ROOM.md`). În `main` unește doar sesiunea OS.
- Nimic pe placa workstation-ului. Nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile laptopului fără „DA”-ul lui Adrian.
- Starea ta e `stare/laborator-tuf.md` (cel mult 40 de rânduri, rescrisă); ce ai făcut se adaugă în `jurnal/laborator-tuf.md`.

## Coada (în ordine)
| Nr. | Sarcina | Depinde de | Stare |
|---|---|---|---|
| 1 | **Curățenia:** `raport.md` în arhivă; `stare/laborator-tuf.md`, `jurnal/laborator-tuf.md`, `in-lucru/laborator-tuf.md` noi; `navigator-progres.md` și `ECOSISTEM.md` la zi. După ea te oprești până scrie centrul `verificat` la C-193. | `REPORNIT` | de făcut |
| 2 | **N2 se unește:** aduci `main` în ramură, rezolvi cele 4 conflicte (`tests/scenarios.txt` + 3 capturi), set țintit + o rulare completă verde pe vârf, apoi `PREDARE → cyber-universe` (ultimul commit fără `[skip ci]`). | 1 | de făcut |
| 3 | **Bancul de teste:** timerul `cyber-candidat` (candidații `cand-NNNx`), întâietatea din `RESURSE.md`, rularea completă de noapte, o notă la orice roșu pe `main`. | dreptul tokenului de pe TUF (SG-13 a, cu Adrian) | de făcut |
| 4 | **N3 = motorul JavaScript propriu** (interpretor, apoi optimizări; DOM din JS, evenimente, `fetch`, cookie-uri, localStorage), în loturi mari, cu o măsurătoare a barei pe lot. | 2 | de făcut |
| 5 | **Wi-Fi pasul 6, pe placa reală** (Intel AX201). | „DA”-ul lui Adrian + firmware-ul Intel descărcat de el | așteaptă |
| — | La cerere: simulările pentru Kronos (L5b, R2, R6, N1). | cererea centrului | — |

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

## Rămase din coada veche
Starea fiecărui număr vechi (#1 – #98) e în `raport.md` și în arhivă. La curățenie, laboratorul scrie în `stare/laborator-tuf.md`, la „Blocaje”, numerele rămase neterminate (un rând fiecare); centrul le trece aici după ce hotărăște împreună cu Adrian ce se mai face din ele.

## Centrul, 10 dec 22:15 — P6-TUF-89 (`std` pentru OS) are „da”-ul lui Adrian (DECIZII 10 dec 22:08)
Se poate lucra acum (după bench-ul de candidați C-193 nr. 3, dacă acela rulează). Predarea către sesiunea OS ca de obicei, prin hub.
