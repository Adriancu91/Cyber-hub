# Harta proiectelor

Istoria până la 8 dec 2026: `arhiva/2026-12-08/PROIECTE.md`. Regulile: `REGULI.md`. Mașinile, placa și orarul: `RESURSE.md`. Principiile lui Adrian: `DECIZII.md`, „În vigoare acum”.

## Kronos / Cyberspace (`kronos`)
- **Ce e:** AI propriu, construit de la zero. Platforma se numește Cyberspace, nucleul AI se numește Kronos.
- **Unde e codul:** repo public `Adriancu91/cyberspace` (cele patru depozite rămân publice, `DECIZII.md` 22 dec 23:46: nicio cheie, parolă sau adresă în ele).
- **Cum se lucrează:** supraveghetorul din cloud (orarul: `DECIZII.md` r. 21) verifică rezultatele față de pragurile scrise dinainte și pune sarcina următoare în `plan/coada.md`. **Antrenările se fac în OS** (C-205: Kronos crește în OS), cu pachetele aprobate, pornite de centru prin coada OS; executantul din Windows face notele, pachetele și rezerva (C-196). Regulile plăcii: `RESURSE.md`.

## Cyber Universe OS (`cyber-universe`)
- **Ce e:** sistem de operare propriu, minim și modular, scris de la zero (nucleu Rust, x86_64, UEFI).
- **Unde e codul:** repo `Adriancu91/cyber-universe`. Versiunile oficiale se numesc `os-NNN`.
- **Cum se lucrează:** o sesiune în cloud (orarul: `DECIZII.md` r. 21), cu o sarcină întreagă din secțiunea „Coada” din `docs/TASKS.md`. Probele pe placă le pornește doar centrul.

## Cyber-GPU (`cyber-gpu`)
- **Ce e:** driverul propriu de calcul pentru placa video (RTX 3070 Ti), fără grafică: puterea de calcul pentru Kronos în Cyber Universe OS.
- **Unde e codul:** repo `Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`.
- **Cum se lucrează:** o sesiune în cloud (orarul: `DECIZII.md` r. 21), fără placa reală (totul e SIMULARE până la proba pe placă). Coada: `docs/COADA.md`. Ce e gata pentru OS se anunță cu `PREDARE → cyber-universe` în `stare/cyber-gpu.md`; nu scrie în repo-ul OS.

## Laboratorul TUF (`laborator-tuf`)
- **Ce e:** laptopul ASUS TUF (Ubuntu) ca mașină de lucru: bancul de teste al OS-ului (candidații `cand-NNNx`, verificarea dinaintea unirii, rularea completă de noapte), navigatorul web, uneltele, Wi-Fi, simulările la cerere.
- **Unde e lucrul:** în hub, dosarul `laborator-tuf/`; în `cyber-universe`, pe ramuri `wip/tuf-*` (în `main` unește doar sesiunea OS).
- **Cum se lucrează:** sesiune locală pe TUF, fără sarcină în cloud. Coada: `laborator-tuf/COADA-UNELTE.md`.

## Navigator (`navigator`)
- **Ce e:** agentul care scrie motorul JavaScript propriu al navigatorului (N3a gata; acum N3b, pagina condusă din JavaScript), după standardul ECMA-262, măsurat cu test262. Pornit pe 13 dec 2026 (C-199).
- **Unde e lucrul:** în hub, dosarul `navigator/` (codul în `navigator/js/`, crate-ul `cyber_js`). Nu scrie în niciun repo; sesiunea OS îi copiază codul la predare.
- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `navigator/CLAUDE.md`. Coada: `navigator/COADA.md`.

## Telecomanda (`telecomanda`)
- **Ce e:** controlul de la distanță al lui Cyber Universe OS — ecran viu, tastatură și mouse, de pe telefon și de pe alt calculator, doar prin rețeaua privată a lui Adrian. Pornit pe 24 dec 2026 (C-211).
- **Unde e lucrul:** în hub, dosarul `telecomanda/` (protocolul, codorul, pagina, simulatorul). Nu scrie în niciun repo; sesiunea OS îi leagă predările, Laboratorul le probează în QEMU.
- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `telecomanda/CLAUDE.md`. Planul: `telecomanda/PLAN.md`. Coada: `telecomanda/COADA.md`.

## Biblioteca lui Kronos (`biblioteca`)
- **Ce e:** biblioteca de date de antrenare a lui Kronos — surse publice scrise de oameni, pe rafturi (discuții, povești, științe, programare, legi, medicină, mecanică…) și pe seturi (baza + experți). Pornită pe 24 dec 2026 (C-212), la cererea lui Adrian.
- **Unde e lucrul:** în hub, dosarul `biblioteca/` (catalogul, fișele, rețetele, manifestele). Datele mari stau pe laptopul TUF, în afara hub-ului; le aduce Laboratorul după rețetă.
- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `biblioteca/CLAUDE.md`. Planul: `biblioteca/PLAN.md`. Coada: `biblioteca/COADA.md`.

## Examene și date (`examene`)
- **Ce e:** agentul care scrie examenele și adună sursele de date publice pentru etapele următoare ale lui Kronos (conversație, context, raționament, planificare, cod). Pornit pe 23 dec 2026 (C-209).
- **Unde e lucrul:** în hub, dosarul `examene/`. Textele mari nu intră în hub: doar programul care le aduce și manifestul.
- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `examene/CLAUDE.md`. Coada: `examene/COADA.md`.

## Suita → OS (`suita-os`)
- **Ce e:** agentul care descrie, pentru OS și Navigator, formatele, fișierele de probă și lista de funcții ale suitei office, și ce cere pagina ei web (C-209, 23 dec 08:13).
- **Unde e lucrul:** citește depozitul suitei, scrie doar în hub, dosarul `suita-os/`; predă Laboratorului (5.1–5.3) și Navigatorului (N3b).
- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `suita-os/CLAUDE.md`. Coada: `suita-os/COADA.md`.

## Echipa 25 (`e25-*`)
- **Ce e:** sesiuni temporare, câte una pe sarcină (simulări, revizii, pachete), de pe 23 dec până **luni, 28 dec 2026, 20:00** (Adrian, 24 dec 07:22); apoi se închid.
- **Unde e lucrul:** doar în hub, `echipa-25/<id>/`. Regulile comune: `echipa-25/REGULI.md`; planul: `echipa-25/PLAN.md`.

## Suita office (`suita-office`) — în afara hub-ului
- **Ce e:** suita proprie de aplicații office (Cyber Office Studio). Lucrează pe ThinkPad; Adrian o conduce direct, din chatul ei.
- **În hub:** nu primește comenzi și nu se dirijează de aici (ultima veste în `stare/suita-office.md`). Partea ei pentru OS o face agentul `suita-os`.

## Centrul de comandă
Chatul în care Adrian vorbește despre toate proiectele. Scrie comenzile, deciziile, regulile plăcii și `ACUM.md`; pune versiunile pe stick și pornește probele. Nu scrie cod și nu scrie în repo-urile proiectelor.

## Legături între proiecte
| De la | Către | Legătura | Unde se urmărește |
|---|---|---|---|
| cyber-gpu | cyber-universe | driverul intră în OS; fiecare lucru gata vine ca `PREDARE` | `stare/cyber-gpu.md` |
| kronos | cyber-universe + cyber-gpu | antrenările Kronos în OS, cu examenul Kronos ca poartă (K1) | C-205, C-210 |
| laborator-tuf | cyber-universe | ramurile `wip/tuf-*`; candidații de probă | `laborator-tuf/teste-os.md`, C-193 |
| navigator | cyber-universe + laborator-tuf | motorul JavaScript intră în navigator; predări la 50 / 75 / 90 % din test262 | `stare/navigator.md`, C-199 |
| suita-office | cyber-universe | din COS și K.G.B. intră în OS doar ce e curat; nimic din Suran | `laborator-tuf/OFFICE-IN-OS.md` |
| suita-os | laborator-tuf + navigator | formatele, funcțiile și cerințele paginii web a suitei | `stare/suita-os.md`, C-209 |
| examene | kronos | examenele scrise dinainte și sursele de date | `stare/examene.md`, C-209 |
| telecomanda | cyber-universe + laborator-tuf | protocolul, pagina și simulatorul; OS-ul le leagă, Laboratorul le probează | `stare/telecomanda.md`, C-211 |
| biblioteca | laborator-tuf + kronos + examene | catalogul și rețetele; Laboratorul aduce datele pe TUF; Kronos le filtrează față de examene; intrarea în antrenare o hotărăște Adrian | `stare/biblioteca.md`, C-212 |

**Ținta comună:** de 5 ori mai repede decât Windows + PyTorch până la aceeași calitate (măsura P = viteza × rețeta × datele): `idei/2026-11-30-centru-tinta-x5.md`.
