# Pasul 3 — Viteza: primele 5 locuri de câștig

**e25-revizie-motor · 23 dec 2026 · doar citire și socoteli; nicio cifră de aici n-a rulat.** Toate estimările sunt DEDUSE din
profilul MĂSURAT din `HARTA-PAS.md` (lot 6, 70,5 ms; forma lui Kronos 6 × 4, 273,4 ms) și au o marjă de ±50 %.
„% din pas” = cât s-ar scurta pasul lui Kronos. Un câștig pe micro-lot are același procent la lot 6 și la 6 × 4.
**Am lăsat deoparte direcțiile închise sau parcate** (`stare/cyber-gpu.md`; `docs/IMPLEMENTATION_STATUS.md` §5 din Cyber-GPU):
A2, B, F1, D1, `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2`, `d3q`, înregistratorul de pas, rotunjirile activărilor
înainte, C-180, „maximele” 2b, `-wsf` / `-wsu`, Adam bf16. Zonele comune (C-205) sunt deja propuse; mai jos sunt folosite ca bază, nu socotite.

| # | Locul | Câștig (DEDUS) | Risc | Aceiași biți? |
|---|---|---|---|---|
| 1 | Atenția F7: proba care desparte cauza (I2) | **−9 %** (−6,4 ms MĂSURAT la lot 6) | mediu | nu (e alt calcul) |
| 2 | Perechile dY / X rotunjite cu scara de la micro-lotul trecut | **−9…−11 %** | **mare** | nu |
| 3 | dY-ul perechilor scris în f16, nu în f32 | **−3…−4 %** | mediu | nu (în toleranță) |
| 4 | Greutățile rotunjite o singură dată pe pas, nu la fiecare micro-lot | **−2,0 %** | **mic** | **da** |
| 5 | Adunarea gradientului în coada produselor (fără `vadd` și fără `g` separat) | **−1,6 %** + 374 MiB | mediu | nu (alt ordin al sumelor) |

## 1. Atenția F7 — proba de cauză, cu perechea qkv în f16 (−9 %)

- **De ce:** atenția ia 20,6 % din pas și merge la ~20 % din plafon. F7 a dat pe placă −6,4 ms (os-630), dar regula LL a picat:
  norma la pasul 4 iese cu +9,86 %. Cyber-GPU a lăsat trei ipoteze: I1 (atenția), I2 (rotunjirea pe 8 biți a perechii qkv),
  I3 (placa ≠ modelul).
- **Propunerea:** nu e un program nou, ci o probă care desparte I2. Același rând F7, cu **perechile qkv (dX, dW) pe drumul f16** de
  dinaintea lui `--pas-q8`. Programele f16 există; lista în care doar qkv rămâne pe f16 e de scris. Dacă abaterea normei la pasul 4 scade sub 1 %, cauza e I2: F7 poate intra cu qkv
  pe f16 (pierdem ~0,5–1 ms din cele 6,4).
- **Risc:** mediu. Cyber-GPU scrie că orice continuare F7 = plan nou, **doar cu comandă**. Aici e doar ideea.
- **Proba (SIMULARE, apoi placa):** normele pe grupuri la pașii 1–10 (`f7_long::grad_groups`, există), F7 + qkv f16 față de
  martorul cu qkv f16. Predicția noastră: abaterea scade sub 2 % (55 %).

## 2. Scara de la micro-lotul trecut pentru perechile dY / X (−9…−11 %, risc mare)

- **De ce:** rotunjirile perechilor (`q8_wmax` + `q8_wq`, ~7,5 ms fără greutăți) citesc de două ori, în f32, ce tocmai au scris
  producătorii. Asta e trafic de memorie, nu calcul.
- **Propunerea:** producătorul fiecărui dY / X rotunjește direct în int8, cu scara (maximul pe rând / coloană) **din micro-lotul
  trecut** × o marjă (de ex. 1,25). Scrie și maximul nou, pentru micro-lotul următor. Valorile peste scară se taie la ±127 și se
  **numără**: dacă proporția trece de un prag, pasul se reface cu drumul de azi. Primul micro-lot al rulării merge pe drumul de azi.
- **Risc:** mare. Tăierea la ±127 e tocmai felul de greșeală care strică învățarea fără eroare (vezi K3 din `CORECTITUDINE.md`).
  Maximul pe coloană al lui dW se schimbă de la un lot la altul. Contorul de tăieri e obligatoriu.
- **Proba (SIMULARE pe date reale, procesor):** pe 200 de pași de la 12 × 768, proporția valorilor tăiate (prag scris înainte:
  ≤ 1e-4) și diferența de pierdere față de drumul de azi (pragul M-1a: ≤ 0,002). Predicția noastră: tăierile trec pentru X, dar
  nu pentru dY-ul capului de atenție (40 %).

## 3. dY-ul perechilor în f16 (−3…−4 %)

- **De ce:** din cele ~37,7 M valori pe strat ale perechilor, ~56 % sunt dY. Ele sunt scrise în f32 doar ca să fie citite de două
  ori de rotunjire. Pasul de int8 e de ~100 de ori mai mare decât eroarea f16.
- **Propunerea:** producătorii dY (`_gelu_pm`, `ln_back_res`, atenția înapoi) scriu f16 acolo unde singurii cititori sunt `q8_wmax`,
  `q8_wq` și sumele pe coloane (acestea adună tot în f32). Se câștigă jumătate din citiri și din scrieri: ~−2,6 ms la lot 6 (DEDUS).
- **Risc:** mediu. Rotunjirea dublă (f32 → f16 → int8) poate muta o valoare aflată exact la jumătate. Biții se schimbă, dar
  rămân în toleranța oracolului. Trebuie verificat că niciun alt program nu citește acele dY în f32.
- **Proba:** SIMULARE: oracolul Q3 al lui Kronos (pasul 1 ≤ 2e-4, pașii 2–10 ≤ 2e-3, ca la `--pas-q8`). Pe placă: −1,5…−3,5 ms
  la lot 6, aceleași 10 pierderi în toleranță.

## 4. Greutățile rotunjite o dată pe pas (−2,0 %, aceiași biți)

- **De ce:** în forma 6 × 4, fiecare dintre cele 4 lanțuri își face singur copiile int8 ale greutăților (etapa „q8”, 1,63 ms) și
  `f16_copy` (0,17 ms). Greutățile **nu se schimbă** până la `opt_step`, deci 3 din cele 4 rânduri sunt muncă dublă. Asta face
  3 × 1,80 = **5,4 ms din 273,4**. Probabil (din forma listei: tot ce e înaintea tăieturii `opt:` intră în fiecare lanț).
- **Propunerea:** cu zonele comune (C-205), lanțurile 2…4 sar peste cele 3 lansări „q8” și peste `f16_copy`. Lista se taie și la
  început, nu doar la `opt:`. Pe un singur lanț nu se schimbă nimic.
- **Risc:** mic. Aceleași valori citite, aceiași biți. Singura grijă e ca zona copiilor să nu fie rescrisă de alt lanț. Cu zonele
  comune nu e.
- **Proba:** SIMULARE, modelul mic, 5 pași 6 × 4 (sau 2 × 4): pierderile, gradientul pasului 1 și greutățile = drumul de azi **bit
  cu bit**. Pe placă: forma lui Kronos 200 de pași −4…−6 ms, pierderile la bit cu martorul (aceeași pornire).

## 5. Adunarea în coada produselor dW (−1,6 % și −374 MiB)

- **De ce:** la 6 × 4, cele 3 adunări pe tot gradientul (`acc = acc + g`, `g = acc + g`) mută ~3,5 GB (DEDUS ~6,3 ms pe pas). În plus,
  `g` și `acc` ocupă împreună 747 MiB.
- **Propunerea:** produsele dW (8 biți, capul f16), `colsum_tab` și `emb_back` (are deja „Add”) primesc un mod „adună în acc”:
  `C = acc + produs`, cu primul micro-lot pe „scrie”. Dispar `vadd`-urile și bufferul `g` separat. Costul: încă o citire a lui
  `acc` în coadă (~0,6 ms pe micro-lot).
- **Risc:** mediu. Biții se schimbă (alt ordin al sumelor). Fiecare producător de gradient are nevoie de varianta lui. Contractul
  „micro-lotul 0 scrie” e chiar greșeala K4 din `CORECTITUDINE.md`, deci are nevoie de aceeași pază.
- **Proba:** SIMULARE: gradientul pasului 1 = suma oracolului pe 4 micro-loturi (toleranța f32 de azi). Pe placă, ca la M-1a:
  200 de pași, |Δ pierdere| ≤ 0,002, −3…−6 ms pe pas, +374 MiB liberi.

## Ce n-am pus în primele 5 (și de ce)

- **Optimizatorul** (7,8 % la lot 6, 2 % la 6 × 4) mută deja ~2,9 GB la viteza memoriei. Doar Adam bf16 ar scurta, și e parcat.
- **Sumele bias în coada producătorilor dY:** `colsum_part` are 3,43 ms, dar sumele γ/β ale LayerNorm au fost încercate (`-lns`, închis).
  Rămân doar bias-urile cu producător `_pm`, sub 1 ms (DEDUS).
- **Lot mai mare** (lot 9 = −5,4 % pe simbol): 12 × 2 nu încape nici cu zonele comune (lipsesc ~3 GiB). Pasul 4 spune ce ar trebui.
- **Corecția K1** (tăierea la 1,0) nu schimbă viteza, dar trebuie făcută **înaintea** oricărei probe lungi de mai sus, ca
  martorul și varianta să aibă rețeta lui Kronos.
