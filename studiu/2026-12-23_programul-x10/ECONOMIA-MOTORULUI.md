# Economia motorului — „bucle și refolosire de calcule” (Adrian, 24 dec 2026, 21:14)

**Vorbele lui Adrian:** „Poți să faci ceva să faci calculele să ocupe mai puțin și să ruleze mai eficient și mai rapid / Acum ca mă gândesc nu cred ca am încercat calcule în bucle și refolosire de calcule pt economie și viteze …. / Adică să optimizam puțin motorul puțin calculele pe placa parametri și ce se mai poate apoi abia după ce scoatem bun din asta să încercăm și ideea adusă din proiect …”

**Ordinea hotărâtă de el:** întâi economia motorului; ideea „bucla” (SIM-B) abia după ce iese ceva bun de aici.

Ține de Programul ×10 (pârghiile V și M). Ce e nou: până acum am grăbit calculele (programe lipite, 8 biți) și am mutat starea în RAM; **nu am căutat ce se calculează sau se ține de două ori.**

## 1. De unde pornim — memoria plăcii la forma nopții (12 × 768, lot 6 × 4)
Socoteala centrului din rândurile raportului `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2102.txt` (Cyber-GPU o confirmă sau o corectează):

| Ce | MiB |
|---|---|
| liber la pornire | 7.474 |
| arena (greutăți, gradient, m, v, calculele lotului 6, `acc` 373) | −5.064 |
| zona pasului pe 8 biți (din care copiile greutăților 162) | −181 |
| copiile pe 16 biți (28 + 96) | −124 |
| tabelele wq / wqa / cst / pmax | −67 |
| **adunarea de 4: 3 copii ale zonelor lanțului × 372** | **−1.117** |
| rămâne liber | ≈ 907 |

Timpul pe feluri de lansări (853 de lansări pe pas): **nu avem încă tabelul** — îl cer la pct. 5.

## 2. Ce am făcut deja (nu repetăm)
- Viteza: programele lipite (C-168 P3–P5), pasul pe 8 biți; record 46.016 simboluri/s (×1,176).
- Starea optimizatorului în RAM (M-1, 24 dec): merge, aceleași numere; costă ~61,5 ms pe pas la fiecare 373 MiB mutați.
- Adam-mini (SIM-A, pe procesor): trece, starea 56,4 → 28,3 MiB. Pe placă încă nu.
- Calcule sărite: harta greutății, ieșirea ieftină, straturile sărite — **nu trec**.
- Probabil: intrarea și ieșirea folosesc deja aceeași matrice de vocabular (98.032.128 = 12 × 7.087.872 + 12.582.912 + 393.216 + 1.536). De confirmat de Cyber-GPU.

## 3. Candidații (R = refolosire). Fiecare cu predicția scrisă înainte.
| | Ce | Câștig așteptat | Cine | Trece dacă |
|---|---|---|---|---|
| **R-1** | **Cele 4 loturi mici rulate pe aceleași zone** (`--zone-comune`, P6-600; scris de sesiunea OS și de Cyber-GPU) | **MĂSURAT pe placă, 24 dec 21:33–21:51: 1.117 MiB eliberați**; pasul +0,8 %, iar cu „greutățile o dată” −1,3 % | `rezultate/2026-12-24-workstation-v4/REZULTAT.md` | memoria: DA. „Aceleași numere pe 200 de pași”: **încă nedovedit** (rata după ceas); pașii 1–2 identici. Rămâne: proba cu rată fixă, apoi intrarea în rândul nopții |
| **R-2** | **v fără loc** (Adam-mini pe placă) | −373 MiB la 12 × 768, −752 la 26 × 768, fără cei 61,5 ms | e25-sim-d (SIM-A2, SIM-A3, deja date) → Cyber-GPU | regula din SIM-A, apoi A/B la Kronos (schimbă numerele) |
| **R-3** | **Zone refolosite între straturi**: ce zone din arenă sunt vii în același timp; cele care nu se întâlnesc stau în același loc | de măsurat | Cyber-GPU (tabelul zonelor: nume, MiB, de la ce lansare până la ce lansare e vie) + e25-revizie-motor (citire independentă) | aceleași numere; MiB eliberați raportați |
| **R-4** | **Refac în loc să țin**: calculele dinainte, ținute pentru drumul înapoi, doar din k în k straturi | memorie contra timp (cam o trecere înainte în plus) | socoteala pe hârtie din tabelul R-3 (Cyber-GPU) + măsurătoare mică pe procesor (e25-sim-c, SIM-RF) | probă doar dacă e mai ieftin decât mutarea în RAM la aceeași memorie eliberată |
| **R-5** | **La răspuns, calculele simbolurilor deja scrise se țin, nu se refac** | presupunere: mare la răspunsuri lungi; de măsurat | Kronos și Cyber-GPU / OS spun dacă azi se reface tot contextul la fiecare simbol; cât aduce, pe model mic: e25-sim-a (SIM-K) | aceleași simboluri; ≥ ×3 la un răspuns de 200 de simboluri |
| **R-6** | **Lansările în buclă**: pasul într-un singur program în loc de 853 de lansări | pârghia V, proba V4 (există) | Cyber-GPU + OS | rămâne în coada plăcii, cu regula ei |
| **R-7** | **Starea pe 16 biți** (m și `acc`) | −187 MiB fiecare la 12 × 768 | e25-sim-b, SIMULARE întâi (schimbă numerele) | diferența de pierdere față de 32 de biți sub zgomotul dintre semințe, pe 3 semințe |

**Adăugate la 22:07 din „vânătoarea de risipă” (`echipa-25/e25-revizie-motor/gata/economie-motor/RISIPA.md`; doar citire de cod, „probabil” până la probă):**

| | Ce | Câștig așteptat | Cine | Trece dacă |
|---|---|---|---|---|
| **R-3a** | `dlogits` pe 32 de biți are loc rezervat în arenă, dar pe drumul nopții nu-l scrie și nu-l citește nimeni | −192 MiB | Cyber-GPU confirmă, sesiunea OS scoate | aceleași pierderi la bit pe 200 de pași |
| **R-3b** | Ciornele drumului înapoi puse în calculele stratului de deasupra, care atunci nu mai sunt vii | −~180 MiB | Cyber-GPU (cod greu) | SIMULARE la bit, apoi placa |
| **R-3c** | dY pe 16 biți în locul lui `dlogits` (doar dacă nu se face R-3a) | −96 MiB | Cyber-GPU | ca la R-3a |
| **D-1** | Copiile greutăților făcute o dată pe pas, nu la fiecare lot mic (`--greutati-o-data`) | **MĂSURAT 24 dec: −5,7 ms pe pas** față de zonele comune | proba V4 | „la bit” încă nedovedit (rata după ceas) |

**Adăugate la 25 dec 09:55 din studiul adus de Adrian (`idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md`). LISTA ÎNCERCĂRILOR SE ÎNCHIDE AICI până la câștiguri măsurate (Adrian, 09:49).**

| | Ce | Câștig așteptat | Cine | Trece dacă |
|---|---|---|---|---|
| **R-8** | **„Triunghiul împăturit”**: P al atenției ținut doar pe jumătatea de sub diagonală | **CALCUL Cyber-GPU (508, 25 dec 14:45): −378 MiB la 12 straturi, −504 la 16, −819 la 26, ~0 ms (PRESUPUS)**, pe plăci 256 × 576 (forma 256 × 513 din fișă nu se așază la 16 octeți); 3 programe noi | Cyber-GPU → SIMULARE la bit → sesiunea OS → placa | aceleași pierderi la bit, pas ± 1 %. Nu se adună cu „P comun”; Cyber-GPU: triunghiul înaintea lui |
| **SIM-RSF-0 / -1** | **„Rădăcina și forma”**: o poziție pe cuvânt = rădăcină + formă, dicționarul scrie literele | PRESUPUS: text mai mult pe pas, P mai mic; preț: Kronos de la zero | Pasul 0 (numărat): Kronos (P0-a) + e25-sim-d; Pasul 1 (simulare): e25-sim-d | pragurile din fișă §4; trecerea la Kronos = hotărârea lui Adrian (C-89 rămâne parcată) |
| **SIM-DI** | **„Dicționarul la ieșire”**: arbore de cuvinte care coboară probabilitatea cuvintelor inexistente, fără reantrenare | PRESUPUS mic; poate cuprins deja în memoria numărată | e25-sim-d, după rezultatul S240 | ≥ 3 % biți pe octet și ≥ 1 % peste tabelul numărat |

**R-5, răspunsul reviziei (sigur, din cod):** pe placă, OS-ul ține deja calculele simbolurilor scrise. La Kronos, `unelte/inferenta_bruta.py` le ține până la 512 simboluri, apoi reface tot contextul la fiecare simbol; `ModelGPT.genereaza` reface tot contextul mereu. Unealta cu memorie există (`unelte/viteza_scris_kv.py`, S142). Câștigul e la Kronos, în Windows, la mostre și examene.

## 3b. Starea la 24 dec 22:39 — după bugetul lui Cyber-GPU (`integrare/cyber-gpu/C-210/BUGETUL-PASULUI_economia_motorului.md`, `160283d`) și verdictul V4 (`verdict_C-210_V4_zone_comune.md`, `5ff9c7e`)
| | Câștig | Fel | Starea |
|---|---|---|---|
| R-1 zonele comune | **1.120 MiB** (25 dec; 1.117 la 24 dec) | MĂSURAT pe placă | **DA, și LA BIT pe 200 de pași** (25 dec 11:14–11:36, `rezultate/2026-12-25-workstation-r3/REZULTAT.md`); +2,0 ms pe pas singure |
| D-1 greutățile o dată | **−5,5 ms** față de zonele comune (**−3,5 ms față de azi**) | MĂSURAT | **DA, LA BIT** (25 dec). În rândul nopții abia după R25-1 (reluarea) |
| R-3 zone nefolosite sau refolosite | **228 MiB MĂSURAT, 0 ms, LA BIT** (`dlogits` + `dwide`, 25 dec); restul de ~162 (zonele înapoi în locul lui `logits`) rămâne „probabil” | MĂSURAT / CALCUL | DA pe rulare fără bucăți; pe rândul nopții lipsește L-3 (planurile de bucăți) |
| R-4 refac în loc să țin | **−432 MiB / +9 ms** la 12 straturi; −936 / +20 la 26; de 6–9 ori mai ieftin pe MiB decât RAM-ul | CALCUL | după R-3; SIM-RF (e25-sim-c) măsoară pe procesor |
| R-5 la răspuns | pe placă se ține deja (36 MiB); câștigul e la motorul lui Kronos din Windows | CITIT | întrebat Kronos |
| R-6 | pasul are **1.964** de lansări, nu 853; rămân V4 / V5 | CALCUL | — |

**Ce cumpără memoria (Cyber-GPU, CALCUL / DEDUS):** cu zonele comune, 16 × 768 la 6 × 4 cu starea pe placă e LA LIMITĂ (+283 MiB); cu R-3 +673; cu „P comun” +1.363. 26 × 768 încape doar la 3 × 8 cu „P comun” (+700, ~644 ms pe pas). Un lot de 12 × 2 ar fi ~7,7 % mai rapid pe simbol, dar nu încape fără „P comun” + R-3 (net ~2–3 %).

**25 dec 11:36 — adunat pe placă: 1.348 MiB eliberați față de azi (904 → 2.252 MiB liberi după arenă), aceiași biți pe 200 de pași, pasul −1,3 % cu „greutățile o dată”.** Lipsesc pentru noapte: R25-1 și L-3.

**25 dec 13:02 — închise prin măsurătoare:** R-2 (Adam-mini: SIM-A2 NU TRECE, SIM-A3 mai rău) și legarea memoriei numărate (Kronos S240: „nu se pornește”; rămâne în cod, oprită). **Verdictele Cyber-GPU la proba de la 11:14 (507): R-V4a DA, R-V4b DA, R3a-1 DA, R3a-2 DA.** R25-1 reparat de sesiunea OS în `c579448` (P6-615).

**25 dec 14:58 — cele trei economii într-un singur rând, cu puncte de control scrise: 2.252 MiB liberi, 268,4 ms pe pas (−1,6 %), 1.600 de pași, punctul A2 neatins.** Reluarea după o întrerupere încă neprobată (ceasul nu a tăiat). Pentru noapte lipsesc: proba reluării, L-3 / `--faza-bucati`, paza NaN.

**25 dec 20:02 — RELUAREA PROBATĂ:** rândul cu cele trei economii, oprit la pasul 10.628 și reluat din punct, a ajuns la 13.000 din 13.000; 2.252 MiB liberi, ~269 ms pe pas. Pentru noapte lipsesc doar: economiile pe `--faza-bucati` (L-3) și hotărârea lui Kronos pentru eroarea de calcul (paza sau S = 8192; proba (b) a trecut: 88.000 → 97.927).

**26 dec 04:48 — PAZA și L-3 probate pe placă:** paza `--garda-scara` trece de 90.290 (pas refăcut la S = 2.048, urcă înapoi singură; 97.297 de pași, nimic scris); economiile merg pe `--faza-bucati` și pe faza a doua a rândului de noapte. **Rămâne pentru noapte: rândul cu economiile + paza în forma cu două locuri și puncte cu cheile pazei (sesiunea OS) și regula lui Kronos.**

**26 dec 07:06 — R-8 „triunghiul împăturit” PROBAT pe placă (05:58–06:11, `cand-834j`):** aceleași sume ca martorul (aceiași biți), arena −378 MiB, liber după arenă 2.024 → **2.402 MiB**, 0 ms (`rezultate/2026-12-26-workstation-r8p/REZULTAT.md`). Cu R-1 + D-1 + R-8 (fără R-3; îndreptat 09:25): +1.498 MiB față de forma fără economii (904 MiB); toate patru împreună nemăsurat (socotit ~2.630 MiB liberi). De măsurat: R-8 + R-3 în același rând, pe forma de noapte, și la 16 straturi.

**26 dec 09:15 — paza pe două locuri (P624) PROBATĂ pe placă (08:44–09:03, `cand-834l`):** la bit cu martorul, cost **+0,67 %** pe pas (273,472 → 275,307 ms), față de +24 % în forma cu un loc (`rezultate/2026-12-26-workstation-p624/REZULTAT.md`). Pentru noapte mai trebuie: rândul de noapte cu economiile (R-1, D-1, R-3, R-8) + paza împreună, probat scurt; apoi „da”-ul lui Adrian pentru paza în rețetă.

**26 dec 13:48 — rândul nopții cu economiile + paza (P626 + P626b) PROBAT pe placă (12:53–13:41, `cand-834m`):** faza pe bucăți cu paza pe două locuri 4.000 / 4.000, puncte cu cheile pazei, cost în zgomot; faza a doua din 88.000 cu R-8 + R-3 = −606 MiB, +3 % pe pas față de L3-B (de lămurit) (`rezultate/2026-12-26-workstation-p626/REZULTAT.md`).

**28 dec 04:37 — oprirea și reluarea la 16 × 768 PROBATE pe placă (A4, `cand-857j`):** reia de la pasul tăierii (22.036) și termină 26.000; poarta pe bucăți ÎNCAPE (marja 3.631 MiB); `rezultate/2026-12-28-workstation-a4/REZULTAT.md`.

**28 dec 00:06 — ZERO-ACC PROBAT pe placă (27 dec 22:53–23:54, `cand-857i`):** pornirea cu ~66 s mai scurtă (pasul 1: 0,046 s în loc de 65,9 s), la bit cu martorul (91 / 91); `rezultate/2026-12-27-workstation-zq/REZULTAT.md`.

**27 dec 19:25 — rândul nopții la 16 × 768 PROBAT pe placă (A3, 18:53–19:11, `cand-857h`):** faza pe bucăți, 114,7 ms pe pas, 4.020 MiB liberi după arenă, 4.000 de pași fără nicio refacere; `rezultate/2026-12-27-workstation-a3/REZULTAT.md`.

**27 dec 12:55 — urcarea pazei la 250 PROBATĂ pe placă (GC, 11:44–12:44, `cand-857g`):** la bit până la depășire, 750 de pași sub plafon în loc de 6.000, nicio depășire nouă până la 97.119; `rezultate/2026-12-27-workstation-gc/REZULTAT.md`.

**27 dec 00:39 — I16 PROBAT pe placă (00:19–00:27, `cand-857e`): 16 × 768 ÎNCAPE cu toate economiile + paza** — liber după arenă 1.280 MiB (marja porții 1.035 MiB), 349,5 ms pe pas (`rezultate/2026-12-27-workstation-i16/REZULTAT.md`). Tot din 26 dec: noaptea 2 pe rândul cu economiile + paza (117.064, la buget; 2.631 MiB liberi la 12 × 768).

**Ordinea de aici (centrul):** (1) rânduri M / Z / O cu rată fixă → dovada la bit; (2) R-3 partea sigură (192 + 36 MiB) → sesiunea OS → probă; (3) `--zone-comune --greutati-o-data` + R-3 în rândul nopții; (4) R-4; (5) cu toate adunate, brațul B (16 × 768) încape în forma nopții cu starea pe placă — hotărârea rămâne a regulii lui Kronos și a pazei NaN.

## 4. Ținte de lucru („scoatem bun” = cel puțin una atinsă pe placă)
- **Memorie:** ≥ 1.000 MiB eliberați la 12 × 768, 6 × 4, cu aceleași numere → 26 × 768 încape cu starea pe placă (îi lipseau 282 MiB).
- **Viteză la învățat:** 46.016 → ≥ 50.600 simboluri/s (+10 %), cu aceleași numere.
- **Viteză la răspuns:** ≥ ×3 la un răspuns de 200 de simboluri.

## 5. Ordinea
1. **Cyber-GPU, fără placă:** tabelul bugetului la forma nopții — memoria zonă cu zonă (cu duratele de viață) și timpul pe feluri de lansări, din raportul nopții A; răspunsurile la R-1, R-3, R-5 cu „sigur / probabil” și predicții. Fișier: `PENTRU-CENTRU/BUGETUL-PASULUI.md` sau unde ține el astfel de note; pomenit în `stare/cyber-gpu.md`.
2. **În paralel:** e25-revizie-motor citește independent („vânătoarea de risipă”); e25-sim-b face R-7; e25-sim-d continuă R-2.
3. **Sesiunea OS:** R-1 când răspunsul e „se poate”: cod, QEMU, apoi „CERERE DE PROBĂ” cu rând și ceas. Pornirile pe placă: prin centru, cu „da”-ul lui Adrian.
4. **Abia apoi:** SIM-B „bucla” (`idei/2026-12-24-adrian-bucla-parametri-refolositi.md`).

**Paze:** R-1, R-3, R-4, R-5, R-6 nu au voie să schimbe niciun număr. R-2 și R-7 schimbă numerele: intră la Kronos doar prin A/B, cu regula lui. Nimic nu atinge punctul 88.000 și nicio sarcină Kronos în lucru.

## 6. Drumul spre un Kronos utilizabil (Adrian, 25 dec 07:26: „testează combină găsește cea mai bună variantă și implementează”)
Patru lucruri trebuie să se întâlnească: **învățare mai bună · calcule mai rapide · model mai mare · bibliotecă curată.** Ordinea, fiecare treaptă cu dovada ei:

| Treapta | Ce | Cine | Gata când |
|---|---|---|---|
| 1 | **Eroarea de calcul (NaN) găsită și păzită** — fără ea nicio noapte nouă nu e sigură | proba `--nefinit-unde` (centrul), Cyber-GPU (paza P3 / P5), Kronos (regula A / B a pazei) | o reluare din 88.000 trece de pasul 90.290 cu numere bune |
| 2 | **Economia motorului în rândul nopții:** zonele comune + greutățile o dată (măsurate), R-3 (~390 MiB), apoi R-4 | sesiunea OS, Cyber-GPU | dovada „la bit pe 200 de pași”, apoi o noapte întreagă cu ele |
| 3 | **Text reparat:** bucata de Wikipedia a pachetelor făcută cu desfacerea plină; verificarea a ce a învățat Kronos (2 cititori + programul) | e25-pachete, Laboratorul, Kronos (A / B pachet reparat față de cel de azi) | raportul MĂSURAT + un pachet nou |
| 4 | **Model mai mare:** brațul B, 16 × 768, cu starea pe placă (încape după treapta 2) | Kronos, Cyber-GPU | noaptea B față de A2, cu regula scrisă de Kronos |
| 5 | **Învățare mai bună, din idei:** memoria numărată legată (S229 / S234 / S235); Adam-mini; starea pe 16 biți; „bucla”; „Rădăcina și forma” (numărătoarea devreme, simularea după „bucla”) și „Dicționarul la ieșire” (25 dec, lista închisă aici); apoi **combinațiile** (care se adună și care se mănâncă între ele) | Kronos (memoria), o sesiune de simulări (restul), Cyber-GPU pentru ce trece | fiecare cu pragul scris înainte; combinația cea mai bună intră în rețetă prin A / B |
| 6 | **Biblioteca pe rafturi → seturi pe categorii → Kronos „utilizabil”:** conversație, apoi experții | biblioteca, cititorii, Kronos | primul set citit întreg + notele lui Kronos pe el |

**Regula combinării:** o schimbare intră pe rând, măsurată singură; combinația se măsoară abia după ce părțile ei au trecut singure, la aceeași memorie și la același timp. Tabelul K din `PROGRAM.md` primește doar ce e măsurat pe placă.

## 6b. Scara lui Adrian, în 10 trepte (25 dec 07:42) — fiecare treaptă = următorul obiectiv
1. Motor fără erori de calcul · 2. Economiile motorului în antrenarea de noapte · 3. Text reparat și verificat · 4. Model mai mare pe aceeași placă (16 straturi) · 5. **Învățare ×10** (rețetă + idei) · 6. **Viteză ×10** · 7. **Unelte ×10** (bibliotecă, seturi, experți) · 8. Kronos utilizabil (conversație + primul expert) · 9. **Hardware dedicat lui Kronos** (ținta lui: 10 plăci de clasa H100, 200 TB de stocare, 10 × 512 GB DDR5; familii de modele pe arhitectura lui) · 10. **Kronos antrenat pentru autodezvoltare.** Treptele 1–4 sunt cele din §6; 5–10 sunt ținte și se judecă doar pe măsurători (tabelul K).
