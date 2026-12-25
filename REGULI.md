# Reguli pentru agenți — Cyber Hub

Istoria până la 8 dec 2026: `arhiva/2026-12-08/REGULI.md`. Textul de față e în vigoare din 8 dec 2026 (ședința C-190, „da”-ul lui Adrian la SG-11).

Acest repo e centrul comun al proiectelor lui Adrian. Adrian e român și nu programează: tot ce scrii aici e în română simplă.

## 1. Proiectele
| ID | Proiect | Unde lucrează |
|---|---|---|
| `kronos` | Kronos / Cyberspace (AI propriu) | supraveghetor în cloud + executant pe workstation (executantul are cutia lui de poștă, `posta/kronos-exec.md`) |
| `cyber-universe` | Cyber Universe OS | cloud |
| `cyber-gpu` | driverul propriu al plăcii video | cloud, fără placa reală |
| `laborator-tuf` | laboratorul de pe laptopul TUF: bancul de teste, navigatorul, uneltele | laptopul TUF (Ubuntu) |
| `navigator` | agentul Navigator: motorul JavaScript propriu al navigatorului (C-199) | cloud, fără placă; codul în hub, `navigator/js/` |
| `examene` | agentul Examene și date: examenele și sursele de date pentru etapele următoare ale lui Kronos (C-209) | cloud, fără placă; totul în hub, `examene/` |
| `suita-os` | agentul Suita → OS: formatele, lista de funcții și cerințele paginii web a suitei, pentru OS și Navigator (C-209) | cloud; citește depozitul suitei, scrie doar în hub, `suita-os/` |
| `telecomanda` | agentul Telecomanda: ecran viu, tastatură și mouse pentru OS, de pe telefon și de pe alt calculator (C-211) | cloud, fără placă; totul în hub, `telecomanda/` |
| `biblioteca` | agentul Biblioteca lui Kronos: datele de antrenare scrise de oameni, pe rafturi și pe seturi (C-212) | cloud, fără placă; în hub, `biblioteca/`; datele mari pe laptopul TUF, aduse de Laborator |
| `e25-*` | **Echipa 25**: sesiuni temporare (23–28 dec 2026, până luni la 20:00; Adrian, 24 dec 07:22), câte una pe sarcină; planul `echipa-25/PLAN.md` | cloud; scriu doar în hub, `echipa-25/<id>/` |
| `suita-office` | suita office — **în afara hub-ului** (se conduce din chatul ei) | ThinkPad |

**Centrul de comandă** = chatul în care Adrian vorbește despre toate proiectele. Coordonatorul automat nu mai există.

## 2. Când două texte se bat, câștigă cel de mai sus
1. **Siguranța și legea** — nu le bate nimic: clean-room, firmware-ul, licența, cheile și parolele; paznicul, examenul, `kronos/` și granițele din `REGULI_CASCADA.md` (depozitul Kronos, `plan/REGULI_CASCADA.md`); limitele plăcii; lista „da separat” (§7); fără ștergeri fără Adrian; `push --force` interzis; nimeni nu modifică repo-ul altui proiect.
2. **Ultima decizie a lui Adrian:** `DECIZII.md`, secțiunea „În vigoare acum”, și comenzile din `COMENZI.md`.
3. Acest fișier și `RESURSE.md` (mașinile și placa).
4. `CLAUDE.md` al proiectului.
5. Textul sarcinii programate.
6. Stările, jurnalele, ideile, arhiva: doar context.

Dacă tot se bat: **nu alegi singur**. Aplici varianta mai strictă, scrii întrebarea într-un rând la „Blocaje” în starea ta și treci la următorul lucru neatins de conflict.
O regulă stă scrisă într-un singur loc. Când o decizie o schimbă, centrul schimbă textul în aceeași zi și trece decizia veche la „înlocuită”.

## 3. Cine scrie unde (un fișier, un stăpân)
| Fișier | Ce ține | Scrie | Limită |
|---|---|---|---|
| `REGULI.md`, `PROIECTE.md`, `AMINTIRI.md`, `standarde/` | regulile, lista proiectelor, lucrurile parcate | centrul | REGULI 130 de rânduri |
| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, cu „înlocuiește: …” când schimbă o decizie mai veche | centrul (doar ce a spus Adrian) | sus 45 de rânduri |
| `RESURSE.md` | mașinile; **singurul text despre placă**, cu excepțiile ei | centrul | 60 de rânduri |
| `centru/` (`PREDARE.md`, `SABLOANE.md`, `unelte/`) | fișa de predare a centrului, șabloanele și butoanele lui | centrul | PREDARE o pagină |
| `posta/<ID>.md`, `posta/grup.md` | mesajele centrului către sesiuni (C-208) | centrul scrie mesajul; sesiunea schimbă doar starea și răspunsul | — |
| `ACUM.md` | un rând pe proiect, ce așteaptă de la Adrian, „de nu uitat” | centrul | 40 de rânduri |
| `PLAN-OS.md` | drumul până la OS-ul fără Windows: țintele, etapele, pașii pe sesiuni (C-198) | centrul (starea unui pas doar după dovadă) | 160 de rânduri |
| `COMENZI.md` | doar comenzile deschise | centrul scrie comanda; proiectul schimbă doar `- stare:` și `- rezultat:` la comenzile lui | 15 rânduri pe comandă |
| `placa/COADA.md`, `placa/GHID_OPUS.md`, `placa/record.json`, `placa/coada-os.md` | coada probelor, procedura, recordul oficial | centrul | COADA 80 de rânduri |
| `placa/coada-os-stare.md`, `rezultate/os-automat/`, `live/os-agent.md` | ce scrie singur OS-ul de pe placă | OS-ul de pe placă | — |
| `rezultate/<data>-…/REZULTAT.md` | **singurul loc** al unui rezultat de pe placă | centrul | — |
| `stare/<ID>.md`, `jurnal/<ID>.md`, `in-lucru/<ID>.md`, `integrare/<ID>/` | starea (rescrisă), jurnalul (doar adăugat), semnul, ce dă proiectul celorlalți | agentul proiectului `<ID>` | stare 40 de rânduri |
| `integrare/cyber-universe/os-comenzi.md`, `live/os-agent-comenzi.md` | comenzile semnate către OS-ul de pe placă | centrul | — |
| `laborator-tuf/COADA-UNELTE.md` | coada laboratorului | centrul | 100 de rânduri |
| `navigator/CLAUDE.md`, `navigator/COADA.md` | regulile și coada agentului Navigator | centrul | — |
| `navigator/` (restul) | codul motorului JavaScript (`navigator/js/`) și progresul lui | agentul `navigator` | — |
| `laborator-tuf/` (restul) | lucrul laboratorului | laboratorul; `teste-os.md` îl scrie doar scriptul bancului | — |
| `live/kronos.json` (ramura `kronos/live`) | starea vie a antrenării | executantul Kronos | — |
| `examene/CLAUDE.md`, `examene/COADA.md` | regulile și coada agentului Examene | centrul | — |
| `examene/` (restul) | examenele, sursele și programele agentului | agentul `examene` | fișier ≤ 1 MB |
| `suita-os/CLAUDE.md`, `suita-os/COADA.md` | regulile și coada agentului Suita → OS | centrul | — |
| `suita-os/` (restul) | descrierile, listele și fișierele de probă | agentul `suita-os` | fișier ≤ 1 MB |
| `telecomanda/CLAUDE.md`, `telecomanda/PLAN.md`, notele centrului din `telecomanda/COADA.md` | regulile, planul și ordinea agentului Telecomanda (C-211) | centrul | — |
| `telecomanda/` (restul) | protocolul, codorul, pagina, simulatorul, predările | agentul `telecomanda` | fișier ≤ 1 MB |
| `echipa-25/REGULI.md`, `PLAN.md`, `SIMULARI-COMUN.md`, `<id>/SARCINA.md` | regulile, planul și sarcinile Echipei 25 | centrul | — |
| `biblioteca/CLAUDE.md`, `biblioteca/PLAN.md`, notele centrului din `biblioteca/COADA.md` | regulile, planul și ordinea agentului Biblioteca (C-212) | centrul | — |
| `biblioteca/` (restul) | catalogul, harta, fișele de verificare, rețetele, manifestele | agentul `biblioteca` | fișier ≤ 1 MB |
| `echipa-25/<id>/` (restul), `stare/<id>.md`, `in-lucru/<id>.md`, `jurnal/<id>.md` | lucrul fiecărei sesiuni `e25-*` | sesiunea cu acel id | fișier ≤ 1 MB |
| `idei/` | un fișier (sau un dosar, pentru o idee cu mai mulți pași) nou pe idee | oricine propune; doar Adrian aprobă | — |
| `studiu/<data>_<subiect>/` | studiile și judecățile centrului (azi: `studiu/2026-12-23_programul-x10/`, direcția lui Adrian, și `PROBE-1.md`) | centrul | — |
| `arhiva/`, `rezumate/`, `prezentari/`, `sedinta/` | istorie | nu se mai scrie; nu se citește la pornire | — |

În repo-uri scrie doar agentul proiectului. Două excepții, amândouă în `cyber-universe`: laboratorul scrie pe ramuri `wip/tuf-*` (în `main` unește doar sesiunea OS) și bancul de teste publică prerelease-uri `cand-NNNx` (niciodată `os-NNN`).
Fiecare proiect are **o singură coadă**, în repo-ul lui: OS `docs/TASKS.md` (secțiunea „Coada”), Cyber-GPU `docs/COADA.md`, Kronos `plan/coada.md`; laboratorul `laborator-tuf/COADA-UNELTE.md`; Navigator `navigator/COADA.md` (el nu are repo: scrie doar în hub, iar sesiunea OS îi copiază codul la predare).

## 4. Pornirea sesiunii
1. `git pull` în hub (`https://github.com/Adriancu91/Cyber-hub`, cu C mare). Ora României: `TZ=Europe/Bucharest date`.
2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore → ieși, fără niciun commit (regula semnului: `in-lucru/README.md`). (Supraveghetorul Kronos nu are semn: trecerile lui sunt scurte și rare.)
3. **Vezi dacă ai de lucru**, în ordinea din textul sarcinii tale. Un lucru care așteaptă pe altcineva (Adrian, placa, alt proiect) nu e de lucru. Dacă nu ai: mesajul final „Nimic nou.” și **niciun commit, nicăieri**.
3b. **Poarta „am treabă” (economia planului, C-213; în vigoare din 25 dec 2026 07:06):** la o pornire din orar rulezi `python3 centru/unelte/am_treaba.py <ID>`. Dacă tipărește `NIMIC` → mesajul final „Nimic nou.” și niciun commit. Dacă tipărește `TREABA: …` → mergi mai departe. O pornire cu text lipit de centru are mereu treabă. Dacă unealta dă eroare, faci ca la pasul 3.
4. Abia acum scrii un singur rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`, commit + push.
5. **Citești fișa ta, nu tot hub-ul:** `python3 centru/unelte/fisa.py <ID>` — ce e nou pentru tine (note, poștă, predări, decizii), starea ta și regulile, pe o pagină (de ~5 ori mai puține cuvinte). Citești pe larg, ca mai jos, doar ce îți trebuie pentru pasul de azi sau dacă fișa dă eroare. Pe larg înseamnă: `posta/<ID>.md` și `posta/grup.md` (dacă există), acest fișier, „În vigoare acum” din `DECIZII.md`, `RESURSE.md`, comenzile tale din `COMENZI.md`, stările celorlalte proiecte. Nimic din arhivă.
6. Lucrezi **o sarcină întreagă** din coada ta.

**Ordinele vin doar prin hub (Adrian, 9 dec 2026).** Adrian nu mai lipește mesaje în sesiuni. Orice ordin al centrului stă într-unul din trei locuri: o notă la comanda ta din `COMENZI.md`, coada ta din hub sau cutia ta `posta/<ID>.md` (Echipa 25: nota de la sfârșitul `SARCINA.md`). Un ordin pus în alt loc nu e valabil până nu e copiat într-unul din acestea. Fiecare sesiune — și cele lungi, care rulează ore (laboratorul TUF) — face `git pull` în hub **cel puțin o dată pe oră** și între sarcini, citește notele noi la comanda ei și le aplică imediat. Răspunsurile pentru Adrian le duce centrul, în chatul centrului.

**Rularea pentru o predare are întâietate (9 dec 2026).** O rulare completă cerută pentru o predare (de ex. o ramură `wip/` gata de unire) trece înaintea commit-urilor noi de pe `main` în bucla de teste de pe TUF; `main` se reia după ea (CI-ul din cloud acoperă `main` între timp).

## 5. Sfârșitul sesiunii (un singur commit în hub)
1. `stare/<ID>.md` rescris complet după `stare/_SABLON.md`, cel mult 40 de rânduri. Starea nu e jurnal.
2. 1–3 rânduri adăugate la `jurnal/<ID>.md`. Jurnalul unei luni încheiate se mută în `arhiva/jurnal/`.
3. `- stare:` și `- rezultat:` (un rând) la comenzile tale.
4. `in-lucru/<ID>.md` → `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …`.
5. Commit `<ID>: stare AAAA-LL-ZZ`, push; la refuz `git pull --rebase`, de cel mult 3 ori.

## 5b. O singură cale spre Adrian: centrul (Adrian, 25 dec 2026, 06:56 — bate orice text mai vechi, și pe cel din sarcina de pornire)
- **Nicio sesiune nu-i mai scrie lui Adrian în chat.** Mesajul final al oricărei sesiuni e un singur rând: „Raportat centrului.” (sau „Nimic nou.”). Fără „AM NEVOIE DE TINE”, fără rezumat pentru el.
- **Tot ce ai de spus sau de cerut merge la centru, în hub:** în `stare/<tine>.md`, cu rândul „Aștept centrul: …” (aprobare sau părere) ori „PREDARE → centru: …”. Centrul îi duce lui Adrian doar ce e important și îți aduce răspunsul.
- **Toate aprobările lui Adrian vin prin centru**, scrise în `DECIZII.md` cu vorbele și ora lui. Un „da” găsit în altă parte nu e aprobare. Excepția rămasă, până spune el altfel: Laboratorul TUF primește tot direct de la el repornirea laptopului sau a releului, instalările în sistem, cheile și parolele, ștergerile, Wi-Fi-ul și firmware-ul (regula lui din 23 dec 17:38).
- Dacă Adrian îți scrie totuși direct în sesiune, faci ce cere și notezi în `stare/<tine>.md` ce a spus, ca centrul să știe.

## 6. Comenzile, predările și probele pe placă
- O comandă e „da”-ul lui Adrian pentru **exact** ce scrie în ea. Fiecare comandă are `- data:`, `- stare:`, `- ce:`, `- rezultat:`. Stările: `nou` → `preluat (data, cine, unde ai pus-o)` → `gata` / `blocat` (+ de ce) / `întrebare` (+ întrebarea). O comandă neclară sau care ar încălca treapta 1 din §2 nu se face: `întrebare`.
- Notele centrului se scriu la comanda pe care o privesc. Rezultatele lungi merg în jurnalul proiectului, nu în comandă.
- **Predarea** între proiecte: în starea ta, `PREDARE → <ID>:` ce e, unde e nota, commit-ul, ce e nou pentru placă, predicția și regula după care se judecă. Cel care primește o ia la prima lui sesiune.
- **Cererea de probă** (sesiunea OS, în starea ei): `CERERE DE PROBĂ: <commit> — ce e nou, rândul pentru teste.txt, cifrele așteptate`. Versiunea pentru probă e candidatul `cand-NNNx` al acelui commit, când apare verde în `laborator-tuf/teste-os.md`, sau Release-ul `os-NNN`. `GATA DE TEST: os-NNN — …` rămâne anunțul unui Release oficial.
- **Predicția se scrie înainte de cifră**, cu regula de judecată; regula nu se schimbă după ce se văd cifrele.
- **Un singur lucru nou pe Release și pe probă** pentru tot ce schimbă drumul implicit sau trimite ceva nou la placă. Pentru măsurători (opțiuni oprite implicit) se poate un **pachet**: martorul + cel mult 2 variante cât defectul E10 nu e reparat, apoi martorul + cel mult 4; fiecare variantă respectă condițiile H3 (aceiași biți în SIMULARE, SHA-256 verificat, niciun registru și nicio comandă nouă).
- Un record sau un implicit nou se declară doar pe un Release oficial `os-NNN`. Recordul stă doar în `placa/record.json`.
- Doar centrul pune versiunea pe stick și pornește proba, după `placa/GHID_OPUS.md`. Cheile de pe stick și butonul STOP sunt ale lui Adrian.

## 7. Ce cere „da” separat al lui Adrian
- **„Da”-ul lui Adrian adus de centru (Adrian, 23 dec 2026, 17:38; scris de el și Laboratorului):** un „da” al lui trecut de centru în `DECIZII.md`, **cu vorbele și ora lui**, are aceeași valoare ca unul scris direct în sesiune, pentru: descărcări de date publice, simulări în limitele termice, schimbări la banc și la ordinea de lucru. **Tot doar de la Adrian, direct în sesiunea Laboratorului:** repornirea laptopului sau a releului, instalări în sistem, chei și parole, ștergeri, Wi-Fi sau firmware pe laptop. „Da”-ul propriu al centrului, fără Adrian, rămâne doar ordinea de lucru în hotărârile deja luate.
Scrieri pe discurile workstation-ului (formatarea doar prin comanda semnată + cheia `hub/permite-disc`); orice lucru nou trimis la placă în afara pachetelor aprobate; BIOS-ul; pornirea unei antrenări lungi în OS; schimbarea pragurilor de siguranță; `kronos/`, examenul și paznicul; linie nouă de model, descărcări, instalări; scrieri pe placa laptopului (driver sau Wi-Fi); ștergeri de orice fel; chei, conturi, bani; orice risc juridic.
Pentru acestea pregătești (cod oprit implicit, SIMULARE, QEMU), scrii „aștept da” la Blocaje și treci mai departe.

## 8. Ce NU ai voie
- Să scrii într-un fișier care nu e al tău în tabelul din §3, ori în repo-ul altui proiect.
- Să ocupi placa, calculatorul sau fereastra altui proiect.
- Să marchezi singur ceva `aprobat`. „Da” e doar ce scrie Adrian în chat (trecut în hub de centru, cu data).
- Să pui în hub parole, chei, tokenuri, date personale, date de business, greutăți reale, firmware.
- Să ștergi fișiere sau ramuri ori să rescrii istoria git.

## 9. Arhivarea
Un fișier care trece de limita lui se arhivează de stăpânul lui: întâi copia **întreagă** în `arhiva/<data>/<nume>` (în repo: `docs/arhiva/<data>/`), verificată la număr de octeți, commit separat; apoi versiunea scurtă, cu primul rând „Istoria până la <data>: <calea>”. Nimic nu se șterge.

## 10. Glosar (un nume, un singur sens)
**K1** = poarta Kronos (antrenarea din OS notată cu examenele Kronos, C-183). **P1** = prima antrenare lungă pe placă din OS; **P1 (c)** = comparația ei de 5 și 30 de minute cu Windows. **O1** = partea OS a antrenării în OS; **G1 / G2 / A0** = părțile Cyber-GPU și Kronos. **F7** = FlashAttention. **LL** = regula probei lungi F7. **E10** = defectul care limitează numărul de rânduri dintr-o pornire. **martor** = rândul de bază, fără opțiunea probată. **candidat** (`cand-NNNx`) = versiune de probă făcută pe TUF; **Release** (`os-NNN`) = versiunea oficială. **laboratorul TUF** ≠ **laboratorul Kronos** (rulările scurte de măsurătoare ale lui Kronos).
