# Ședința generală C-190 — PLANUL NOU: organizare, sarcini, repornire

**Statut:** PROPUNERE (8 dec 2026, forma a doua, după o verificare independentă). Intră în vigoare bucată cu bucată, doar cu „da”-ul lui Adrian la deciziile din §1. De ce: `RAPORT.md`. Textele noi ale regulilor: `ciorne/`.
Deciziile ședinței se numesc **SG-1 … SG-15** (ca să nu se încurce cu D-001…D-015 din OS sau cu familia „D1” a atenției).

## 0. Cele cinci principii ale planului
1. **O regulă stă scrisă într-un singur loc.** Celelalte fișiere trimit la ea, nu o repetă.
2. **Un fișier are un singur stăpân** (la `COMENZI.md`: centrul; proiectele ating doar `stare` și `rezultat` la comenzile lor).
3. **Starea e scurtă și se rescrie; istoria se adaugă în jurnal.** Niciun fișier citit la pornire nu trece de limita lui.
4. **O sesiune = o sarcină întreagă din coadă.** Cine nu are de lucru iese fără niciun commit.
5. **Placa nu așteaptă un Release întreg:** probele merg pe candidatul rapid de pe TUF, în pachete.

## 1. Deciziile cerute lui Adrian (răspunzi pe număr: „da” / „nu” / altceva)
| Nr. | Ce hotărăști | Ce înlocuiește | Recomandarea mea |
|---|---|---|---|
| **SG-1** | Pachetul F7, după cele două condiții ale tale din 8 dec 09:12: (a) proba de cauză a Cyber-GPU (planul lor §28.4); (b) proba lungă — 1 000 de pași martor + 1 000 cu F7, lot 6, date reale, regula LL scrisă înainte; (c) rândul F7 lot 12. F7 devine implicit doar dacă trec și (a), și (b). | — | **da** |
| **SG-2** | „Pachetul de probă”: într-o pornire, martorul + cel mult 2 variante cât defectul E10 nu e reparat, apoi martorul + cel mult 4. Doar opțiuni oprite implicit, fiecare cu predicția scrisă înainte, cu condițiile H3 (aceiași biți în SIMULARE, SHA-256 verificat, niciun registru și nicio comandă nouă). Tot ce schimbă drumul implicit rămâne „un singur lucru nou”. | lărgește excepția H3 (24 nov); atinge D-013 din OS (22 oct) | **da** |
| **SG-3** | Probele pe placă folosesc candidatul rapid de pe TUF (`cand-NNNx`, ~10 min). Release-ul oficial `os-NNN` se face pe GitHub o dată pe noapte sau la cerere; un record sau un implicit nou se declară doar pe el. Simulările generațiilor vechi trec în rularea săptămânală. | GHID §2 („GATA DE TEST = Release + CI verde”) | **da** |
| **SG-4** | Orarul: OS la 2 ore, Cyber-GPU la 3 ore, Kronos neschimbat (§4). | orarul din 21 nov | **da** |
| **SG-5** | Placa: ziua 07–19 probele OS / driver, noaptea 19–07 Kronos. Laboratorul Kronos rulează noaptea; supraveghetorul aprobă singur rulări care încap într-o noapte, pe rețeta existentă; linia lungă de conversație rămâne pe pauză. | C-156 (21 nov), H1 (24 nov), rândul „pe lucrări” (30 nov) | **da** |
| **SG-6** | Memoria plăcii la Kronos: **(a)** rămâne oprirea la 7.000 MB, cum e azi în cod și în regulile lui (vârful săptămânii: 6.553 MB), și îndreptăm doar textul din hub; sau **(b)** 7.000 avertizare / 7.900 oprire (decizia ta din 1 dec), care cere schimbări în `cyberspace` (config, reguli, instrucțiunea executantului). | la (a): decizia din 1 dec | **(a)**, dacă nicio rulare nu s-a oprit degeaba la 7.000 |
| **SG-7** | S172 (L3 în rețeta de bază): întâi a doua sămânță la bugetul lung, apoi hotărâm. | — | **încă nu** |
| **SG-8** | După verdictul F7 oprim micro-vitezele (sub ~1 ms; lista în §7.2, cu tot cu reglorul automat aprobat pe 3 dec) și trecem la antrenarea lungă în OS (P1 → P1 (c) → poarta K1), **înaintea uneltelor**. | ordinea din 3 dec (viteze → unelte → antrenare) | **da** — abia în OS contează viteza câștigată |
| **SG-9** | O vizită a ta la workstation (30–45 min), cu lista din §7.6. | — | **da** — spune când |
| **SG-10** | Laboratorul: N2 se unește, apoi N3 = motorul JavaScript, în loturi mari. Wi-Fi pe placa reală: „DA” + firmware-ul Intel, când vrei tu. | — | **da** la N2 / N3 |
| **SG-11** | Curățenia și organizarea: arhivarea (fără ștergeri), cele trei texte din `ciorne/` (`REGULI.md`, „În vigoare acum”, `RESURSE.md`), `cyber-gpu` și `laborator-tuf` trecute ca proiecte, coordonatorul desființat, `ACUM.md` în loc de `PANOU.md`, închiderea comenzilor vechi (`RAPORT.md` §3), cozile-comandă C-157 și C-158 închise. | REGULI.md de azi | **da** |
| **SG-12** | Vechi, fără răspuns: C-180 (logit f16) — nu acum; C-178 — nu; scrierile pe placa laptopului (C-116) — parcat; cheia API (C-159 pasul 5) — parcat; pasul 3 din C-189 (fila din panou) — parcat cât panoul e pe pauză; fazele P3-10 și P6-10 — închise cu ce există; P5-07 / P5-08 — redefinite ca „office în OS pe drumul K.G.B.”; bibliotecile din `office/vendor/` — permise cu licența notată. | — | cum scrie în stânga |
| **SG-13** | Drepturi: (a) tokenul de pe TUF să poată publica un prerelease `cand-NNNx`; (b) un tag stabil nou pe `cyber-gpu`. | — | **da** — te ghidează centrul |
| **SG-14** | Centrul vechi își scrie predarea și se închide; pornește chatul nou din `CENTRU-PORNIRE.md`. | — | **da** |
| **SG-15** | Supraveghetorul Kronos rămâne pornit în pauză **doar ca să vegheze S171** la noapte (nu aprobă nimic nou, nu face curățenie). | — | **da** |
Vin mai târziu, nu acum: notarea examenelor pe TUF; unde rulează executantul Kronos după mutarea în OS; propunerea „`std` pentru OS” (după verdictul sesiunii OS).

## 2. Cine face ce (un singur responsabil pe lucru)
| Cine | Răspunde de | Nu face |
|---|---|---|
| **Centrul de comandă** (chat nou, pe workstation) | comenzi, decizii, `RESURSE.md`, `ACUM.md`, coada plăcii, pornirea probelor, **aducerea la zi a regulilor în aceeași zi cu decizia**, închiderea comenzilor, lista „de nu uitat” | cod; stările și repo-urile proiectelor |
| **Cyber Universe OS** (cloud) | codul OS-ului, legarea predărilor, unirile în `main`, Release-ul oficial | probele pe placă; codul driverului |
| **Cyber-GPU** (cloud) | driverul, predicțiile scrise înainte, verdictele pe cifrele de pe placă | repo-ul OS |
| **Kronos** (supraveghetor + executant) | antrenările, examenele, pragurile, nopțile plăcii | testele OS |
| **Laboratorul TUF** | **bancul de teste** (candidați, verificarea dinaintea unirii, rularea completă de noapte), navigatorul, uneltele, Wi-Fi, simulările la cerere | `main`, Release-uri oficiale, placa workstation-ului |
| **Suita office** | rămâne în chatul ei, în afara hub-ului | — |
Lucruri care aveau doi stăpâni și primesc unul: **Wi-Fi** → laboratorul (C-118 se închide ca „mutat la laborator”). **Testele** → laboratorul ține bancul, sesiunea OS ține Release-ul oficial. **Regulile plăcii** → centrul, în `RESURSE.md`.

## 3. Bucla nouă de test (unde câștigăm timpul) — după SG-3
| Banda | Unde | Ce | Cât | Pentru |
|---|---|---|---|---|
| **Rapidă** | TUF | `tools/candidat.sh`: setul de siguranță al plăcii (`tests/set-placa.txt`) + scenariile opțiunii schimbate → prerelease `cand-NNNx` | 7,5–9,6 min (măsurat 4 dec) | orice probă pe placă |
| **De unire** | TUF | set țintit pe zona schimbată (de ex. navigator = 7 scenarii + testele pe gazdă) | 10–20 min | înainte de unirea unei ramuri `wip/*` |
| **Oficială** | GitHub | CI complet fără istoric → `os-NNN` | ~55 min, pe noapte sau la cerere | recorduri, implicite, versiunea „bună” |
| **Istoric** | GitHub, săptămânal | toate generațiile vechi | ore | să nu se strice ce e vechi |
Cum curge o probă:
1. Sesiunea OS urcă commit-ul cu `[candidat]` în mesaj și scrie în starea ei `CERERE DE PROBĂ: <commit> — ce e nou, rândul pentru teste.txt, cifrele așteptate`.
2. Bancul de pe TUF îl construiește și scrie rezultatul în `laborator-tuf/teste-os.md` (fișierul lui).
3. Centrul vede candidatul verde și pornește proba. **Nimeni nu așteaptă o sesiune care vine la 2 ore.**
Reguli:
- **Întâietatea pe TUF** e în `ciorne/RESURSE.md`. TUF e un singur laptop (~95 °C la CI complet): dacă e ocupat sau oprit peste 30 de minute, proba trece pe Release-ul GitHub.
- **Cinstit:** TUF e mai rapid la seturi mici și nu are coadă (scenariile lungi ale driverului: 451–575 s față de ~1 900 s pe GitHub). Suita completă în fundal durează pe TUF ~2 ore, față de ~55 min pe GitHub; de aceea Release-ul oficial rămâne acolo.
- **Versiunea unei probe în așteptare nu se șterge.** Azi GitHub păstrează doar ultimele 5 Release-uri, iar `candidat.sh` doar ultimii 3 candidați. Până se repară (sarcina OS 3): cel mult 3 candidați în așteptare, iar Release-urile cu probă în așteptare se trec în `docs/RELEASES_PASTRATE.md`.
- **Ce lipsește ca banda rapidă să meargă:** OS-ul să primească `cand-` (P6-351, cu proba paznicului la vizita SG-9); timerul `cyber-candidat` pe TUF; dreptul de publicare (SG-13 a). **Până atunci probele merg ca azi.**

## 4. Orarul sesiunilor — după SG-4
| Sesiune | Când (ora României) | Azi |
|---|---|---|
| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 | neschimbat |
| Cyber Universe OS | la 2 ore, la **:35** | de 2 ori pe oră (:10 și :40) |
| Cyber-GPU | la 3 ore, la **:05** | din oră în oră (:10) |
| Centrul | verificări la **:50**, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat | „din oră în oră” |
| Laboratorul TUF | sesiune locală + bancul de teste în fundal | la fel |
Minutele sunt diferite ca două sesiuni să nu împingă în hub în aceeași clipă. Regulile de pornire și de sfârșit (întâi vezi dacă ai de lucru, abia apoi scrii `ocupat`; fără lucru = niciun commit): `ciorne/REGULI.md` §4–§5.

## 5. Harta fișierelor și ordinea de întâietate
Sunt scrise o singură dată, în `ciorne/REGULI.md` §2–§3. Ce se schimbă față de azi:
- Apar treapta de siguranță deasupra oricărui alt text și regula „dacă tot se bat, aplici varianta mai strictă și întrebi”.
- Apar ca proiecte `cyber-gpu` și `laborator-tuf` (cu stare, jurnal și semn `in-lucru` proprii).
- `ACUM.md` în locul `PANOU.md`; coordonatorul dispare.
- Tot ce ține de placă stă în `RESURSE.md`, cu excepțiile ei; `placa/COADA.md` ține doar coada și ultimele 20 de rânduri de jurnal.
- Un rezultat de pe placă se scrie într-un singur loc (`rezultate/…/REZULTAT.md`); recordul doar în `placa/record.json`.
- Fiecare proiect are o singură coadă, în repo-ul lui; C-157 și C-158 se închid.
- Starea are cel mult 40 de rânduri; ce se scria în stare ca jurnal merge în jurnal.

## 6. Curățenia (prima sarcină a fiecăruia, înainte de orice lucru nou) — după SG-11
**Metoda (aceeași pentru toți, nimic nu se șterge):** `ciorne/REGULI.md` §9 — întâi copia întreagă în arhivă, verificată la octet, commit separat; apoi versiunea scurtă. Ramurile nu se șterg: se scrie doar lista lor.
| Cine | Ce arhivează și scurtează | Gata când |
|---|---|---|
| Centrul | `COMENZI.md` (întreg în arhivă; cel nou cu comenzile deschise rescrise scurt), `DECIZII.md` (capul din `ciorne/`), `RESURSE.md`, `REGULI.md`, `PROIECTE.md`, `PANOU.md` → `ACUM.md`, GHID, `placa/COADA.md`, `COADA-UNELTE.md` | REGULI + „În vigoare acum” + RESURSE + ACUM < 300 de rânduri |
| Cyber Universe OS | `docs/STATE.md` (≤ 150), `docs/TASKS.md` („Coada” + deschise + tabelul fazelor), `docs/jurnal/` nou, `CLAUDE.md` și `docs/SCHEDULE.md` aduse la zi, lista ramurilor, `stare/cyber-universe.md` (≤ 40), `stare/cyber-universe-F2.md` și `-F4.md` → arhivă | pornirea citește < 500 de rânduri |
| Cyber-GPU | `stare/cyber-gpu.md` (≤ 40: lanțul implicit și cifra martor; predările deschise; direcțiile închise), `docs/IMPLEMENTATION_STATUS.md` (≤ 200), `docs/COADA.md` nou | pornirea citește < 500 de rânduri |
| Kronos (supraveghetorul) | `plan/coada.md`: sarcinile vii sus, istoria în `plan/arhiva/` — **doar ziua, când nicio sarcină nu e `aprobat` sau `in_lucru`** (în acel fișier scrie și executantul) | coada ≤ 300 de rânduri |
| Laboratorul TUF | `raport.md` → arhivă; `stare/laborator-tuf.md`, `jurnal/laborator-tuf.md`, `in-lucru/laborator-tuf.md` noi; `navigator-progres.md` și `ECOSISTEM.md` la zi | starea ≤ 40 de rânduri |
`REGULI_CASCADA.md`, `CLAUDE.md` din `cyberspace`, `config/` și instrucțiunea executantului **nu se ating în curățenie**; se schimbă doar dacă o cere SG-5 sau SG-6 (b), cu „da”-ul lui Adrian, prin executant.
Capcana de la `COMENZI.md`: notele active stau uneori sub altă comandă (rezultatele F7 sunt sub C-165). De aceea se arhivează fișierul întreg, iar comenzile deschise se rescriu de mână, citind și ultimele note din coada fișierului. Starea suitei nu se atinge; „adormit din 6 nov” se scrie în `PROIECTE.md`.

## 7. Sarcinile, redistribuite (în ordinea de lucru)
**Etapele:** (0) curățenia → (1) închidem viteza: pachetul F7 → (2) antrenarea lungă în OS: P1 → P1 (c) → K1 → (3) uneltele. Benzile merg în paralel fiindcă folosesc resurse diferite: placa ziua (probe), placa noaptea (Kronos), TUF (teste + navigator), cloud (cod).

### 7.1 Cyber Universe OS
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia proprie (§6) | SG-11 |
| 2 | `--pasi-513 N` + rândurile pachetului F7 (proba de cauză, proba lungă, lot 12) | SG-1 |
| 3 | Banda rapidă: OS-ul primește `cand-`; `candidat.sh` nu șterge un candidat cu probă în așteptare; un rând scurt de probă (un singur cuvânt pentru lanțul de bază, în locul celor 32 de opțiuni) | SG-3 |
| 4 | Defectul E10 (limitează pachetul la 3 rânduri) | — |
| 5 | CI în trepte: istoricul în rularea săptămânală; Release oficial la cerere / pe noapte (plan scris întâi); decizia nouă din `docs/DECISIONS.md` care înlocuiește D-013 | SG-2, SG-3 |
| 6 | Unirea N2, după predarea laboratorului (ultimul commit fără `[skip ci]`) | laborator 2 |
| 7 | Antrenarea lungă pe date reale de pe disc (O1 pasul 2), apoi P1 pe placă; ferestre de 128 / 256 / 512 dacă L3 intră în rețetă | SSD formatat (SG-9), „da” la pornire, SG-7 |
| 8 | Verdictul pe cele 3 puncte ale propunerii „`std` pentru OS” | — |
| 9 | După vizită: P6-388, P6-399 pasul 5 | SG-9 |
| 10 | Etapa 3, uneltele rămase în urmă: agentul de bord, discul propriu (checkpoint-urile), managerul de lucrări; B-007; oprirea la `i7-citit` | — |
### 7.2 Cyber-GPU
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia proprie (§6) | SG-11 |
| 2 | Pachetul F7: cauza abaterii (§28.4) și verdictul probei lungi după regula LL; dacă se poate, în același pachet măsurătoarea „dO lângă subnormale” | OS 2, placa |
| 3 | Dacă F7 trece amândouă condițiile: implicit, apoi lot 12; recordul oficial pe date reale, la același lot ca reperul Windows; un singur reper Windows | 2 |
| 4 | Antrenarea în OS: G1 / G2 / A0 pe placă, împreună cu OS; ferestre scurte dacă intră L3 | OS 7 |
| 5 | Punct stabil nou (tag); de verificat ce s-a ales de lanțul pe placă P7 | SG-13 b |
Parcate (SG-8, SG-12): C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul automat, scrierile pe GA106.
### 7.3 Kronos
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | S171 la noapte (aprobat), citit dimineața | SG-15 |
| 2 | Curățenia cozii, ziua (§6) | SG-11 |
| 3 | A doua sămânță la bugetul lung, înainte de S172 | SG-7 |
| 4 | Nopți pline: **o singură sarcină pe noapte care cuprinde toate rulările necondiționate ce încap în fereastră** (cum e S171), aprobată dinainte de supraveghetor; executantul nu alege nimic | SG-5 |
| 5 | P1 (c) și poarta K1 împreună cu OS (pragurile sunt scrise) | OS 7 |
### 7.4 Laboratorul TUF
| # | Sarcina | Depinde de |
|---|---|---|
| 1 | Curățenia (§6) | SG-11 |
| 2 | N2: aduce `main` în ramură, rezolvă cele 4 conflicte (`tests/scenarios.txt` + 3 capturi), set țintit + **o rulare completă verde pe vârf**, apoi `PREDARE → cyber-universe` | — |
| 3 | Bancul de teste: timerul `cyber-candidat`, întâietatea, rularea completă de noapte, o notă la orice roșu pe `main` | SG-3, SG-13 a |
| 4 | N3 = motorul JavaScript, în loturi mari (o măsurătoare a barei pe lot) | SG-10 |
| 5 | Wi-Fi pasul 6, pe placa reală | „DA” + firmware |
Umplutură, doar la cerere: simulările pentru Kronos (L5b, R2, R6, N1).
### 7.5 Centrul de comandă
Curățenia hub-ului → comenzile noi (câte una pe proiect) → repornirea pe rând (§8) → dispeceratul plăcii → `ACUM.md` la zi. Rânduri de probă rămase de rulat când se reia placa: pachetul F7, „adunare-2” cu F7, `cpu proba-rezervare 500`.
**„De nu uitat”** (centrul le ține în `ACUM.md`, cu stăpân și dată): decizia de hardware — Adrian, amintire pe 14 dec; estimarea „când ne mutăm în OS” — centrul, după prima antrenare lungă în OS; cheia reală de semnare a actualizărilor — laboratorul + Adrian; D-011 (verificarea criptografiei) și D-015 (avocatul) — Adrian; raportul de dimineață de la 07:05 și `AMINTIRI.md` — rămân cum sunt.
### 7.6 Lista pentru vizita lui Adrian la workstation (SG-9)
1. Proba paznicului (cheia `hub/permite-paznic`) — deschide coada de teste din hub (P6-351).
2. Formatarea SSD-ului SATA (C-188) — deschide antrenarea lungă pe date reale.
3. Proba ecranului la distanță, ~30 min (`telecomanda.cheie`, C-189 pasul 5).
4. Rândul `cpu proba-rezervare 500` (P6-388).
5. Opțional: tag-ul stabil pentru Cyber-GPU și dreptul tokenului TUF (SG-13).
Centrul pregătește dinainte fiecare pas și îți spune exact ce apeși.

## 8. Repornirea, în ordine (ca să nu se suprapună nimic)
1. **Înainte de 12:00, dacă se poate:** Adrian lipește în chatul vechi al centrului textul din `CENTRU-PORNIRE.md` §7 (ca el să nu mai facă un al doilea inventar la 12:00, ci doar pauza și predarea lui).
2. **12:00:** pauza intră cum scrie în C-190; cele patru sarcini programate se opresc. Cu SG-15, supraveghetorul Kronos se repornește imediat, doar pentru veghea S171.
3. **Adrian** răspunde la SG-1 … SG-15.
4. **Centrul nou** pornește din `CENTRU-PORNIRE.md`. Cât celelalte sunt oprite, e singura sesiune care scrie în hub (bancul de pe TUF scrie doar `laborator-tuf/teste-os.md`, pe care centrul nu-l atinge). Face curățenia hub-ului (§6), pune cele trei texte din `ciorne/`, scrie deciziile și comenzile noi.
5. **Sarcinile programate primesc textele noi** (`SARCINI-PROGRAMATE.md`), cât sunt oprite, după verificarea dinainte din `CENTRU-PORNIRE.md` §4 pasul 6.
6. **Proiectele repornesc pe rând**, fiecare cu „da”-ul tău: OS → Cyber-GPU → laboratorul; Kronos iese din „doar veghe” după citirea S171. **Prima sesiune a fiecăruia face doar curățenia și se oprește**; următoarea pornește abia după ce centrul scrie „verificat” la comanda de curățenie.
7. La fiecare repornire centrul adaugă la C-190 un rând `REPORNIT: <proiect>, data ora`. Rândul **„ÎNCHEIAT” se scrie o singură dată, la sfârșit**, când toate sunt repornite. Laboratorul și executantul Kronos (care nu sunt sarcini în cloud) pornesc doar la rândul lor `REPORNIT`.
8. Lucrul nou începe cu etapa 1 (§7).
