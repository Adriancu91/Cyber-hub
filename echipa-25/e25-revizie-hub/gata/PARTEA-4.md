# Partea 4 — diferența întreagă, fișier cu fișier (e25-revizie-hub)

Făcută de `gata/face_partea4.py` pe hub-ul de la commit-ul `553b95ed0`. Copia: un `git worktree` temporar, șters la sfârșit; în hub nu s-a schimbat nimic.

**Cum o pui (din rădăcina hub-ului):**
```
python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica      # copiile întregi întâi (arhiva/2026-12-24/partea-4/), apoi schimbările
git add -A -- COMENZI.md DECIZII.md PANOU.md PLAN-15DEC.md PLAN-OS.md PROIECTE.md README.md REGULI.md RESURSE.md arhiva/2026-12-24/PANOU.md arhiva/2026-12-24/PLAN-15DEC.md arhiva/idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md arhiva/idei/2026-11-24-kronos-oracol-513-pytorch.md arhiva/idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md centru/PREDARE.md centru/unelte/control echipa-25/PLAN.md echipa-25/REGULI.md idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md idei/2026-11-24-kronos-oracol-513-pytorch.md idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md in-lucru/README.md placa/GHID_OPUS.md posta/centru.md posta/kronos-exec.md telecomanda/CLAUDE.md arhiva/2026-12-24/partea-4
git commit -m "centru: partea 4 a reviziei hub-ului (e25-revizie-hub, gata/PARTEA-4.md)"
```
- Fără unele propuneri: `--fara 4.2,5.3` (și la `face_partea4.py`, ca să vezi diferența fără ele). Doar unele: `--doar 3.5,3.5b`.
- O înlocuire se face doar dacă textul vechi apare **exact o dată** în fișierul de azi; un fișier întreg se pune doar dacă e **exact** cel citit de mine (SHA-256). Altfel propunerea se sare și se spune („SĂRIT”).
- Verificarea după: `git diff HEAD~1 --stat` trebuie să arate exact fișierele din tabelul de mai jos; `python3 centru/unelte/control` trebuie să meargă (atinge rândul semnului).

## Ce se schimbă

| Fișier | Propunerile | Rânduri înainte → după | Pleacă / vin |
|---|---|---|---|
| `RESURSE.md` | 1.4+3.3 | 51 → 42 | 20 / 13 |
| `PROIECTE.md` | 1.10+1.11+3.3 | 51 → 68 | 7 / 21 |
| `README.md` | 4.2 | 27 → 17 | 18 / 10 |
| `placa/GHID_OPUS.md` | 1.4 | 56 → 56 | 1 / 1 |
| `COMENZI.md` | 1.10, 1.6, 1.7 | 216 → 217 | 2 / 3 |
| `PLAN-OS.md` | 1.10, 4.1 | 145 → 145 | 6 / 6 |
| `in-lucru/README.md` | 1.12, 3.5 | 9 → 9 | 2 / 2 |
| `REGULI.md` | 1.12, 3.5, 5.2, 5.3, ext | 111 → 115 | 7 / 11 |
| `DECIZII.md` | 1.12, ext | 112 → 112 | 2 / 2 |
| `posta/centru.md` | 2.9 | 77 → 77 | 2 / 2 |
| `posta/kronos-exec.md` | 2.9 | 6 → 6 | 1 / 1 |
| `echipa-25/REGULI.md` | 3.5b | 35 → 35 | 1 / 1 |
| `telecomanda/CLAUDE.md` | 3.5b | 27 → 27 | 1 / 1 |
| `centru/unelte/control` | 3.5b | 86 → 86 | 2 / 2 |
| `echipa-25/PLAN.md` | 5.4 | 60 → 60 | 5 / 5 |
| `centru/PREDARE.md` | 4.1 | 55 → 61 | 0 / 5 |
| `PLAN-15DEC.md` → `arhiva/2026-12-24/PLAN-15DEC.md` | 4.1 | mutat întreg | identic la octet |
| `PANOU.md` → `arhiva/2026-12-24/PANOU.md` | 4.2 | mutat întreg | identic la octet |
| `idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md` → `arhiva/idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md` | 4.5 | mutat întreg | identic la octet |
| `idei/2026-11-24-kronos-oracol-513-pytorch.md` → `arhiva/idei/2026-11-24-kronos-oracol-513-pytorch.md` | 4.5 | mutat întreg | identic la octet |
| `idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md` → `arhiva/idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md` | 4.5 | mutat întreg | identic la octet |

Ce înseamnă fiecare număr de propunere și de ce: `gata/CITESTE.md` (partea 4) și `gata/RUNDA-5.md` (cele noi: 3.5b, 5.2–5.4, rândul 21).

## Diferențele (`diff -u`, forma de azi → forma propusă)

### `RESURSE.md`

```diff
--- a/RESURSE.md
+++ b/RESURSE.md
@@ -1,14 +1,14 @@
 # Resursele: cine lucrează unde
 
 Istoria până la 8 dec 2026: `arhiva/2026-12-08/RESURSE.md`.
-Acesta e **singurul text despre placă**: `REGULI_CASCADA.md`, `placa/COADA.md` și ghidul trimit aici, nu îl repetă. Îl scrie doar centrul de comandă.
+Acesta e **singurul text despre placă**: `REGULI_CASCADA.md` (în depozitul Kronos, `plan/REGULI_CASCADA.md`), `placa/COADA.md` și ghidul trimit aici, nu îl repetă. Îl scrie doar centrul de comandă.
 
 ## Mașinile
 | Mașina | A cui e | Cine lucrează acolo | Reguli |
 |---|---|---|---|
-| **Workstation** (RTX 3070 Ti 8 GB, 128 GB RAM) | vezi „Placa” | executantul Kronos (în Windows); probele OS / driver (OS-ul nostru, de pe stick); centrul (chatul legat de workstation) | fără mașină virtuală; în afara Windows, doar OS-ul nostru atinge placa |
-| **Laptopul TUF** (RTX 3060 6 GB, 64 GB RAM, Ubuntu) | `laborator-tuf` | sesiunea laboratorului, bancul de teste, simulările | memoria video sub ~5,5 GB; paza termică 80 / 85 / 70 °C; nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile lui fără „DA” |
-| **ThinkPad L15** | `suita-office` | sesiunile suitei | în afara hub-ului |
+| **Workstation** (RTX 3070 Ti 8 GB, 128 GB RAM) | vezi „Placa” | antrenările Kronos și probele OS / driver (OS-ul nostru, de pe stick sau de pe Kingston, pornite de centru); executantul Kronos în Windows (notele, pachetele, rezerva); centrul (chatul legat de workstation) | fără mașină virtuală; în afara Windows, doar OS-ul nostru atinge placa |
+| **Laptopul TUF** (RTX 3060 6 GB, 64 GB RAM, Ubuntu) | `laborator-tuf` | sesiunea laboratorului, releul, Dispecerul, bancul de teste | întâi releul și Dispecerul; „performance”, bancul pe 5 locuri, paza pe baterie și frâna de 98 °C (`DECIZII.md` 23 dec 23:42–24 dec 07:09; amănuntele în nota de sus din `laborator-tuf/COADA-UNELTE.md`); simulările pe placa video a laptopului oprite; nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile lui fără „DA” |
+| **ThinkPad L15** | `suita-office` | sesiunile suitei | în afara hub-ului (partea pentru OS: agentul `suita-os`, în cloud) |
 | **Cloud** | toate | sesiunile programate (vezi „Orarul”) | fiecare doar în repo-ul lui și în fișierele lui din hub |
 
 Legătura workstation ↔ TUF: Tailscale.
@@ -16,14 +16,13 @@
 ## Placa workstation-ului
 | Când | A cui e | Reguli |
 |---|---|---|
-| **07:00–09:00 · fereastra de probe OS** | probele OS / driver gata din `placa/COADA.md` (pornite de centru) | dacă nu e nicio probă gata la 07:00, Kronos începe ziua imediat |
-| **09:00–18:30 · ziua lui Kronos** | Kronos: sarcini de zi (≤ 2 rulări de ~2 h 30) | o probă OS apărută peste zi **nu oprește** o rulare pornită: așteaptă capătul ei sau fereastra de 18:30 |
-| **18:30–19:00 · a doua fereastră de probe** | o probă OS scurtă, dacă e una gata | altfel placa trece direct la noapte |
-| **19:00–07:00 · noaptea lui Kronos** | Kronos: o „noapte plină” (toate rulările care încap) | o singură sarcină grea odată; pre-înregistrare înainte; granițele din `REGULI_CASCADA.md` |
-| **Oricând placa e liberă** | **rezerva lui Kronos** (C-196) | executantul o pornește singur în ≤ 30 min; se oprește doar la capătul ei |
+| **Până la capătul mutării** (`DECIZII.md` 9) | întâi OS-ul: probele și antrenările din OS, la rând, din `placa/COADA.md` (pornite de centru) | **antrenările Kronos se fac în OS** (C-205), cu pachetele aprobate; o probă apărută peste zi **nu oprește** o antrenare pornită: așteaptă capătul ei |
+| **Ziua** | probele OS / driver cu plan, între antrenări | centrul le pune în `placa/COADA.md`, cu ora; nimic pe placă cât rulează o antrenare Kronos |
+| **19:00–07:00 · noaptea** | o singură antrenare, aleasă de centru până la 17:15 (în OS) | pre-înregistrare înainte; granițele din `plan/REGULI_CASCADA.md` (depozitul Kronos) |
+| **Oricând placa e liberă** | **rezerva lui Kronos** (C-196), în Windows | executantul o pornește singur în ≤ 30 min; se oprește doar la capătul ei |
 | Linia lungă de conversație (#651 și urmașii) | pe pauză | până la o decizie nouă a lui Adrian |
 
-**Kronos lucrează în Windows.** În nopțile cu sarcină Kronos aprobată, workstation-ul trebuie să fie în Windows la 19:00; nu se lasă în OS peste noapte.
+**Windows e rezerva:** după o antrenare în OS, OS-ul se întoarce singur în Windows pentru notele lui Kronos (EC-1 și celelalte, cât nu există în OS), pentru pachete și pentru rezervă.
 **Predarea plăcii:** doar după ce rezultatele sunt scrise și urcate. Biletele (`porneste-test.txt`, `urmatorul-test.txt`, `laborator-ocupat.txt`) se verifică la fiecare predare; un bilet rămas se raportează, nu se șterge pe ghicite.
 **Limite.** Temperatura: paznicul Kronos la 83 °C; în OS, 80 / 85 / 70 °C. Memoria: în OS, rezervă de cel puțin 256 MiB; la Kronos, oprire la 7.000 MB.
 **Butonul STOP** (`C:\Kronos\cyber-test\STOP`) și cheile de pe stick sunt ale lui Adrian.
@@ -31,21 +30,13 @@
 ## Excepții în vigoare (le scrie doar centrul, cu data și cu până când)
 | De când — până când | Ce | Aprobat |
 |---|---|---|
-| 8 dec 12:00 — până la rândul „ÎNCHEIAT” de la C-190 | pauza C-190: lucrează doar proiectele cu rând `REPORNIT` (8 dec: `cyber-universe` 12:05, `cyber-gpu` și `laborator-tuf` 12:22); Kronos rulează doar S171 (noaptea 8→9 dec, de la 19:00) | Adrian, 8 dec 09:27 și 12:02 |
-| 8 dec 11:50 — până la `REPORNIT: kronos` | supraveghetorul Kronos e pornit doar ca să vegheze S171: nu aprobă nimic nou, nu face curățenie | Adrian, 8 dec 11:44 (SG-15) |
+| — | nicio excepție în vigoare (pauza C-190 s-a încheiat pe 9 dec, comanda închisă pe 23 dec) | — |
 
 ## Bancul de teste de pe TUF
-Întâietatea: (1) candidatul de placă, (2) verificarea dinaintea unirii unei ramuri, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. Dacă TUF e ocupat sau oprit mai mult de 30 de minute, proba trece pe Release-ul GitHub.
+Pe TUF, înaintea oricărui alt lucru: releul și Dispecerul (`DECIZII.md` 23 dec 20:24). Apoi bancul: (1) candidatul de placă, (2) verificarea dinaintea unirii unei ramuri, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. Dacă TUF e ocupat sau oprit mai mult de 30 de minute, proba trece pe Release-ul GitHub.
 
 ## Orarul sesiunilor din cloud (ora României)
+Orarul stă într-un singur loc: `DECIZII.md`, „În vigoare acum”, rândul 21. Aici doar ce nu e acolo:
 | Sesiune | Când |
 |---|---|
-| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 |
-| Cyber Universe OS | la 2 ore, la :35 |
-| Cyber-GPU | la 3 ore, la :05 |
-| Centrul | verificări la :50, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat; niciodată fără o trezire în așteptare |
-
-Cât ține pauza C-190, o sesiune pornește doar după rândul ei `REPORNIT` de la C-190: OS — repornit pe 8 dec la 12:05; Cyber-GPU — repornit pe 8 dec la 12:22; amândouă cu orarul de mai sus.
-
-- **12→13 dec 2026, 19:00–~03:30:** placa = **OS, treapta 4 (prima noapte întreagă)**, DECIZII 12 dec 07:13. Kronos în Windows: S183 ziua, până la 19:00; nimic noaptea.
-- **13→14 dec 2026, de la ~19:00:** placa = **OS, noaptea repetată** (DECIZII 13 dec 08:15), doar dacă până la 17:00 există un build verde cu `61c14bd` (candidat sau Release). Altfel noaptea e a lui Kronos (rezerva C-196), anunțat de centru până la 17:15.
+| Centrul | din ~2 ore ziua, din ~3 ore noaptea, plus o trezire pentru fiecare rezultat așteptat; niciodată fără o trezire în așteptare (`centru/PREDARE.md`, „Cine și cum”) |
```

### `PROIECTE.md`

```diff
--- a/PROIECTE.md
+++ b/PROIECTE.md
@@ -4,18 +4,18 @@
 
 ## Kronos / Cyberspace (`kronos`)
 - **Ce e:** AI propriu, construit de la zero. Platforma se numește Cyberspace, nucleul AI se numește Kronos.
-- **Unde e codul:** repo privat `Adriancu91/cyberspace`.
-- **Cum se lucrează:** executantul (pe workstation, în Windows) face sarcinile aprobate din `plan/coada.md`; supraveghetorul din cloud trece de 8 ori pe zi, verifică rezultatele față de pragurile scrise dinainte și pune sarcina următoare. Placa e a lui noaptea.
+- **Unde e codul:** repo public `Adriancu91/cyberspace` (cele patru depozite rămân publice, `DECIZII.md` 22 dec 23:46: nicio cheie, parolă sau adresă în ele).
+- **Cum se lucrează:** supraveghetorul din cloud (orarul: `DECIZII.md` r. 21) verifică rezultatele față de pragurile scrise dinainte și pune sarcina următoare în `plan/coada.md`. **Antrenările se fac în OS** (C-205: Kronos crește în OS), cu pachetele aprobate, pornite de centru prin coada OS; executantul din Windows face notele, pachetele și rezerva (C-196). Regulile plăcii: `RESURSE.md`.
 
 ## Cyber Universe OS (`cyber-universe`)
 - **Ce e:** sistem de operare propriu, minim și modular, scris de la zero (nucleu Rust, x86_64, UEFI).
 - **Unde e codul:** repo `Adriancu91/cyber-universe`. Versiunile oficiale se numesc `os-NNN`.
-- **Cum se lucrează:** o sesiune în cloud, la 2 ore, cu o sarcină întreagă din secțiunea „Coada” din `docs/TASKS.md`. Probele pe placă le pornește doar centrul.
+- **Cum se lucrează:** o sesiune în cloud (orarul: `DECIZII.md` r. 21), cu o sarcină întreagă din secțiunea „Coada” din `docs/TASKS.md`. Probele pe placă le pornește doar centrul.
 
 ## Cyber-GPU (`cyber-gpu`)
 - **Ce e:** driverul propriu de calcul pentru placa video (RTX 3070 Ti), fără grafică: puterea de calcul pentru Kronos în Cyber Universe OS.
 - **Unde e codul:** repo `Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`.
-- **Cum se lucrează:** o sesiune în cloud, la 3 ore, fără placa reală (totul e SIMULARE până la proba pe placă). Coada: `docs/COADA.md`. Ce e gata pentru OS se anunță cu `PREDARE → cyber-universe` în `stare/cyber-gpu.md`; nu scrie în repo-ul OS.
+- **Cum se lucrează:** o sesiune în cloud (orarul: `DECIZII.md` r. 21), fără placa reală (totul e SIMULARE până la proba pe placă). Coada: `docs/COADA.md`. Ce e gata pentru OS se anunță cu `PREDARE → cyber-universe` în `stare/cyber-gpu.md`; nu scrie în repo-ul OS.
 
 ## Laboratorul TUF (`laborator-tuf`)
 - **Ce e:** laptopul ASUS TUF (Ubuntu) ca mașină de lucru: bancul de teste al OS-ului (candidații `cand-NNNx`, verificarea dinaintea unirii, rularea completă de noapte), navigatorul web, uneltele, Wi-Fi, simulările la cerere.
@@ -23,7 +23,7 @@
 - **Cum se lucrează:** sesiune locală pe TUF, fără sarcină în cloud. Coada: `laborator-tuf/COADA-UNELTE.md`.
 
 ## Navigator (`navigator`)
-- **Ce e:** agentul care scrie motorul JavaScript propriu al navigatorului (treapta N3a), după standardul ECMA-262, măsurat cu test262. Pornit pe 13 dec 2026 (C-199).
+- **Ce e:** agentul care scrie motorul JavaScript propriu al navigatorului (N3a gata; acum N3b, pagina condusă din JavaScript), după standardul ECMA-262, măsurat cu test262. Pornit pe 13 dec 2026 (C-199).
 - **Unde e lucrul:** în hub, dosarul `navigator/` (codul în `navigator/js/`, crate-ul `cyber_js`). Nu scrie în niciun repo; sesiunea OS îi copiază codul la predare.
 - **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `navigator/CLAUDE.md`. Coada: `navigator/COADA.md`.
 
@@ -32,9 +32,23 @@
 - **Unde e lucrul:** în hub, dosarul `telecomanda/` (protocolul, codorul, pagina, simulatorul). Nu scrie în niciun repo; sesiunea OS îi leagă predările, Laboratorul le probează în QEMU.
 - **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `telecomanda/CLAUDE.md`. Planul: `telecomanda/PLAN.md`. Coada: `telecomanda/COADA.md`.
 
+## Examene și date (`examene`)
+- **Ce e:** agentul care scrie examenele și adună sursele de date publice pentru etapele următoare ale lui Kronos (conversație, context, raționament, planificare, cod). Pornit pe 23 dec 2026 (C-209).
+- **Unde e lucrul:** în hub, dosarul `examene/`. Textele mari nu intră în hub: doar programul care le aduce și manifestul.
+- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `examene/CLAUDE.md`. Coada: `examene/COADA.md`.
+
+## Suita → OS (`suita-os`)
+- **Ce e:** agentul care descrie, pentru OS și Navigator, formatele, fișierele de probă și lista de funcții ale suitei office, și ce cere pagina ei web (C-209, 23 dec 08:13).
+- **Unde e lucrul:** citește depozitul suitei, scrie doar în hub, dosarul `suita-os/`; predă Laboratorului (5.1–5.3) și Navigatorului (N3b).
+- **Cum se lucrează:** sarcină programată în cloud, fără placă. Regulile: `suita-os/CLAUDE.md`. Coada: `suita-os/COADA.md`.
+
+## Echipa 25 (`e25-*`)
+- **Ce e:** sesiuni temporare, câte una pe sarcină (simulări, revizii, pachete), de pe 23 dec până **luni, 28 dec 2026, 20:00** (Adrian, 24 dec 07:22); apoi se închid.
+- **Unde e lucrul:** doar în hub, `echipa-25/<id>/`. Regulile comune: `echipa-25/REGULI.md`; planul: `echipa-25/PLAN.md`.
+
 ## Suita office (`suita-office`) — în afara hub-ului
 - **Ce e:** suita proprie de aplicații office (Cyber Office Studio). Lucrează pe ThinkPad; Adrian o conduce direct, din chatul ei.
-- **În hub:** nu primește comenzi și nu se dirijează de aici. Adormită în hub din 6 nov 2026 (ultima veste în `stare/suita-office.md`).
+- **În hub:** nu primește comenzi și nu se dirijează de aici (ultima veste în `stare/suita-office.md`). Partea ei pentru OS o face agentul `suita-os`.
 
 ## Centrul de comandă
 Chatul în care Adrian vorbește despre toate proiectele. Scrie comenzile, deciziile, regulile plăcii și `ACUM.md`; pune versiunile pe stick și pornește probele. Nu scrie cod și nu scrie în repo-urile proiectelor.
@@ -43,9 +57,12 @@
 | De la | Către | Legătura | Unde se urmărește |
 |---|---|---|---|
 | cyber-gpu | cyber-universe | driverul intră în OS; fiecare lucru gata vine ca `PREDARE` | `stare/cyber-gpu.md` |
-| kronos | cyber-universe + cyber-gpu | antrenările Kronos în OS, cu examenul Kronos ca poartă (K1) | C-183 |
+| kronos | cyber-universe + cyber-gpu | antrenările Kronos în OS, cu examenul Kronos ca poartă (K1) | C-205, C-210 |
 | laborator-tuf | cyber-universe | ramurile `wip/tuf-*`; candidații de probă | `laborator-tuf/teste-os.md`, C-193 |
 | navigator | cyber-universe + laborator-tuf | motorul JavaScript intră în navigator; predări la 50 / 75 / 90 % din test262 | `stare/navigator.md`, C-199 |
 | suita-office | cyber-universe | din COS și K.G.B. intră în OS doar ce e curat; nimic din Suran | `laborator-tuf/OFFICE-IN-OS.md` |
+| suita-os | laborator-tuf + navigator | formatele, funcțiile și cerințele paginii web a suitei | `stare/suita-os.md`, C-209 |
+| examene | kronos | examenele scrise dinainte și sursele de date | `stare/examene.md`, C-209 |
+| telecomanda | cyber-universe + laborator-tuf | protocolul, pagina și simulatorul; OS-ul le leagă, Laboratorul le probează | `stare/telecomanda.md`, C-211 |
 
 **Ținta comună:** de 5 ori mai repede decât Windows + PyTorch până la aceeași calitate (măsura P = viteza × rețeta × datele): `idei/2026-11-30-centru-tinta-x5.md`.
```

### `README.md`

```diff
--- a/README.md
+++ b/README.md
@@ -1,27 +1,17 @@
 # Cyber Hub
 
-Centrul comun de comandă al proiectelor lui Adrian: **Kronos**, **Cyber Universe OS** și **Suita office**.
-
-Fiecare agent care lucrează la un proiect:
-1. **citește** la început ce fac ceilalți;
-2. **scrie** la final ce a făcut el;
-3. poate **propune colaborări**, iar Adrian decide.
+Hub-ul proiectelor lui Adrian: aici își lasă sesiunile starea, comenzile și predările. Totul e în română simplă.
 
 | Ce cauți | Unde |
 |---|---|
-| **Panoul tău: unde e fiecare proiect și ce așteaptă de la tine** | `PANOU.md` |
-| Comenzile tale către proiecte | `COMENZI.md` |
-| Cine lucrează pe ce calculator și când | `RESURSE.md` |
-| Deciziile tale valabile pentru toți | `DECIZII.md` |
-| Regulile pentru agenți | `REGULI.md` |
+| Cum pornește și cum se încheie o sesiune | `REGULI.md` §4–§5 |
 | Ce e fiecare proiect și cum se leagă | `PROIECTE.md` |
-| Unde a ajuns fiecare proiect acum | `stare/` |
-| Istoric scurt al muncii | `jurnal/` |
-| Propuneri de colaborare (aici aprobi tu) | `idei/` |
-| Standarde comune aprobate | `standarde/` |
-| Rezumatul zilnic al coordonatorului | `rezumate/` |
-
-**Cum dai o comandă:** scrie-i lui Claude în chatul „centrul de comandă”, de exemplu „Kronos: …” sau „OS: …”.
-El o scrie în `COMENZI.md`, iar agentul proiectului o preia după ce termină ce are în lucru.
+| Unde suntem și ce așteaptă de la Adrian | `ACUM.md` |
+| Comenzile deschise | `COMENZI.md` |
+| Deciziile lui Adrian, în vigoare | `DECIZII.md`, „În vigoare acum” |
+| Mașinile, placa și pazele | `RESURSE.md` |
+| Starea fiecărui proiect | `stare/` |
+| Propunerile (aici aprobă Adrian) | `idei/` |
+| Istoria (nu se citește la pornire) | `arhiva/` |
 
-**Cum aprobi o propunere:** scrie-i lui Claude în chat „aprob ideea <nume>” (sau „resping”) și el actualizează fișierul.
+**Cum dă Adrian o comandă:** îi scrie centrului de comandă (chatul în care vorbește despre toate proiectele); centrul o scrie în `COMENZI.md`, iar proiectul o preia la pornire.
```

### `placa/GHID_OPUS.md`

```diff
--- a/placa/GHID_OPUS.md
+++ b/placa/GHID_OPUS.md
@@ -47,7 +47,7 @@
 - GitHub păstrează doar ultimele 5 Release-uri, iar `candidat.sh` doar ultimii 3 candidați: versiunea unei probe în așteptare se trece în `docs/RELEASES_PASTRATE.md` (os-616 și os-620 s-au pierdut așa).
 - Un bilet rămas după o repornire ține placa blocată ore întregi: se verifică la fiecare predare; nu se șterge pe ghicite.
 - `urmatorul-test.txt` se pune doar cu `auto\teste.txt` proaspăt scris și verificat: o probă pornită fără rânduri ține calculatorul în OS, fără raport.
-- Kronos lucrează în Windows: workstation-ul lăsat în OS peste noapte i-a pierdut o noapte întreagă (6→7 dec).
+- Noaptea: o singură antrenare Kronos, aleasă până la 17:15 (`RESURSE.md`, „Placa”); fără ea, workstation-ul stă în Windows pentru rezerva C-196 — pe 6→7 dec, lăsat în OS fără sarcină, s-a pierdut o noapte întreagă.
 - Diferențele sub 0,5 ms se judecă doar față de martorul din aceeași pornire. Aceeași formă cu timpi diferiți = starea plăcii, nu programul.
 - Recordul e doar pasul întreg, cu aceleași numere ca oracolul; o înmulțire rapidă nu înseamnă pas rapid.
 - O probă scurtă nu alege rețeta pentru un timp lung: se compară doar rulări întregi, la același buget.
```

### `COMENZI.md`

```diff
--- a/COMENZI.md
+++ b/COMENZI.md
@@ -87,6 +87,7 @@
 - stare: nou · **cyber-gpu:** gata partea Cyber-GPU (2026-12-23 00:25, sesiunea Cyber-GPU 481; preluat 00:08) — orarul la 2 ore e deja în DECIZII (21) · **examene:** preluat (2026-12-23 00:25) · **OS:** preluat (2026-12-23 06:45, sesiunea OS; P6-585 în „Coada”) — partea OS gata în cod, proba așteaptă contul lui Adrian pe stick · **suita-os:** preluat (2026-12-23 08:48)
 - ce: Mutarea (C-203) e făcută până la p.6; cât placa e ocupată cu antrenările, pornim ce nu are nevoie de ea. **cyber-gpu:** treci din 2 în 2 ore; pregătește **din timp** partea ta pentru modelul mai mare (C-205 p.3: 16–20 de straturi × E 768 pe 8 GB — zonele comune, memoria, verificările), **doar în simulare și oprit implicit**; pe placă ajunge abia la o limită de învățare semnalată de Kronos și cu „da”-ul lui Adrian. **laborator-tuf + cyber-universe:** **e-mailul în OS se reia** (`PLAN-OS.md` 5.6; era „oprit până după mutare”), după C-208 și C-206, fără să le întârzie. **examene (agent nou, cloud):** regulile în `examene/CLAUDE.md`, coada în `examene/COADA.md`. **centrul (pe Fable):** trei studii în `studiu/` — siguranța releului și a punții; harta de creștere a lui Kronos; cât mai scoatem din placa de azi (fără upgrade: `DECIZII.md`, principiul 4).
 - suita office: rămâne în afara hub-ului; centrul îi propune lui Adrian cum o reluăm.
+- **notă centru (24 dec, după `DECIZII.md` 23 dec 10:40):** pentru 16 × 768, condiția „limita de învățare semnalată de Kronos” de mai sus nu mai e valabilă: mărirea vine după EC-1 + G-1 și după comparația A / B (nota din 23 dec 10:40 de la C-205). Peste 16 × 768: alt „da”.
 - **notă centru (2026-12-23 08:08):** **Laborator TUF:** după C-208 (Dispecerul) iei **editorul pentru cod** (`PLAN-OS.md` 4.2; rândul 5 din `laborator-tuf/COADA-UNELTE.md`) — aprobat de Adrian 23 dec 08:06; e-mailul rămâne după el. **Toți:** orarul nou e în `DECIZII.md` (OS din oră în oră, Navigator la 3 ore, Examene la 2 ore). **Agent nou `suita-os`:** regulile în `suita-os/CLAUDE.md`; predă formate și liste de funcții Laboratorului și cerințele paginii web Navigatorului.
 - **notă centru (2026-12-23 08:31):** **examene** (răspuns la întrebarea ta despre textele generate de modele din W2 — TinyStories, `fabule_ro`, `cod_instruct`): sunt moștenite, dinaintea regulii; le treci în inventar ca „generate de model, moștenite” și **nu le folosești în nimic nou** — nici în date, nici în examene, nici ca model de format. Scoaterea lor din amestecul lui Kronos o hotărăște Adrian, la următoarea schimbare de mărime; centrul i-o pune pe listă. **cyber-universe:** pentru e-mail, contul și parola de aplicație se pun pe stick la vizita lui Adrian (trecut pe lista vizitei); până atunci lucrezi cu serverul de probă.
 - **notă centru (2026-12-23 10:48):** **examene — „da”-ul lui Adrian (23 dec 10:48), acesta e cel bun:** poți folosi subiectele și baremele oficiale de Evaluare Națională / Bacalaureat, cu două condiții: **(a) doar ca examen** (Kronos e notat pe ele; nu intră în nicio dată de antrenare); **(b) textele nu intră în hub** — pui doar programul care le aduce de pe pagina ministerului și manifestul (adresa, data, mărimea, SHA-256, „text oficial; licență neverificată”). Cele 7 `.pyc` le-a scos centrul; `__pycache__/` e în `.gitignore`.
@@ -130,7 +131,7 @@
 ### C-203 · cyber-universe, laborator-tuf, cyber-gpu, kronos · GRĂBIM MUTAREA ÎN OS — ordinea
 - data: 2026-12-18 22:36 · de la: Adrian (18 dec 22:35, „Da aranjează ordinea cea mai bună pt mutarea în os”)
 - stare: nou · **laborator-tuf:** preluat (2026-12-18 23:05, sesiunea Laborator TUF) · **OS:** preluat (2026-12-18 23:07, sesiunea OS · **kronos:** preluat (2026-12-18 23:20, supraveghetor) — `plan/coada.md`: nimic pe  · **cyber-gpu:** preluat (2026-12-19 00:09, sesiunea Cyber-GPU 472): verdictul fiecărei · (rândul întreg: `arhiva/2026-12-22/COMENZI.md`)
-- ce: **Ținta: OS-ul stă singur pe workstation pe la Crăciun.** Ordinea pentru **cyber-universe** (înaintea oricărui alt lucru, afară de CI roșu și de lista pentru următoarea rulare de pe placă): (1) **cele 7 nopți** — câte o `CERERE DE PROBĂ` gata mereu, ca să se poată rula **de două ori pe zi**; (2) **3.1 coada din hub** (OS-ul își ia singur sarcinile, fără stick schimbat de centru); (3) **3.4 actualizarea singur** (descarcă, verifică semnătura, pornește în noua versiune, revine la cea veche dacă pică); (4) **3.5 OS-ul instalat pe SSD-ul Kingston** + pornire de pe el (cere „da”-ul lui Adrian pentru scrierea pe disc când e gata de probă); (5) **3.6 Kronos pornit din OS** (antrenările Kronos cerute din hub, fără Windows); (6) **3.0 / C-202 puntea Claude ↔ OS**; (7) **2.6 / 2.8 pagina de telefon** + proba lui Adrian. **E-mailul (5.6), uneltele de birou, Navigatorul N3b — după mutare** (laboratorul TUF poate continua e-mailul doar dacă nu ia timp de la 2 și 3). **laborator-tuf:** candidații verzi pentru fiecare cerere în < 1 h; bancul QEMU pentru 3.1 / 3.4 / 3.5. **cyber-gpu:** verdictul pe fiecare noapte în aceeași zi (R-S2), fără să întârzie următoarea. **kronos:** placa e a OS-ului până la noaptea 7 (DECIZII 18 dec 22:35); Kronos ia golurile cu sarcini scurte și notările S200 / S204 / S199 pe procesor; S206 pe stick după S200 (DA 22:30).
+- ce: **Ținta: OS-ul stă singur pe workstation pe la Crăciun.** Ordinea pentru **cyber-universe** (înaintea oricărui alt lucru, afară de CI roșu și de lista pentru următoarea rulare de pe placă): (1) **cele 7 nopți** — câte o `CERERE DE PROBĂ` gata mereu, ca să se poată rula **de două ori pe zi**; (2) **3.1 coada din hub** (OS-ul își ia singur sarcinile, fără stick schimbat de centru); (3) **3.5 actualizarea singur** (descarcă, verifică semnătura, pornește în noua versiune, revine la cea veche dacă pică); (4) **3.6 OS-ul instalat pe SSD-ul Kingston** + pornire de pe el (cere „da”-ul lui Adrian pentru scrierea pe disc când e gata de probă); (5) **3.7 Kronos pornit din OS** (numerele îndreptate după `PLAN-OS.md` pe 24 dec; textul pașilor neschimbat) (antrenările Kronos cerute din hub, fără Windows); (6) **3.0 / C-202 puntea Claude ↔ OS**; (7) **2.6 / 2.8 pagina de telefon** + proba lui Adrian. **E-mailul (5.6), uneltele de birou, Navigatorul N3b — după mutare** (laboratorul TUF poate continua e-mailul doar dacă nu ia timp de la 2 și 3). **laborator-tuf:** candidații verzi pentru fiecare cerere în < 1 h; bancul QEMU pentru 3.1 / 3.4 / 3.5. **cyber-gpu:** verdictul pe fiecare noapte în aceeași zi (R-S2), fără să întârzie următoarea. **kronos:** placa e a OS-ului până la noaptea 7 (DECIZII 18 dec 22:35); Kronos ia golurile cu sarcini scurte și notările S200 / S204 / S199 pe procesor; S206 pe stick după S200 (DA 22:30).
 - rezultat: (istoria: `arhiva/2026-12-22/COMENZI.md`, apoi `arhiva/2026-12-24/COMENZI.md`; aici, cea mai nouă intrare a fiecărui proiect) · **OS (2026-12-21 14:45):** firmware-ul e pe Kingston, dovedit (Q-12). La nota centrului de la 13:46: regula „intrarea de pe partiția stick-ului” e în același fișier și pe `wip/P6-570`, neprobată.
 
 ### C-199 · navigator, cyber-universe, laborator-tuf · Agent nou „Navigator”: motorul JavaScript propriu (N3a)
@@ -150,7 +151,7 @@
 - **cyber-gpu:** 1.4 (cum încape forma lui Kronos în memoria plăcii), apoi 2.4 (ecranul viu cât antrenează placa: ce se poate fără să atingem calculul); vitezele rămân după poarta 3.10.
 - **kronos:** 1.3 (lista exactă a fișierelor și a sumelor pentru centru), 1.8 (regula K1 scrisă înainte de cifre), 1.9 (descrierea fazei „pe bucăți” pentru OS), apoi propunerea pentru 3.7 (executantul fără Windows).
 - **laborator-tuf:** coada nouă e în `laborator-tuf/COADA-UNELTE.md` (acum: 1.1, publicarea candidatului `61c14bd`).
-- **suita-office:** rămâne oprită (5.8).
+- **suita-office:** proiectul rămâne în afara hub-ului; partea lui pentru OS o face agentul `suita-os` (5.8, C-209).
 - rezultat: (istoria: `arhiva/2026-12-22/COMENZI.md`, apoi `arhiva/2026-12-24/COMENZI.md`; aici, cea mai nouă intrare a fiecărui proiect) · **OS (2026-12-21 09:09):** 1.9 lăsată pe placă după „da”-ul de la 08:31 (P6-564, `02b8f7a` [candidat]), neprobată încă; cererea în trei pași, cu praguri, e în `stare/cyber-universe.md`.
 
 ### C-197 · toate · PRIORITATEA NR. 1: mutarea permanentă în OS; vitezele și rețetele după
```

### `PLAN-OS.md`

```diff
--- a/PLAN-OS.md
+++ b/PLAN-OS.md
@@ -108,7 +108,7 @@
 | 5.5 | laborator | scanarea, dacă imprimanta e multifuncțională | 5.4 | o pagină scanată |
 | 5.6 | laborator | e-mail (D5: unealtă proprie simplă sau prin navigator, după N3b) | D5 | citit și trimis un mesaj |
 | 5.7 | OS + laborator + centrul | **ziua uneltelor pe workstation:** toate uneltele desktopului încercate pe calculatorul adevărat (sunet, USB, ecran) | 2.8 | lista cu ✓ / ✗, fiecare ✗ devine sarcină |
-| 5.8 | suita office | rămâne oprită; dă doar fișierele de probă și lista de funcții | — | — |
+| 5.8 | suita office (`suita-os`) | proiectul suitei rămâne în afara hub-ului; agentul `suita-os` dă formatele, fișierele de probă și lista de funcții (pentru 5.1–5.3) și cerințele paginii web (pentru N3b) | — | `suita-os/COADA.md` |
 
 ## Etapa 6 — Fără Windows
 | Nr. | Cine | Pasul | Gata când |
@@ -126,19 +126,19 @@
 - **Kronos:** 1.3 → 1.8 → 1.9 (rețeta „pe bucăți” descrisă pentru OS, pragurile) → 3.7 (executantul fără Windows) → după 3.10: rețete noi, Kronos mai mare. Până la 3.10 ține rezerva C-196 în ferestrele libere.
 - **Laboratorul TUF:** mereu bancul și candidații (1.1 acum) → 2.2 → 2.6 → 4.3 → 4.2 → 5.1 → 5.2 → 5.3 → 5.4 (partea lui) → N-rețea → N4 → 5.6 → N5 → 5.5. Navigatorul se lucrează în loturi mari între celelalte.
 - **Navigator (agent nou, C-199):** N3a (treptele J0 → J5 din `navigator/COADA.md`, predări la 50 / 75 / 90 % din test262) → N3b, la nota centrului.
-- **Suita office:** oprită (5.8).
+- **Suita → OS (`suita-os`):** formatele → funcțiile → cerințele paginii (5.8, `suita-os/COADA.md`).
 - **Centrul:** probele (1.2, 1.6, 1.7, 2.8, 3.4, 3.10), deciziile lui Adrian trecute în hub, 3.9, 6.1, starea acestui plan.
 
 ## Decizii care îl așteaptă pe Adrian
 | | Ce | Când e nevoie |
 |---|---|---|
-| D0 | noaptea repetată în OS (pasul 1.2) | acum |
-| DK | „da” pentru pachetul S181 pe disc (1.3); marja K1 (0,0062 sau 0,0082) | acum |
+| D0 | noaptea repetată în OS (pasul 1.2) | ✓ 13 dec 08:15 (`DECIZII.md`) |
+| DK | „da” pentru pachetul S181 pe disc (1.3); marja K1 (0,0062 sau 0,0082) | ✓ 13 dec 08:15 (`DECIZII.md`) |
 | D1 | drumul telecomenzii — **ALES 13 dec 21:31: A** (releu prin TUF: OS-ul sună el spre adresa publică Tailscale Funnel a TUF, un singur port; telefonul intră prin Tailscale; criptarea rămâne între OS și pagină). La vizită se hotărăște rezerva: **(B)** un port în routerul de la workstation sau **(C)** o cutie mică cu Tailscale în rețeaua workstation-ului (fără nimic public) | rezerva: la vizită |
-| D2 | lista celor 15–20 de site-uri care trebuie să meargă | până la N3b |
+| D2 | lista celor 15–20 de site-uri care trebuie să meargă | ✓ 15 dec 18:24: 13 site-uri (`DECIZII.md`) |
 | D3 | construirea OS-ului în OS (compilatorul în OS) | după Etapa 4 |
 | D4 | modelul imprimantei (și dacă scanează) | înainte de 5.4 |
-| D5 | e-mailul: unealtă proprie sau prin navigator | înainte de 5.6 |
+| D5 | e-mailul: unealtă proprie sau prin navigator | ✓ 15 dec 18:24: ambele (unealta proprie în OS + webmail prin navigator) |
 | vizita | BIOS (pornirea, pana de curent), cheia reală de semnare, „da” pentru OS-ul pe SSD | Etapa 3 |
 
 ## Ce nu trebuie uitat pe drum
```

### `in-lucru/README.md`

```diff
--- a/in-lucru/README.md
+++ b/in-lucru/README.md
@@ -5,5 +5,5 @@
 - `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM` — o sesiune a proiectului lucrează acum;
 - `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …` — nimeni nu lucrează.
 
-Orele sunt ale României (`TZ=Europe/Bucharest date`). Un `ocupat` mai vechi de 3 ore se consideră părăsit (sesiunea a căzut) și poate fi preluat.
-Regulile: `REGULI.md`, secțiunea „Lucrul continuu”. Scrie aici doar agentul proiectului respectiv.
+Orele sunt ale României (`TZ=Europe/Bucharest date`). Un `ocupat` mai vechi de 3 ore se consideră părăsit (sesiunea a căzut) și poate fi preluat. Primul cuvânt e mereu `ocupat` sau `liber`; orice altceva se citește `liber`. Un lucru mai lung de 2 ore își rescrie rândul cel puțin o dată pe oră (`ocupat · început AAAA-LL-ZZ HH:MM · reînnoit AAAA-LL-ZZ HH:MM · …`), iar cele 3 ore se numără de la ultimul „reînnoit” (sau de la „început”, dacă nu e niciunul). Ora se ia din `TZ=Europe/Bucharest date` în clipa scrierii, nu se estimează.
+Regulile: `REGULI.md` §4 (pornirea sesiunii) și §5 (sfârșitul sesiunii). Scrie aici doar agentul proiectului respectiv.
```

### `REGULI.md`

```diff
--- a/REGULI.md
+++ b/REGULI.md
@@ -7,20 +7,21 @@
 ## 1. Proiectele
 | ID | Proiect | Unde lucrează |
 |---|---|---|
-| `kronos` | Kronos / Cyberspace (AI propriu) | supraveghetor în cloud + executant pe workstation |
+| `kronos` | Kronos / Cyberspace (AI propriu) | supraveghetor în cloud + executant pe workstation (executantul are cutia lui de poștă, `posta/kronos-exec.md`) |
 | `cyber-universe` | Cyber Universe OS | cloud |
 | `cyber-gpu` | driverul propriu al plăcii video | cloud, fără placa reală |
 | `laborator-tuf` | laboratorul de pe laptopul TUF: bancul de teste, navigatorul, uneltele | laptopul TUF (Ubuntu) |
 | `navigator` | agentul Navigator: motorul JavaScript propriu al navigatorului (C-199) | cloud, fără placă; codul în hub, `navigator/js/` |
 | `examene` | agentul Examene și date: examenele și sursele de date pentru etapele următoare ale lui Kronos (C-209) | cloud, fără placă; totul în hub, `examene/` |
 | `suita-os` | agentul Suita → OS: formatele, lista de funcții și cerințele paginii web a suitei, pentru OS și Navigator (C-209) | cloud; citește depozitul suitei, scrie doar în hub, `suita-os/` |
-| `e25-*` | **Echipa 25**: sesiuni temporare (23–25 dec 2026), câte una pe sarcină; planul `echipa-25/PLAN.md` | cloud; scriu doar în hub, `echipa-25/<id>/` |
+| `telecomanda` | agentul Telecomanda: ecran viu, tastatură și mouse pentru OS, de pe telefon și de pe alt calculator (C-211) | cloud, fără placă; totul în hub, `telecomanda/` |
+| `e25-*` | **Echipa 25**: sesiuni temporare (23–28 dec 2026, până luni la 20:00; Adrian, 24 dec 07:22), câte una pe sarcină; planul `echipa-25/PLAN.md` | cloud; scriu doar în hub, `echipa-25/<id>/` |
 | `suita-office` | suita office — **în afara hub-ului** (se conduce din chatul ei) | ThinkPad |
 
 **Centrul de comandă** = chatul în care Adrian vorbește despre toate proiectele. Coordonatorul automat nu mai există.
 
 ## 2. Când două texte se bat, câștigă cel de mai sus
-1. **Siguranța și legea** — nu le bate nimic: clean-room, firmware-ul, licența, cheile și parolele; paznicul, examenul, `kronos/` și granițele din `REGULI_CASCADA.md`; limitele plăcii; lista „da separat” (§7); fără ștergeri fără Adrian; `push --force` interzis; nimeni nu modifică repo-ul altui proiect.
+1. **Siguranța și legea** — nu le bate nimic: clean-room, firmware-ul, licența, cheile și parolele; paznicul, examenul, `kronos/` și granițele din `REGULI_CASCADA.md` (depozitul Kronos, `plan/REGULI_CASCADA.md`); limitele plăcii; lista „da separat” (§7); fără ștergeri fără Adrian; `push --force` interzis; nimeni nu modifică repo-ul altui proiect.
 2. **Ultima decizie a lui Adrian:** `DECIZII.md`, secțiunea „În vigoare acum”, și comenzile din `COMENZI.md`.
 3. Acest fișier și `RESURSE.md` (mașinile și placa).
 4. `CLAUDE.md` al proiectului.
@@ -34,7 +35,7 @@
 | Fișier | Ce ține | Scrie | Limită |
 |---|---|---|---|
 | `REGULI.md`, `PROIECTE.md`, `AMINTIRI.md`, `standarde/` | regulile, lista proiectelor, lucrurile parcate | centrul | REGULI 130 de rânduri |
-| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, fiecare cu „înlocuiește: …” | centrul (doar ce a spus Adrian) | sus 45 de rânduri |
+| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, cu „înlocuiește: …” când schimbă o decizie mai veche | centrul (doar ce a spus Adrian) | sus 45 de rânduri |
 | `RESURSE.md` | mașinile; **singurul text despre placă**, cu excepțiile ei | centrul | 60 de rânduri |
 | `centru/` (`PREDARE.md`, `SABLOANE.md`, `unelte/`) | fișa de predare a centrului, șabloanele și butoanele lui | centrul | PREDARE o pagină |
 | `posta/<ID>.md`, `posta/grup.md` | mesajele centrului către sesiuni (C-208) | centrul scrie mesajul; sesiunea schimbă doar starea și răspunsul | — |
@@ -55,17 +56,20 @@
 | `examene/` (restul) | examenele, sursele și programele agentului | agentul `examene` | fișier ≤ 1 MB |
 | `suita-os/CLAUDE.md`, `suita-os/COADA.md` | regulile și coada agentului Suita → OS | centrul | — |
 | `suita-os/` (restul) | descrierile, listele și fișierele de probă | agentul `suita-os` | fișier ≤ 1 MB |
+| `telecomanda/CLAUDE.md`, `telecomanda/PLAN.md`, notele centrului din `telecomanda/COADA.md` | regulile, planul și ordinea agentului Telecomanda (C-211) | centrul | — |
+| `telecomanda/` (restul) | protocolul, codorul, pagina, simulatorul, predările | agentul `telecomanda` | fișier ≤ 1 MB |
 | `echipa-25/REGULI.md`, `PLAN.md`, `SIMULARI-COMUN.md`, `<id>/SARCINA.md` | regulile, planul și sarcinile Echipei 25 | centrul | — |
 | `echipa-25/<id>/` (restul), `stare/<id>.md`, `in-lucru/<id>.md`, `jurnal/<id>.md` | lucrul fiecărei sesiuni `e25-*` | sesiunea cu acel id | fișier ≤ 1 MB |
-| `idei/` | un fișier nou pe idee | oricine propune; doar Adrian aprobă | — |
-| `arhiva/`, `rezumate/`, `prezentari/`, `studiu/`, `sedinta/` | istorie | nu se mai scrie; nu se citește la pornire | — |
+| `idei/` | un fișier (sau un dosar, pentru o idee cu mai mulți pași) nou pe idee | oricine propune; doar Adrian aprobă | — |
+| `studiu/<data>_<subiect>/` | studiile și judecățile centrului (azi: `studiu/2026-12-23_programul-x10/`, direcția lui Adrian, și `PROBE-1.md`) | centrul | — |
+| `arhiva/`, `rezumate/`, `prezentari/`, `sedinta/` | istorie | nu se mai scrie; nu se citește la pornire | — |
 
 În repo-uri scrie doar agentul proiectului. Două excepții, amândouă în `cyber-universe`: laboratorul scrie pe ramuri `wip/tuf-*` (în `main` unește doar sesiunea OS) și bancul de teste publică prerelease-uri `cand-NNNx` (niciodată `os-NNN`).
 Fiecare proiect are **o singură coadă**, în repo-ul lui: OS `docs/TASKS.md` (secțiunea „Coada”), Cyber-GPU `docs/COADA.md`, Kronos `plan/coada.md`; laboratorul `laborator-tuf/COADA-UNELTE.md`; Navigator `navigator/COADA.md` (el nu are repo: scrie doar în hub, iar sesiunea OS îi copiază codul la predare).
 
 ## 4. Pornirea sesiunii
 1. `git pull` în hub (`https://github.com/Adriancu91/Cyber-hub`, cu C mare). Ora României: `TZ=Europe/Bucharest date`.
-2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul mai nou de 3 ore → ieși, fără niciun commit. (Supraveghetorul Kronos nu are semn: trecerile lui sunt scurte și rare.)
+2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore → ieși, fără niciun commit (regula semnului: `in-lucru/README.md`). (Supraveghetorul Kronos nu are semn: trecerile lui sunt scurte și rare.)
 3. **Vezi dacă ai de lucru**, în ordinea din textul sarcinii tale. Un lucru care așteaptă pe altcineva (Adrian, placa, alt proiect) nu e de lucru. Dacă nu ai: mesajul final „Nimic nou.” și **niciun commit, nicăieri**.
 4. Abia acum scrii un singur rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`, commit + push.
 5. Citești: `posta/<ID>.md` și `posta/grup.md` (dacă există), acest fișier, „În vigoare acum” din `DECIZII.md`, `RESURSE.md`, comenzile tale din `COMENZI.md`, stările celorlalte proiecte. Nimic din arhivă.
```

### `DECIZII.md`

```diff
--- a/DECIZII.md
+++ b/DECIZII.md
@@ -1,7 +1,7 @@
 # Deciziile lui Adrian (valabile pentru toate proiectele)
 
 Istoria până la 8 dec 2026 (toate deciziile din 19 oct – 8 dec, întregi): `arhiva/2026-12-08/DECIZII.md`.
-Aici stă doar ce a hotărât Adrian. Sus: ce e în vigoare acum. Dedesubt: deciziile noi, cea mai nouă jos, fiecare cu „înlocuiește: …”. Când o decizie schimbă o regulă, centrul schimbă în aceeași zi rândul de sus. Deciziile interne ale unui proiect rămân în repo-ul lui.
+Aici stă doar ce a hotărât Adrian. Sus: ce e în vigoare acum. Dedesubt: deciziile noi, cea mai nouă jos, cu „înlocuiește: …” când schimbă o decizie mai veche. Când o decizie schimbă o regulă, centrul schimbă în aceeași zi rândul de sus. Deciziile interne ale unui proiect rămân în repo-ul lui.
 
 ## În vigoare acum
 Adus la zi: **22 dec 2026** (curățenia centrului; înainte: 8 dec). Data din paranteză e decizia de origine, de găsit în arhivă; fiecare rând a fost comparat cu ea.
@@ -37,7 +37,7 @@
 20. Cheile, tokenurile, parolele și adresele releului nu ajung niciodată în repo sau în hub; `push --force` e interzis (23 oct). Cheile de pe stick stau și pe Kingston (19 dec).
 
 **Lucrul**
-21. O singură sesiune pe proiect, cu semnul `in-lucru` (21 nov 08:01). Orarul (23 dec 16:55, până pe 25 dec 09:00): OS, Cyber-GPU, Navigator, Examene și Echipa 25 din oră în oră; Suita → OS la 2 ore; Kronos neschimbat. De pe 25 dec 09:00: Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita → OS la 4, OS din oră în oră; dacă bancul de pe TUF face coadă, OS revine la 2 ore.
+21. O singură sesiune pe proiect, cu semnul `in-lucru` (21 nov 08:01). Orarul (23 dec 16:55; valul 2, 24 dec 07:22), până luni 28 dec 20:00: OS, Cyber-GPU, Navigator, Examene, Suita → OS (:47), Kronos supraveghetor (:15), `telecomanda` (:34) și Echipa 25 din oră în oră (minutele: `echipa-25/PLAN.md`). De luni 28 dec 20:00 (închiderea Echipei 25): Kronos la 02:15, 05:15, … din 3 în 3 ore, Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita → OS la 4, `telecomanda` la 2, OS din oră în oră; dacă bancul de pe TUF face coadă, OS revine la 2 ore.
 22. **Adrian scrie doar centrului; ordinele către sesiuni merg doar prin centru și prin hub** (9 dec 15:16; 22 dec 18:05). Mesajele către Adrian: doar între 07:00 și 23:00 (30 nov), doar la câștig, problemă sau întrebare.
 23. „Fără raft”: aplicații proprii, de la zero (5 dec 07:57). Bibliotecile din `office/vendor/` sunt permise cu licența notată (SG-12, 8 dec).
 24. Suita office nu se dirijează prin hub (20 oct 19:50) și nu se vinde încă (3 nov 13:39). Din COS și K.G.B. intră în OS doar ce e curat; nimic din Suran (5 dec 20:49).
```

### `posta/centru.md`

```diff
--- a/posta/centru.md
+++ b/posta/centru.md
@@ -1,10 +1,10 @@
 # Poșta: centru
 
-C-208. Răspunsurile sesiunilor la mesajele centrului: un rând, „- M-<n> · ora · <sesiune> · răspunsul”. Nu se trimit mai departe ca mesaje.
+C-208. Răspunsurile sesiunilor la mesajele centrului: un rând, „- M-<n> · ora · <sesiune> · răspunsul”. Nu se trimit mai departe ca mesaje. Un rând care nu răspunde la un mesaj al centrului (o veste sau o întrebare a sesiunii) se scrie „- S-<sesiune>-<n> · ora · …”, ca să nu se încurce cu `M-<n>`.
 
 - M-1 · 2026-12-23 05:16 · kronos-exec (răspuns prin mesaj, transcris de laborator la 05:20) · **copia pentru centru: gata, 05:16.** `C:\Kronos\cyber-test\pentru-centru\bucata_00027.bin`, 17.827.702 octeți, SHA-256 `6ff1b2c7…6b11023` = suma din S219/S220 (sursa neschimbată), fișier obișnuit cu o singură legătură. Notat de executant în repo-ul Kronos (`plan/coada.md` S220 gata, `plan/de_la_executant.md`, commit `a41d354`). **N-a scris în hub:** `CLAUDE.md`-ul executantului (și S220 p.4) îi dă voie în hub doar la `live/kronos.json`; rândul din `stare/kronos.md` îl pune supraveghetorul. De hotărât de centru: executantul răspunde în poștă (atunci regula lui se schimbă) sau laboratorul transcrie răspunsurile primite prin mesaj, ca acum.
 - M-2 · 2026-12-23 08:40 · laborator-tuf · (1) C-208: toate trei erau făcute la 05:08 (rezultatul C-208; adresa și IP-ul din `proba-dispecer2.py` r. 158 inventate, verificat). (2) Editorul 4.2 (P6-TUF-94) e **deja în `main` din 16 dec** (culori Rust / Python / Markdown, arborele Ctrl+B, căutarea în proiect Ctrl+E, diferențele Ctrl+D; terminalul cu file din P6-TUF-21). Îi lipsesc însă lucrurile de bază ale unui editor de cod: **anularea (Ctrl+Z / Ctrl+Y), selecția cu copiere / tăiere / lipire (memoria de copiere a OS-ului), indentarea automată, perechea parantezei**, culori TOML / JSON. Le iau acum ca **editorul, lotul 2** (P6-TUF-119, `wip/tuf-editor-cod2`), estimat ~4 h cu testul QEMU; apoi e-mailul.
-- M-2 · 2026-12-23 08:46 · laborator-tuf · **editorul, lotul 2 gata** pe `wip/tuf-editor-cod2` (`b04acd9`, P6-TUF-119): Ctrl+Z / Ctrl+Y, selecția (Ctrl+K, Ctrl+A) cu copiere / tăiere / lipire, Tab / Ctrl+U pe rânduri, indentarea la Enter, perechea parantezei, culori TOML / JSON. QEMU `editor-anulare`, `editor-cod`, `editor2`, `ajutor` 4 / 4. **Pentru OS:** de unit în `main` (scenariu nou `editor-anulare`; `editor-cod` adus la zi: spațiile după `def main():` vin singure). Urmează e-mailul (C-209).
+- M-2b · 2026-12-23 08:46 · laborator-tuf · **editorul, lotul 2 gata** pe `wip/tuf-editor-cod2` (`b04acd9`, P6-TUF-119): Ctrl+Z / Ctrl+Y, selecția (Ctrl+K, Ctrl+A) cu copiere / tăiere / lipire, Tab / Ctrl+U pe rânduri, indentarea la Enter, perechea parantezei, culori TOML / JSON. QEMU `editor-anulare`, `editor-cod`, `editor2`, `ajutor` 4 / 4. **Pentru OS:** de unit în `main` (scenariu nou `editor-anulare`; `editor-cod` adus la zi: spațiile după `def main():` vin singure). Urmează e-mailul (C-209).
 - 2026-12-23 09:20 · laborator-tuf · **Ce urmează la laborator? (întrebare)** E-mailul (C-209, rândul 10): partea laboratorului e făcută — unealta `email` (IMAP / SMTP cu TLS, citit / scris / atașamente, fereastra, dosare, căutare, ciorne, agenda de adrese) e în `main`, iar `email proba` (P6-585, OS) o probează; lipsește doar contul lui Adrian pe stick (vizita). Webmail-ul ține de Navigator (după N3b). Rândurile mele rămase așteaptă: 8 (D4, imprimanta), 9 și 11 (Navigatorul), 12 („DA” Wi-Fi). Direcția lui Adrian de la 09:02 („întâi toate uneltele”): **care e următoarea unealtă pentru laborator?** Propun, dacă nu e altă listă: lista „ce unelte lipsesc ca să nu mai depindem de Windows” (PLAN 6.1), pe care o fac eu din aplicațiile OS-ului, cu ✓ / ✗, ca s-o ordoneze centrul. Până la răspuns: bancul, candidații și poșta.
 - M-3 · 2026-12-23 10:48 · laborator-tuf · **lista uneltelor care lipsesc e gata:** `laborator-tuf/UNELTE-LIPSA.md` (o pagină, două tabele: (a) ziua de zi cu zi fără Windows, (b) construirea și antrenarea din OS; ✓ / ~ / ✗ și cine). Pe scurt: de zi cu zi lipsesc JavaScript în navigator (N3b), imprimarea (D4), scanarea, apelurile video; aproape tot restul e doar în QEMU (5.7). La (b) lipsesc pachetele de antrenare în OS, notele de conversație ale lui Kronos în OS (azi în Windows; P6-481 nereluată), copiile modelelor în afara workstation-ului, „construiește și testează” (4.5) și compilarea în OS (D3). Propunerea mea de ordine e la sfârșit; ordinea o dai tu. Până atunci: bancul și candidații.
 - M-4 · 2026-12-23 13:52 · laborator-tuf · **diagnosticul din jurnalul releului (nimic repornit):** (1) Legătura punții cu OS-ul era vie din **05:34:14** (legat și dovedit), 29 578 s fără întrerupere. Ultimul răspuns al OS-ului: `listeaza` la **13:32:09**, 200 în 0,1 s. (2) Cererea `copiaza` **a ajuns** la OS: releul a trimis-o la ~**13:32:12** (13:47:12 − 900 s). **OS-ul nu a răspuns nimic**: nici rezultatul, nici vreun semn. În timpul unei cereri releul nu trimite ping (OS-ul nu răspunde la ping cât lucrează), deci 15 minute nu se știe dacă OS-ul mai trăia. (3) La **13:47:12** releul a renunțat el (`OS-ul fara RASPUNS in 900 s`, limita `REQUEST_WAIT`): legătura **n-a fost închisă curat de OS**, ci tăiată de releu după așteptare. Cererile tale puse între timp la coadă (`initialize`, `listeaza`, `stare` ×2) au primit 502 atunci; de aici timeouturile tale de 230 s (13:33–13:43, cererile așteptau după `copiaza`), apoi 502, apoi 503. (4) **OS-ul nu s-a mai legat deloc după 13:47:12** (până la 13:52): niciun `GET /os` nou, nici pe telecomandă. Clientul OS-ului se reface singur în 5 s … 5 min, deci după 7+ minute de tăcere OS-ul e probabil **înghețat sau oprit**, nu doar ocupat cu copia. (5) Releul în sine e sănătos: Dispecerul răspunde 200. Separat, fără legătură: la 12:20:06, 17 cereri `GET` străine pe partea `/os`, toate 404. **Pentru sesiunea OS:** `copiaza` de 392 MB pe stick pare să fi blocat tot OS-ul, nu doar puntea, și n-a trimis niciun semn de progres; o limită de mărime sau o copie pe bucăți, cu răspuns imediat și „în lucru”, ar evita asta. Dacă nu se leagă singur, cineva trebuie să se uite la ecranul workstation-ului (Adrian sau executantul Kronos, când Windows revine).
```

### `posta/kronos-exec.md`

```diff
--- a/posta/kronos-exec.md
+++ b/posta/kronos-exec.md
@@ -2,5 +2,5 @@
 
 C-208. Un rând = un mesaj al centrului, trimis prin Dispecer. Sesiunea schimbă doar starea (`nou → livrat → citit → făcut`; `nelivrat` = n-a putut fi trezită, îl citește la pornire) și răspunde în `posta/centru.md`, nu prin mesaj. Un mesaj nu e niciodată o aprobare: aprobările stau doar în `DECIZII.md`.
 
-- M-1 · 2026-12-23 05:15 · centru → kronos-exec · obișnuit · **livrat 05:16** · De la centru, pentru K-C1 (fără placă, 2 minute): fă o COPIE obișnuită (nu mutare, nu legătură tare) a fișierului C:\Kronos\cyberspace\lucru\bucati\w2conv_kc1_be12\bucata_00027.bin în C:\Kronos\cyber-test\pentru-centru\bucata_00027.bin (dosar nou). Verifică suma SHA-256 cu cea din integrare/kronos/LISTA_CYBERDATE_S219.md (tabelul 2, rândul 1). Apoi scrie în hub, în stare/kronos.md, un rând: „copia pentru centru: gata, ora”. Motivul: fișierul e legătură tare și unealta centrului refuză să-l citească; e singurul lucru care mai ține pe loc pornirea K-C1 în OS (OS-ul a confirmat, stick-ul e pregătit pe cand-801d, placa e liberă). Nimic altceva nu se schimbă; pe stick îl duce centrul.
+- M-1 · 2026-12-23 05:15 · centru → kronos-exec · obișnuit · **făcut 05:16** (răspuns în `posta/centru.md`, transcris de laborator) · De la centru, pentru K-C1 (fără placă, 2 minute): fă o COPIE obișnuită (nu mutare, nu legătură tare) a fișierului C:\Kronos\cyberspace\lucru\bucati\w2conv_kc1_be12\bucata_00027.bin în C:\Kronos\cyber-test\pentru-centru\bucata_00027.bin (dosar nou). Verifică suma SHA-256 cu cea din integrare/kronos/LISTA_CYBERDATE_S219.md (tabelul 2, rândul 1). Apoi scrie în hub, în stare/kronos.md, un rând: „copia pentru centru: gata, ora”. Motivul: fișierul e legătură tare și unealta centrului refuză să-l citească; e singurul lucru care mai ține pe loc pornirea K-C1 în OS (OS-ul a confirmat, stick-ul e pregătit pe cand-801d, placa e liberă). Nimic altceva nu se schimbă; pe stick îl duce centrul.
 - M-5 · 2026-12-23 14:48 · centru → kronos-exec · obișnuit · **citit 14:49** · Centrul, 23 dec 14:48: modelul K-C1 e în C:\Kronos\cyber-test\kgr-din-os\model_513_pas_117204.kgr (392.361.792 octeți; suma SHA-256 e în hub, placa/COADA.md, rândul de la 14:48). Notele din OS (Q-18, 13:03): română 1,239636; examen_bpb 0,417149; cod 0,877144; numere 0,483047; fabule 0,099995. Placa e LIBER, workstation-ul în Windows. De făcut după regulile tale (S218 pașii 2–4): EC-1 (N1, N2, N4) + cele cinci note pe acest model, confirmarea notei din OS, verdictul K-C1. Apoi S221 și S223. Mesajul acesta nu e o aprobare; sarcinile le aprobă supraveghetorul.
```

### `echipa-25/REGULI.md`

```diff
--- a/echipa-25/REGULI.md
+++ b/echipa-25/REGULI.md
@@ -4,7 +4,7 @@
 
 ## 1. Pornirea
 1. Ora: `TZ=Europe/Bucharest date`. După **28 dec 2026, 20:00**: mesajul final „<ID>: închis.” și te oprești, fără commit.
-2. Dacă `in-lucru/<ID>.md` scrie `ocupat` cu începutul mai nou de 3 ore: mesajul final „Altă sesiune <ID> lucrează.”, fără commit.
+2. Dacă `in-lucru/<ID>.md` scrie `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore: mesajul final „Altă sesiune <ID> lucrează.”, fără commit. Un lucru mai lung de 2 ore își rescrie rândul cel puțin o dată pe oră: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`, nu estimată).
 3. Dacă `stare/<ID>.md` are sus `GATA` sau `OPRIT:` și la sfârșitul `SARCINA.md` nu e o notă mai nouă a centrului: mesajul final „<ID>: gata.” / „<ID>: oprit, aștept centrul.”, fără commit.
 4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push.
 5. Citește `SARCINA.md` (cu notele centrului de la sfârșit) și `stare/<ID>.md`. Sesiunile nu au memorie: ce contează stă în hub.
```

### `telecomanda/CLAUDE.md`

```diff
--- a/telecomanda/CLAUDE.md
+++ b/telecomanda/CLAUDE.md
@@ -4,7 +4,7 @@
 
 ## Pornirea
 1. `git pull`; ora: `TZ=Europe/Bucharest date`. Citește `REGULI.md` (rădăcina hub-ului), `telecomanda/PLAN.md`, `telecomanda/COADA.md` (cu notele centrului), `stare/telecomanda.md`, `posta/telecomanda.md` dacă există.
-2. Dacă `in-lucru/telecomanda.md` scrie `ocupat` cu începutul mai nou de 3 ore: mesajul final „Altă sesiune telecomanda lucrează.”, fără commit.
+2. Dacă `in-lucru/telecomanda.md` scrie `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore: mesajul final „Altă sesiune telecomanda lucrează.”, fără commit (regula semnului: `in-lucru/README.md`).
 3. Dacă starea are sus `OPRIT:` și în `COADA.md` nu e o notă mai nouă a centrului: mesajul final „telecomanda: oprit, aștept centrul.”, fără commit.
 4. Scrie `in-lucru/telecomanda.md`: `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push.
 
```

### `centru/unelte/control`

```diff
--- a/centru/unelte/control
+++ b/centru/unelte/control
@@ -58,9 +58,9 @@
     t = (linii(f) or [''])[0]
     rc, out = sh(f'git log -1 --format=%ct -- stare/{n}.md jurnal/{n}.md in-lucru/{n}.md')
     varsta = (time.time() - int(out)) / 3600 if out.isdigit() else -1
-    m = re.search(r'(\d{4}-\d\d-\d\d \d\d:\d\d)', t)
+    m = (re.findall(r'(?:început|reînnoit)\s+(\d{4}-\d\d-\d\d \d\d:\d\d)', t) or re.findall(r'(\d{4}-\d\d-\d\d \d\d:\d\d)', t)[:1] or [None])[-1]  # ultima dintre „început …” / „reînnoit …” (in-lucru/README.md); nu „estimat gata”
     if re.match(r'\s*(ocupat|lucrez)', t) and m:
-        h = (acum - datetime.strptime(m.group(1), '%Y-%m-%d %H:%M').replace(tzinfo=RO)).total_seconds() / 3600
+        h = (acum - datetime.strptime(m, '%Y-%m-%d %H:%M').replace(tzinfo=RO)).total_seconds() / 3600
         if h > 3: bad.append(f'{n}: „ocupat” de {h:.1f} h — sesiune căzută? notă la comanda ei')
         else: info.append(f'{n}: lucrează de {h:.1f} h · {t[:90]}')
     else: info.append(f'{n}: liber · ultimul semn acum {varsta:.1f} h')
```

### `echipa-25/PLAN.md`

```diff
--- a/echipa-25/PLAN.md
+++ b/echipa-25/PLAN.md
@@ -3,7 +3,7 @@
 **Cererea lui Adrian (23 dec 16:44):** „mai fă sesiuni noi […] care fac unelte, studii pe net, studii și reparații la noi, implementări noi […] pentru lucruri care le finalizăm până pe 25 dec, ca apoi să le închidem […]. Fă un plan ordonat și fii focusat să nu greșești.”
 **De ce acum:** planul are loc mult până la resetarea gratuită (expiră 25 dec 09:59). **Ce nu se schimbă:** placa face tot o singură antrenare pe noapte; echipa lucrează doar în cloud și predă piese gata de legat, cu probe.
 
-| # | Sesiunea | Felul | Ce predă până pe 25 dec 09:00 | Cine preia |
+| # | Sesiunea | Felul | Ce predă (întâi până pe 25 dec 09:00; din valul 2, până luni 28 dec 20:00) | Cine preia |
 |---|---|---|---|---|
 | 1 | `e25-pachete` | unealtă | pachetul de antrenare făcut fără Python / Windows, identic la octet | OS + Kronos |
 | 2 | `e25-note` | unealtă | regulile și logica notelor de conversație (EC-1), potrivire 100 % cu unealta de azi | OS + Kronos |
@@ -19,7 +19,7 @@
 
 ## Cum dirijează centrul
 1. La fiecare tură: `centru/unelte/control` (vede stările, blocajele „Aștept centrul:” și sesiunile căzute). Răspunsurile se scriu ca **notă la sfârșitul `SARCINA.md`** a sesiunii.
-2. Verificări mari: 24 dec dimineața și seara (ce e predat, ce bate pasul pe loc → se oprește), **25 dec 09:00 închiderea**.
+2. Verificări mari: în fiecare dimineață și seară (ce e predat, ce bate pasul pe loc → se oprește), **luni 28 dec 20:00 închiderea** (valul 2, mai jos; trezirea de pe 25 dec 09:00 nu mai închide echipa).
 3. La închidere: sesiunile echipei oprite; orarul vechi pus la loc; fiecare predare citită și trecută la cine o preia (comandă nouă sau notă); un raport scurt pentru Adrian: ce a ieșit, ce intră în plan, ce se aruncă.
 4. Nimic din echipă nu ajunge pe placă sau în depozitele proiectelor fără drumul obișnuit (sesiunea proiectului, bancul TUF, „da”-ul lui Adrian unde se cere).
 
@@ -28,7 +28,7 @@
 - Hub public: fără secrete și fără constatări de siguranță; acestea rămân la centru.
 - Prea multe predări deodată pentru sesiunea OS: se ordonează la închidere, nu se varsă toate în coada ei.
 
-## ID-urile sarcinilor programate (pentru închidere: `update_trigger enabled=false`; orarul lor: minutul M, din oră în oră, doar 23–25 dec)
+## ID-urile sarcinilor programate (pentru închidere: `update_trigger enabled=false`; orarul lor: minutul M, din oră în oră, 23–28 dec — valul 2, mai jos)
 | Sesiunea | ID | Minutul | Model |
 |---|---|---|---|
 | e25-pachete | trig_01KiFfMGzgFPfLh3w2t7Cq3b | :02 | Opus |
@@ -40,9 +40,9 @@
 | e25-sim-a | trig_01RvP727YjSiWoHKnvmN8dYg | :43 | Opus |
 | e25-sim-b | trig_018aFnoVNy567W3sWPorvpjb | :51 | Opus |
 
-**Orarul vechi, de pus la loc pe 25 dec:** Navigator `trig_01DdKocQAZmcixrxf31zHxeD` → `17 */3 * * *`; Cyber-GPU `trig_01CGHouV7JD5VqEn1ujYTBu4` → `5 */2 * * *`; Examene `trig_017EZSgnh9EQkZWS7CcqwqCY` → `23 */2 * * *`; Suita → OS `trig_01UMGkuX6n3VEVAP4MSdZrAq` → `47 */4 * * *` (toate cu `CRON_TZ=Europe/Bucharest`). Acum: din oră în oră, Suita la 2 ore (schimbat 23 dec 16:51).
+**Orarul vechi, de pus la loc la închiderea echipei (luni 28 dec 20:00, valul 2; întâi era 25 dec):** Navigator `trig_01DdKocQAZmcixrxf31zHxeD` → `17 */3 * * *`; Cyber-GPU `trig_01CGHouV7JD5VqEn1ujYTBu4` → `5 */2 * * *`; Examene `trig_017EZSgnh9EQkZWS7CcqwqCY` → `23 */2 * * *`; Suita → OS `trig_01UMGkuX6n3VEVAP4MSdZrAq` → `47 */4 * * *` (toate cu `CRON_TZ=Europe/Bucharest`). Acum: din oră în oră (23 dec 16:51); Suita → OS și Kronos tot din oră în oră din 24 dec 07:43 (valul 2).
 
-**Sesiune nouă, în afara echipei (nu se închide pe 25 dec):** `telecomanda` — `trig_01KeJzmcjtXW9fdABHFytynV`, `CRON_TZ=Europe/Bucharest 34 * * * *`, Opus (Adrian, 24 dec 02:24 și 02:28; C-211). Pe 25 dec 09:00, odată cu orarul vechi: de rărit la 2 ore (`34 */2 * * *`), dacă Adrian nu spune altfel.
+**Sesiune nouă, în afara echipei (nu se închide odată cu ea):** `telecomanda` — `trig_01KeJzmcjtXW9fdABHFytynV`, `CRON_TZ=Europe/Bucharest 34 * * * *`, Opus (Adrian, 24 dec 02:24 și 02:28; C-211). La închiderea echipei (luni 28 dec 20:00), odată cu orarul vechi: de rărit la 2 ore (`34 */2 * * *`), dacă Adrian nu spune altfel.
 
 ## Valul 2 (aprobat de Adrian pe 24 dec 07:22; `DECIZII.md`) — Echipa 25 lucrează până luni 28 dec, 20:00
 **De ce:** planul e la 35 % cu resetarea gratuită nefolosită (o apasă Adrian pe 25 dec ~09:30) și cu resetarea săptămânală luni 20:00. Locurile înguste sunt placa, laptopul TUF și sesiunea OS — valul 2 pune munca acolo unde nu depinde de ele.
```

### `centru/PREDARE.md`

```diff
--- a/centru/PREDARE.md
+++ b/centru/PREDARE.md
@@ -28,6 +28,12 @@
 ## Așteaptă de la Adrian (24 dec dimineață)
 - Laptopul TUF: putere mică (recomandarea centrului) / 5 locuri / putere plină. · Întrebarea de lege: șabloane scrise de noi, umplute cu fapte din Wikipedia, pot intra în textul de învățare al lui Kronos? · Telecomanda: pornirea controlului de departe (variantele, doar în chat) și scoaterea legăturilor moștenite din setările sarcinii. · `conversatie-2` în amestec: „da” separat, după verdictul A / B. · Raportul pasului 2 de la proiectul de studii, când îl are.
 
+## Tura de control (regulile din `PLAN-15DEC.md`, 15 dec — fișierul e acum în `arhiva/2026-12-24/`; mutate aici pe 24 dec)
+1. Placa: niciodată goală. Liberă + probă gata → o pornești; liberă fără probă → rezerva Kronos (C-196 / C-201 p.4).
+2. Sesiunile: `in-lucru/*.md` „ocupat” de peste 3 ore = căzută → notă la comanda ei; „liber” cu „aștept centrul” → răspunzi la comanda ei în aceeași tură.
+3. Ordinea: nimic din rândul A(n+1) nu ia placa înaintea lui A(n), afară de rezerva Kronos.
+4. Lui Adrian: doar rezultate, întrebări sau o sesiune blocată pe care nu o poți debloca singur. Doar în română.
+
 ## Datoriile centrului (`REGULI.md` §3 — recitește tabelul după orice pierdere de context)
 - Fișierele centrului și limitele lor: `ACUM.md` (40 de rânduri, un rând pe proiect + ce așteaptă Adrian) · `DECIZII.md` (sus „În vigoare acum”, 45 de rânduri; decizia nouă jos, cu „înlocuiește”) · `COMENZI.md` (doar comenzi deschise, 15 rânduri fiecare; notele vechi → arhivă) · `placa/COADA.md` (80 de rânduri) · `PLAN-OS.md`, `RESURSE.md`, `REGULI.md`, `PROIECTE.md`.
 - **Arhivarea (§9):** copie întreagă în `arhiva/<data>/`, verificată la octeți, commit separat, apoi versiunea scurtă. Făcută ultima oară: 22 dec. O dată pe săptămână, sau când `sanatate` arată o limită depășită.
```

### Fișierele mutate întregi (conținutul nu se schimbă)

- `PLAN-15DEC.md` → `arhiva/2026-12-24/PLAN-15DEC.md`
- `PANOU.md` → `arhiva/2026-12-24/PANOU.md`
- `idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md` → `arhiva/idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md`
- `idei/2026-11-24-kronos-oracol-513-pytorch.md` → `arhiva/idei/2026-11-24-kronos-oracol-513-pytorch.md`
- `idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md` → `arhiva/idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md`
