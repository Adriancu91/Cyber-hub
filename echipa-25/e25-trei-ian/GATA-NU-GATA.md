# GATA / NU E GATA — pentru hotărârea lui Adrian de pe ~3 ianuarie

Scris de `e25-trei-ian`, 28 dec 2026, 19:15–19:35 (ora României). **Doar citire de fișiere**: n-am rulat nimic, nici pe placă, nici în simulare.
Hub-ul citit la commitul `3f7a39dc8` (28 dec, 19:14), iar rândul A9 L-2 la `43fc5d5ae` (19:18, după ce a apărut rezultatul PF-4); depozitul Kronos (doar citire) la `4b1680c` (28 dec, 18:22).
Punctele sunt cele din `centru/PLAN-5-IANUARIE.md` (părțile A–E). „r.” = rândul din fișier. Unde n-am găsit o dovadă scriu **„fără dovadă găsită”** (nu înseamnă că nu există, doar că n-am găsit-o în fișierele cerute de sarcină).
Stările: **GATA pe placă** · **GATA în simulare** · **în lucru** · **neînceput**. Verdictele sunt ale celor care au făcut probele; eu doar le arăt.

## A. Motorul și sistemul
| # | Ce e | Starea | Dovada (fișier, rând) | Ce mai lipsește, la cine |
|---|---|---|---|---|
| A1 | Paza care urcă la loc după 250 de pași buni | **GATA pe placă** | `rezultate/2026-12-27-workstation-gc/REZULTAT.md` r. 20 („TRECE: GC-1, GC-2, GC-3 DA”; 750 de pași în loc de 6.000, r. 12) | nimic |
| A2 | Pornirea fără a doua scriere a zerourilor (ZERO-ACC) | **GATA pe placă** | `rezultate/2026-12-27-workstation-zq/REZULTAT.md` r. 18 („TRECE: ZQ-1 și ZQ-2 DA”; 0,046 s față de 65,9 s, r. 12) | unirea ramurii `wip/P6-639` în `main` (cerută în `centru/PLAN-5-IANUARIE.md` r. 16): **fără dovadă găsită** în `stare/cyber-universe.md` → sesiunea OS |
| A3 | Rândul nopții la 16 × 768, faza pe bucăți, ca probă | **GATA pe placă** | `rezultate/2026-12-27-workstation-a3/REZULTAT.md` r. 22 („TRECE: A3-1 … A3-6 DA”) | cele două „rămâne” de la r. 25–26 (trecerea la simboluri, poarta „la limită”) — vezi A9 L-2 și poarta de la A4 |
| A4 | Oprire și reluare la 16 straturi (pe bucăți) | **GATA pe placă** | `rezultate/2026-12-28-workstation-a4/REZULTAT.md` r. 16 („TRECE”); poarta pe bucăți „INCAPE, marja 3.631 MiB”, r. 9 | reluarea după o tăiere pe faza pe **simboluri** la 16 straturi: doar în simulare (același fișier, r. 19) → centrul hotărăște dacă o cere |
| A5 | După noapte la 16 straturi: notele și modelul pe stick | **GATA în simulare** (notele); pe placă **neînceput** | `stare/cyber-universe.md` r. 11 (cererea vine cu primul model de 16 straturi scris; așteptările scrise după simularea P6-642) | proba pe placă se poate face abia după prima noapte → centrul. Modelul de 16 straturi pus pe stick: **fără dovadă găsită** (rândul `model-pe-stick` e doar în lista din `stare/cyber-universe.md` r. 8) |
| A6 | Pornirea unei linii noi de la zero, fără să se piardă punctul 117.064 și copia 88.000 | **GATA în simulare** (lista și refuzurile); pe placă **neînceput** | `stare/cyber-universe.md` r. 8 (lista nopții, variantele A și B, primite de unealta de verificare) și r. 6 (P6-661: după un „NU” al copiei, scrierea peste punct e refuzată); constatarea reviziei: `stare/e25-revizie-os.md` r. 10 | repetiția întreagă a listei în simulare: „în coadă, pentru bancul TUF” (`stare/cyber-universe.md` r. 8) → Laborator + OS. Cum se face modelul de pornire de la zero: **fără dovadă găsită** → sesiunea OS. Alegerea A sau B: Adrian (3 ian) |
| A7 | Ceasul ratei (diferența de ~63 s) lămurit; întrebările reviziilor închise | **în lucru** | ceasul: `integrare/cyber-gpu/C-210/raspuns_C-210_plan_5_ianuarie.md` r. 17 („ceasul nu e în bibliotecă”) — o lămurire scrisă: **fără dovadă găsită**. R36-2 e încă în lista deschisă: `echipa-25/e25-revizie-os/RUNDA-5.md` r. 1118. R40-1, R41-1: **fără dovadă găsită** | sesiunea OS (ceasul) + reviziile (lista) |
| A8 | Fiecare candidat nou: verificările automate verzi, unealta de verificat rândul, lista reviziei cu sumă | **în lucru** (se face la fiecare candidat) | verificările automate ale ultimelor schimbări sunt „la coadă”, nu verzi încă: `stare/cyber-universe.md` r. 4, `stare/cyber-gpu.md` r. 2; lista reviziei cu sumă pentru PF-4: `stare/e25-revizie-motor.md` r. 9 | verde pe candidatul nopții → OS + Cyber-GPU; lista nopții cu sumă → revizii |
| A9 L-1 | Felul de tăiere a textului rămâne cel de azi (16.384 / 512) | **hotărât ca recomandare** (nu e probă) | `centru/PLAN-5-IANUARIE.md` r. 26; ciorna Kronos `plan/ciorna_preinregistrare_linia_noua.md` r. 15 | alegerea finală: Adrian (3 ian) |
| A9 L-2 | Trecerea de la faza pe bucăți la faza pe simboluri, la 16 straturi (proba PF-4) | **rulată pe placă azi (18:23–19:10); citirea centrului: „toate cifrele prezise s-au ținut”; verdictul oficial încă nescris** | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` r. 3 (citirea centrului; verdictul îl dă Cyber-GPU), r. 10–13 (prezis / ieșit), r. 15 (`punct.ck` 117.064 neatins), r. 19 (ce rămâne); `centru/PLAN-5-IANUARIE.md` r. 48. Am găsit aceleași rânduri și în raportul din hub: `rezultate/os-automat/2026-12-28/ciclu-auto-20261228-1909-randuri-513.txt` r. 188 („acum: faza pe SIMBOLURI”), r. 198 („INCAPE (marja 1035 MiB)”), r. 244 (reia de la 5.175), r. 395 (punct după pasul 8.000) | **verdictul după regula scrisă înainte** (PT-2, PT-3, PT-4) → Cyber-GPU (sesiunea 539 a pornit pentru el la ~19:17, `in-lucru/cyber-gpu.md`); citirea raportului → revizia motorului. Eu nu dau verdictul. |
| A9 L-3 | La prima noapte: numărarea refacerilor pazei în primii ~2.000 de pași, cu regulă scrisă înainte | **în lucru** | o întrebare deschisă la centru: `stare/cyber-universe.md` r. 38 („Aștept centrul (L-3)”) | răspunsul centrului; regula scrisă → Cyber-GPU |
| A9 L-4 | ZERO-ACC doar cu condiția ei | **fără dovadă găsită** (în fișierele citite) | — | de arătat de OS / revizii |
| A9 L-5 | Notele la 16 straturi: folosesc placa? | **probabil nu** (pe procesor) | `stare/cyber-universe.md` r. 11 („durata pe procesor … ~98 min”) | un răspuns scris limpede → sesiunea OS |

## B. Kronos
| # | Ce e | Starea | Dovada | Ce mai lipsește, la cine |
|---|---|---|---|---|
| B1 | Regulile liniei noi scrise înaintea oricărei cifre | **în lucru** (ciornă, „NU e în vigoare”) | depozitul Kronos, `plan/ciorna_preinregistrare_linia_noua.md` r. 3–6; ce lipsește: r. 83–90; citită de `examene`, numerele corecte: `stare/examene.md` r. 12–13 | lotul și viteza de la A3, orele nopților, sămânța, predicția, lista finală de rafturi → Kronos + centrul; apoi „da”-ul lui Adrian |
| B2 | Constructorul pachetului pentru amestecul nou | **GATA în simulare** (unealta); pachetul adevărat **neînceput** | unealta: depozitul Kronos `plan/coada.md` r. 39 („S251 e verificată și închisă”); pachetul: `stare/kronos.md` r. 19 („cu rafturile finale (~3–4 ian)”) | rafturile semnate de centru (C3); răspunsul la întrebarea despre textul din web FineWeb-2 (`stare/kronos.md` r. 28–29) → centrul; apoi Kronos |
| B3 | Setul pus deoparte din textul lui Adrian + măsura „recită sau a înțeles” | **GATA în simulare** (unealta); setul adevărat **în lucru** | unealta: `plan/coada.md` r. 37 („S252 e verificată și închisă”); primele fișiere deoparte (2 fișiere, 1.370 de cuvinte, din cărțile lui Adrian): `biblioteca/COADA.md` r. 205 | mai mult text de la Adrian; regula „1 din 10 fișiere” pe tot textul lui → biblioteca + Kronos |
| B4 | Examenele liniei noi (R4 zero, conversația mică CM-1), româna ca reper păzit | **în lucru** (construite; scurgerile pe amestecul nou nefăcute) | `stare/examene.md` r. 12–13 și r. 19–20; nota martorului: `plan/coada.md` r. 33 („S256 … CM-D 1,373410, valabil”) | scurgerile pe amestecul final, ~3–4 ian (`stare/examene.md` r. 23, r. 30) → Kronos + examene; paza CM-X refăcută pe reuniune (`stare/examene.md` r. 14–15; e deja adăugată în ciornă, r. 39–41) |
| B5 | Cele patru alegeri pentru Adrian, cu recomandare | **GATA (pe hârtie)** | ciorna Kronos §10 (r. 141–151); `centru/PENTRU-ADRIAN-3-IAN.md` r. 5–9 | „fiecare cu … cifră” (PLAN B5): cifrele lipsesc la alegerile 3 și 4. Ciorna mai are alegerile e, f, g (r. 74–77), care nu sunt pe pagina lui Adrian — vezi `NEPOTRIVIRI.md` nr. 9 |
| B6 | Adaosul examenelor: unealta de biți pe item, CM-1 înaintea pachetului, `surse_zero.json`, scurgerile, martorul, pragurile | **în lucru** | făcute: unealta și CM-1 construit — `examene/PANA-PE-5-IANUARIE.md` r. 43–44; martorul: `plan/coada.md` r. 33. Nefăcute: `surse_zero.json` și scurgerile — `stare/examene.md` r. 30; pragurile sunt doar în ciornă (B1) | Kronos (`surse_zero.json`, fereastra Windows ~3–4 ian); „da”-ul lui Adrian pune pragurile în vigoare |

## C. Biblioteca
| # | Ce e | Starea | Dovada | Ce mai lipsește, la cine |
|---|---|---|---|---|
| C1 | Primirea textului lui Adrian | **în lucru** (unealta a rulat pe primul text; nu pe TUF) | rețeta și drumul fișierelor: `biblioteca/retete/text-adrian/RETETA.md` r. 27, r. 35; prima rulare (la centru, în afara hub-ului): `biblioteca/COADA.md` r. 205 — 20 de capitole primite, 0 oprite; la învățare 18 fișiere / 8.734 de cuvinte, deoparte 2 fișiere / 1.370 de cuvinte; hotărârea lui Adrian: `DECIZII.md` r. 212 | ajungerea fișierelor pe TUF și o rulare acolo: **fără dovadă găsită**; rețeta v0.3 (raftul separat `adrian-carti`) → biblioteca. Pragul lui Kronos (~200 de pagini, ~100 de fișiere; `centru/PLAN-5-IANUARIE.md` r. 44) e departe |
| C2 | Raftul prietenilor | **neînceput** | `biblioteca/CATALOG.md` r. 274 („încă nu există”) | text și voia fiecăruia, prin Adrian |
| C3 | Cărți și alt text scris de oameni, la „gata” | **în lucru** (lista făcută, nesemnată) | `biblioteca/GATA-PENTRU-KRONOS.md` r. 43 (132.107.742 de cuvinte, română 38.171.584; propuse 130.296.195, română 38.063.552), r. 50 (dezbaterile UE, 9.569.243, „pe drum”), r. 82 (căsuța semnăturii e goală) | semnătura centrului; sumele Laboratorului pentru dezbateri; răspunsurile la Î70–Î73 (`stare/biblioteca.md` r. 28–29) → centrul |

## D. Examene
| # | Ce e | Starea | Dovada | Ce mai lipsește, la cine |
|---|---|---|---|---|
| D1 | R4 zero și CM-1 construite, cu sume | **în lucru** | CM-1 construit: `examene/PANA-PE-5-IANUARIE.md` r. 43–44; sumele: `stare/examene.md` r. 17–18; R4 zero predat: r. 19–20 | rularea pe amestecul nou (~3–4 ian) → Kronos pe workstation |

## E. Centrul
| # | Ce e | Starea | Dovada | Ce mai lipsește, la cine |
|---|---|---|---|---|
| E1 | Probele pe placă la rând, doar cu „sigur” de la ambele revizii | **în lucru** (A1–A4 făcute, PF-4 rulată) | `DECIZII.md` r. 201–202 (A4), r. 211 (PF-4); `centru/PLAN-5-IANUARIE.md` r. 48 (ce rămâne din partea A); „sigur”-urile: `stare/e25-revizie-os.md` r. 12, `stare/e25-revizie-motor.md` r. 9 | verdictul PF-4; apoi A5 și A6, care cer prima noapte sau acordul lui Adrian |
| E2 | Reviziile rămân până pe 5 ianuarie | **nelămurit** | `centru/PLAN-5-IANUARIE.md` r. 38 spune că rămân; regulile echipei spun că după 28 dec, 20:00 orice sesiune a echipei se închide (`echipa-25/REGULI.md` §1) — vezi `NEPOTRIVIRI.md` nr. 6 | centrul: o notă în sarcinile celor două revizii sau o regulă nouă |
| E3 | Lista „gata / nu e gata” și întrebările pentru Adrian (~3 ian) | **în lucru** | ciorna: `centru/PENTRU-ADRIAN-3-IAN.md`; fișierul de față și `PENTRU-ADRIAN-propunere.md` | aducerea la zi pe 3 ian → centrul |
| E4 | Datoriile vechi (după A–D) | **neînceput** (așa cere planul) | Telecomanda: `stare/telecomanda.md` r. 9 („T1–T6 nu sunt închise”) | după A–D |

## Pe scurt
- **Probat pe placă (4):** A1, A2, A3, A4. **Rulat pe placă, cifrele prezise ținute după citirea centrului, verdictul oficial nescris (1):** trecerea între faze (A9 L-2).
- **Doar în simulare sau pe hârtie:** A5, A6, B2 și B3 (uneltele), B5.
- **În lucru:** A7, A8, B1, B4, B6, C1, C3, D1, E1, E3. **Neînceput:** C2, E4, pachetul adevărat (B2).
- **Fără dovadă găsită:** unirea ZERO-ACC în `main` (A2), modelul de pornire de la zero (A6), lămurirea ceasului ratei și R40-1 / R41-1 (A7), condiția ZERO-ACC (L-4), textul lui Adrian ajuns pe TUF (C1).
