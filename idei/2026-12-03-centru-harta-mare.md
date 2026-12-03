# Harta mare: Kronos pe acest hardware + Cyber Universe fără Windows

- **De la:** centrul de comandă (pe Fable), la cererea lui Adrian (3 dec 19:19) · **Pentru:** toate proiectele
- **Stare:** **propus — direcție, nu comandă.** Nu pornește nimic din ea până la „da”-ul lui Adrian pe fiecare treaptă.
  Treptele Kronos încep după antrenarea cap-coadă (regula lui din 3 dec 19:00). Scrisă ca să poată fi dusă mai departe de sesiunile Opus.
- Cifrele marcate (DEDUS) sunt socoteli din ce am măsurat; cele marcate (DIN CE ȘTIU) sunt despre alții și trebuie verificate înainte de a fi spuse în afară.

## 1. Adevărul despre hardware (RTX 3070 Ti, 8 GB; 128 GB RAM)
- **Ce ne limitează nu e memoria, e timpul plăcii.** Azi: 98 mil. parametri, ~39 400 simboluri/s = **~3,4 miliarde de simboluri pe zi**.
  Un model de 3 ori mai mare merge de ~3 ori mai încet: ~300 mil. parametri → ~1,1 miliarde pe zi (DEDUS).
- **Câți parametri încap la antrenare:** pasul nostru cere ~28 de octeți pe parametru (greutăți, gradient, stările lui Adam, copiile
  pe 8 biți — cifra Cyber-GPU). Cu ~1,5 GB lăsați activărilor: **~200 de milioane azi; ~300–350 de milioane** dacă strângem stările
  (16 octeți pe parametru). (DEDUS)
- **Câți încap doar la folosire (fără învățare):** pe 8 biți, 1 octet pe parametru → câteva miliarde ar încăpea. Dar un model atât de
  mare nu-l putem **antrena** aici de la zero într-un timp omenesc. Deci mărimea utilă = cât putem antrena, nu cât încape.
- **Repere (DIN CE ȘTIU):** nivelul „GPT-2 mic” (124 mil.) se atinge azi cu ~10 miliarde de simboluri de text bun → **~3 zile** de placă la
  noi. Modelele mici moderne ale firmelor mari (135–360 mil.) sunt antrenate pe sute sau mii de miliarde de simboluri — de neatins aici
  prin forță. Modelele mari (ChatGPT, Claude) au de peste 1 000 de ori mai mulți parametri.
- **Concluzia cinstită:** nu batem modelele mari la „orice”. Putem ținti, cu dovadă: (1) **cel mai bun model de română la mărimea lui**
  (modelele mici ale altora știu slab româna — de măsurat cu același examen, `unelte/compara_externe.py`); (2) **cel mai rapid pe acest
  hardware** (deja peste Windows + PyTorch la antrenare); (3) **mai util pe datele tale** decât orice model care nu le vede: memorie
  proprie, căutare, lucru fără internet, totul în sistemul nostru.

## 2. Cum creștem fără să pierdem viteza
- **RAM-ul (128 GB) nu e pentru parametri la antrenare.** Un GB mutat între RAM și placă la fiecare pas costă cât un pas întreg (~80 ms).
  RAM-ul se folosește la: (a) pregătirea datelor înaintea plăcii; (b) **memoria din afara modelului** (texte, conversații, documente,
  căutate la nevoie — cunoștințe fără parametri); (c) **specialiști pe raft** (doar cel activ stă pe placă); (d) modele mai mari la
  folosire, strat cu strat, când viteza nu contează.
- **„Straturi comprimate” — da, în trei feluri:** (a) 8 biți la calcul (dovedit: învață la fel, verdict Q3); (b) **creștere în trepte**:
  antrenăm 100 mil., apoi îl lărgim / adâncim la 200–300 mil. păstrând ce știe (`unelte/creste_model.py` există), în loc să reluăm de la
  zero; (c) **bază înghețată pe 8 biți + piese mici care învață** (din conversații, din context) — învățare ieftină, în minute, nu zile.
- **Învățarea pe maximum de parametri:** rețeta (R) și datele (D) se refac la fiecare mărime (lecția C-171: rețeta depinde de buget);
  text mult mai mult și mai bun (azi avem 8 GB; pentru 300 mil. trebuie de ~10 ori mai mult → descărcări cu licențe verificate, „da”-ul lui Adrian);
  datele nefolositoare scoase pe parcurs (C-175 e primul pas).

## 3. Treptele lui Kronos (fiecare cu poartă măsurată; nu se sare)
| Treaptă | Ce știe | Poarta (dovada) | Timp de placă (DEDUS) |
|---|---|---|---|
| K0 | antrenarea cap-coadă în sistemul nostru, cu rețeta și datele câștigătoare | aceeași notă ca în Windows, mai repede | 1–2 nopți |
| K1 | **limba**: română + engleză fluente în scris (~100 mil., apoi ~300 mil.) | examenele de română / engleză; comparația cu modele din afară de aceeași mărime | 3–5 zile (100 mil.); 3–4 săptămâni (300 mil.) |
| K2 | **conversația**: răspunde la întrebări și cereri, ține firul | examenul de conversație + 20 de răspunsuri citite de Adrian | zile (peste K1) |
| K3 | **memoria**: învață din context și din chat; păstrează ce e important (cu acordul omului) pentru antrenări viitoare | întrebări despre lucruri spuse ieri / săptămâna trecută | puțină placă; mult cod |
| K4 | **uneltele**: caută pe internet, citește pagini, calculează, lucrează cu fișiere | sarcini cu răspuns verificabil, cu și fără unelte | zile |
| K5 | **codul**: scrie și repară programe mici, verificate prin rulare | probleme cu teste automate | săptămâni; nivel limitat de mărimea modelului |
| K6 | **agentul**: sarcini în mai mulți pași, mediu de creat aplicații, interfață pentru utilizatori | sarcini întregi făcute cap-coadă | după K3–K5 |
Reguli: de la zero, niciun alt AI în Kronos; fiecare „batem pe X” doar cu dovada lângă; K5–K6 la 300 mil. de parametri vor fi
modeste — se spune dinainte.

## 4. Treptele sistemului de operare (independența de Windows)
Ce există deja: nucleu, ferestre și mouse, manager de module, USB, disc, rețea pe cablu, HTTPS, actualizare din sistem, calculul pe placă.
| Treaptă | Ce | Greutatea reală |
|---|---|---|
| O1 | Kronos întreg în sistem (antrenare, folosire, fereastră de chat) | aproape: e K0 |
| O2 | **Biblioteca de aplicații**: format de pachet, instalare / dezinstalare, listă; minimul: fișiere, editor, setări, terminal, imagini, PDF, muzică / video, arhive, apoi suita office | luni; fără necunoscute mari |
| O3 | **Wi-Fi**: driver pentru cipul din calculatorul ales + parolele de rețea (WPA2 / WPA3) | 2–4 luni pe cip; cere firmware-ul producătorului, descărcat de Adrian (ca la NVIDIA) |
| O4 | **Browser**: (a) pagini simple, citire, descărcări; (b) pagini cu aranjare; (c) site-urile moderne (JavaScript) | (a)–(b) luni; (c) e unul dintre cele mai mari programe din lume: ani de la zero |
| O5 | **„Orice fișier”** = se deschid toate felurile obișnuite de fișiere; programele făcute pentru Windows (.exe) = Faza 7, treptat, cele simple întâi | continuu; „orice .exe” nu e realist curând |
| O6 | **Ziua independenței**: o săptămână de lucru a lui Adrian fără să pornească Windows (lista lui de lucruri zilnice, bifată) | poarta finală |
**Decizie pentru Adrian la O4:** browser 100 % propriu (ani; multă vreme doar site-uri simple) sau aducerea unui motor deschis cu licență
permisivă (mult mai repede, legal, dar nu „de la zero”). Regulile clean-room rămân: fără GPL, fără cod copiat fără drept.

## 4b. Claude în sistemul nostru, fără Windows și fără cheie API (întrebarea lui Adrian, 3 dec 19:33)
Claude nu rulează pe calculator, ci pe serverele Anthropic; pe calculator stă doar „fereastra” și „mâinile” (uneltele care execută local).
Azi în OS există deja agentul de bord (Claude prin cheie API, cu unelte și canal de comenzi semnate din hub). Fără cheie API, pe abonament:
- **(A) Telecomanda** — sesiunile din cloud (ca centrul de comandă, pe abonament) lucrează în OS prin canalul agentului de bord, lărgit:
  citit / scris fișiere, construit, rulat, cu confirmările lui Adrian unde trebuie. Aproape totul există; săptămâni, nu luni.
- **(B) Programul oficial Claude Code direct în OS** — el există doar pentru Windows, macOS și Linux (cerințele oficiale:
  code.claude.com/docs/en/setup). Ca să-l rulăm neschimbat, OS-ul trebuie să „vorbească Linux” (un strat de compatibilitate scris de noi
  după documentația publică, clean-room, fără cod GPL). Piesă mare (luni), dar deschide ușa și altor programe gata făcute.
  Conectarea: cu abonamentul, pe calea oficială a programului.
- **(C) Emulator de Windows** — fie o mașină virtuală cu Windows adevărat înăuntru (rămânem dependenți de Windows), fie un strat care
  rulează .exe (Faza 7; ani pentru programe complexe). **Nu pentru scopul ăsta.**
- **Nu facem:** un client propriu care se dă drept aplicația oficială ca să folosească abonamentul (împotriva regulilor Anthropic).
Propunerea centrului pentru pasul 2 din ordinea lui Adrian: (A) întâi, (B) ca piesă mare a „uneltelor”.

## 4c. Aplicația oficială Claude în OS și „regulile mai puțin stricte” (Adrian, 3 dec 19:39) — PROPUNERE, neaprobată
Cerințele oficiale (code.claude.com/docs/en/setup și /desktop-linux): programul de terminal Claude Code = Windows, macOS sau Linux
(Ubuntu 20.04+, Debian 10+, Alpine), 4 GB RAM, internet, un shell. Aplicația cu fereastră = Windows, macOS sau (beta) Ubuntu 22.04+ /
Debian 12+, cu tot ce are un Linux de birou în jur (bibliotecile sistemului, grafică, portofelul de parole), iar partea Cowork cere
virtualizare (KVM + QEMU). Conectarea: cu abonamentul.
- **(D) „Cutia cu Linux”** — o mașină virtuală scrisă de noi în OS, în care rulează un Ubuntu adevărat, neschimbat, iar în el aplicația
  oficială, neschimbată, cu un dosar comun cu OS-ul nostru. Dă dintr-odată și browser și orice program de Linux. Luni, teren cunoscut.
  Limită: partea Cowork cere virtualizare în interiorul cutiei (s-ar putea să nu meargă la început); Chat și Claude Code da.
- Direct, fără cutie: programul de terminal = stratul „vorbește Linux” (B, luni); aplicația cu fereastră = aproape tot un Linux de birou refăcut (un an sau mai mult) — nerecomandat.
- **Regulile, propunere „două rafturi”** (schimbă regulile clean-room ale OS-ului → doar cu „da”-ul lui Adrian, scris în DECISIONS):
  *raftul 1, produsul* — codul nostru rămâne de la zero, fără GPL, proprietar; *raftul 2, atelierul privat* — unelte de lucru: programe
  deschise NESCHIMBATE (inclusiv GPL: Linux în cutie), ținute separat, niciodată amestecate în codul nostru și niciodată livrate ca ale noastre.
  Nu se relaxează, privat sau nu: termenii conturilor (abonamentul doar prin aplicațiile oficiale), licența firmware-ului NVIDIA,
  licențele datelor, cod scurs / dezasamblat.

## 4d. Ideea lui Adrian (3 dec 19:45): OS-ul rulează continuu + un panou de control din Windows sau de pe telefon — PROPUNERE, neaprobată
„Un control panel pe care îl accesăm din Windows sau de pe telefon, dar OS-ul rulează continuu, fără să mai fie nevoie să îl comutăm pe Windows.”
- **Ce există deja în OS (citit din TASKS):** agentul de bord cu unelte, canalul de comenzi din hub (semnate), ascultătorul de hub,
  `test-placa` și `lucrare` porniți prin canal, actualizarea de sine din Release-uri cu revenire automată, comanda `ciclu-test os-N`
  (pregătită, dezactivată), starea live în `live/os-agent.md`.
- **Ce lipsește:** (1) panoul = o pagină (merge în orice browser, pe Windows și pe telefon): starea, coada de teste, jurnalele, butoane,
  discuția cu agentul; (2) un canal mai iute decât cele ~2 minute prin hub (OS-ul sună singur spre un releu, prin HTTPS; nimic nu
  intră din afară în workstation); (3) comutarea la cerere pe Windows pentru ferestrele Kronos (PyTorch), cât timp Kronos nu se antrenează
  încă în OS; (4) regulile de siguranță: comenzi semnate, listă albă, confirmarea lui Adrian la ce scrie / șterge / repornește.
- **Urmări de știut:** cu OS-ul pornit continuu, Windows-ul de pe workstation nu mai e la îndemână (tipărit, Kronos pe PyTorch, legătura
  de azi a centrului cu workstation-ul, care trece prin aplicația Claude din Windows) → centrul lucrează prin canal, Kronos primește ferestre anunțate.
- **Câștig imediat pentru cursele de viteză:** teste unul după altul, cu actualizare din Release, fără drumul prin Windows și fără stick scris de mână.
- **Adrian, 3 dec 19:46–19:50:** „Workstation rămâne pe OS-ul nostru și îl putem controla de pe laptop, din Windows.” — „Mai stăm la viteze, dar adu-mi aminte când aceasta aduce un avantaj mai mare și atunci hotărâm în funcție de situație.” Semnele la care centrul îi reamintește: `placa/GHID_OPUS.md` §1b.
- Înlocuiește varianta (A) din 4b (e aceeași telecomandă, cu față). (B) și (D) rămân pentru „aplicația oficială în OS”.

## 5. Ordinea propusă și ce se poate face în paralel
- Placa e una: cursele de viteză → K0 → K1 (100 mil.) → K1 (300 mil.) → K2 … ocupă placa pe rând.
- **Nu cer placa** și pot merge în paralel, în sesiunile de cloud: O2 (biblioteca), O3 (Wi-Fi), O4 (a), K3 (memoria — cod), datele noi (alegere, licențe, curățare).
- Piese care ar schimba harta: o placă video mai mare sau a doua placă (driverul nostru e scris pentru familia RTX 30) — dublează sau triplează ce se poate antrena.

## Aprobări
- **2026-12-03 19:28 — Adrian, ordinea mare („le facem pe rând”):**
  1. **întâi trecem de viteze** (cursele de viteză, până la regula lui din 19:00: toate piesele exploatate, nicio piesă nouă);
  2. **apoi uneltele cu care se poate lucra direct în sistemul nostru, fără Windows** (treptele O);
  3. **când le avem:** lucrul la unelte continuă și, în paralel, **lunile de antrenare ale lui Kronos** (treptele K).
  Deci nimic din O2–O6 și K1–K6 nu pornește acum, nici în paralel. Rămâne de hotărât de el, când ajungem acolo: browserul (propriu sau motor deschis).

## Discuție
