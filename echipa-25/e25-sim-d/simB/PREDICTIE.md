# SIM-B „bucla” — PREDICȚIA, scrisă înaintea oricărei note (2026-12-25 15:10, ora României)

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu spune ceva despre placă, despre Kronos sau despre motorul pe 8 biți.
Sursa probei: fișa `idei/2026-12-24-adrian-bucla-parametri-refolositi.md` §7 (B1, B2, B3) și nota centrului din `echipa-25/e25-sim-b/SARCINA.md` (24 dec 21:07: B4 și norma gradientului);
în lista mea: notele centrului din `echipa-25/e25-sim-d/SARCINA.md` (25 dec 07:28, 09:55, 13:02). Până acum am rulat doar 20 de pași de probă a vitezei și măsurarea memoriei (fără nicio notă privită).

## Montajul (scris înainte)
- Textul, împărțirea și vocabularul (4.096) ale lui SIM-5 / SIM-M16, refăcute cu `aduceB.py` (copia neschimbată a lui `e25-sim-b/cod/aduce.py`): sha256 al sursei
  `3caae45c…653a` și numerele de simboluri ies identice cu `e25-sim-b/date/MANIFEST.json` (2.593.864 antrenare, 161.610 probă).
- Rețeta lui SIM-5: lot 16 × 128, lr 1e-3 constant după 100 de pași de încălzire, tăierea la 1,0, AdamW (0,9, 0,95), wd 0,1, ferestrele alese cu `default_rng(sămânța)`.
  Codul: `simB.py` (modelul echipei, `cod/model.py`, cu un „drum” al blocurilor; un bloc trecut de două ori = aceiași parametri).
  Ieșirile reziduale pornesc cu abaterea 0,02 / √(2 × treceri) (la modelul obișnuit treceri = straturi, deci S4 e exact modelul echipei).
- **Nota:** biți pe octet pe proba nevăzută (640 de ferestre), la capăt; pe drum din 100 în 100 și la 375 / 750 / 1.125. **Semințele 1, 2, 3** la fiecare braț
  (nota centrului 07:28 cere 3; fișa scria 2). Aceeași sămânță = aceleași ferestre la toate brațele cu aceiași pași.
- **„Același timp de calcul”** = același număr de înmulțiri, după formula (scrisă acum): pe simbol, înainte, F = treceri × (12·d² + 128·d) + 4.096·d
  (blocurile + atenția + capul; antrenarea ≈ 3 × F, raportul nu se schimbă). Timpul măsurat pe ceas îl dau alături, fără prag (procesor împărțit, zgomotos).
- **Zgomotul** unei comparații = cea mai mare − cea mai mică notă dintre cele 3 semințe ale brațului de referință (S4 la B1; brațul (a), respectiv (b), la B2; S6 la B4).

## Brațele
| probă | braț | unice | drum (treceri) | text | pași | parametri |
|---|---|---|---|---|---|---|
| B1 | S4 (referința) | 4 | 0,1,2,3 (4) | tot textul de antrenare | 1.500 | 4.240.896 |
| B1 | J2 „jumătate” | 2 | 0,1,0,1 (4) | tot | 1.500 | 2.661.376 |
| B2 | L „bucla” | 4 | 0,1,2,1,2,3 (6) | felia: primele 192.000 de simboluri (1.500 × 16 × 128 / 16 → **16 treceri** prin felie) | 1.500 | 4.240.896 |
| B2 | (a) S4 la același calcul | 4 | 0,1,2,3 (4) | felia (≈ 22 de treceri) | **2.068** (= 1.500 × F_L / F_S4 = 1.500 × 5.963.776 / 4.325.376) | 4.240.896 |
| B2 | (b) S6 nelegat | 6 | 0,…,5 (6) | felia | 1.500 (F egal cu L) | 5.820.416 |
| B4 | L272 „bucla + memoria rămasă în lățime” | 4 | 0,1,2,1,2,3 (6), d = 272 | felia | **1.345** (= 1.500 × F_S6 / F_L272 = 1.500 × 5.963.776 / 6.649.856) | 4.714.848 |

- **B4, cum s-a ales d (regula, scrisă acum; măsurătoarea memoriei e făcută, nu e o notă):** cel mai mare d multiplu de 8 la care parametrii + gradientul + m + v (16 octeți pe parametru)
  + activările ținute pentru drumul înapoi (măsurate cu `saved_tensors_hooks`, un lot) nu trec de cele ale lui S6. Măsurat: S6 = 332,6 MB (93,1 + 239,5);
  L la d = 256: 307,4 MB; d = 264: 317,5; **d = 272: 327,8**; d = 280: 338,2 (trece). Deci L272.
- **B4, varianta „memoria rămasă în lot” doar socotită, nerulată (hotărât acum):** memoria rămasă (S6 − L = 25,3 MB) încape în ~1,7 ferestre în plus la lotul de 16
  (activările lui L: 15,0 MB pe fereastră) → lot 17, adică +6 %; la calcul egal pașii scad cu tot atâta. O diferență așa de mică nu se poate vedea la 3 semințe;
  n-o rulez (ar fi consum fără folos). Socoteala intră în `REZULTAT.md`, cu cea pentru 12 × 768 din cifrele fișei.
- **B3 (paza):** S4-s1 antrenat (B1) se salvează; i se adaugă bucla (drumul 0,1,2,1′,2′,3, unde 1′ și 2′ sunt trecerile a doua prin blocurile 1 și 2, fiecare cu o poartă g
  pornită la 0: x ← x + g·(bloc(x) − x)). **Trece dacă** nota și toate ieșirile (logits) sunt identice la bit cu S4-s1 fără buclă. Dau alături gradientul porților la 0
  (dacă e nenul, antrenarea poate porni bucla).
- **Norma gradientului (fără prag, cerută de centru):** la fiecare 50 de pași, norma gradientului (înainte de tăiere) pe fiecare bloc unic și cea mai mare |g|;
  la L se compară blocurile 1–2 (trecute de două ori) cu 0 și 3, și cu blocurile 1–2 ale lui S6 / S4.

## Pragurile (ale fișei, §7, neschimbate; zgomotul definit mai sus)
- **B1 trece** dacă media J2 − media S4 ≤ 2 × zgomotul S4 (J2 „nu e mai slab cu mai mult de 2 × zgomotul”).
- **B2 (a) trece** dacă media (a) − media L > 2 × zgomotul (a); **B2 (b) trece** dacă media (b) − media L > 2 × zgomotul (b). (Mai mic = mai bine.)
  După fișă: **B2 (a) pică → bucla nu merită timpul plăcii la mărimea noastră**; rămâne doar felul „jumătate”, dacă B1 trece.
- **B3 trece** dacă nota și logits sunt identice la bit.
- **B4** (prag scris acum, în spiritul lui B2): trece dacă media S6 − media L272 > 2 × zgomotul S6 (la memorie egală și calcul egal, bucla cu lățimea câștigată bate straturile nelegate).

## Paza liniei de bază (înaintea oricărei comparații)
- S4-s1 (B1) trebuie să scadă lin (nicio urcare mai mare de 0,02 între două note din 100 în 100) și să stea la cel mult 0,02 de `e25-sim-b/rezultate/simM16/v0-s1.json`
  (aceeași rețetă, acolo lotul era doar împărțit în 4) la pașii 375 … 1.500. Altfel mă opresc și caut greșeala.
- **Regula de refolosire (scrisă acum):** dacă S4-s1 al meu iese la cel mult 0,001 de v0-s1 la pasul 1.500, folosesc v0-s2 și v0-s3 ale lui `e25-sim-b` ca S4-s2 / S4-s3
  (economie de ~22 de minute); altfel le rulez eu.
- Cele două mărimi (S4 / S6) le am doar pe felia repetată, unde un model mai mare poate învăța mai mult pe de rost: acolo „cel mare îl întrece pe cel mic” **nu** e paza
  (ar putea pica din motive bune). Paza pe felie: fiecare braț scade lin cel puțin până la pasul 300 (unde nicio fereastră n-a fost văzută de mai mult de ~3 ori).

## Ce cred că iese (înainte de cifre)
- **B3 trece** (≈ 99 %): x + 0·(…) = x exact, cât timp blocul dă numere finite.
- **B1:** J2 mai slab decât S4 cu **+0,015 … +0,040** biți pe octet (o trecere refolosită valorează cam jumătate de strat nou, după legea „iso-adâncime” citată în fișă;
  J2 are 1,58 M parametri mai puțin). Zgomotul S4 ~0,003 (ca la SIM-M16) → pragul ~0,007. **B1 pică ~75 %** (fișa: trece ~40 %).
- **B2:** pe felia repetată toate brațele învață pe de rost spre capăt. (b) S6 are mai mulți parametri, deci ține minte mai mult → nota pe text nevăzut mai rea decât L:
  L − S6 ≈ **−0,01 … +0,02**; **B2 (b) trece ~35 %** (fișa: ~60 %). (a) S4 la 2.068 de pași trece de ~22 de ori prin felie, L de 16 ori, dar S4 are mai puțină adâncime;
  L − (a) ≈ **−0,03 … +0,02**; **B2 (a) trece ~40 %** (fișa: ~35 %). Zgomotul pe felie: mai mare decât pe tot textul, ~0,005–0,015.
- **B4:** L272 față de S6: **−0,02 … +0,02**; trece ~30 %.
- Norma gradientului: la L, blocurile 1–2 (două treceri) au norma de **~1,3–2 ori** mai mare decât 0 și 3 și decât blocurile 1–2 ale lui S6; cea mai mare |g| tot sub 1.

## Ce nu va spune proba
Nimic despre placă, despre 12 × 768, despre zeci de mii de pași, despre rotunjirea pe 8 / 16 biți (totul aici e pe 32 de biți: depășirea de pe drumul cu scară fixă
nu se poate vedea, doar mărimea gradientului) sau despre textul de conversație real (felia e Wikipedia repetată, o înlocuire a feliei de conversație).
