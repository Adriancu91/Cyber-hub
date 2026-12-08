# Ședința generală C-190 — PLANUL NOU: organizare, sarcini, repornire

**Statut:** PROPUNERE (8 dec 2026). Intră în vigoare bucată cu bucată, doar cu „da”-ul lui Adrian la deciziile din §1. De ce: vezi `RAPORT.md`.

## 0. Cele cinci principii ale planului
1. **O regulă stă scrisă într-un singur loc.** Celelalte fișiere trimit la ea, nu o repetă.
2. **Un fișier are un singur stăpân.** Nimeni altcineva nu scrie în el.
3. **Starea e scurtă și se rescrie; istoria se adaugă în jurnal.** Niciun fișier citit la pornire nu trece de limita lui (§5).
4. **O sesiune = o sarcină întreagă din coadă.** Cine nu are de lucru iese fără niciun commit.
5. **Placa nu stă și nu așteaptă un Release întreg:** probele merg pe candidatul rapid de pe TUF, în pachete.

## 1. Deciziile cerute lui Adrian (răspuns: „da” / „nu” / altceva, pe număr)
| Nr. | Ce hotărăști | Recomandarea mea |
|---|---|---|
| **D1** | Proba lungă F7: 1 000 de pași martor + 1 000 cu F7, lot 6, date reale, regula LL-1…LL-3 scrisă înainte; în același pachet rândul F7 lot 12. | **da** — e singurul drum spre cauză și spre decizie |
| **D2** | „Pachetul de probă”: într-un test pot intra cel mult 4 variante + martorul, fiecare cu predicția scrisă înainte și verdict propriu. Doar pentru opțiuni oprite implicit. Tot ce schimbă drumul implicit rămâne „un singur lucru nou pe test”. | **da** |
| **D3** | Probele pe placă folosesc candidatul rapid de pe TUF (`cand-NNN`, ~10 min). Release-ul oficial `os-NNN` de pe GitHub se face o dată pe noapte sau la cerere; un record sau un implicit nou se declară doar pe un Release oficial. Simulările generațiilor vechi trec în rularea săptămânală. | **da** |
| **D4** | Orarul: OS la 2 ore, Cyber-GPU la 3 ore, Kronos neschimbat (§4). | **da** |
| **D5** | Placa: ziua 07–19 probele OS / driver, noaptea 19–07 Kronos. „Pauza” C-156 se înlocuiește cu: laboratorul Kronos rulează noaptea, supraveghetorul aprobă singur rulări care încap într-o noapte, pe rețeta existentă; linia lungă de conversație rămâne pe pauză. | **da** |
| **D6** | Memoria plăcii la Kronos: avertizare la 7.000 MB, oprire la 7.900 MB (decizia ta din 1 dec), scrisă la fel peste tot. Până la „da” rămâne oprirea la 7.000. | **da** |
| **D7** | S172 (L3 în rețeta de bază): întâi a doua sămânță la bugetul lung, apoi hotărâm. | **încă nu** |
| **D8** | După verdictul F7 oprim micro-vitezele (sub ~1 ms) și mutăm efortul pe antrenarea lungă în OS (P1 (c) → poarta K1). | **da** |
| **D9** | O vizită a ta la workstation (30–45 min), cu lista din §7.6. | **da** — spune când |
| **D10** | Laboratorul: N2 se unește, apoi N3 = motorul JavaScript, în loturi mari. Wi-Fi pe placa reală: „DA” + firmware-ul Intel, când vrei tu. | **da** la N2 / N3; Wi-Fi când ai timp |
| **D11** | Curățenia și organizarea din §5–§6: arhivarea (fără ștergeri), `REGULI.md` nou, `cyber-gpu` și `laborator-tuf` trecute ca proiecte, coordonatorul desființat, `ACUM.md` în loc de `PANOU.md`, închiderea comenzilor vechi (lista în `RAPORT.md` §3). | **da** |
| **D12** | Vechi, rămase fără răspuns: C-180 (logit f16) — nu acum; C-178 — nu; scrierile pe placa laptopului (C-116) — parcat; cheia API (C-159 pasul 5) — parcat; bibliotecile străine din `office/vendor/` — un rând în DECIZII că sunt permise cu licența notată, sau se rescriu. | cum scrie în stânga |
| **D13** | Drepturi: (a) tokenul de pe TUF să poată publica un prerelease `cand-NNN`; (b) cineva cu drept să pună un tag stabil nou pe `cyber-gpu`. | **da** — te ghidează centrul |
| **D14** | Centrul vechi își scrie predarea și se închide; pornește chatul nou din `CENTRU-PORNIRE.md`. | **da** |
Scadență care se apropie și nu e a nimănui: decizia de hardware „la jumătatea lui decembrie”.

## 2. Cine face ce (un singur responsabil pe lucru)
| Cine | Răspunde de | Nu face |
|---|---|---|
| **Centrul de comandă** (chat nou, pe workstation) | Comenzi, decizii, `RESURSE.md`, `ACUM.md`, coada plăcii, pornirea probelor, **aducerea la zi a regulilor în aceeași zi cu decizia**, închiderea comenzilor | Cod; fișierele de stare ale proiectelor |
| **Cyber Universe OS** (cloud) | Codul OS-ului, legarea predărilor, unirile în `main`, Release-ul oficial | Probele pe placă; codul driverului |
| **Cyber-GPU** (cloud) | Driverul, predicțiile scrise înainte, verdictele pe cifrele de pe placă | Repo-ul OS |
| **Kronos** (supraveghetor în cloud + executant pe workstation) | Antrenările, examenele, pragurile, nopțile plăcii | Testele OS; hub-ul în afara fișierelor lui |
| **Laboratorul TUF** (laptopul TUF) | **Bancul de teste** (candidați, verificarea dinaintea unirii, rularea completă de noapte), navigatorul, uneltele, Wi-Fi, simulările la cerere | `main`, Release-uri, placa workstation-ului |
| **Suita office** | Rămâne în chatul ei, în afara hub-ului | — |
Lucruri care aveau doi stăpâni și primesc unul: **Wi-Fi** → laboratorul (C-118 a sesiunii OS se închide ca „mutat la laborator”). **Testele** → laboratorul ține bancul, sesiunea OS ține Release-ul oficial. **Ecranul la distanță** → sesiunea OS; pasul 3 nu mai depinde de panoul TUF. **Regulile plăcii** → centrul, în `RESURSE.md`.

## 3. Bucla nouă de test (unde câștigăm timpul)
| Banda | Unde | Ce | Cât | Pentru |
|---|---|---|---|---|
| **Rapidă** | TUF | `tools/candidat.sh`: setul de siguranță al plăcii (`tests/set-placa.txt`) + scenariile opțiunii schimbate → prerelease `cand-NNN` | ~8–10 min | orice probă pe placă |
| **De unire** | TUF | set țintit pe zona schimbată (de ex. navigator = 7 scenarii + testele pe gazdă) | 10–20 min | înainte ca o ramură `wip/*` să fie unită |
| **Oficială** | GitHub | CI complet fără istoric → `os-NNN` | ~55 min, o dată pe noapte sau la cerere | recorduri, implicite, versiunea „bună” |
| **Istoric** | GitHub (săptămânal) sau TUF noaptea | toate generațiile vechi (v4…v10 etc.) | ore | să nu se strice ce e vechi |
Reguli:
- **Întâietatea pe TUF:** (1) candidatul de placă, (2) verificarea dinaintea unirii, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. TUF e un singur laptop (ajunge la ~95 °C la CI complet): când e ocupat sau oprit, proba trece pe Release-ul GitHub — nimeni nu așteaptă după el mai mult de 30 de minute.
- **Cinstit:** TUF e mai rapid la seturi mici și nu are coadă (7,5–9,6 min față de ~1 h 44 pe GitHub pentru același set; scenariile lungi de 3–4 ori mai repede). Suita completă în fundal durează pe TUF ~2 ore, față de ~55 min pe GitHub. De aceea Release-ul oficial rămâne pe GitHub.
- **Pachetul de probă** (D2): variantele unei idei merg împreună, cu martorul, într-o singură pornire. Fiecare are predicția scrisă înainte și verdict propriu.
- **Versiunea unui test în așteptare nu se șterge:** sesiunea OS o trece în `RELEASES_PASTRATE.md` când scrie `GATA DE TEST`.
- **Ce lipsește ca banda rapidă să meargă** (sarcini în §7): OS-ul să primească `cand-NNN` și coada din hub (P6-351, cu proba paznicului la vizita D9); timerul `cyber-candidat` instalat pe TUF; dreptul de publicare (D13 a). Până atunci probele merg ca azi.

## 4. Orarul sesiunilor (ca să nu se calce)
| Sesiune | Când (ora României) | Azi |
|---|---|---|
| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 | neschimbat |
| Cyber Universe OS | la 2 ore, la **:35** (00:35, 02:35 …) | de 2 ori pe oră, :10 și :40 |
| Cyber-GPU | la 3 ore, la **:05** (00:05, 03:05 …) | din oră în oră, :10 |
| Centrul | la evenimente; verificări programate la **:50** | „din oră în oră” |
| Laboratorul TUF | sesiune locală continuă + bancul de teste în fundal | la fel |
Minutele sunt diferite (:05, :15, :35, :50) ca două sesiuni să nu împingă în hub în aceeași clipă. Regulile de pornire, aceleași pentru toți:
1. `git pull` în hub. Citești `in-lucru/<ID>.md`: `ocupat` mai nou de 3 ore → ieși, fără commit.
2. **Te uiți dacă ai de lucru** (coada ta, comenzile `nou`, predările, rezultatele noi). Dacă nu → ieși cu „Nimic nou.”, **fără niciun commit** (nici `in-lucru`, nici stare, nici jurnal, nici în repo).
3. Abia acum scrii `ocupat · început … · sarcina: …`, commit + push, și lucrezi **o sarcină întreagă**.
4. La sfârșit: starea rescrisă (≤ 40 de rânduri), 1–3 rânduri în jurnal, `liber · terminat … · următorul pas: …`, un singur commit în hub.

## 5. Harta fișierelor (cine scrie unde) și ordinea de întâietate
**Când două texte se bat, câștigă cel de mai sus:**
1. Siguranța și legea: clean-room, firmware-ul, licența, cheile, paznicul și examenul Kronos, limitele plăcii, „fără ștergeri fără Adrian”. Nimic nu le bate.
2. Ultima decizie a lui Adrian: `DECIZII.md`, secțiunea „În vigoare acum”, și comenzile din `COMENZI.md`.
3. `REGULI.md` din hub (și `RESURSE.md` pentru mașini și placă).
4. `CLAUDE.md` al proiectului.
5. Textul sarcinii programate.
6. Stările, jurnalele, ideile, acest pachet: doar context.
Dacă tot se bat: sesiunea **nu alege singură**. Scrie întrebarea într-un rând în starea ei, la „Blocaje”, și trece la următorul lucru neatins de conflict.

| Fișier (hub) | Ce ține | Stăpân | Limită |
|---|---|---|---|
| `REGULI.md` | cine scrie ce, pornirea și sfârșitul sesiunii, întâietatea, glosarul | centrul | 120 de rânduri |
| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, cu „înlocuiește: …” | centrul | sus 40 de rânduri |
| `RESURSE.md` | mașinile; **singurul text despre placă** (cine, când, limite, cum pornește o probă) | centrul | 60 de rânduri |
| `ACUM.md` (în locul `PANOU.md`) | un rând pe proiect + ce așteaptă de la Adrian | centrul | 40 de rânduri |
| `COMENZI.md` | doar comenzile deschise; fiecare cu `- data:`, `- stare:`, `- ce:`, `- rezultat:` | centrul scrie comanda; proiectul doar `stare` și `rezultat` (un rând) | 15 rânduri pe comandă |
| `placa/COADA.md` | coada probelor și ultimele 20 de rânduri de jurnal | centrul | 80 de rânduri |
| `placa/record.json` | recordul oficial (un singur loc) | centrul | — |
| `stare/<ID>.md`, `jurnal/<ID>.md`, `in-lucru/<ID>.md` | starea (rescrisă), jurnalul (adăugat), semnul | agentul proiectului `<ID>` | stare 40 de rânduri |
| `laborator-tuf/COADA-UNELTE.md` | coada laboratorului | centrul | 100 de rânduri |
| `laborator-tuf/` (restul), `laborator-tuf/teste-os.md` | lucrul laboratorului; rezultatele bancului | laboratorul; scriptul `ci-tuf.sh` | — |
| `rezultate/<data>-…/REZULTAT.md` | **singurul loc** al unui rezultat de pe placă; restul doar trimit la el | centrul (`rezultate/os-automat/` îl scrie OS-ul de pe placă) | — |
| `integrare/<ID>/` | ce dă proiectul `<ID>` celorlalți | proiectul `<ID>` | — |
| `live/kronos.json` (ramura `kronos/live`) | starea vie a antrenării | executantul Kronos | — |
| `idei/` | un fișier nou pe idee | oricine propune; doar Adrian aprobă | — |
| `arhiva/` | copiile întregi ale fișierelor vechi | cine arhivează | nu se citește la pornire |
În repo-uri scrie doar agentul proiectului. Singura excepție: laboratorul scrie în `cyber-universe` pe ramuri `wip/tuf-*`; în `main` unește doar sesiunea OS. Fiecare proiect are **o singură coadă**, în repo-ul lui: OS `docs/TASKS.md` (secțiunea „Coada”), Cyber-GPU `docs/COADA.md`, Kronos `plan/coada.md`, laboratorul `laborator-tuf/COADA-UNELTE.md`. Cozile-comandă C-157 și C-158 se închid. Legătura între proiecte rămâne rândul `PREDARE → <ID>:` din stare.
Notele centrului pentru un proiect: fie la comanda pe care o privesc, fie comandă nouă, scurtă. Niciodată sub altă comandă.

## 6. Curățenia (prima sarcină a fiecăruia, înainte de orice lucru nou)
**Metoda, aceeași pentru toți — nimic nu se șterge:**
1. Copiezi fișierul vechi **întreg** în arhivă (`arhiva/2026-12-08/<nume>` în hub; `docs/arhiva/2026-12-08/<nume>` în repo; la Kronos `plan/arhiva/`). Verifici că are același număr de octeți. Commit: „arhivă: copie exactă a <nume>”.
2. Scrii versiunea scurtă, cu primul rând „Istoria până la 8 dec 2026: <calea din arhivă>”. Commit separat.
3. Ramurile nu se șterg: se scrie doar lista lor (unită / neunită) într-un fișier. Ștergerea e a lui Adrian.
| Cine | Ce arhivează și scurtează | Gata când |
|---|---|---|
| Centrul | `COMENZI.md` (întreg în arhivă; cel nou cu ~20 de comenzi deschise, rescrise scurt, fiecare cu trimitere la arhivă), `DECIZII.md`, `RESURSE.md`, `PROIECTE.md`, `PANOU.md` → `ACUM.md`, `REGULI.md`, GHID, `placa/COADA.md`, `COADA-UNELTE.md`, `stare/cyber-universe-F2.md` / `-F4.md`, starea suitei marcată „adormit” | setul de pornire din hub < 400 de rânduri |
| Cyber Universe OS | `docs/STATE.md` (≤ 150), `docs/TASKS.md` („Coada” + deschise + tabelul fazelor), `CLAUDE.md` adus la zi, `docs/SCHEDULE.md`, lista ramurilor, `stare/cyber-universe.md` (≤ 40) | pornirea citește < 500 de rânduri |
| Cyber-GPU | `stare/cyber-gpu.md` (≤ 40, cu trei tabele: lanțul implicit și cifra martor; predările deschise; direcțiile închise), `docs/IMPLEMENTATION_STATUS.md` (≤ 200), `docs/COADA.md` nou | pornirea citește < 500 de rânduri |
| Kronos (supraveghetorul) | `plan/coada.md` (sarcinile vii sus, ≤ 15 KB), `plan/pentru_adrian.md` (ultimele 3 zile); `REGULI_CASCADA.md` și `CLAUDE.md` aduse la zi **doar cu „da”-ul lui Adrian** | coada < 300 de rânduri |
| Laboratorul TUF | `raport.md` → arhivă; `stare/laborator-tuf.md`, `jurnal/laborator-tuf.md`, `in-lucru/laborator-tuf.md` noi; `navigator-progres.md` și `ECOSISTEM.md` la zi | starea ≤ 40 de rânduri |
Capcana de la `COMENZI.md`: notele active stau uneori sub altă comandă (de ex. rezultatele F7 sub C-165). De aceea se arhivează fișierul **întreg**, iar comenzile deschise se rescriu de mână, verificând ultimele note din coada fișierului.

## 7. Sarcinile, redistribuite (în ordinea de lucru)
**Etapele:** (0) curățenia → (1) închidem viteza: proba lungă F7 → (2) antrenarea lungă în OS: P1 (c) → poarta K1 → (3) uneltele. Benzile merg în paralel fiindcă folosesc resurse diferite: placa ziua (probe), placa noaptea (Kronos), TUF (teste + navigator), cloud (cod).

### 7.1 Cyber Universe OS
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia proprie (§6) | D11 |
| 2 | `--pasi-513 N` + rândurile probei lungi F7 și lot 12, într-un pachet | D1, D2 |
| 3 | Banda rapidă: OS-ul primește `cand-NNN`; regula „versiunea în așteptare nu se șterge” | D3 |
| 4 | CI în trepte: istoricul în rularea săptămânală; Release oficial la cerere / pe noapte (plan scris întâi) | D3 |
| 5 | Unirea N2, după ce laboratorul predă ramura la zi și verde (ultimul commit fără `[skip ci]`) | laborator #2 |
| 6 | Antrenarea lungă pe date reale de pe disc (O1 pasul 2), apoi P1 pe placă | SSD formatat (D9), „da” la pornire |
| 7 | Verdictul pe cele 3 puncte ale propunerii „`std` pentru OS” | — |
| 8 | P6-388, P6-399 pasul 5 (după vizită); B-007; E10 | D9 |
### 7.2 Cyber-GPU
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia proprie (§6) | D11 |
| 2 | Proba lungă: verdict după regula LL; în același pachet, dacă se poate, măsurătoarea „dO lângă subnormale” | OS #2, placa |
| 3 | Dacă F7 trece: implicit, apoi lot 12; recordul oficial pe date reale, la același lot ca reperul Windows; un singur reper Windows | #2 |
| 4 | Antrenarea în OS: G1 / G2 / A0 pe placă, împreună cu OS | OS #6 |
| 5 | Punct stabil nou (tag) | D13 b |
Parcate (D8, D12): C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul automat, GA106.
### 7.3 Kronos
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | S171 la noapte (aprobat), citit dimineața | — |
| 2 | Curățenia (§6) | D11 |
| 3 | A doua sămânță la bugetul lung, înainte de S172 | D7 |
| 4 | „Lanțul nopții” scris dinainte: 2–3 rulări cu ce urmează după fiecare verdict, în pragurile pre-înregistrate, ca placa să nu stea între treceri | D5 |
| 5 | P1 (c) și poarta K1 împreună cu OS (pragurile sunt scrise) | OS #6 |
### 7.4 Laboratorul TUF
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia (§6) | D11 |
| 2 | N2: aduce `main` în ramură, rezolvă cele 4 conflicte (`tests/scenarios.txt` + 3 capturi), set țintit + **o rulare completă verde pe vârf**, apoi `PREDARE → cyber-universe` | — |
| 3 | Bancul de teste: timerul `cyber-candidat`, întâietatea din §3, rularea completă de noapte, o notă la orice roșu pe `main` | D3, D13 a |
| 4 | N3 = motorul JavaScript, în loturi mari (o măsurătoare a barei pe lot, nu pe fiecare test) | D10 |
| 5 | Wi-Fi pasul 6, pe placa reală | „DA” + firmware |
Umplutură, doar la cerere: simulările pentru Kronos (L5b, R2, R6, N1).
### 7.5 Centrul de comandă
Curățenia hub-ului → comenzile noi (câte una pe proiect, cu „prima sarcină: curățenia”) → repornirea pe rând (§8) → dispeceratul plăcii în pachete → `ACUM.md` la zi.
### 7.6 Lista pentru vizita lui Adrian la workstation (D9)
1. Proba paznicului (cheia `hub/permite-paznic`) — deschide coada de teste din hub (P6-351).
2. Formatarea SSD-ului SATA (C-188) — deschide antrenarea lungă pe date reale.
3. Proba ecranului la distanță, ~30 min (`telecomanda.cheie`, C-189 pasul 5).
4. Rândul `cpu proba-rezervare 500` (P6-388).
5. Opțional: tag-ul stabil pentru Cyber-GPU și dreptul tokenului TUF (D13).
Centrul pregătește dinainte fiecare pas și îți spune exact ce apeși.

## 8. Repornirea, în ordine (ca să nu se suprapună nimic)
1. **Acum → 12:00:** pauza intră cum e scris în C-190. Sarcinile programate se opresc. Toate `in-lucru` sunt `liber`.
2. **Adrian** citește pachetul și răspunde la D1–D14.
3. **Centrul vechi** își scrie predarea (`sedinta/2026-12-08/PREDARE-CENTRU-VECHI.md`: tot ce știe și nu e în hub) și nu mai scrie nimic după aceea.
4. **Centrul nou** pornește din `CENTRU-PORNIRE.md`. Cât toate celelalte sunt oprite, e singurul care scrie în hub: face curățenia hub-ului (§6), scrie deciziile, comenzile noi și `RESURSE.md`.
5. **Sarcinile programate primesc textele noi** (`SARCINI-PROGRAMATE.md`) și orarul nou, cât sunt încă oprite.
6. **Proiectele repornesc pe rând**, fiecare cu „da”-ul tău: întâi OS, apoi Cyber-GPU, apoi Kronos (supraveghetorul; S171 rulează oricum la noapte), apoi laboratorul. **Prima sesiune a fiecăruia face doar curățenia.** Centrul verifică limita din §6 înainte de a porni următorul.
7. Centrul scrie rândul „ÎNCHEIAT” la C-190 **pentru fiecare proiect în parte**, în clipa în care îl repornește.
8. Lucrul nou începe cu etapa 1 (§7).

## 9. Glosar (un nume, un singur sens)
| Nume | Sensul păstrat | Celelalte sensuri se numesc |
|---|---|---|
| **K1** | poarta Kronos: antrenarea din OS notată cu examenele Kronos (C-183) | „paza de memorie” (C-170); „treapta limba” (harta mare) |
| **P1 (c)** | proba de 5 și 30 de minute din OS față de Windows | — |
| **L1, L3, L5d** | ideile de învățare din simulările TUF | — |
| **F7** | FlashAttention, varianta de pe placă | — |
| **martor** | rândul de bază de azi, fără opțiunea probată | — |
| **candidat** (`cand-NNN`) | versiune de probă făcută pe TUF | **Release** (`os-NNN`) = versiunea oficială de pe GitHub |
| Laborator | la TUF: **laboratorul TUF**; la Kronos: **laboratorul Kronos** (rulările scurte de măsurătoare) | — |
Laboratorul TUF folosește de acum o singură numerotare pentru sarcini: `P6-TUF-NN`.
