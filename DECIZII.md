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
