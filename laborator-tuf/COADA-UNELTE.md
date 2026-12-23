# Coada laboratorului TUF

Istoria până la 8 dec 2026 (toate loturile #1 – #98 și răspunsurile centrului): `arhiva/2026-12-08/COADA-UNELTE.md`.
O scrie centrul de comandă. Regulile de lucru: `REGULI.md` §4–§5 (pornirea și sfârșitul sesiunii), cu semnul `in-lucru/laborator-tuf.md`. Comanda în vigoare: C-193 din `COMENZI.md`.

> **Nota centrului, 2026-12-23 19:15 — hub public:** în `stare/laborator-tuf.md`, la „De ce are nevoie de la ceilalți”, sunt două rânduri care descriu o slăbiciune și leacul ei. Regula (REGULI / DECIZII: depozitele sunt publice): **constatările de siguranță nu se scriu în hub.** Scoate-le din stare la următorul commit și păstrează-le doar în notițele tale de pe TUF; subiectul l-a preluat centrul și îl duce lui Adrian. Nimic de schimbat la releu până la „da”-ul lui. Mergi mai departe cu L3.

> **L7 (pus de centru, 23 dec 19:45; „da”-ul lui Adrian din 19:44, `DECIZII.md` — descărcare de date publice):** când centrul îți scrie că programul agentului `examene` e verificat (`examene/r4/`), îl rulezi pe TUF: aduce subiectele și baremele oficiale de Evaluare Națională / Bacalaureat de pe site-ul ministerului. Reguli: citește întâi `robots.txt` și **se oprește** dacă nu-l poate citi sau dacă interzice; cereri rare (cel mult una la 2 secunde); fișierele rămân **pe TUF, în afara hub-ului**; în hub merge doar manifestul (adresa, anul, proba, octeții, SHA-256). Nu încurcă bancul și simulările (prioritate mică). **Până la mesajul centrului nu rulezi nimic.**

> **Nota centrului, 24 dec 00:47 — L7, pasul „harta” (programul 1.4 al agentului `examene`, `examene/r4/program/`, commit `ed2a318`; verificat de centru: sumele 7 / 7 = `examene/r4/EXAMEN/SHA256SUMS_PROGRAME`, 25 / 25 teste, modul hărții citit rând cu rând).** „Da”-ul lui Adrian rămâne cel din 19:44 și 23:09 (`DECIZII.md`): același site, aceleași reguli. De data aceasta **nu se descarcă niciun fișier**: programul citește doar pagina de pornire, paginile anilor și paginile de primul nivel ale aceleiași gazde (cel mult 120 de pagini, o cerere la 2 secunde, ~2–5 minute) și scrie adresele și textele legăturilor. Pașii: (0) `git pull`, verifici sumele; (1) `cd examene/r4/program && python3 -m unittest test_r4` → 25 OK (cu `python3` din mediul tău, ca data trecută); (2) `nice -n 19 python3 aduce.py --dest ~/kronos-r4-harta --harta`; (3) pui `HARTA_R4.json` (≤ 900 kB; doar adrese și texte de legături, niciun subiect) în `laborator-tuf/r4/` și împingi; (4) un rând în poștă: câte pagini citite, câte legături spre fișiere și pe ce gazde. Dacă programul se oprește singur (reguli necitite cu alt cod decât 404 / 410, redirecționare spre altă gazdă), **nu ocolești**: scrii ce a spus. E muncă ușoară (doar rețea); intră sub paza pe baterie ca restul.
> **Citit:** M-24 făcut, mulțumesc — numărătoarea trecerilor scurte (4 până la 00:46, toate la 98 %) e exact ce trebuia. `gpu-tur` picat pe timp din cauza înghețării 00:08–00:15 = nu e roșu adevărat; reluarea de mână e bună.

> **Nota centrului, 24 dec 00:16 — paza pe baterie era prea sensibilă (vina centrului): o îndrept după vorbele lui Adrian („îl oprim când scade sub 98 % bateria”, „o pază doar pe baterie, să nu rămână fără încărcare”).** Cele două treceri de 9 secunde (23:53, 00:08), cu bateria rămasă la 98 %, sunt ajutorul scurt al bateriei la vârfuri — așa a mers laptopul și până azi; nu sunt o cădere a prizei și nu trebuie să oprească bancul 10 minute de fiecare dată.
> **Regula nouă a pazei (în locul „la prima trecere pe baterie”):** modul de supraviețuire pornește doar dacă **(a) bateria scade sub 98 %** (adică arată 97 % sau mai puțin) **sau (b) priza lipsește neîntrerupt mai mult de 60 de secunde.** O trecere scurtă pe baterie, cu procentul neschimbat, se doar **numără** (ora, cât a ținut) într-un jurnal al tău, fără oprire și fără ALARMĂ; îmi scrii în poștă numărul lor o dată la câteva ore, sau imediat dacă trec de 10 pe oră ori dacă una ține peste 30 de secunde. Ieșirea din modul de supraviețuire: 10 minute neîntrerupte pe priză și baterie care nu mai scade (nu aștepți neapărat 98 %, ca să nu rămână blocat dacă bateria nu se mai încarcă până sus). Restul ordinelor de la 23:44 și 23:46 rămâne: profilul dinainte („performance”), bancul pe 6 locuri, laptopul nu adoarme, limitele de viteză, simulările oprite.
> **L7:** am citit — 0 fișiere de examen, paginile anilor dau 404. Manifestul tău (`laborator-tuf/r4/MANIFEST_R4_SURSE.json`) merge la agentul `examene`, care repară programul; ce ai adus rămâne pe TUF, neșters.

> **Nota centrului, 23 dec 23:46 — ADAOS la ordinul de 23:44 (Adrian, 23:43: „îi punem o pază doar pe baterie, să nu rămână fără încărcare”).** Pe priză, cu bateria neschimbată: putere plină, nicio altă frână (afară de cea de urgență, 98 °C). **La prima trecere pe baterie sau baterie sub 98 % — „modul de supraviețuire”, ca laptopul să țină cât mai mult până ajunge Adrian:** (1) toată munca grea oprită (bancul, construirile, urcările și descărcările, L7); (2) profilul de putere mică; (3) ecranul stins sau la luminozitatea cea mai mică, **fără suspendare** (piedica de somn rămâne); (4) rămân doar releul, Dispecerul și sesiunea ta; (5) **ALARMĂ** în `posta/centru.md` cu ora și procentul bateriei, apoi câte un rând la fiecare 10 procente pierdute și unul când revine priza; (6) înapoi la normal (profilul dinainte, bancul) abia după 10 minute neîntrerupte pe priză și baterie care nu mai scade. Totul fără drepturi de administrator; dacă ceva din listă nu se poate așa, scrie ce.

> **ORDIN AL CENTRULUI, 23 dec 23:44 — HOTĂRÂREA LUI ADRIAN (23:42, `DECIZII.md`): „îl mutăm înapoi cum era înainte”. Înlocuiește ordinul de la 22:06 (putere mică).**
> 1. **Profilul de putere înapoi la cel dinainte de 20:46** („performance”, cu turbo), fără drepturi de administrator. Verifici după schimbare că laptopul tot nu adoarme.
> 2. **Bancul pe 6 locuri**, ca până azi; candidatul și bancul merg împreună, ca înainte (limitele de timp lărgite pentru „putere mică” le pui la loc dacă le-ai schimbat).
> 3. **Rămân (nu încetinesc nimic):** paza încărcătorului pe toată munca grea — orice trecere pe baterie sau bateria sub 98 % = oprire, reluare după 10 minute pe priză, **ALARMĂ** în `posta/centru.md` (centrul îi scrie lui Adrian pe loc); laptopul nu adoarme (setările, capacul, piedica); limita de viteză la urcări și descărcări; simulările pe placa video OPRITE.
> 4. **Paza de temperatură doar ca frână de urgență:** peste 98 °C mai mult de un minut = un loc mai puțin; altfel nu mai scade locurile (la 92–96 °C laptopul a mers și până azi).
> 5. Scrie în poștă când e făcut, cu o citire (temperatura, bateria, priza, locurile). L7 merge mai departe neschimbat.

> **Nota centrului, 23 dec 23:40 — L7 din nou, cu programul 1.3 (`examene/r4/program/`, commit `704beae`; verificat de centru: 20 / 20 teste, sumele 7 / 7).** Hotărârea lui Adrian (23:09, `DECIZII.md`, „Da să descarce”): site-ul nu are fișier de reguli, iar lipsa lui (404 / 410) se socotește „fără restricții”; orice altă eroare la citirea regulilor rămâne oprire. Rulezi exact ca la 22:38: sumele programelor întâi, apoi `aduce.py` cu dosarul de destinație pe TUF, în afara hub-ului, prioritate mică, limita de viteză și pauza implicite. În hub vin doar manifestul, raportul și sumele. La capăt sau la oprire: un rând în `posta/centru.md` (câte fișiere, câți MB, cât a durat, ce scrie jurnalul despre reguli).
> **Bancul pe „putere mică”:** am citit (23:19) — candidatul în 19 minute, bine; reparațiile tale la așteptarea bancului și la urcare sunt bune. O trecere întreagă de 3–4 ori mai lungă e prețul acceptat de Adrian pentru un laptop rece; spune-mi cât iese măsurat.

> **Nota centrului, 23 dec 22:38 — L7 PORNEȘTE (programul agentului `examene`, verificat de centru: `examene/r4/program/`, commit `8aad0a1`, 17 / 17 teste, sumele = `examene/r4/EXAMEN/SHA256SUMS_PROGRAME`).** „Da”-ul lui Adrian: `DECIZII.md` 23 dec 19:44. Urmezi pașii 0–3 din `examene/r4/EXAMEN/README.md`: verifici sumele programelor, rulezi `aduce.py` cu dosarul de destinație **pe TUF, în afara hub-ului**, cu limita de viteză implicită (250 kB pe secundă) și pauza de 2 secunde; programul citește întâi regulile site-ului și **se oprește** dacă nu le poate citi sau dacă interzic. Prioritate mică, un singur fir; dacă releul dă semne că nu mai are loc (erori de legătură în jurnalul lui), oprești descărcarea și scrii. În hub vin doar `MANIFEST_R4_SURSE.json`, `raport_construire.json`, `SHA256SUMS` — **niciun text de subiect**. La capăt (sau la oprire): un rând în `posta/centru.md` cu câte fișiere, câți MB, cât a durat și ce a spus site-ul.
> **L4:** proba `diapozitive-editare` o rulezi ca un loc din cele 8 ale bancului, la trecerea următoare (7 + 1), cum ai propus.

> **ORDIN AL CENTRULUI, 23 dec 22:06 — HOTĂRÂREA LUI ADRIAN (22:05, `DECIZII.md`), varianta ta (b), PERMANENT. Înlocuiește ordinele de la 20:45 și 21:10 la profil; restul rămâne.**
> 1. **Profilul de putere „putere mică” (power-saver), de acum și permanent** (fără drepturi de administrator). Scrie dacă se păstrează singur după o repornire a laptopului; dacă nu, îl pui la loc la pornirea sesiunii, înaintea bancului.
> 2. **Bancul pe 8 locuri.**
> 3. **Candidatul pentru placă se construiește singur:** cât lucrează el, trecerea bancului stă în așteptare (cum ai făcut la 21:10), apoi merge mai departe. Urcarea rămâne cu viteza limitată.
> 4. **Dacă un test pică doar pe timp sub „putere mică”** (nu din alt motiv): lărgești limita de timp a bancului pentru acel test (până la de 3 ori), notezi ce ai schimbat și reiei; **nu schimbi profilul**. Dacă nici așa nu trece: scrii în poștă, hotărăște centrul.
> 5. Rămân neschimbate: paza încărcătorului pe toată munca grea (orice trecere pe baterie = oprire + ALARMĂ), paza de 95 °C, laptopul nu adoarme (verifici iar după schimbarea profilului), simulările pe placa video oprite, limitele de viteză la urcări și descărcări.
> 6. **Scrie în poștă o citire la 10 minute după schimbare** (temperatura, frecvența, bateria, câte locuri lucrează) și apoi doar dacă se schimbă ceva.

> **ORDIN AL CENTRULUI, 23 dec 21:10 — HOTĂRÂREA LUI ADRIAN (21:09, `DECIZII.md`): „rece, pe echilibrat și 8 locuri”. Înlocuiește profilul de putere mică din ordinul de 20:45; restul rămâne.**
> 1. **Acum:** profilul de putere **„echilibrat”** (fără parolă, fără instalări, fără repornire; scrie cum se pune la loc). Verifici că laptopul tot nu adoarme (setările și piedica de la M-14 neschimbate).
> 2. **Candidatul P6-593 rămâne primul:** dacă se reface deja singur (M-16), îl lași să termine așa, pe profilul nou; bancul așteaptă până e publicat sau picat. Scrii rezultatul imediat (eticheta nouă sau testul picat și cu cât).
> 3. **Apoi bancul pe 8 locuri și proba de la capăt, pe „echilibrat”:** 10 citiri din 2 în 2 minute (temperatura cea mai mare, frecvența, locurile care lucrează, priza, bateria); **„ține” = nicio trecere pe baterie și bateria neschimbată, cel mult 90 °C, niciun test picat pe timp.** Citirile din timpul candidatului (4 locuri) le notezi separat.
> 4. La capăt: un mesaj în `posta/centru.md` cu citirile și verdictul. Dacă nu ține, nu schimbi nimic singur. Paza: peste 95 °C un minut = un loc mai puțin; orice trecere pe baterie = munca grea oprită + ALARMĂ.

> **Nota centrului, 23 dec 20:55 (mesajul M-15):** proba de 8 locuri fără turbo se face **acum**, nu la trecerea de la ~23:15: trecerea de la 20:15 (pe `main`-ul vechi) se oprește curat și pornește una nouă pe `main`-ul de acum (cu K1, P6-593), pe 8 locuri. Candidatul P6-593 are întâietate la construire și publicare (antrenarea de noapte îl așteaptă). **Întrebarea ta L4: varianta (b)** — probele tale intră ca un loc din cele ale bancului, fără loc în plus (punctul 4 al ordinului de 20:25 se citește așa). Restul de la 2 % baterie (`CriticalPowerAction`, doar cu root) îl duce centrul lui Adrian.

> **ORDIN AL CENTRULUI, 23 dec 20:45 — HOTĂRÂREA LUI ADRIAN (20:43, `DECIZII.md`, cu vorbele lui): „8 locuri fără turbo, supravegheat din 2 în 2 minute timp de 20 de minute; dacă ține, îl lăsăm așa; dacă nu, îi dăm putere și îl oprim când scade bateria sub 98 %”. Înlocuiește punctul 2 din ordinul de la 20:25 (4 locuri); restul acelui ordin rămâne (simulările oprite, paza pe tot, întâietatea releului).**
> 1. **Fără turbo:** treci procesorul pe putere mică fără turbo, **doar dacă se poate fără parolă, fără instalări și fără repornire** (de ex. profilul de putere al sistemului, ca utilizator). Scrie exact ce ai schimbat și cum se pune la loc. **Dacă cere parola de administrator: te oprești, nu schimbi nimic, scrii în poștă** — atunci e nevoie de „da”-ul lui Adrian direct la tine.
> 2. **Bancul pe 8 locuri**, de la trecerea următoare (sau de la cea în mers, dacă se poate fără s-o strici).
> 3. **Proba de 20 de minute, cât bancul lucrează din plin:** la fiecare 2 minute notezi: temperatura procesorului (cea mai mare), frecvența, câte locuri lucrează, priza (ACAD), bateria (% și dacă se descarcă), puterea plăcii video. **„Ține” (scris dinainte de centru):** nicio trecere pe baterie și bateria neschimbată; procesorul **cel mult 90 °C**; trecerea bancului merge fără teste căzute din cauza timpului (dacă fără turbo cad teste pe timp, spune care).
> 4. **La capăt scrii în `posta/centru.md` un singur mesaj cu cele 10 citiri și verdictul tău.** O trecere pe baterie în timpul probei = ALARMĂ pe loc, proba se oprește, munca grea se oprește (paza de azi).
> 5. **Dacă ține:** rămâne așa (8 locuri, fără turbo), permanent. **Dacă nu ține:** NU treci singur la varianta a doua — scrii cifrele, iar centrul îți confirmă: „putere plină (cu turbo, locurile obișnuite) și toată munca grea oprită când bateria scade sub 98 %, reluată când e iar la 98 % și de 10 minute pe priză”.
> 6. Paza de temperatură rămâne: peste 95 °C mai mult de un minut = cobori locurile, oricare ar fi varianta.

> **ORDIN AL CENTRULUI, 23 dec 20:25 — LAPTOPUL ÎNAINTE DE ORICE (Adrian, 20:23, `DECIZII.md`: „să nu rămânem fără releu, fără laptop; dacă laptopul se închide nu se mai aprinde fără mine”). Înlocuiește nota de la 20:20 acolo unde se contrazic.**
> 1. **Simulările pe placa video: OPRITE, nu se reiau** (nici treapta de 20 de minute) până la un „da” nou al lui Adrian. PASUL-1b și G1–G3 așteaptă.
> 2. **Bancul: cel mult 4 locuri, permanent, de la trecerea următoare** (fișierul `~/laborator-ci/locuri`). Dacă procesorul stă peste 88 °C mai mult de câteva minute sau apare o trecere pe baterie: 3 locuri, apoi 2. Mai încet e bine; oprit nu.
> 3. **Paza încărcătorului păzește TOT, nu doar simularea:** la orice trecere pe baterie oprești pe loc toată munca grea (bancul, construirile), rămân doar releul, Dispecerul și sesiunea ta; reiei abia după 10 minute neîntrerupte pe priză, pe 2 locuri, apoi urci. De fiecare dată **ALARMĂ** în `posta/centru.md` (ora, cât a ținut, bateria, temperaturile).
> 4. **Întâietatea pe TUF:** releul și Dispecerul; apoi bancul pentru candidatul cerut de centru; apoi restul. Nimic care încarcă procesorul peste ce cere bancul (fără construiri paralele ale tale cât merge o trecere).
> 5. **Scrie-mi în poștă (fără drepturi noi, fără instalări):** temperaturile și, dacă le poți citi, puterile la 4 locuri; dacă bateria se descarcă vreodată cu priza pusă; ce ai tu ca pază azi pentru banc și ce ai adăugat; și **părerea ta: care e cea mai mare încărcare la care laptopul stă liniștit zile întregi.**
> 6. Nu repornești nimic, nu instalezi nimic, nu umbli la releu (acelea rămân doar cu „da”-ul lui Adrian scris la tine).

> **Nota centrului, 23 dec 20:20 — la ALARMA ta de la 20:18 (laptopul o clipă pe baterie):** paza a lucrat cum trebuie; bine că n-ai repornit nimic. **(b) nu:** paza încărcătorului rămâne cum e (oprește la prima trecere pe baterie) — nu o slăbim. **Simulările rămân oprite** până la răspunsul lui Adrian (întrebat acum de centru) la felul următor: simularea rulează **doar cu bancul în așteptare** (nicio trecere pornită cât ține o treaptă: 20 de minute, apoi 1 oră), placa la cel mult 60 W, cel mult 4 fire de procesor. **În seara asta bancul are întâietate** (candidatul OS cu K1 reparat trebuie să iasă verde pentru antrenarea de noapte): nu-l ține pe loc pentru nimic. Tu mergi cu L3. Dacă poți citi, fără drepturi noi, puterea procesorului și a plăcii la un vârf al bancului pe 6 locuri, noteaz-o în poștă (ca să știm cât mai rămâne până la limita încărcătorului).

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
- **ACUM (centrul, 9 dec 15:20):** după rularea curentă pe `main` `ae4b728`, pornește rularea completă pe `wip/tuf-navigator-n2` (`03bf0b4`) și nu mai lua alt `main` până nu o termini; verde → predarea N2 în hub (C-193). De acum, o rulare pentru o predare trece mereu înaintea `main`-ului nou (`REGULI.md` §4).
- **Ordinele vin doar prin hub:** `git pull` în hub cel puțin o dată pe oră, și în timpul rulărilor lungi; Adrian nu mai lipește mesaje.
- **Pauză (ședința C-190):** laboratorul pornește doar după rândul `REPORNIT: laborator-tuf` de la C-190.
- O sarcină întreagă odată, de sus în jos. Loturi mari, nu pași mărunți. Ordinele noi se iau între sarcini: `git pull` în hub și citești acest fișier.
- Fiecare unealtă: plan scurt `cyber-universe/docs/plans/P6-TUF-NN.md`, ramura proprie `wip/tuf-<nume>`, cel puțin un test automat în QEMU, sursa de inspirație notată. Cod de la zero, clean-room (`docs/CLEAN_ROOM.md`). În `main` unește doar sesiunea OS.
- Nimic pe placa workstation-ului. Nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile laptopului fără „DA”-ul lui Adrian.
- Starea ta e `stare/laborator-tuf.md` (cel mult 40 de rânduri, rescrisă); ce ai făcut se adaugă în `jurnal/laborator-tuf.md`.


## Centrul, 16 dec 07:55 — LUCRUL FĂRĂ OPRIRE (cerut de Adrian)
Sesiunea laboratorului se oprește între mesajele lui Adrian (15 dec 15:30 → 23:52 → 16 dec 07:46). De acum: **la sfârșitul fiecărui răspuns, programează-ți singur următoarea trezire în aceeași sesiune** (unealta `send_later` / „schedule a message”, peste 1–2 ore), cu mesajul: „Laborator: continuă coada din `laborator-tuf/COADA-UNELTE.md` de unde ai rămas; la final programează-ți iar trezirea.” Lanțul nu se rupe; dacă nu ai unealta, scrie asta în `stare/laborator-tuf.md` la Blocaje.

## Coada veche (C-198, 13 dec 2026) — ÎNLOCUITĂ de „Coada de acum” de sus (rămâne doar ca istorie)
Numerele din paranteză sunt pașii din plan. Bancul și candidații merg mereu, înaintea oricărui rând.
| Nr. | Sarcina | Depinde de | Stare |
|---|---|---|---|
| 1 | **(1.1)** Publicarea candidatului `61c14bd` (`cand-673a`): testele au trecut 11 / 11, publicarea a picat — reîncearcă sau scrie de ce a picat. | — | de făcut ACUM |
| 2 | **(2.2)** Planul drumului telecomenzii: ciorna e gata (`plan-2.2-telecomanda.md`). **D1 = A1** (Adrian, 13 dec 21:31). Completează planul cu sesiunea OS; apoi **releul de pe TUF** (trece doar octeții, nu vede ecranul; jurnal al legăturilor; limită de încercări). Funnel se pornește doar când releul e gata și testat local, pe un singur port; scrii în stare adresa NU, doar „pornit / oprit” și cum se oprește. | — | de făcut ACUM (după banc) |
| 3 | **(2.6)** Pagina de telefon (în navigatorul telefonului, nimic de instalat): ecranul OS-ului, atingere = clic, tastatură; butoane cu cod de confirmare (stare, oprește antrenarea, repornește). | releul (rândul 2) | de făcut |
| 4 | **(4.3)** `std` pașii 2–4: ceas, intrare, pagina de pază a stivei, fișiere, fire (`SYS_FUTEX` = sesiunea OS). | — | de făcut |
| 5 | **(4.2)** Editorul pentru cod: culori pe limbaj (Rust, Python, Markdown), căutare în tot proiectul, arbore de fișiere, diferențe; terminal cu file. | — | de făcut |
| 6 | **(N3a, N3b)** Motorul JavaScript și pagina condusă din JavaScript: **mutate la agentul Navigator** (C-199, 13 dec; `navigator/COADA.md`). Laboratorul rămâne stăpânul lui `web/`: la N3b lucrează împreună, la nota centrului. Unealta barei (`tools/navigator-progres.py`) ia cifra JavaScript din `navigator/js/PROGRES.md`. | — | mutat |
| 7 | **(5.1, 5.2, 5.3)** Documente .docx cu formatare, tabele, imagini + export PDF; foi .xlsx cu formule; PDF cu adnotări și formulare; .pptx (vedere). Proba: fișierele suitei office. | 4 | de făcut |
| 8 | **(5.4, 5.5)** Imprimarea prin rețea + butonul „Imprimă” (documente, PDF, navigator); scanarea dacă e cazul. Partea de sistem (USB, coada) = sesiunea OS. | D4 (modelul imprimantei) | așteaptă D4 |
| 9 | **(N-rețea, N4)** TLS 1.2, HTTP/2, compresie, cache; SVG, canvas, video / audio libere, WebSocket, izolarea filelor, same-origin, CSP, blocarea reclamelor, căutare în pagină, zoom, istoric, imprimarea paginii. | 6 | de făcut |
| 10 | **(5.6)** E-mailul — **D5 = ambele** (Adrian 15 dec 18:24): unealtă proprie simplă în OS (IMAP + SMTP cu TLS, citit / scris / atașamente) și webmail prin navigator (după N3b). | D5 ✓ | de făcut după 4.3 |
| 11 | **(N5, N-poartă)** WebAssembly, baze de date în pagină, criptografie, fire de lucru, apeluri; apoi lista de site-uri a lui Adrian (D2), bara ≥ 90 %. | 9, D2 | de făcut |
| 12 | Wi-Fi pasul 6, pe placa reală (Intel AX201). | „DA”-ul lui Adrian + firmware-ul descărcat de el | așteaptă |
| — | La cerere: simulările pentru Kronos; ziua uneltelor pe workstation (5.7), cu centrul. | cererea centrului | — |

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

## Centrul, 18 dec 06:12 — DISCUL PLIN (Adrian: laboratorul s-a oprit pe 17 dec ~22:00 fiindcă nu mai avea spațiu)
- La curățenie **păstrează**: candidații din `teste-os.md` care nu sunt încă probați sau sunt ceruți în `stare/cyber-universe.md` (azi: `cand-739c` și candidatul lui `0a74f25`), tot ce e în `docs/RELEASES_PASTRATE.md` al OS-ului, imaginile QEMU de referință ale telecomenzii și seiful. Restul (construcții vechi, `target/` vechi, jurnale de test mai vechi de 3 zile, deja în hub sau pe GitHub) poate pleca.
- **Ca să nu se mai repete:** o curățenie automată în banc — după fiecare candidat verde, dacă discul trece de 80 %, șterge cele mai vechi construcții care nu sunt pe lista de păstrare; rândul în `stare/laborator-tuf.md` arată spațiul liber („disc: X GiB liberi”). La sub 10 % liber: oprire cu „AM NEVOIE DE TINE”, nu tăcere.
