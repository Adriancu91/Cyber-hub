# Deciziile lui Adrian (valabile pentru toate proiectele)

Istoria până la 8 dec 2026 (toate deciziile din 19 oct – 8 dec, întregi): `arhiva/2026-12-08/DECIZII.md`.
Aici stă doar ce a hotărât Adrian. Sus: ce e în vigoare acum. Dedesubt: deciziile noi, cea mai nouă jos, fiecare cu „înlocuiește: …”. Când o decizie schimbă o regulă, centrul schimbă în aceeași zi rândul de sus. Deciziile interne ale unui proiect rămân în repo-ul lui.

## În vigoare acum
Adus la zi: 8 dec 2026, după ședința C-190. Data din paranteză e decizia de origine, de găsit în arhivă; fiecare rând a fost comparat cu ea.

- 2026-11-18 17:48 — **ciclu-test activat** (Adrian: „Da chei”), în vigoare: ciclul automat de probe pe placă (lista de pe stick, cheia `hub/permite-test-placa`) merge fără Adrian de față. Repus aici pe 10 dec 2026 08:00 cu „Da”-ul lui Adrian (07:59): curățenia din 8 dec îl mutase doar în arhivă, iar OS-ul îl caută în acest fișier (`shell/ciclu.rs`) — proba F7 de la 07:14 a fost refuzată din cauza asta.

**Principii**
1. Totul de la zero, cel puțin 90 % propriu, modular, rapid pe hardware slab, în pași reversibili; niciun proiect nu modifică repo-ul altuia (principiile permanente).
2. Kronos e un AI propriu, fără alt AI ca nucleu, profesor sau evaluator (22 oct 01:42). Claude stă lângă Kronos, nu în el (25 nov 09:55).
3. Ordinea mare: întâi vitezele, apoi uneltele pentru lucru direct în OS, apoi lunile de antrenare (3 dec 19:28) — cu schimbarea din SG-8 (8 dec): după verdictul F7, antrenarea lungă în OS trece înaintea uneltelor.
4. „Versiunea 1” = hardware-ul de azi dus la maxim (23 nov 08:20). Hardware nou: decizia la jumătatea lui decembrie, cumpărarea pe 10–15 ian 2027 (23 nov 20:45).

**Cine hotărăște**
5. Centrul aprobă singur ce se potrivește direcției (26 oct 17:45). Rămân la Adrian lucrurile din lista „da separat”, `REGULI.md` §7.
6. Nucleul `kronos/` se schimbă doar dacă schimbarea aduce avantaj nucleului însuși (6 nov 17:59). Examenul de română decide antrenările, alături de `examen_bpb`, care rămâne neschimbat (7 nov 17:45). Granițele supraveghetorului Kronos: `REGULI_CASCADA.md` (19 oct).

**Placa și mașinile** (textul întreg: `RESURSE.md`)
7. Pe placa reală a workstation-ului rulează doar Cyber Universe (1 nov 12:00). Fără mașină virtuală pe workstation (4 nov 23:10).
8. Doar centrul pune versiunea pe stick și pornește proba; cheile de pe stick și butonul STOP sunt ale lui Adrian (18 nov 17:48, 21 nov 08:01).
9. Ziua, 07:00–19:00, placa e a probelor OS / driver; noaptea, 19:00–07:00, a lui Kronos. Laboratorul Kronos rulează noaptea; linia lungă de conversație rămâne pe pauză (SG-5, 8 dec).
10. Un singur lucru nou pe Release și pe probă, pentru tot ce schimbă drumul implicit (D-013 din OS, 22 oct; păstrat pe 21 nov). Pentru măsurători se poate un pachet: martorul + cel mult 2 variante cât defectul E10 nu e reparat, apoi + cel mult 4, cu condițiile H3 din 24 nov (SG-2, 8 dec).
11. Probele pe placă merg pe candidatul rapid de pe TUF; un record sau un implicit nou se declară doar pe Release-ul oficial (SG-3, 8 dec).
12. Regula „trei surse” înaintea fiecărui pas nou pe placă (11 nov 14:41). Predicția se scrie înaintea probei; simulatorul e unealtă de ajutor, nu judecător (24 nov 18:29).
13. Memoria plăcii: în OS, arena fără plafon fix, cu rezervă de cel puțin 256 MiB (25 nov 11:55). La Kronos, în Windows, oprire la 7.000 MB, cum e în cod (SG-6 (a), 8 dec).
14. Temperatura: în OS paza 80 / 85 / 70 °C rămâne pornită (27 nov); viteza maximă continuă doar cu ceasul termic pornit (30 nov 14:39). La Kronos, paznicul la 83 °C.
15. Workstation-ul trece pe OS-ul nostru permanent (5 dec 07:53, C-179); dacă OS-ul se blochează, îl repornește doar paznicul din OS (5 dec 08:45).
16. Laptopul TUF e mașina de lucru a laboratorului (3 dec 22:09). Laboratorul lucrează pe ramuri; sesiunea OS verifică și unește (5 dec 07:53). Laboratorul nu atinge placa workstation-ului (`sedinta/2026-12-08/PLAN.md` §2, SG-11).

**Legea și siguranța**
17. OS de la zero: doar documentație publică și comportament observat; codul open-source se citește pentru idei, nu se copiază (20 oct 19:40). Limita legală rămâne și când Adrian spune „aprob tot” (5 dec 07:53, punctul 3).
18. Firmware-ul NVIDIA 570.144 stă doar pe stick, niciodată în repo sau în hub, și nu se desface (26 oct). Firmware-ul Intel pentru Wi-Fi îl descarcă Adrian (7 dec 04:53).
19. Licența: cod proprietar după `0bf1303` (OS) și `8313973` (GPU), MIT înainte; de verificat cu un avocat înainte de investitori (28 oct 14:30).
20. Cheile, tokenurile și parolele nu ajung niciodată în repo sau în hub; `push --force` e interzis (23 oct 19:05 și 19:30).

**Lucrul**
21. O singură sesiune pe proiect, cu semnul `in-lucru` (21 nov 08:01). Orarul: OS la 2 ore, Cyber-GPU la 3 ore, Kronos neschimbat (SG-4, 8 dec).
22. Mesajele către Adrian: doar între 07:00 și 23:00 (30 nov 14:56), doar la rezultat, problemă sau întrebare (`placa/GHID_OPUS.md` §1).
23. „Fără raft”: aplicații proprii, de la zero (5 dec 07:57). Bibliotecile din `office/vendor/` sunt permise cu licența notată (SG-12, 8 dec).
24. Suita office nu se dirijează prin hub (20 oct 19:50) și nu se vinde încă (3 nov 13:39). Din COS și K.G.B. intră în OS doar ce e curat; nimic din Suran (5 dec 20:49).
25. Prezentările nu se actualizează acum (5 dec 07:53, punctul 7).

**Parcate:** tokenizerul românesc la 1 miliard de parametri și Kronos pe telefon (cu amintire în `AMINTIRI.md`); „2 din 4” (6 dec 10:11); Kronos-Cod; mai multe nuclee și antrenarea pe procesor (13 nov).

**Ședința C-190** (8 dec 09:27): pauză de la 12:00; repornire doar cu „da”, proiect cu proiect; nimeni nu șterge nimic. Răspunsurile la SG-1 … SG-15 sunt mai jos, la 8 dec 11:44.

## Decizii noi (de la 8 dec 2026)
- 2026-12-08 09:12 · Adrian: „1” → F7 (FlashAttention, −9 %) doar după ce Cyber-GPU lămurește abaterea, iar o antrenare mai lungă martor/F7 arată că învață la fel.
- 2026-12-08 09:27 · Adrian: ședință generală a proiectului → C-190: pauză pentru toate proiectele de la 8 dec 12:00 (Kronos S171 rulează la noapte), inventar + curățenie + plan nou de la centru, repornire doar cu „da”-ul lui.
- 2026-12-08 11:44 · Adrian, la deciziile ședinței SG-1 … SG-15 (`sedinta/2026-12-08/PLAN.md` §1): 11:41 „Majoritatea cum recomanzi”; întrebat la care numere vrea altceva, 11:44: „Niciuna: toate 15 cum e recomandat”. Pe numere:
  - **SG-1 — da.** Pachetul F7: (a) proba de cauză a Cyber-GPU, (b) proba lungă (1 000 de pași martor + 1 000 cu F7, lot 6, date reale, regula LL scrisă înainte), (c) rândul F7 lot 12. F7 devine implicit doar dacă trec și (a), și (b). Înlocuiește: nimic (duce mai departe decizia din 8 dec 09:12).
  - **SG-2 — da.** Pachetul de probă: într-o pornire, martorul + cel mult 2 variante cât defectul E10 nu e reparat, apoi martorul + cel mult 4; doar opțiuni oprite implicit, cu predicția scrisă înainte și cu condițiile H3. Ce schimbă drumul implicit rămâne „un singur lucru nou”. Înlocuiește: lărgește excepția H3 (24 nov 17:35); atinge D-013 din OS (22 oct).
  - **SG-3 — da.** Probele pe placă folosesc candidatul rapid de pe TUF (`cand-NNNx`); Release-ul oficial `os-NNN` o dată pe noapte sau la cerere; un record sau un implicit nou se declară doar pe el. Înlocuiește: „GATA DE TEST = Release + CI verde” din `placa/GHID_OPUS.md` §2.
  - **SG-4 — da.** Orarul: Cyber Universe OS la 2 ore (:35), Cyber-GPU la 3 ore (:05), Kronos neschimbat. Înlocuiește: orarul din 21 nov (OS la :10 și :40, Cyber-GPU din oră în oră).
  - **SG-5 — da.** Placa: ziua 07:00–19:00 probele OS / driver, noaptea 19:00–07:00 Kronos. Laboratorul Kronos rulează noaptea; supraveghetorul aprobă singur rulări care încap într-o noapte, pe rețeta existentă; linia lungă de conversație rămâne pe pauză. Înlocuiește: C-156 (21 nov), H1 (24 nov 17:35), rândul „pe lucrări” (30 nov 14:39).
  - **SG-6 — (a).** Memoria plăcii la Kronos rămâne cu oprirea la 7.000 MB, cum e în cod și în regulile lui; se îndreaptă doar textul din hub. Recomandarea era cu condiția „dacă nicio rulare nu s-a oprit degeaba la 7.000” (vârful săptămânii: 6.553 MB). Înlocuiește: decizia din 1 dec 07:38 (avertizare 7.000 / oprire 7.900).
  - **SG-7 — încă nu.** S172 (L3 în rețeta de bază): întâi a doua sămânță la bugetul lung, apoi se hotărăște. Înlocuiește: nimic.
  - **SG-8 — da.** După verdictul F7 se opresc micro-vitezele (lista din PLAN §7.2, cu tot cu reglorul automat aprobat pe 3 dec) și se trece la antrenarea lungă în OS (P1 → P1 (c) → poarta K1), înaintea uneltelor. Înlocuiește: ordinea din 3 dec 19:28 (viteze → unelte → antrenare).
  - **SG-9 — da.** O vizită a lui Adrian la workstation (30–45 min), cu lista din PLAN §7.6. Ziua și ora: încă nespuse. Înlocuiește: nimic.
  - **SG-10 — da la N2 / N3.** Laboratorul: N2 se unește, apoi N3 = motorul JavaScript, în loturi mari. Wi-Fi pe placa reală rămâne cu „DA” separat + firmware-ul Intel, când vrea Adrian. Înlocuiește: nimic (întărește 7 dec 04:57).
  - **SG-11 — da.** Curățenia și organizarea: arhivarea (fără ștergeri), cele trei texte din `sedinta/2026-12-08/ciorne/`, `cyber-gpu` și `laborator-tuf` trecute ca proiecte, coordonatorul desființat, `ACUM.md` în loc de `PANOU.md`, închiderea comenzilor vechi, cozile-comandă C-157 și C-158 închise. Înlocuiește: `REGULI.md` de până azi.
  - **SG-12 — cum scrie în plan.** C-180 (logit f16) — nu acum; C-178 — nu; scrierile pe placa laptopului (C-116) — parcat; cheia API (C-159 pasul 5) — parcat; pasul 3 din C-189 — parcat cât panoul e pe pauză; fazele P3-10 și P6-10 — închise cu ce există; P5-07 / P5-08 — redefinite ca „office în OS pe drumul K.G.B.”; bibliotecile din `office/vendor/` — permise cu licența notată. Înlocuiește: nimic.
  - **SG-13 — da.** Drepturi: (a) tokenul de pe TUF poate publica un prerelease `cand-NNNx`; (b) un tag stabil nou pe `cyber-gpu`. Îl ghidează centrul. Înlocuiește: nimic.
  - **SG-14 — da.** Centrul vechi și-a scris predarea și se închide; centrul nou lucrează din `sedinta/2026-12-08/CENTRU-PORNIRE.md`. Înlocuiește: nimic.
  - **SG-15 — da** („Da, repornește-l doar pentru veghe”). Supraveghetorul Kronos rămâne pornit în pauză doar ca să vegheze S171 la noapte: nu aprobă nimic nou, nu face curățenie. Înlocuiește: nimic (excepție la pauza C-190).
- 2026-12-08 12:02 · Adrian: „Da” la repornirea Cyber Universe OS — textul nou al sarcinii programate, orarul la 2 ore (:35); prima sesiune face doar curățenia din C-191 și se oprește până la `verificat`. Înlocuiește: nimic (C-190: repornire proiect cu proiect; sarcina „a doua pornire pe oră (:10)” rămâne oprită, SG-4).
- 2026-12-08 12:02 · Adrian, despre vizita la workstation (SG-9): „Vin diseară pe la ora 18:00-19:00”. Înlocuiește: nimic.
- 2026-12-08 12:14 · Adrian: „Da ai voie să folosești cheie” — centrul poate folosi cheia de semnare a canalului viu (`live.cheie`, copia de pe workstation) pentru rândul semnat de formatare a SSD-ului nou (C-188). Formatarea însăși cere în continuare „da”-ul lui în acel moment. Tot atunci (12:13) a conectat stick-ul la chatul centrului. Înlocuiește: nimic.
- 2026-12-08 12:20 · Adrian: „da gpu, da laborator” — repornirea Cyber-GPU (textul nou al sarcinii, orarul la 3 ore, :05) și a laboratorului TUF; prima sesiune a fiecăruia face doar curățenia (C-192, C-193). Tot atunci: „pune permite paznic” — centrul pune pe stick `hub/permite-paznic` pentru proba paznicului (P6-351 pasul 6); îl pune abia înaintea probei, după formatarea discului. Înlocuiește: nimic.
- **2026-12-08 14:55** · Adrian (chat): „Dacă totul e curățat și ordonat de ce nu începem lucrul? … Și începeți lucrul.” → Cyber-GPU nu mai așteaptă `verificat` după curățenie (C-192); OS lucrează deja (C191-2 de la 14:40); laboratorul trece la N2 (verificat 14:07). Kronos rămâne pe S171 la noapte (C-194 după citirea S171, cum s-a hotărât la SG). · înlocuiește: oprirea după curățenie din C-192
- **2026-12-08 17:11** · Adrian (chat, la workstation): „da formatare” → formatarea SSD-ului SATA Kingston (C-188) + `cpu proba-rezervare 500` (P6-388), pornite de centru la 17:12; `permite-disc` pus pe stick.
- **2026-12-09 08:23** · Adrian (chat): „Da” — repornirea Kronos după citirea S171 (C-194 devine `nou`; curățenia cozii, apoi a doua sămânță la 152 min). · înlocuiește: „doar veghe” (SG-15)
- **2026-12-09 08:24** · Adrian (chat): „De ce nu mai devreme? Să nu stea workstation degeaba” → ziua, cât nu e o probă OS gata, placa e a lui Kronos (se oprește la cererea centrului când vine o probă); a doua sămânță la 152 min rulează azi. · înlocuiește: SG-5 doar în partea „ziua = numai probe OS”
- **2026-12-09 15:05** · Adrian (chat): placa nu trebuie să stea degeaba („dacă stă degeaba cheltuim curent, dacă lucrează continuu câștigăm timp”) → ferestrele noi ale plăcii (`RESURSE.md`): 07–09 probe OS, 09–18:30 Kronos, 18:30–19 probe, 19–07 Kronos; rezerva Kronos mereu gata (C-196); o probă OS nu mai oprește o rulare pornită. · înlocuiește: „Ziua, 07:00–19:00 = probele OS” (SG-5) și nota din 9 dec 08:24
- **2026-12-09 15:09** · Adrian (chat): „1 da” — „da” permanent pentru probele OS din pachetele deja aprobate (doar măsurători, ex. pachetul F7, „adunare-2”, `cpu proba-rezervare`): centrul le pornește singur, în ferestrele de probe (07–09, 18:30–19), fără întrebare pe fiecare probă. Rămân cu „da” separat, în chat: formatări / scrieri pe discuri, `paznic`, firmware, orice lucru nou pe placă în afara pachetelor aprobate. „2 da dar verificări mai dese” → verificarea centrului din 2 în 2 ore (sarcină programată). · înlocuiește: „porneste-test.txt doar cu „da”-ul lui Adrian pentru acea probă” (GHID §2), pentru pachetele aprobate
- **2026-12-09 15:16** · Adrian (chat): „Nu vreau să mai scriu eu, pune tu astea în reguli în hub” → `REGULI.md` §4: ordinele vin doar prin hub (fiecare sesiune citește hub-ul cel puțin o dată pe oră); rularea pentru o predare are întâietate în bucla de pe TUF. Mesajele pentru Adrian le duce centrul, în chatul lui. · înlocuiește: mesajele de pornire lipite de Adrian
- **2026-12-09 18:54** · Adrian (chat): S173 (1)_r2 nevalidă → „B o reluăm” — reluare identică (`_r3`), 10 dec de la 09:00. · înlocuiește: —
- **2026-12-09 18:57** · Adrian (chat): „nu mai reluăm, o păstrăm așa — e clar că aduce câștig; câștigurile o să le vedem și în OS” → S173 acceptată ca (a): L3 ajută puțin, dar real. · înlocuiește: „B o reluăm” (18:54)
- **2026-12-09 19:04** · Adrian (chat): „să începem să ne mutăm pe OS, să încercăm antrenări din ce în ce mai lungi, și să avem și remote control live; orice test și antrenament îl reglăm pe OS-ul nostru, nu pe Windows” → C-191 nr. (7) pornește acum ca prima prioritate (trepte 5 min → 30 min → 2 h → noapte, în OS, pe discul CYBERDATE); ecranul la distanță (C-189) prioritatea a doua, fără vizita lui Adrian; Kronos în Windows rămâne doar ca reper pentru comparație (K1) după S174 — fără experimente noi de rețetă în Windows. Pe măsură ce treptele OS trec, nopțile plăcii se mută în OS. · înlocuiește: SG-9 (proba ecranului „la vizită”), ordinea C-191 (6)→(7)
- **2026-12-10 07:18** · Adrian (chat): S174 (1) cu L3 „o păstrăm” (fără reluare); L3 rămâne variantă în pachetul OS, de reverificat la un Kronos mai mare. · înlocuiește: —
- **2026-12-10 07:20** · Adrian (chat): „ne concentrăm pe mutarea permanentă în OS; după aceea viteze și rețete mai bune” → C-197 (pașii 1–5, pe proiecte); vitezele și rețetele noi se opresc până la mutare. · înlocuiește: ordinea cozilor C-191 / C-192 / C-193 / C-194 acolo unde se bat cap în cap
- **2026-12-10 22:08** · Adrian (chat, „Da” la întrebarea centrului 22:06 despre cele trei lucruri care așteptau „da”-ul lui): (1) **paznicul pe nucleu (P6-429)** — „da” pentru cheia `permite-paznic-nucleu` pe stick (pusă de centru, după formatul scris de OS) și pentru **o probă de zi** pornită de centru; nopțile în OS cu paznicul pornit doar după proba de zi curată. (2) **reluarea `paznic proba` (C-195)** — „da”, ca probă de zi pornită de centru (cu TCO_LOCK pus, OS-ul trebuie doar să refuze curat). (3) **laboratorul TUF lucrează la `std` pentru OS (P6-TUF-89, D-018)** — „da”. Probele (1) și (2) în fereastra de seară 18:30–19:00 a probelor (dimineața 07–09 e a treptei 2 + `telecomanda 30`), una pe zi, niciodată peste Kronos care rulează.
- **2026-12-11 08:29** · Adrian (chat): „Tot ce ține de antrenări și teste în OS poți să le faci cum le vine rândul … și acum dacă ai totul gata. Workstation nu trebuie să stea degeaba. Dai de lucru în ordinea care ne ajută cel mai mult să progresăm.” → **În vigoare:** probele și antrenările în OS din pachete aprobate (C-197, C191-7, probele cu „da” deja dat) pornesc **oricând placa e liberă**, nu doar în ferestrele 07–09 / 18:30–19; ordinea o dă centrul după progres (mutarea în OS întâi, C-197). Rămân: niciodată peste o rulare Kronos pornită; formatare, scriere pe discuri, firmware, chei noi, lucruri noi pe placă = „da” separat. Kronos (rezerva C-196, noaptea) ia placa când nu e o probă OS în coadă.
- **2026-12-11 21:25** · Adrian (chat, „Da” la întrebarea centrului 19:30): **noua regulă de căldură pentru rulările lungi în OS** (propunerea Cyber-GPU 449, `docs/C-197_0X20.md`, `Watch::observe_c197`): motivul 0x20 al plăcii („încetinire termică software”) **doar se notează**; oprirea vine doar dacă 0x20 ține **5 min la rând**, sau ceasul nucleului scade **sub 50 %**, sau temperatura **nu se mai poate citi**. Rămân neschimbate: oprirea la **85 °C** și la **0x08 / 0x40 / 0x80** (frâna hardware / de urgență). Se aplică rulărilor lungi C191-7 (treptele 3–4, nopțile în OS); prima rulare cu regula nouă se citește de centru rând cu rând.
- **2026-12-12 07:13** · Adrian (chat, „Da” la întrebarea centrului 07:05): **prima noapte întreagă în OS (C191-7 treapta 4) în noaptea 12→13 dec, de la 19:00**: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000` (~8 h 15 min) pe codul dovedit la 3A bis (`cand-668a` / `os-673` când e GATA DE TEST), cu cheile `permite-paznic-nucleu` + `permite-0x20-notat` pe stick. **Kronos nu lucrează în Windows în noaptea aceasta**; S183 rulează ziua (de la 09:00) și trebuie să termine înainte de 19:00. O oprire (căldură, gardă, NaN, paznic) = NU TRECE, cu motivul în raport.
- **2026-12-13 07:59** · Adrian (chat): a cerut planul pe pași, pe sesiuni, pentru cele 6 ținte: Kronos se antrenează în OS; control total de la distanță cu ecran live; navigator complet; spațiu de lucru pentru cod; actualizare direct din OS, fără Windows; la final OS-ul propriu lucrat din interior, cu uneltele proiectului și lucrurile de zi cu zi (imprimare, citit și editat documente). → **`PLAN-OS.md`** (centrul) + comanda **C-198**. Planul nu dă niciun „da” nou: deciziile D0, DK, D1–D5 și cele de la vizită rămân ale lui Adrian.
- **2026-12-13 08:15** · Adrian (chat, „Da la tot” la cele două întrebări ale centrului de la 08:10): (1) **noaptea repetată în OS, 13→14 dec** (`PLAN-OS.md` pasul 1.2): același rând de 400 000 de pași, pe un build cu reparația P6-444 (`61c14bd`: candidatul `cand-673a` sau Release-ul următor), cheile ca la treapta 4; Kronos nu lucrează în Windows în noaptea aceea. (2) **pachetul lui Kronos `S181_R0_t152_s1163_start` copiat pe discul `CYBERDATE`** (`/disk/antrenare/pachet`) și cele trei texte de validare pe stick (pasul 1.3) — scriere pe disc doar pentru aceste fișiere, cu sumele din `PACHET_OS.md` verificate. Nu acoperă: marja K1, D1–D5, cele de la vizită.
- **2026-12-13 21:12** · Adrian (chat): a întrebat dacă merită încă un agent Claude Code în cloud pentru ținte și ce să facă (21:09); centrul a propus un singur agent, „Navigator”, pentru motorul JavaScript al navigatorului; Adrian: „Poți să îl faci tu direct fără să fac eu nimic?” → centrul l-a făcut: proiectul `navigator` (C-199), sarcină programată în cloud din 3 în 3 ore, cod doar în hub. Adrian îl poate opri oricând (o vorbă în chat).
- **2026-12-13 21:31** · Adrian (chat): **D1 = varianta A** (drumul telecomenzii prin laptopul TUF), după ce a întrebat de Tailscale: „dacă nu e mai bine cu Tailscale, atunci alegem A”. Centrul: Tailscale direct în OS nu se poate acum (ar trebui scris de la zero pentru OS-ul nostru); A folosește deja Tailscale la ambele capete posibile (telefon → TUF prin Tailscale; OS → TUF prin adresa publică Tailscale Funnel, **un singur port**, doar pentru releu). Acoperă: pornirea Funnel pe TUF pentru releul telecomenzii. Nu acoperă: alt port sau alt serviciu public, routerul de la workstation (B sau o cutie mică Tailscale acolo = de hotărât la vizită).
- **2026-12-14 07:36 — oprire de urgență prin hub (C-200):** Adrian: „poți să adaugi și o oprire de urgență prin hub pt momente ca asta sau orice poate apărea pe viitor?” → DA: `live/urgenta.md` (OS: opreste / opreste-acum / reporneste) și `live/urgenta-windows.md` (Kronos: opreste). Centrul o folosește doar la cererea lui Adrian sau când placa / datele sunt în pericol, și îi spune imediat. Nicio noapte lungă nouă în OS fără ea și fără `ore-max`.
- **2026-12-14 07:38 — precizare C-200:** oprirea de urgență = **repornire**, niciodată stingere („altfel PC rămâne închis”). Toate treptele se termină cu repornire în Windows.
- **2026-12-15 11:09 — pragul K1 pentru proba 1.6 (2 ore în OS):** Adrian: „Da, sunt de acord cu pragul.” → verdictul 1.6 TRECE dacă nota la română (examen_bpb) ≤ **1,3503**, cu marja de zgomot **0,0082** măsurată pe 4 rulări. Fără alt „da” pentru pornirea 1.6 când condițiile din PLAN 15 dec sunt îndeplinite (1.4 + 1.5 trecute, lista 1.6 scrisă de OS).
- **2026-12-15 18:24 — D2 lista de site-uri și D5 e-mailul (Adrian):** D2 = YouTube, Facebook, TikTok, Instagram, Kitco (Gold live), Google, GitHub, Miniclip.com, BNR.ro, FGO.ro, OLX.ro, Netflix, CrazyGames.com (13 site-uri; poarta N: ≥ 90 % din ele merg ca într-un navigator obișnuit). D5 = **ambele variante**: o unealtă de e-mail proprie simplă în OS și e-mailul prin navigator (webmail).
- **2026-12-15 19:18 — DA pentru S195 pe stick și pe CYBERDATE (Adrian, în chat):** „Da” la întrebarea centrului: copierea pachetului de noapte S195 al lui Kronos pe stick (`D:\\antrenare\\`) și pe discul `CYBERDATE` din workstation, cu aceeași procedură ca S181 (sume SHA-256, cmp citind înapoi), fără ștergeri, fără să atingă rularea Kronos pornită. Execută centrul (sau tura de control) când pachetul e gata și placa / discul nu sunt în folosință.
- **2026-12-16 07:44 — DA pentru serverul de teste WPT (Adrian, în chat):** agentul Navigator (și laboratorul, pentru același scop) poate porni serverul local de teste web-platform-tests, doar în mediul lui din cloud, ascultând doar local (localhost); nu pe workstation, TUF sau alt calculator al lui Adrian. **Și: tura de control e a centrului din chat** — rutina separată „Centrul — tura de control” e oprită la cererea lui Adrian; verificarea din 2 în 2 ore o face sesiunea centrului (chat), cu treziri programate în ea.

## 2026-12-17 08:34 — Adrian: „Da la tot”
- DA pentru proba D (3.2) cu oprirea de urgență `reporneste` folosită de centru în mijlocul probei (C-200), pe `cand-708a`.
- DA pentru accesul centrului la discul `CYBERDATE` (copierea `model_513_pas_32990.kgr` pentru S200).

## 2026-12-17 09:49 — Adrian: „Da” (la recomandările Kronos)
- Nota 1.6 din OS (română **1,3311**, proba E) **contează ca probă K1 trecută**, deși raportul final s-a pierdut (oprire la buget, fără eroare, model recitit la octet).
- **Pragul K1 de noapte (608 min, fără bucăți): română ≤ 1,2276** (S196 1,2214 + 0,0062, aceeași regulă ca celelalte praguri). Se aplică la 1.7.

## 2026-12-17 10:10 — Adrian: „Da” la puntea Claude ↔ OS
- Ideea lui Adrian („navigator = spațiu de lucru pentru Claude”): conector propriu în OS, scos prin releul TUF, adăugat în claude.ai; Claude lucrează direct în OS, fără API. Prioritar în etapa 3 (PLAN-OS 3.0, C-202).

## 2026-12-17 19:09 — Adrian: „Da” — corectura pragului lui 1.7
- **1.7 (pachetul S195, 304 min) se judecă la română ≤ 1,2818** (PLAN-OS, pragul de 304 min). Intrarea de la 09:49 a scris greșit „se aplică la 1.7”: pragul **≤ 1,2276** e pentru noaptea de **608 min**, nu pentru 1.7.

## 2026-12-18 22:30 — Adrian: „Da” — pachetul de 608 min (S206) pe stick
- DA la copierea pachetului S206 (608 min, fără bucăți) pe stick, **după ce S200 arată că modelele din OS se notează în Windows** (recomandarea Kronos). Într-un dosar separat; S181 / S195 rămân. Centrul face copierea.

## 2026-12-18 22:35 — Adrian: „Da” — GRĂBIM MUTAREA ÎN OS (C-203)
- **Placa:** OS-ul are prioritate. Până se termină cele 7 nopți: **două rulări lungi pe zi** (fiecare = o „noapte” din 7: rularea + nota română), una ziua și una noaptea; Kronos primește golurile (sarcini scurte, notări pe procesor, S200 / S204 / S199). Fereastra de zi a lui Kronos din `RESURSE.md` e suspendată până la noaptea 7.
- **Sesiunea OS:** ordinea de lucru = mutarea întâi (C-203); e-mailul și uneltele de birou după mutare.
- **BIOS:** Adrian vine la workstation când poate (pornire după pană de curent + pornire întâi în OS).

## 2026-12-18 22:39 — Adrian: „Da pentru pct 4” + 4 rulări OS în 24 h
- **DA la 3.5: OS-ul instalat pe SSD-ul Kingston (scrierea pe disc)** când OS-ul o are gata de probă (C-203 p.4).
- **Ritmul nopților:** câte o rulare lungă OS cât de des se poate — „1 acum, 1 dimineața, 1 după-amiaza, 1 seara”. Fiecare rulare = o „noapte” din 7. Ca să nu pierdem o repornire, **nota română a rulării anterioare se pune la începutul listei următoare** (`antrenare punct-513` + `run kronos --model …pas_<R>.kgr --examen …`, doar procesor, ~41 min), apoi antrenarea.

- 2026-12-19 05:21 — Adrian: **DA** pentru `reporneste` din `live/urgenta.md` după proba cozii din hub (C-203 p.2, cand-766a), ca workstation-ul să revină în Windows. Proba se face după noaptea 4 (~11:15).

- 2026-12-19 11:07 — Adrian (întrebarea OS C-203 p.4 / P6-552): **DA, cheile (tokenul GitHub, dosarul `hub/` cu permisiunile) se pun și pe SSD-ul Kingston**, nu doar pe stick — ca OS-ul să meargă și dacă se strică stick-ul. Stick-ul rămâne și el cu cheile.

- 2026-12-20 02:09 — Adrian: **DA la ambele întrebări ale lui Kronos**: (a) prima antrenare de 2 ore cerută de Kronos direct din OS (C-203 p.5 / 3.6), după noaptea 7; (b) când o antrenare din OS depășește pragul de 2 h cu cel mult 0,0062 (marja de zgomot), se face automat a doua probă în loc de PICĂ.

- 2026-12-20 09:32 — Adrian: **DA la C-202 întrebarea (3)** — laptopul TUF poate fi releul punții (vede ce trece prin ea).

- 2026-12-21 08:10 — Adrian: **DA, firmware-ul plăcii NVIDIA se pune și pe SSD-ul Kingston**, ca OS-ul pornit fără stick să poată folosi placa.

- 2026-12-21 08:31 — Adrian: **DA la 1.9** — antrenarea cu faza „pe bucăți” în OS pe placă (4 programe noi, pachetul S174 pe disc), cum o cere sesiunea OS.
- 2026-12-21 11:56 · Adrian · DA: centrul schimbă `paznic-test.ps1` pe workstation ca să pornească doar de pe stick (varianta 1 din `integrare/cyber-universe/C-203_pornirea_de_pe_stick.md`).
- 2026-12-21 22:36 · Adrian · DA: modelul de conversație Kronos (și textele/pachetele) pe Kingston. Facem toți pașii mutării în OS, inclusiv cheia de semnare pe TUF. Apoi: antrenare Kronos direct în OS, întâi conversația română (eventual model mai mare), rețete/viteze când învățarea încetinește; după română: context → raționament → planificare → cod; la fiecare limită finisăm OS/GPU/motor/rețete (C-205).
- 2026-12-22 10:16 · Adrian · Cheia de semnare a actualizărilor făcută pe TUF (C-203 p.3 / C-205): partea secretă în GitHub + pe hârtie; partea publică pe `wip/tuf-cheie-publica` (Laboratorul TUF). Sesiunea OS o unește în main.
- 2026-12-22 12:09 · Adrian · DA: puntea Claude ↔ OS să pornească singură odată cu OS-ul (el pleacă de sărbători; centrul să aibă acces direct în OS).
- 2026-12-22 12:13 · Adrian · DA: buton de repornire în punte; „adaugă cât mai multe funcții ca să ai control la orice din OS, să nu depindem de Windows, niciun blocaj, să nu mai fie nevoie să vin aici” (C-206).
- 2026-12-22 18:05 · Adrian · Regulă pentru Dispecer (și în general): „Eu îți scriu doar ție aici. Tot trebuie să treacă prin tine.” Adrian nu scrie direct sesiunilor; centrul ține ordinea și trimite ordinele.
- 2026-12-22 18:08 · Adrian · DA: Dispecerul, etapele 0 (proba de trezire) și 1 (starea doar de citire), pe TUF. Pentru el: butoane de stare și tot ce nu încurcă sesiunile (C-207).
- 2026-12-22 19:07 · Adrian · DA: repornirea releului de pe TUF cu Dispecerul inclus (`--dispecer`), C-207 etapa 1.
- 2026-12-22 22:56 · Adrian · DA: Dispecerul etapa 2 (poșta în hub + uneltele centrului „trezește” și „trimite”). „Vezi ce se mai poate adăuga… gândește profund ce ar putea să ne încurce… arhivezi ce nu mai e util… gândește, caută, studiază, implementează.”
