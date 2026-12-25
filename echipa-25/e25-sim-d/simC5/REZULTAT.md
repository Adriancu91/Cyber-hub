# SIM-C5 „combinațiile” (pasul 5 din listă) — REZULTAT (2026-12-25 20:40, ora României)

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0, `../simB/aduceB.py`), totul pe 32 de biți afară de ce se rotunjește
anume pe 16 biți. Nimic despre placă, despre Kronos sau despre programele motorului. Pragurile: `PREDICTIE.md` (commit e5c038886, înaintea oricărei cifre;
scrisă pe la 18:55, nu la 19:00 cum scrie în ea). Codul: `comb.py` (antrenarea, memoria), `timp.py` (timpul intercalat), `lantC5.sh`, `lantC5b.sh`.
**Se verifică cu `python3 -I analizaC5.py`** (din `echipa-25/e25-sim-d/simC5/`; doar citește `rezultate/*.json`; ieșirea în `analizaC5-rezultat.txt`).
Fără Adam-mini și fără „Rădăcina și forma” (nota centrului, 18:30). Piesele: **M** = M16 (3) (m și `acc` pe 16 biți, `e25-sim-b`), **R** = refacerea k = 2 (`e25-sim-c`),
**L** = bucla 0,1,2,1,2,3. Bucla a intrat după regula scrisă dinainte, fiindcă B4 a trecut (cu litera pragului; `../simB/REZULTAT.md`).

## Pe scurt
| probă | întrebarea | cifra | prag | verdict |
|---|---|---|---|---|
| 1 (S4) | refacerea peste 16 biți schimbă ceva? | MR = M la bit (200 de pași, greutăți SHA-256 egale); martorul R = (0) la bit | la bit | **TRECE** |
| 1 (bucla) | la fel, pe buclă | LMR = LM și LR = L la bit | la bit | **TRECE** |
| 2 | memoria se adună? | economia MR = 1,0000 × (M + R) | ≥ 0,95 | **SE ADUNĂ** |
| 3 (S4) | timpul se adună? | MR +54,7 % față de M +33,1 % și R +25,2 % | ≤ M + R + 5 puncte = +63,2 % | **SE ADUNĂ** |
| 3 (bucla) | la fel, pe buclă | LMR +44,2 % față de LM +20,7 % și LR +24,0 % | ≤ +49,7 % | **SE ADUNĂ** |
| 4 | bucla + 16 biți ține nota? | LM − L = **+0,0120**; 0 infinite (\|`acc`\| până la 12,4) | \|Δ\| < 0,0254 și niciun infinit | **TRECE** (dar mai slab în 3 din 3 semințe: nedovedit în ambele sensuri) |

## Proba 1 — la bit (200 de pași, sămânța 1, 1 fir)
- S4, tot textul: R = (0) și MR = M **la bit** (pierderea fiecăruia din cei 200 de pași și amprenta greutăților: `15bc8ce9…` / `ccd56337…`). M față de (0) diferă la 193 din 200 de pași (cum trebuie: 16 biții schimbă numerele).
- Bucla, felia: LR = L și LMR = LM la bit (`78d20bfd…` / `a4996683…`). La buclă, cel mai mare |`acc`| scris pe f16 a fost **12,4** (vârful de normă de la pasul 50, văzut și în B2), departe de 65.504: **niciun infinit**.
- Paza codului meu: M (comb.py, 1 fir) reface `e25-sim-b` v3-s1 (2 fire) la 3·10⁻⁵ la pasul 100 și 1,2·10⁻⁴ la pasul 200 (diferă doar numărul de fire, deci ordinea sumelor).
- **Sigur (urmărit de două ori: pierderi + greutăți, pe două modele):** pe procesor, refacerea nu se amestecă cu rotunjirea pe 16 biți — rotunjirea se face după drumul înapoi, pe aceleași numere.

## Proba 2 — memoria (un lot mic de 4 × 128; starea după formulă: w 4 + g 4 + m 4 / 2 + v 4 + `acc` 4 / 2 octeți pe greutate; activările ținute, măsurate)
| braț | starea | activări ținute | împreună | economia față de (0) |
|---|---|---|---|---|
| (0) S4 | 84,82 MB | 43,08 MB | 127,90 MB | — |
| M | 67,85 MB | 43,08 MB | 110,94 MB | 16,96 MB |
| R | 84,82 MB | 10,51 MB | 95,33 MB | 32,57 MB |
| **MR** | 67,85 MB | 10,51 MB | **78,37 MB** | **49,53 MB (−38,7 %)** |

Economia lui MR = exact suma (raport 1,0000): ating zone diferite (starea față de activări). **Limita:** partea M e după formulă (codul ține m și `acc` tot în tensori de 32 de biți,
doar rotunjiți), deci „se adună” la memorie e adevărat prin construcție; măsurat e doar că refacerea nu schimbă starea și 16 biții nu schimbă activările.
Din activările lui R, ~8,4 MB sunt ieșirea capului (4 × 128 × 4.096 numere): la modelul mic capul e cea mai mare bucată rămasă.

**Fără prag, bucla (aceeași măsurătoare):** activările lui L 59,89 MB (6 treceri) → cu refacerea **11,04 MB**, aproape cât S4 cu refacere (10,51). Adică refacerea
șterge aproape tot costul în activări al buclei, iar ce rămâne e economia ei de parametri și stare. Față de 6 straturi nelegate (S6: 5.820.416 greutăți; activări egale cu ale lui L,
fiindcă trecerile sunt aceleași — socotit, nemăsurat): fără refacere bucla ține cu **17,9 %** mai puțin (144,7 față de 176,3 MB), cu refacere cu **24,8 %** (95,9 față de 127,5 MB),
cu refacere + 16 biți cu 24,3 % (78,9 față de 104,2 MB). **Aici bucla și refacerea se ajută una pe alta** la memorie; la notă, bucla tot n-a dovedit nimic (B1, B2 (b), B4).

## Proba 3 — timpul (pas cu pas, intercalat, ordinea rotită, 40 de runde după 5 de încălzire, 2 fire)
| braț | S4: s / pas (mediana) | S4: față de (0), mediana (sferturile) | bucla: față de L, mediana (sferturile) |
|---|---|---|---|
| (0) | 0,391 | — | — (L: 0,379 s / pas) |
| M | 0,527 | +33,1 % (+23,2 … +45,6) | +20,7 % (+18,9 … +22,4) |
| R | 0,497 | +25,2 % (+15,3 … +40,8) | +24,0 % (+22,9 … +26,4) |
| MR | 0,607 | **+54,7 %** (+46,6 … +69,2) | **+44,2 %** (+41,7 … +46,8) |

Costul lui R (+25 %) e în intervalul lui `e25-sim-c` (+29 % la 12 × 256). Costul lui M e **al procesorului**: rotunjirea e făcută în Python, tensor cu tensor, cu numărătoarea
pierderilor; pe placă ar intra în `opt_step` / adunarea micro-loturilor (PRESUPUS, nemăsurat). Sferturile sunt largi (mașina din nor își schimbă viteza).

## Proba 4 — bucla + 16 biți (LM, 1.500 de pași, felia, 3 semințe) față de L din B2
| braț | semințele (1; 2; 3) | media | zgomotul | cel mai bun punct de pe drum (media) |
|---|---|---|---|---|
| L (B2, 32 de biți, lotul întreg) | 2,9437; 2,9243; 2,9183 | 2,9287 | 0,0254 | 2,6456 |
| **LM** (m și `acc` pe 16 biți, 4 loturi mici) | 2,9537; 2,9260; 2,9425 | **2,9407** | 0,0277 | 2,6555 |
- **Cu litera pragului: TRECE** (+0,0120 < 0,0254; niciun infinit: cel mai mare |`acc`| 12,4 la sămânța 1, la vârful de normă, apoi 0,56 și 0,25; |m| ≤ 0,058).
- **Dar LM e mai slab în toate 3 semințele** (+0,010; +0,002; +0,024) și la cel mai bun punct (+0,010). Pe S4, M16 (3) dădea +0,0025 (`e25-sim-b`); aici +0,012, de ~5 ori mai mult,
  însă pe text repetat, cu zgomot de 8 ori mai mare. Deci „ține nota” e **nedovedit în ambele sensuri**, nu „egal”. Pierderile la zero la scriere: m 0,25 %, `acc` 0,64–0,76 %
  (pe S4: 0,16 % și 0,60 %): ceva mai multe la buclă.
- O abatere de montaj (scrisă de la început în predicție, „față de L din B2”): L din B2 a mers cu lotul întreg, LM cu 4 loturi mici (cum cere M16). Pe S4 diferența
  dintre cele două feluri a fost sub 10⁻⁴ (paza lui SIM-B), deci nu explică +0,012; dar nu e o comparație cu un singur lucru schimbat.

## Verdictul pasului 5
- **Refacerea (k = 2) și 16 biții (m, `acc`) se adună**, pe model obișnuit și pe buclă: la bit (refacerea nu schimbă nimic din ce face rotunjirea), memoria exact suma, timpul cel mult suma.
  Nu se mănâncă între ele. Combinația care rămâne de dus mai departe (de Cyber-GPU / Kronos, nu de noi): **M16 (3) + refacerea k = 2**.
- **Bucla** intră cu 16 biții și cu refacerea fără să strice nimic numeric (la bit, niciun infinit), iar refacerea îi face economia de memorie mai mare (24,8 % față de 17,9 % față de S6).
  Dar la notă bucla n-a dovedit niciun câștig al ei (B1 pică, B2 (b) nedovedit, B2 (a) și B4 trec doar din mai puțini pași pe text repetat), iar cu 16 biți e puțin mai slabă (nedovedit).
  După regula „combinațiile celor care au trecut singure”, bucla a intrat doar cu litera lui B4; eu n-aș sprijini pe ea o hotărâre.

## Față de ce am crezut (`PREDICTIE.md`)
- Proba 1: la bit (95 %) → la bit, pe ambele modele. Proba 2: 0,98 … 1,02 (97 %) → 1,0000. Activările: am zis ~40 → 12 MB, a ieșit 43,1 → 10,5.
- Proba 3: R +25 … +35 % → +25,2 %; M +5 … +30 % → **+33,1 %** (peste, rotunjirea în Python e mai scumpă decât credeam); MR „suma ± 5” → +54,7 față de suma +58,3: se adună.
- Bucla: credeam că B4 trece ~30 % și că bucla nu intră; B4 a trecut (din mai puțini pași), deci a intrat. Proba 4: LM trece 75 % → trece, dar mai slab în 3 / 3 semințe (n-am prezis semnul). Timpul pe buclă: n-am prezis cifre; M e mai ieftin pe buclă (+21 %), fiindcă rotunjirea e aceeași, iar pasul e mai lung.

## Ce nu spune proba
- Nimic despre placă: acolo rotunjirea pe f16 și refacerea sunt alte programe; c-ul motorului (ce ține un strat) îl dă Cyber-GPU, nu modelul mic.
- „La bit” e pe procesor, cu un fir și cu aceleași programe la a doua trecere. Pe placă ține doar dacă drumul înainte refăcut dă aceiași biți (**probabil**, nu sigur; vezi `e25-sim-c`).
- Memoria lui M e după formulă; nimic nu s-a cumpărat cu memoria eliberată (întrebarea „la aceeași memorie, ce model?” e a lui SIM-A3, închisă ca informativă).
- Socoteala la 12 × 768, din cifrele deja predate (nu din proba asta): M16 (3) eliberează 4 octeți × 98.032.128 = **374,0 MiB**, refacerea k = 2 **~1.389 MiB** (c = 16 al modelului mic),
  împreună **~1.763 MiB**, care se adună (ating zone diferite); timpul: +29 % al refacerii (`e25-sim-c`) plus cât costă rotunjirea pe placă (necunoscut aici).
