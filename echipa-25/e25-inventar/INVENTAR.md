# INVENTARUL PROIECTULUI — 28 dec 2026 (sesiunea `e25-inventar`, pentru centru)

Scris o singură dată, din fișierele hub-ului, cu calea lângă fiecare cifră. **Nimic rulat de mine, nimic măsurat de mine:** doar citire. Cuvintele MĂSURAT / SOCOTIT / DEDUS / SIMULARE sunt cele din fișierul-sursă. Unde n-am găsit dovada scriu „fără dovadă găsită”. Ce n-am apucat să citesc e la sfârșit („Ce n-am citit”).

---

## (a) CE AVEM

### a.1 Unelte
| Ale cui | Ce | Unde e scris |
|---|---|---|
| **Centrul** | 16 unelte în `centru/unelte/` (`am_treaba.py`, `arhiveaza`, `candidat`, `coada`, `control`, `fisa.py`, `nota`, `posta`, `proba-gata`, `proba-note`, `proba-pregateste`, `ritm.py`, `sablon.py`, `stare`, `tura`, `verifica-stick`) + șabloane | `centru/unelte/`, `centru/unelte/CITESTE-unelte-noi.md`, `centru/SABLOANE.md` |
| Centrul (noi, de la Echipa 25) | uneltele și șabloanele predate azi de `e25-unelte-centru` (5 pași, GATA 19:24) | `stare/e25-unelte-centru.md`, `echipa-25/e25-unelte-centru/CITESTE.md` |
| Centrul | Dispecerul (poșta între sesiuni, trezirea), poarta „am treabă”, fișa, două revizii care citesc codul înaintea plăcii | `centru/ANALIZA-2026-12-25.md` §2; `laborator-tuf/dispecer/README.md` |
| **OS** | coada din hub, antrenarea Kronos ca rând al cozii, pachetele Kronos, `instaleaza-os`, actualizarea semnată, puntea, e-mailul cu `email proba`, pierderea pe fereastră (`--pierderi-ferestre`) | `stare/cyber-universe.md`, „Ce oferă proiectul celorlalți” |
| OS | verificarea rândului de listă (`verifica-rand.py`), lista primei nopți de 16 straturi (variantele A și B) | `stare/cyber-universe.md` (P6-657, P6-659: `docs/LISTA-NOPTII.md` în depozitul OS) |
| OS | 42 de aplicații gata, 10 pe jumătate, 13 lipsă; banc de 462 de scenarii (starea din 25 dec) | `centru/ANALIZA-2026-12-25.md` §2 |
| OS | fereastra de chat cu Kronos și înfățișarea nouă a desktopului: pe ramura `wip/P6-660`, **neunite** | `stare/cyber-universe.md` (C-215); capturile `rezultate/2026-12-28-infatisare/` |
| **Motorul (Cyber-GPU)** | lanțul implicit `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`; economiile de memorie; paza erorii de calcul; poarta `model_mare`; mărirea 12 → 16 straturi | `stare/cyber-gpu.md` |
| **Biblioteca** | catalogul, fișele, rețetele, manifestele; unelte proprii: `primire_text`, `dgt_tm`, `curata_wiki_en`, `fraze_noi` | `stare/biblioteca.md`; `centru/PLAN-5-IANUARIE.md` C1; `centru/ANALIZA-2026-12-25.md` §7.6 |
| **Laboratorul TUF** | bancul OS-ului (candidații `cand-NNNx`), paza pe baterie `paza-banc.py`, citirile pe oră `citiri-zi.py`, bucla #97 cu `ci/alege-ramura.sh`, `candidat-ceas.sh`, releul, Dispecerul, editorul de cod | `stare/laborator-tuf.md` (actualizată ultima oară 24 dec 17:50) |
| **Examene** | unealta de biți pe octet `bpo.py` + `compara_bpo.py` (33 de teste) | `stare/examene.md`; `examene/masurare-ro/` |
| **Navigator** | motorul JavaScript `cyber_js`: test262 48.954 / 48.974 = 99,96 % | `stare/navigator.md` |
| **Telecomanda** | protocolul, codorul, pagina, simulatorul, avertizarea (toate SIMULARE în cloud) | `stare/telecomanda.md` |

### a.2 Viteze MĂSURATE pe placă
| Ce | Cifra | Data | Candidatul / versiunea | Raportul |
|---|---|---|---|---|
| **Recordul de viteză** (lot 9 × 512, date sintetice) | **46.016 simboluri / s = 117,6 % din Windows** (100,138 ms pe pas) | 7 dec 16:41 | `os-620` | `placa/record.json`; dovada numită acolo: `rezultate/os-automat/2026-12-07/ciclu-auto-20261207-1641.txt` |
| Reperul Windows + PyTorch | 39.115 simboluri / s | 20 nov | Windows | `placa/record.json`; `rezultate/2026-11-20-workstation-kronos513-windows-viteza/` |
| Martorul pe date reale, lot 6 | 70,334 ms = 43.675 simboluri / s; la 6 × 4: 273,3 ms | fără dovadă găsită (data) | `os-630` | `stare/cyber-gpu.md` (rândul „Lanțul implicit”); raportul: fără dovadă găsită |
| Pasul nopții la 12 × 768 (6 × 4) | 272,5 → 271,95 ms | 26 dec | `cand-857a` | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` |
| 12 × 768, 200 de pași: ca azi / zone comune / + greutățile o dată | 272,754 / 274,969 / **269,257 ms** | 24 dec | `cand-834b` | `rezultate/2026-12-24-workstation-v4/REZULTAT.md` |
| Costul pazei pe două locuri | +0,67 % | 26 dec | `cand-834l` | `stare/cyber-gpu.md` („P624”); `rezultate/2026-12-26-workstation-p624/REZULTAT.md` |
| **16 × 768**, faza pe simboluri | **349,5 ms** (= 8.790 simboluri / s) | 27 dec | `cand-857e` | `rezultate/2026-12-27-workstation-i16/REZULTAT.md` |
| 16 × 768, proba trecerii: pe bucăți / pe simboluri | 114,7 ms / 349,1 ms | 28 dec | `cand-857q` | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` |
| Pași pe noapte la 12 / 16 / 20 / 24 de straturi | ~119.500 / ~93.600 / ~73.600 / ~62.400 — **SOCOTIT, nu măsurat** | 28 dec | — | `studiu/2026-12-28_mai-mare/REZUMAT.md` |

### a.3 Rețeta de învățare în vigoare
- **Rețeta lui Kronos:** rata după ceas, lot 6 × 4, pachetul cu faza pe bucăți și apoi pe simboluri; vocabular 16.384, fereastră 512 — `centru/ANALIZA-2026-12-25.md` §2; `centru/PLAN-5-IANUARIE.md` (A9, „Hotărât de Kronos”).
- **Rândul nopții, așa cum a rulat ultima oară la 16 × 768 (ca probă):** `--rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati` + economiile `--zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit` + paza `--garda-scara --garda-creste 250` + `--mareste-16` — `stare/cyber-universe.md` (cererea PF-4).
- **Linia nouă (16 straturi) e doar ciornă, NU e în vigoare** până pe ~3 ianuarie — `stare/kronos.md`.

### a.4 Modelele de pe disc (stația de lucru)
| Ce | Mărimea | Unde e scris |
|---|---|---|
| Punctul nopții 2: `punct.ck`, pasul 117.064 (terminat, „oprită: buget”) | 12 × 768 | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`; neatins și după PF-4: `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` |
| Copia punctului 88.000 (`deoparte/punct-513-pas88000.ck`) | 1.122 MiB | același raport al nopții 2 |
| Modelul nopții 2: `model_513_pas_117064.kgr` (f32) | 374 MiB (392.361.952 octeți); și pe stick, și în Windows | același raport, adaosurile din 26 și 27 dec |
| Modelul implicit al chatului: `kronos_513_q8_0.kgr` | fără dovadă găsită (mărimea) | `stare/cyber-universe.md` (C-215) |
| `punct-proba.ck` (proba PF-4, pasul 8.000, 16 straturi) | doar probă, nu e model | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` |
| **Model antrenat de 16 straturi** | **nu există încă** (A4 și PF-4 n-au scris niciun model) | `stare/cyber-universe.md` („A5 pe placă”) |

Mărimile: 12 × 768 = **98.032.128** greutăți; 16 × 768 = **126.383.616** — `rezultate/2026-12-27-workstation-i16/REZULTAT.md`; `stare/kronos.md`.

### a.5 Biblioteca în cifre (toate: `biblioteca/GATA-PENTRU-KRONOS.md`, 28 dec 18:36; **lista nu e încă semnată de centru**)
- **15 rânduri „gata”: 132.107.742 de cuvinte** — română 38.171.584, engleză 93.936.158 (SOCOTIT din cifre MĂSURATE pe TUF).
- **Propuse să intre: 130.296.195** — română 38.063.552, engleză 92.232.643.
- Română pe drum: dezbateri UE 9.569.243 (MĂSURAT); DGT-TM 2012 ~3,7 mil. (SOCOTIT); discuțiile Wikipediei RO ~3,9 mil. (SOCOTIT, adus, deoparte); de întrebat: romane ELTeC ≤ 5,2 mil., Curtea de Justiție a UE ~35 mil. (SOCOTIT). Dacă trec toate: ~95 mil. cuvinte românești (SOCOTIT).
- Textul de antrenare de azi: ~590 de milioane de simboluri — `centru/PLAN-5-IANUARIE.md` C3. Linia de 16 straturi cere ~0,63 miliarde de simboluri unice (regulă împrumutată, neprobată la noi) — `studiu/2026-12-28_mai-mare/REZUMAT.md`.
- „Gata” nu înseamnă „aprobat”: ce intră în antrenare hotărăște Adrian — același fișier, primul paragraf.

---

## (b) TERMINATE
| Ce | Când | Dovada |
|---|---|---|
| Noaptea a doua, reluată din 88.000 până la 117.064 (verdictul lui Kronos: „informativă”) | 26 dec | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` |
| Eroarea de calcul de la pasul 90.290: locul găsit, apoi paza care reface doar pasul stricat | 25–26 dec | `rezultate/2026-12-25-workstation-nefinit/`, `…-nefinit-b/`, `rezultate/2026-12-26-workstation-garda/` |
| Economiile de memorie ale motorului, la bit (zonele comune, greutățile o dată, zonele moarte, „triunghiul”) | 24–26 dec | `rezultate/2026-12-24-workstation-v4/`, `2026-12-25-workstation-r3/`, `…-reluare/`, `2026-12-26-workstation-l3/`, `…-r8p/` |
| A1 urcarea pazei la 250 — TRECE | 27 dec | `rezultate/2026-12-27-workstation-gc/REZULTAT.md` |
| A2 ZERO-ACC — TRECE (rămâne de unit `wip/P6-639`) | 27 dec | `rezultate/2026-12-27-workstation-zq/REZULTAT.md`; `centru/PLAN-5-IANUARIE.md` |
| I16: 16 × 768 încape pe placă | 27 dec | `rezultate/2026-12-27-workstation-i16/REZULTAT.md` |
| A3 rândul nopții la 16 × 768, pe bucăți — TRECE | 27 dec | `rezultate/2026-12-27-workstation-a3/REZULTAT.md` |
| A4 oprire și reluare la 16 straturi — TRECE | 28 dec | `rezultate/2026-12-28-workstation-a4/REZULTAT.md` |
| PF-4 trecerea bucăți → simboluri la 16 × 768 — TRECE | 28 dec | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md`; verdictul: `stare/cyber-gpu.md` (539) |
| Modelul nopții 2 pe stick, aceiași octeți | 27 dec | adaosul din `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` |
| Studiul „mai mare” (doar hârtie) | 28 dec | `studiu/2026-12-28_mai-mare/REZUMAT.md` |
| Navigator: test262 la 99,96 %; obiectele motorului micșorate | 28 dec | `stare/navigator.md` |
| Suita → OS: coada 1–6 gata | 28 dec | `stare/suita-os.md` |
| Examene: pașii 1–5, 7, 8 gata și predați | 28 dec | `stare/examene.md` |
| Echipa 25 cu `GATA` sus în stare (16): cercetas, chat-unelte, drum24, masura-adrian, memoria, note, revizie-hub, sim-a, sim-b, sim-c, sim-d, surse-en, surse-ro, surse-ro2, trei-ian, unelte-centru (+ acest inventar, la predare) | 24–28 dec | `stare/e25-*.md`, primul rând |

---

## (c) ÎNCEPUTE, ÎN LUCRU
| Ce | Cine | Ce lipsește | Unde e scris |
|---|---|---|---|
| Linia nouă de 16 straturi (pornirea: 5 ianuarie, cu „da”-ul lui Adrian) | Kronos | pre-înregistrarea e ciornă; B2 / B3 (pachetul, setul pus deoparte) pe ~3–4 ian | `stare/kronos.md`; `centru/PLAN-5-IANUARIE.md` B |
| A5 (notele la 16 straturi) și A6 | OS + centrul | vin cu primul model de 16 straturi și cu pachetul lui Kronos | `centru/PLAN-5-IANUARIE.md` (rândul din 28 dec 19:10) |
| Candidatul cu toate reparațiile pe stick | Laboratorul + centrul | de făcut | același rând |
| „Fără `acc`” la 16 × 768 | Cyber-GPU → OS | nelegată încă în OS; apoi proba | `stare/cyber-gpu.md` (540) |
| Drumul spre 24 de straturi (C-216) | mai multe sesiuni | doar hârtie și SIMULARE până acum | `stare/cyber-gpu.md`; `stare/e25-drum24.md`; `stare/kronos.md` |
| Înfățișarea nouă + chatul cu Kronos în OS | OS | unirea ramurii; categoria „Kronos” în meniu | `stare/cyber-universe.md` |
| Rafturile românești „pe drum” | biblioteca + Laboratorul | sumele, unealta, răspunsuri la întrebările raftului | `stare/biblioteca.md` |
| Măsurarea față de un model românesc public | examene + Kronos | textul și pragul, scrise înaintea rulării | `stare/examene.md`; `stare/kronos.md` |
| Telecomanda T1–T6 | telecomanda → OS, Laboratorul | nu sunt închise; legarea din OS, apoi QEMU | `stare/telecomanda.md` (25 dec) |
| Cererile de probă deschise ale OS-ului (peste 20 de rânduri „CERERE DE PROBĂ”) | centrul | cele mai multe „vin singure” cu prima noapte de 16 straturi; unele cer chei sau vizita lui Adrian | `stare/cyber-universe.md` |
| Reviziile `e25-revizie-os`, `e25-revizie-motor` | rămân până pe 5 ian | — | `centru/PLAN-5-IANUARIE.md` E2 |
| `e25-integrator`, `e25-pachete` | fără `GATA` în stare (ultimele: 25 dec, 27 dec) | de închis de centru | `stare/e25-integrator.md`, `stare/e25-pachete.md` |

---

## (d) PARCATE / PE PAUZĂ — cu ce le trezește
| Ce | Mărimea sau condiția de reluare | Unde e scris |
|---|---|---|
| „Fără `acc`” (4 octeți pe greutate) | singură face 20 de straturi să încapă cu lotul rapid | `studiu/2026-12-28_mai-mare/REZUMAT.md` |
| „Refac în loc să țin” | la 20 de straturi (~8 % mai iute) | același |
| „Adam pe 16 biți” | la mărire; cere probă și „da” separat | același |
| Lotul 12 × 2 | pe o placă de 24 GB | același |
| Starea AdamW în RAM (M-1 / M-2) | 28–32 de straturi pe 8 GB, cu pasul +38 % | același; `rezultate/2026-12-24-workstation-m1/REZULTAT.md` |
| Placa de 24 GB | când avem de câteva ori mai mult text bun; discuția: începutul lui februarie | același; `centru/PLAN-5-IANUARIE.md` „Mai târziu” |
| 20 / 24 de straturi | după trei măsurători pe linia de 16 și dacă textul ajunge | `studiu/2026-12-28_mai-mare/REZUMAT.md` |
| Tokenizerul românesc | la 1 miliard de parametri | `DECIZII.md`, „Parcate” |
| Kronos pe telefon; „2 din 4”; Kronos-Cod; mai multe nuclee | „2 din 4”: când Kronos crește (16 × 768) | `DECIZII.md`, „Parcate”; `centru/COADA-MARE.md` V.10 |
| Puntea p. 1–6, e-mailul din OS, OS-ul pe discul propriu | cheile pe stick / contul / vizita la BIOS (ale lui Adrian) | `centru/COADA-MARE.md` V.1–V.3 |
| Panoul live | îl înlocuiește Telecomanda | `centru/COADA-MARE.md` V.5 |
| Coada Laboratorului L1–L6 (documente, foi, PDF) | după citire și candidați | `centru/COADA-MARE.md` V.8 |
| Rețeta L3; straturile sărite (SIM-E) | variantă de comparat; „după Kronos mărit” | `centru/COADA-MARE.md` V.9, V.11 |
| Memoria numărată (în cod, oprită) | nu se pornește: strică numerele și fabulele | `centru/ANALIZA-2026-12-25.md` §6 |
| Motorul: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106 | fără condiție scrisă găsită | `stare/cyber-gpu.md`, rândul „Parcate” |
| Engleza bibliotecii | amânată, nu anulată (întâi româna) | `biblioteca/GATA-PENTRU-KRONOS.md` §0 |
| Datoriile vechi (COMENZI.md prea mare, SIM-8 / SIM-C / SIM-G3 / SIM-1b, T6) | după A–D din planul de 5 ianuarie | `centru/PLAN-5-IANUARIE.md` E4 |
| Închise, **nu se redeschid** | harta greutății, ieșirea ieftină, stiva / rampa; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | `studiu/2026-12-28_mai-mare/REZUMAT.md`; `stare/cyber-gpu.md` „Închise” |

---

## (e) ERORILE MARI DE PÂNĂ ACUM ȘI CE LE-A PRINS (23–28 dec; o propoziție fiecare)
1. **Eroarea de calcul de la pasul 90.290** a oprit noaptea a doua pe 24 dec; a prins-o oprirea la primul număr stricat, locul l-a găsit proba de diagnostic, iar paza o trece acum singură — `rezultate/2026-12-25-workstation-nefinit/REZULTAT.md`, `rezultate/2026-12-26-workstation-garda/REZULTAT.md`.
2. **Patru probe (DP) n-au rulat deloc** pe 24 dec, fiindcă pachetul de pe disc avea o fază pe care placa n-o știa încă; le-a prins refuzul de dinaintea primului pas, nimic stricat — `rezultate/2026-12-24-workstation-dp/REZULTAT.md`.
3. **Proba M-1 a fost tăiată de ceas** la ultima formă — `rezultate/2026-12-24-workstation-m1/REZULTAT.md`.
4. **Noaptea a doua a ieșit „informativă”, nu „valabilă”**: a prins-o regula scrisă dinainte de Kronos (prea mulți pași la scară mică după un singur eveniment) — `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`.
5. **Prima probă a reluării n-a probat reluarea** (o presupunere despre ceas); a prins-o citirea raportului, a doua oară s-a făcut cu `ore-max` — `centru/ANALIZA-2026-12-25.md` §7.3.
6. **Proba pazei ar fi fost refuzată la pornire**; a prins-o revizia, înaintea plăcii — același, §7.4.
7. **O sesiune de simulări a mers 17 ore pe rulări fără folos**; a prins-o centrul, de atunci o sesiune = un pas — același, §7.2.
8. **Unelte predate fără măsură pe date adevărate** (desfacerea textului avea încă 17 % texte stricate); a prins-o eșantionul fix de 12 felii — același, §7.6.
9. **Consumul prea mare** (2,6 % pe oră); l-a prins numărătoarea centrului, s-a rărit orarul — același, §7.1.
10. **Ore scrise din cap**; de atunci ora se ia cu `date` — același, §7.8.
11. **Un rând de 16 straturi ar fi putut scrie peste punctul de 12 straturi**; a prins-o revizia OS-ului, acum e refuzat fără acord — `stare/cyber-universe.md` (T46-2).
12. **Stația de lucru a repornit singură de 3 ori** în noaptea de 27–28 dec, fără pagube; cauza: fără dovadă găsită — `stare/kronos.md`, „Blocaje”.

Erorile mari dinainte de 23 dec: fără dovadă găsită în fișierele citite (ar fi în `arhiva/` și în `sedinta/`, necitite).

---

## (f) PROPUNERILE CENTRULUI
*(loc gol — îl umple centrul)*

1.
2.
3.

---

## Ce n-am citit (timp scurt: o singură sesiune, 19:33–19:57)
- `jurnal/*.md`: am citit doar ultimele 6 rânduri din `jurnal/laborator-tuf.md`, `jurnal/kronos.md`, `jurnal/biblioteca.md`, `jurnal/telecomanda.md`; restul necitite — m-am sprijinit pe `stare/*.md`.
- De știut: `stare/laborator-tuf.md` și `jurnal/laborator-tuf.md` se opresc la 24 dec 17:50; `stare/telecomanda.md` la 25 dec 11:45. Ce au făcut de atunci nu se vede în aceste două fișiere.
- Martorul `os-630` (70,334 ms): am căutat cifra în rapoartele brute din 5–12 dec (`rezultate/os-automat/`) și n-am găsit-o; rămâne doar în `stare/cyber-gpu.md`.
- `idei/` — doar numele fișierelor (49 intrări); verdictele ideilor sunt luate din `centru/ANALIZA-2026-12-25.md` §6.
- `rezultate/` dinainte de 24 dec (peste 150 de dosare) — doar `placa/record.json` și ce citează stările.
- `COMENZI.md` — doar titlurile: deschise C-179, C-189, C-191…C-194, C-196…C-199, C-203, C-205, C-206, C-208…C-216; stările lor rând cu rând: necitite.
- `stare/suita-office.md` e din 6 nov (în afara hub-ului, nu se dirijează de aici).
