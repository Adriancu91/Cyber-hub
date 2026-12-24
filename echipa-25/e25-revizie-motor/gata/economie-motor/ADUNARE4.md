# R-3 pe listele adunării pe 4, la forma nopții (golul lăsat deschis în `R3-COD.md` §4)

**e25-revizie-motor, sesiunea 21, 2026-12-25, 01:33–01:40 (ora României).** Cloud, fără placă. **SIMULARE pe procesor, doar gazda:** se fac
listele de comenzi și se verifică; nimic nu rulează și nimic nu e simulat la nivel de placă. Predicția, scrisă înainte: `PREDICTIE-ADUNARE4.md`.
Codul probei: `proba_adunare4.rs` (se lipește la capătul testului T517 al lor; în depozitul lor nu am trimis nimic, copia locală e refăcută).
**Pe ce:** Cyber-GPU `d52979c` (neschimbat de la sesiunea 20); OS `main` `49ad128` (R-3 încă nelegat).
**Citit în plus față de sesiunea 20:** OS `gpu_i14.rs` r. 16060-16260 (arena cu `acc` și zonele de lot A), 18780-18830 (lista cu
`step_mixed_accum`), 19430-19475 (lanțurile A0 … A2 și G), 22397-22440 (`micro_area_513`, `micro_plan_513`); Cyber-GPU
`v10_xent_o16.rs` r. 60-120 (`named_by`, refuzul „dY f32 e numit si de alta lansare”), `grad_accum.rs` r. 40-70, `train_step.rs` r. 4442-4466.

## 1. Rezultatul, față de predicție (toate 8 împlinite)
| # | Predicția | Ce a ieșit | |
|---|---|---|---|
| A1 | `check` trece pe A0, A1, A2, G (85 %) | **TRECE** pe toate patru | împlinită |
| A2 | o singură lansare tăcută pe lanț (85 %) | `quiet: 1` pe fiecare | împlinită |
| A3 | 487 de QMD-uri pe lanț (70 %) | 487 pe fiecare (807.424 o. de cbuf, 15.424 o. de tabele, ca T517) | împlinită |
| A4 | mutare pură; în fereastră doar câmpul erorii + src-ul copiei netrimise (75 %) | 0 cuvinte în afara mutării; în fereastră exact cele două (0x25938, 0x85200), pe fiecare lanț | împlinită |
| A5 | fereastra la începutul lui `acc`: PRIMITĂ de `with_dead_zones_out` (95 %) | PRIMITĂ | împlinită |
| A6 | …refuzată pe A0 (90 %) | **A0 nu se poate împacheta**: „v10 xent_o16: dY f32 e numit si de alta lansare” (înainte de `check`) | împlinită (refuzul vine din altă pază) |
| A7 | …trece pe G (65 %) | G: 487 QMD-uri, `check` TRECE | împlinită |
| A8 | fereastra la începutul zonei de lot A0: primită; A0 refuzat, G trece (60 %) | primită; **A0, A1, A2** nu se împachetează (același refuz); G trece | împlinită |
| — | cazul B din sesiunea 20 (fereastra la capătul arenei vechi = în `acc`, după începutul lui), nepredis | primită; A0, A1, A2 refuzate (același refuz); G trece | rezultat în plus |

Arena la forma nopții (lot 6, rezidentă): azi 4.689,95 MiB, cu R-3 4.461,95 MiB; `acc` coboară cu 228 MiB odată cu arena (`acc` e
lipit de capătul ei), iar zonele de lot A coboară cu el.

## 2. Ce înseamnă
- **Pe lanțurile nopții, R-3 rămâne mutare pură de adrese și cu adunarea pe 4. Sigur** (4 lanțuri, cuvânt cu cuvânt, plus `check`).
  Golul din `R3-COD.md` §4 („lista cu adunarea n-a trecut prin `check`”) e închis.
- **Z-5 e prins pe forma nopții, dar nu de `check`, ci de împachetarea lui A0. Sigur pentru cazurile probate** (fereastra în `acc` la
  început sau după el, fereastra în zonele de lot A): `named_by` din `xent_o16` refuză orice lansare care numește o adresă în primii 192 MiB
  ai ferestrei (`dlogits`); A0 scrie gradientul în `acc` (`pa.g = acc.acc`, OS r. 19469-19471), deci numește adrese din fereastră.
  Refuzul e vizibil și vine înaintea pasului 1, cu cuvintele de mai sus, nu cu numele R-3.
- **Unde Z-5 rămâne deschis (probabil, neprobat aici):**
  1. **Cu `--zone-comune`** (P6-600): A0 scrie în `g`, nu în `acc` (OS r. 19469: `if j == 0 && !shared_on`), deci niciun lanț nu numește
     `acc`. Doar copia `acc = g` și adunările `adunare:acc` / `adunare:final`, puse de OS după tăietură, îl numesc, și doar prin început
     (sesiunea 20, MINI). O fereastră în `acc`, după primul lui octet, ar trece și de împachetare, și de `check`. Noaptea de azi nu are
     zonele comune (are cele 3 copii ale zonelor: `ciclu-auto-20261224-2102.txt` r. 261, „3 copii ale zonelor lantului”), dar poarta lui 16 × 768 se socotește cu ele (`model_mare::budget(…, true)`, OS r. 16157).
  2. `named_by` se uită doar la **începutul** fiecărui argument și doar la partea `dlogits` a ferestrei: o zonă care începe înaintea
     ferestrei și intră în ea, sau una aflată doar în partea `dwide` (ultimii 36 MiB), nu e văzută de el.
- **Ce rămâne neschimbat:** propunerea din `R3-COD.md` §2 (intervalele mapate de OS date lui `check`, sau fereastra luată dintr-o gaură
  nemapată a împărțitorului de adrese). Proba de azi arată că fără ea paza ține pe noapte doar printr-o regulă care are alt scop.

## 3. Ce nu acoperă proba
Copiile lotului prin RAM (`--lot-prin-ram`), lansările adăugate de OS după tăietură (adunările, copia pierderilor), zonele comune,
`--pas-atentie-fa` (`with_flash`, vezi Z-7), copiile separate ale zonelor lanțurilor A la alte adrese (am pus aceleași adrese pentru toate
patru: `check` se uită doar la fereastră, deci nu schimbă răspunsul; probabil). Nimic din toate acestea nu e „merge pe placă”.

## 4. Pe scurt, pentru centru (→ cyber-gpu, cyber-universe)
`check` trece pe toate cele 4 lanțuri ale adunării pe 4 la forma nopții, iar R-3 e acolo tot mutare pură (sigur, probat pe procesor).
Z-5 e prins azi pe noapte de împachetarea lanțului A0 (refuz vizibil, înainte de pasul 1), dar **nu și cu `--zone-comune`** (probabil):
acolo rămâne nevoie de verificarea pe intervale din `R3-COD.md` §2 înainte ca R-3 să meargă împreună cu zonele comune (brațul B).
