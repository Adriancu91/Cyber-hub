# SIM-B „bucla” — REZULTAT (2026-12-25 18:25; B4 adăugat 19:40, ora României) · B1, B2, B3, B4 gata

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic (4 × 256 și vecinii lui), Wikipedia RO (CC BY-SA 4.0), 3 semințe pe braț, totul pe 32 de biți.
Nu spune nimic despre placă, despre Kronos sau despre motorul pe 8 biți. Condițiile și pragurile: `PREDICTIE.md` (commit 333c5f6bd, înaintea oricărei note).
Codul: `simB.py` (antrenarea), `b3.py` (paza), lanțul `lantB.sh`. Cifrele: `rezultate/*.json`.
**Se verifică cu `python3 -I analizaB.py`** (din `echipa-25/e25-sim-d/simB/`; doar citește fișierele; ieșirea în `analizaB-rezultat.txt`).

## Pe scurt
| probă | întrebarea (fișa §7) | cifra | prag | verdict |
|---|---|---|---|---|
| **B1** „jumătate” | 2 straturi unice trecute de 2 ori nu sunt mai slabe decât 4 obișnuite (aceiași pași) | J2 − S4 = **+0,0334** | ≤ 0,0067 | **PICĂ** |
| **B2 (a)** | pe text repetat ×16, bucla bate modelul simplu la același calcul | S4@2.068 − L = **+0,5236** | > 0,0593 | **TRECE** (vezi mai jos de ce asta nu e un câștig al buclei) |
| **B2 (b)** | …și bate 6 straturi nelegate la aceiași pași | S6 − L = **+0,0140** | > 0,0237 | **PICĂ** (bucla e puțin mai bună în medie, nedovedit) |
| **B3** paza | bucla adăugată cu poarta la 0 lasă nota identică la bit | logits identice, abaterea 0,0 | la bit | **TRECE** |
| **B4** | la memorie egală și calcul egal, bucla cu lățimea câștigată bate straturile nelegate | S6 − L272 = **+0,0788** | > 0,0237 | **TRECE** (cu litera pragului; la fel ca B2 (a), din mai puțini pași pe text repetat — vezi B4 mai jos) |

## Paza liniei de bază — TRECE
S4-s1 scade lin (cea mai mare „urcare” din 100 în 100: −0,0139, adică nicio urcare) și reface `e25-sim-b/rezultate/simM16/v0-s1.json` la a patra zecimală la 375 … 1.500
(2,168427 față de 2,1684). După regula scrisă dinainte (|diferența| ≤ 0,001), S4-s2 și S4-s3 sunt v0-s2 / v0-s3 ale lui `e25-sim-b` (economie de ~22 de minute).
Pe felia repetată toate brațele scad lin până la pasul ~700 (cel mai bun punct), apoi urcă din cauza învățatului pe de rost (așteptat, scris în predicție; nu e o greșeală de cod).

## Tabelul (biți pe octet pe proba nevăzută, 640 de ferestre; mai mic = mai bine)
| braț | text | pași | semințele (1; 2; 3) | media | zgomotul (max − min) |
|---|---|---|---|---|---|
| B1 S4 (referința) | tot (2,59 M simboluri) | 1.500 | 2,1684; 2,1652; 2,1686 | **2,1674** | 0,0033 |
| B1 J2 „jumătate” (2 unice × 2) | tot | 1.500 | 2,2059; 2,2039; 2,1925 | **2,2008** | 0,0134 |
| B2 L „bucla” (0,1,2,1,2,3) | felia 192.000 × 16 | 1.500 | 2,9437; 2,9243; 2,9183 | **2,9287** | 0,0254 |
| B2 (a) S4, același calcul | felia (×22) | 2.068 | 3,4710; 3,4413; 3,4447 | **3,4523** | 0,0297 |
| B2 (b) S6 nelegat | felia (×16) | 1.500 | 2,9380; 2,9498; 2,9404 | **2,9427** | 0,0119 |
| B4 L272 (bucla, d = 272) | felia (×14) | 1.345 | 2,8582; 2,8773; 2,8563 | **2,8639** | 0,0209 |

Pe drum (media semințelor), felia: L 2,7401 / 2,6545 / 2,7237 / 2,9287 la 375 / 750 / 1.125 / 1.500; S4 2,6910 / 2,6514 / 2,7681 / 3,0069 (și 3,4523 la 2.068);
S6 2,7338 / 2,6568 / 2,7313 / 2,9427. B1: J2 2,6258 / 2,4067 / 2,2842 / 2,2008.

**Fără prag, ca să se vadă ce înseamnă B2 (a):** cea mai bună notă de pe drum (din 100 în 100, media semințelor) e **aceeași la toate trei**: L 2,6456 (pașii 700–800),
S4 2,6463 (600–750), S6 2,6528 (700–900). La aceiași 1.500 de pași (S4 cu mai puțin calcul decât L): S4 3,0069 față de L 2,9287.

## Ce înseamnă (cu vorbele mele)
- **B1:** „jumătate” costă aici +0,033 biți pe octet (~1,5 %), de 10 ori pragul. Cu 37 % mai puțini parametri, dar nu „gratis”. Cât predicția (+0,015 … +0,040; pică ~75 %).
- **B2 (a) trece, dar nu din pricina buclei.** La „același calcul” modelul simplu face 2.068 de pași, adică trece de ~22 de ori prin felie în loc de 16, și la capăt
  e cu mult mai adânc în învățatul pe de rost. Câștigul de 0,52 vine din **mai multe repetări**, nu din adâncimea buclei: cel mai bun punct de pe drum e același
  (2,646 față de 2,646). Dacă oprirea se face la cel mai bun punct (cum ar face orice antrenare cu probă ținută deoparte), B2 (a) nu arată nimic.
  Pragul fișei e pe nota de la capăt, așa că verdictul rămâne „TRECE”; îl scriu cu limita lui.
- **B2 (b):** bucla e mai bună decât 6 straturi nelegate cu 0,014 în medie (în 2 din 3 semințe), sub 2 × zgomotul (0,024): **nedovedit**. Cu 27 % mai puțini parametri
  e cel puțin la fel de bună pe text repetat — asta e partea care se potrivește cu „bucla ține minte mai puțin pe de rost” din fișă, dar la noi nu e dovedită.
- **B3:** la bit. Gradientul porților la 0 e nenul (−0,0009 și −0,0108; semnul arată că deschiderea porții ar scădea pierderea), deci antrenarea poate porni bucla.

## Norma gradientului (cerută de centru, fără prag)
Măsurată din 50 în 50 de pași, înainte de tăierea la 1,0 (vârfurile dintre eșantioane nu se văd).
| braț | norma pe bloc unic (media pașilor 500…capăt) | cea mai mare normă (blocurile) pe semințe | cea mai mare \|g\| |
|---|---|---|---|
| B1 S4 | 0,744 / 0,136 / 0,127 / 0,128 | 1,02 | 0,23 |
| B1 J2 | 0,766 / 0,248 | 1,11; 1,04; 1,01 | 0,24 |
| B2 L | 1,141 / **0,332 / 0,347** / 0,211 | **121,0; 10,3; 3,4 — toate la pasul 50** | **12,4** |
| B2 S4 | 1,535 / 0,398 / 0,378 / 0,355 | 2,56; **46,3 (pasul 50)**; 2,50 | 3,9 |
| B2 S6 | 1,139 / 0,210 / 0,214 / 0,212 / 0,206 / 0,201 | 1,91; 1,93; 1,78 | 0,24 |
- **Blocurile trecute de două ori (1 și 2 la L) au norma de ~1,6 ori** cea a blocului 3 și a blocurilor 1–2 ale lui S6 (0,33–0,35 față de 0,21); la J2, de ~1,9 ori cea a lui S4 (0,248 față de 0,13).
  Cât predicția (1,3–2). Gradientele celor două treceri se adună în același loc, cum bănuia centrul.
- **Vârful de la pasul 50** (în încălzire): la L în **toate 3** semințele (norma până la 121, |g| până la 12,4), la S4 pe felie într-una din 3 (46), la S6 și pe tot textul niciodată.
  Deci nu e numai al buclei, dar la buclă a fost mai des și mai mare. Aici tăierea la 1,0 l-a înghițit (pe 32 de biți). **Probabil** contează pentru un drum cu scară fixă,
  unde un |g| de ~12 față de ~0,2 obișnuit cere loc în plus: de verificat de cei care au motorul (paza NaN, condiția (1) a lui Kronos), nu de mine.

## B4 — rezultatul (L272, rulat 25 dec 18:49–19:38)
- **Cu litera pragului: TRECE** (S6 − L272 = +0,0788 > 2 × 0,0119). **Dar nu din pricina buclei:** L272 face 1.345 de pași în loc de 1.500 (calcul egal),
  adică trece de ~14 ori prin felie în loc de 16, deci a învățat mai puțin pe de rost la capăt. Fără prag, ca la B2 (a):
  **cel mai bun punct de pe drum e același** (L272 2,6505 la pașii 700–800; S6 2,6528), iar **la același pas** (1.300) L272 e **mai slab** cu 0,036
  (2,8429 față de 2,8073). Deci la memorie egală și calcul egal, lățimea câștigată nu se vede ca un câștig pe textul repetat; „trece” e al numărului mai mic de pași.
- Norma: L272 n-a avut vârful de la pasul 50 în nicio sămânță (cea mai mare normă 1,6–1,7, la pasul 1.300; |g| max 0,24); blocurile 1–2 tot de ~1,6 × blocul 3 (0,30 / 0,31 față de 0,19).
- Față de predicție (L272 − S6 între −0,02 și +0,02, trece ~30 %): −0,079, trece — **am greșit iar** din aceeași pricină ca la B2 (a) (repetarea, nu adâncimea).

## B4 — socoteala „la aceeași memorie”
- **Măsurat aici** (parametri + gradient + m + v = 16 octeți pe parametru; activările ținute, cu `saved_tensors_hooks`, un lot de 16 × 128): S4 67,9 + 172,3 MB;
  L (4 unice, 6 treceri) 67,9 + 239,5 = 307,4 MB; S6 93,1 + 239,5 = **332,6 MB**. Bucla scapă doar de parametrii și starea a 2 blocuri: **25,3 MB (7,6 %)**; activările rămân ale celor 6 treceri.
  Un bloc aici: 12,6 MB parametri + stare față de ~40 MB activări pe trecere (raport 1 : 3,2).
- **Memoria rămasă în lot:** 25,3 / 15,0 MB pe fereastră → **lot 17 în loc de 16 (+6 %)**; la calcul egal, cu 6 % mai puțini pași. Prea mic ca să se vadă la 3 semințe; nerulat (hotărât dinainte).
- **Memoria rămasă în lățime:** cel mai mare d (multiplu de 8) care încape: **272** (327,8 MB), 1.345 de pași la calcul egal. Rulat: rezultatul e mai sus.
- **La 12 × 768, din cifrele fișei** (142 MiB parametri + stare și ~266 MiB activări pe strat; CALCUL, nemăsurat): 12 straturi + 4 trecute de două ori față de 16 nelegate
  → bucla eliberează 4 × 142 = **568 MiB**, dar ține tot activările celor 16 treceri (16 × 266 = 4.256 MiB) → pusă în lot, **~+13 %**. Felul „jumătate” (6 unice × 2) eliberează 852 MiB,
  dar B1 arată aici că pierde ~1,5 % din notă la aceiași pași.

## Față de ce am crezut (`PREDICTIE.md`)
- B3: trece (99 %) → trece. B1: +0,015 … +0,040, pică ~75 % → +0,033, pică.
- B2 (b): L − S6 −0,01 … +0,02, trece ~35 % → −0,014, pică (în interval). B2 (a): L − (a) −0,03 … +0,02, trece ~40 % → −0,52, trece: **am greșit mult** —
  n-am socotit cât de tare strică repetarea în plus (22 față de 16 treceri) nota de la capăt. Zgomotul pe felie: 0,005–0,015 → 0,012–0,030 (mai mare).
- Norma blocurilor din buclă 1,3–2 × → ~1,6 ×; „max |g| sub 1” → **greșit** (12,4 la pasul 50).

## Ce n-a mers / limite
- Regula fișei pentru B2 (a) („același calcul”, nota la capăt) amestecă două lucruri pe text repetat: adâncimea și numărul de repetări. Am dat alături cel mai bun punct de pe drum, fără prag.
- Norma din 50 în 50 de pași: un vârf între eșantioane nu se vede; vârful de la pasul 50 ar putea fi mai mare sau mai des decât arată tabelul.
- „Același calcul” e socotit cu formula din predicție (blocuri + atenție + cap), nu pe ceas; pe ceas: S4 0,42 s pe pas, L 0,56, S6 0,62 (procesor împărțit, zgomotos).
- B4-L272-s1 a mers alături de probele de la bit ale lui SIM-C5 (pe aceleași 2 nuclee): timpul lui pe pas (0,97 s) e umflat; nota nu depinde de asta.
- S4-s2 / s3 de la B1 sunt rulările lui `e25-sim-b` (aceeași rețetă, lotul împărțit în 4), după regula scrisă dinainte; abaterea la sămânța 1 a fost sub 0,0001.

## Ce nu spune proba
Nimic despre placă, despre 12 × 768, despre zeci de mii de pași sau despre textul de conversație real (felia e Wikipedia repetată, o înlocuire).
Nimic despre rotunjirea pe 8 / 16 biți: totul e pe 32 de biți, deci depășirea pe drumul cu scară fixă nu se poate vedea, doar mărimea gradientului.
Nu spune dacă bucla ajută **cu oprire la cel mai bun punct** sau la **mai mult text** (aici textul repetat e singura situație în care modelul mic a stat pe loc).
După fișă: B2 (a) și B4 au trecut doar cu litera pragului (din mai puțini pași pe text repetat), iar B1 și B2 (b) au picat; hotărârea „merită timpul plăcii” nu se poate sprijini pe proba asta. Hotărârea de a merge la Kronos e a lui Adrian.
