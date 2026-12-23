# Deciziile lui Adrian (valabile pentru toate proiectele)

Istoria până la 8 dec 2026 (toate deciziile din 19 oct – 8 dec, întregi): `arhiva/2026-12-08/DECIZII.md`.
Aici stă doar ce a hotărât Adrian. Sus: ce e în vigoare acum. Dedesubt: deciziile noi, cea mai nouă jos, fiecare cu „înlocuiește: …”. Când o decizie schimbă o regulă, centrul schimbă în aceeași zi rândul de sus. Deciziile interne ale unui proiect rămân în repo-ul lui.

## În vigoare acum
Adus la zi: **22 dec 2026** (curățenia centrului; înainte: 8 dec). Data din paranteză e decizia de origine, de găsit în arhivă; fiecare rând a fost comparat cu ea.

- 2026-11-18 17:48 — **ciclu-test activat** (Adrian: „Da chei”), în vigoare: ciclul automat de probe pe placă (lista de pe stick, cheia `hub/permite-test-placa`) merge fără Adrian de față. Repus aici pe 10 dec 2026 08:00 cu „Da”-ul lui Adrian (07:59): curățenia din 8 dec îl mutase doar în arhivă, iar OS-ul îl caută în acest fișier (`shell/ciclu.rs`) — proba F7 de la 07:14 a fost refuzată din cauza asta.

**Principii**
1. Totul de la zero, cel puțin 90 % propriu, modular, rapid pe hardware slab, în pași reversibili; niciun proiect nu modifică repo-ul altuia (principiile permanente).
2. Kronos e un AI propriu, fără alt AI ca nucleu, profesor sau evaluator (22 oct 01:42). Claude stă lângă Kronos, nu în el (25 nov 09:55).
3. Ordinea mare: **mutarea permanentă în OS întâi** (10 dec, C-197; 18 dec, C-203). După mutare **Kronos crește în OS**: conversația română, eventual model mai mare, apoi context → raționament → planificare → cod; rețetele și vitezele când învățarea încetinește (21 dec, C-205).
4. „Versiunea 1” = hardware-ul de azi dus la maxim (23 nov 08:20). **Deocamdată fără upgrade de hardware** (22 dec 23:17): cu cât scoatem mai mult din hardware-ul de azi, cu atât proiectul e mai valoros. Înlocuiește: „decizia la jumătatea lui decembrie, cumpărarea pe 10–15 ian 2027” (23 nov 20:45).

**Cine hotărăște**
5. Centrul aprobă singur ce se potrivește direcției (26 oct 17:45). Rămân la Adrian lucrurile din lista „da separat”, `REGULI.md` §7.
6. Nucleul `kronos/` se schimbă doar dacă schimbarea aduce avantaj nucleului însuși (6 nov 17:59). Examenul de română decide antrenările, alături de `examen_bpb`, care rămâne neschimbat (7 nov 17:45). Granițele supraveghetorului Kronos: `REGULI_CASCADA.md` (19 oct).

**Placa și mașinile** (textul întreg: `RESURSE.md`)
7. Pe placa reală a workstation-ului rulează doar Cyber Universe (1 nov 12:00). Fără mașină virtuală pe workstation (4 nov 23:10).
8. Doar centrul pune versiunea pe stick și pornește proba; cheile de pe stick și butonul STOP sunt ale lui Adrian (18 nov 17:48, 21 nov 08:01).
9. **Placa nu stă degeaba** (9 dec). OS-ul are întâietate la placă până la capătul mutării (18 dec); când nu e o probă OS gata, placa e a lui Kronos. Antrenările și probele din OS, la rând, au „da” permanent în pachetele aprobate (9 dec 15:09, 11 dec 08:29).
10. Un singur lucru nou pe Release și pe probă, pentru tot ce schimbă drumul implicit (D-013 din OS, 22 oct; păstrat pe 21 nov). Pentru măsurători se poate un pachet: martorul + cel mult 2 variante cât defectul E10 nu e reparat, apoi + cel mult 4, cu condițiile H3 din 24 nov (SG-2, 8 dec).
11. Probele pe placă merg pe candidatul rapid de pe TUF; un record sau un implicit nou se declară doar pe Release-ul oficial (SG-3, 8 dec).
12. Regula „trei surse” înaintea fiecărui pas nou pe placă (11 nov 14:41). Predicția se scrie înaintea probei; simulatorul e unealtă de ajutor, nu judecător (24 nov 18:29).
13. Memoria plăcii: în OS, arena fără plafon fix, cu rezervă de cel puțin 256 MiB (25 nov 11:55). La Kronos, în Windows, oprire la 7.000 MB, cum e în cod (SG-6 (a), 8 dec).
14. Temperatura: în OS paza 80 / 85 / 70 °C rămâne pornită (27 nov); viteza maximă continuă doar cu ceasul termic pornit (30 nov 14:39). La Kronos, paznicul la 83 °C.
15. Workstation-ul trece pe OS-ul nostru permanent (5 dec, C-179). Oprirea de urgență = **repornire**, niciodată stingere (14 dec, C-200). Pe SSD-ul Kingston ajung doar versiuni trecute pe stick; OS-ul se actualizează singur doar cu versiuni semnate cu cheia lui Adrian (22 dec).
16. Laptopul TUF e mașina de lucru a laboratorului (3 dec 22:09). Laboratorul lucrează pe ramuri; sesiunea OS verifică și unește (5 dec 07:53). Laboratorul nu atinge placa workstation-ului (`sedinta/2026-12-08/PLAN.md` §2, SG-11).

**Legea și siguranța**
17. OS de la zero: doar documentație publică și comportament observat; codul open-source se citește pentru idei, nu se copiază (20 oct 19:40). Limita legală rămâne și când Adrian spune „aprob tot” (5 dec 07:53, punctul 3).
18. Firmware-ul NVIDIA 570.144 stă doar pe stick și pe SSD-ul Kingston (21 dec), niciodată în repo sau în hub, și nu se desface (26 oct). Firmware-ul Intel pentru Wi-Fi îl descarcă Adrian (7 dec 04:53).
19. Licența: cod proprietar după `0bf1303` (OS) și `8313973` (GPU), MIT înainte; de verificat cu un avocat înainte de investitori (28 oct 14:30).
20. Cheile, tokenurile, parolele și adresele releului nu ajung niciodată în repo sau în hub; `push --force` e interzis (23 oct). Cheile de pe stick stau și pe Kingston (19 dec).

**Lucrul**
21. O singură sesiune pe proiect, cu semnul `in-lucru` (21 nov 08:01). Orarul (23 dec): OS din oră în oră, Cyber-GPU la 2 ore, Navigator la 3 ore, Examene la 2 ore, Suita → OS la 4 ore, Kronos neschimbat; dacă bancul de pe TUF face coadă, OS revine la 2 ore.
22. **Adrian scrie doar centrului; ordinele către sesiuni merg doar prin centru și prin hub** (9 dec 15:16; 22 dec 18:05). Mesajele către Adrian: doar între 07:00 și 23:00 (30 nov), doar la câștig, problemă sau întrebare.
23. „Fără raft”: aplicații proprii, de la zero (5 dec 07:57). Bibliotecile din `office/vendor/` sunt permise cu licența notată (SG-12, 8 dec).
24. Suita office nu se dirijează prin hub (20 oct 19:50) și nu se vinde încă (3 nov 13:39). Din COS și K.G.B. intră în OS doar ce e curat; nimic din Suran (5 dec 20:49).
25. Prezentările nu se actualizează acum (5 dec 07:53, punctul 7).
26. **Puntea Claude ↔ OS** prin releul de pe TUF (17, 20 dec, C-202); pornește singură și dă control întreg de la distanță (22 dec, C-206). **Dispecerul:** etapele 0–2 aprobate (22 dec, C-207, C-208); etapele 3–5 nu.
27. Pragurile se scriu înaintea rulării și nu se schimbă după cifre. La cel mult 0,0062 peste prag: a doua probă, nu „picat” (20 dec). Ce se repetă a treia oară devine buton sau șablon (22 dec).

**Parcate:** tokenizerul românesc la 1 miliard de parametri și Kronos pe telefon (cu amintire în `AMINTIRI.md`); „2 din 4” (6 dec 10:11); Kronos-Cod; mai multe nuclee și antrenarea pe procesor (13 nov).

## Decizii noi (de la 19 dec 2026; cea mai nouă jos)
Istoria 8–18 dec (întreagă, cu răspunsurile ședinței SG-1 … SG-15): `arhiva/2026-12-22/DECIZII.md`.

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
- 2026-12-22 23:17 · Adrian · Deocamdată fără upgrade de hardware: „vreau să văd cât putem stoarce din hardware-ul ăsta; cu cât scoatem mai mult fără upgrade, cu atât devine mai valoros proiectul”. Înlocuiește: decizia de cumpărare pe 10–15 ian 2027 (23 nov 20:45). Trecut în „În vigoare acum”, principiul 4.
- 2026-12-22 23:19 · Adrian · DA („Da pornește”): pachetul de lucru în paralel — e-mailul și suita office în OS reluate, Cyber-GPU mai des, o sesiune nouă pentru examenele și datele etapelor următoare (doar surse publice, nimic scris de alt AI), și trei studii ale centrului pe Fable: siguranța releului și a punții, harta de creștere a lui Kronos, maximul din placa de azi.
- 2026-12-22 23:23 · Adrian · Adrian (23:23, „Da”): aprobă crearea sarcinii programate a agentului `examene` (cloud, din 4 în 4 ore). Creată 23:23; prima pornire 23 dec 00:23.
- 2026-12-22 23:26 · Adrian · Adrian (23:25): sesiunile programate rămân pe Opus; Fable doar la ce e mai greu și la centru, cât avem plan mai mult. Sarcina `examene` mutată pe Opus.
- 2026-12-22 23:30 · Adrian · Adrian (23:28): centrul își face de pe acum unealta cu care să lucreze pe Opus aproape ca pe Fable, cu economie. Făcut: `centru/JUDECATA.md`, butonul `centru/unelte/control`, `centru/PENTRU_FABLE.md`.
- 2026-12-22 23:46 · Adrian · Adrian (23:46): „Deocamdată stăm pe gratuit” — cele patru depozite (hub, Kronos, OS, Cyber-GPU) rămân publice. Urmarea: regula 20 se ține strict (nicio cheie, parolă, adresă de releu); amănuntele studiului de siguranță nu se scriu în hub.
- 2026-12-23 00:23 · Adrian · Adrian (00:23): „Da aprob” — repornirea releului de pe TUF cu etapa 2 a Dispecerului (C-208), acum.
- 2026-12-23 00:27 · Adrian · Adrian (00:27): „Da îți dau voie chiar și dacă este nevoie și mai mult de 6” — centrul poate porni pe loc o sesiune programată din cloud (OS, Cyber-GPU, Navigator, Examene, supraveghetorul Kronos) când un mesaj nu poate aștepta ora ei; în mod obișnuit cel mult 6 pe zi, mai mult la nevoie.
- 2026-12-23 00:35 · Adrian · Adrian (00:35), cele 7 cereri „aștept da”: **(1) DA** — `instaleaza-os scrie` duce pe Kingston și `punte.cheie` + `telecomanda.releu`. **(2) DA** — sesiunea OS rulează PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate (P6-570). **(3) DA** — cheia `hub/permite-punte-lista` pe stick (o pune centrul). **(4) „da, mai târziu”** — `permite-windows-o-data` + `CyberInapoi`: după vizita la BIOS, nu acum. **(5) NU** — fără ștergerea automată a modelelor vechi (`permite-rotire`); „o să facem un SSD de 2 TB pentru arhive, când avem bani și nevoie mai mare”. **(6) DA** — tokenul de GitHub pe stick, făcut de Adrian la vizită, cu drepturi minime (centrul îi dă pașii; tokenul nu trece prin chat sau hub). **(7) NU deocamdată** — cheile de acces și intrarea cu alt cont în navigator, „decât dacă avem alt motiv mai întemeiat”.
- 2026-12-23 07:56 · Adrian · Adrian (07:56), despre ideea lui „Data Pool”: „Nu trebuie să înlocuiască ceva la Kronos, Kronos să poată funcționa și fără. Ideea vine ca un ajutor pentru el. Nu îi dă variantele absolute, doar i le dă pe cele mai relevante — așa caută mai puțin și în cele mai relevante se amestecă și contextul.” (Regulile, pe larg: `studiu/2026-12-23_data-pool/README.md`.)
- 2026-12-23 08:08 · Adrian · Adrian (08:06, „Da”): pornesc cele șase — OS din oră în oră; Navigator la 3 ore și Examene la 2 ore; sesiune nouă în cloud pentru suita office → OS; editorul pentru cod la Laborator după Dispecer; pașii următori la „Data Pool” (făcuți de centru, după regulile lui de la 07:56); restanțele centrului pe Fable (siguranța releului, harta de creștere, răspuns la ideile vechi).
- 2026-12-23 08:13 · Adrian · Adrian (08:11, „Da aprob”): crearea sarcinii programate „Suita office → OS” (cloud, din 4 în 4 ore, Opus). Creată 08:12.
- 2026-12-23 09:03 · Adrian · Adrian (09:02) — DIRECȚIA: întâi completăm toate uneltele sistemului nostru, „să nu mai depindem de nimeni”; apoi căutăm soluții pentru viteze mai mari de calcul, un Kronos mult mai mare în aceeași placă, RAM și procesor care ajută placa fără s-o încetinească, rețete mai bune, unelte care elimină calcule inutile, șabloane de răspuns alese de Kronos — ca să concurăm cu servere cu Windows de 5–10 ori mai puternice; „asta ar fi drumul să întrecem AI-urile mari la general”. A spus NU țintei „mai bun doar pe sarcinile lui”. Programul: `studiu/2026-12-23_programul-x10/PROGRAM.md`.
- 2026-12-23 09:10 · Adrian · Adrian (09:06) — „Da”: centrul dă ordinele pentru primele trei probe de pârghie, cu praguri scrise dinainte: M-1 (model de ≥ 2 ori mai mare în 8 GB, cu starea de antrenare în RAM), E-1 (săritul peste textul deja învățat), A-1 (rezerva de date, cu Kronos și fără). Comanda C-210; pragurile `studiu/2026-12-23_programul-x10/PROBE-1.md`. Antrenările de conversație rămân primele pe placă.
- 2026-12-23 09:13 · Adrian · Adrian (09:11) — ordinea drumului: probele care au nevoie de un model deja învățat se fac după ce Kronos e „un pic mai mare și deja antrenat”, ca să se vadă diferențele. Centrul a ordonat drumul în `studiu/2026-12-23_programul-x10/PROGRAM.md` §1b: acum mecanica (M-1, G-1) și fotografiile dinainte (A-1); apoi conversația, mărirea din modelul antrenat, linia de bază, viteza pe forma mărită și abia apoi E-1, rezerva de date, rețetele, șabloanele, câte una. E-1 amânată (notă la C-210).
- 2026-12-23 10:40 · Adrian · Adrian (10:40, „Ok 👍” la întrebarea centrului de la 09:13) — MĂRIREA MAI DEVREME: Kronos se mărește la 16 straturi × 768 (de la 98 la ~127 de milioane de parametri), din modelul antrenat, nu de la zero, imediat ce (a) conversația trece examenul EC-1 și (b) proba G-1 arată că mărirea păstrează notele — fără să mai așteptăm limita de învățare. Înlocuiește condiția „doar la o limită de învățare” din C-205 p.3 și C-209 pentru 16 × 768; mai mare de atât cere iar „da”.
- 2026-12-23 10:45 · Adrian · ANULAT (centrul, 23 dec 10:47): centrul a citit greșit mesajul lui Adrian de la 10:44 — „Am dat da” era despre cererile de aprobare din aplicație, nu despre subiectele oficiale de examen și nici despre fișierele `.pyc`. Adrian NU a hotărât nimic la cele două; rămân întrebări deschise. Ce se făcuse (7 fișiere scoase, nota către `examene`) a fost întors la 10:47.
- 2026-12-23 10:48 · Adrian · Adrian (10:48, „Da 👍 la amândouă cum ai recomandat”) — (1) sesiunea Examene poate folosi subiectele și baremele oficiale de Evaluare Națională / Bacalaureat **doar ca examen, nu ca text de antrenare**, iar **textele nu intră în hub** (în hub: programul care le aduce de pe pagina ministerului + lista lor; textele rămân pe workstation). (2) Cele 7 fișiere `.pyc` din `examene/context/program/__pycache__/` se scot din hub (rămân în istoria git). Înlocuiește rândul anulat de la 10:45.
- 2026-12-23 11:33 · Adrian · Adrian (11:33, „Dacă nu ne încurcă, da, scoate”) — scoase din hub și ultimele două fișiere `.pyc` (`laborator-tuf/releu/__pycache__/`, `studiu/2026-11-03_simulare-echipe/__pycache__/`). Verificat înainte: nu încurcă — Python le reface singur la următoarea rulare, releul pornit nu e atins, rămân în istoria git; `.gitignore` le ține de acum afară.
- 2026-12-23 13:55 · Adrian · Adrian (13:54) — „Aprob repornirea de urgență ‼️ Nu am cum să ajung la workstation”: urgența 12 `reporneste` scrisă în `live/urgenta.md` (OS-ul nu răspunde de la 13:32, după `copiaza` de 392 MB prin punte; diagnosticul Laboratorului: M-4 în `posta/centru.md`).
