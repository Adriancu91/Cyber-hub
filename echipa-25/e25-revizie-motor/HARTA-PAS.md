# Pasul 1 — Harta pasului de antrenare (unde se duce timpul)

**e25-revizie-motor · 23 dec 2026 · citire de cifre și socoteli pe procesor, nimic rulat pe placă.**
Etichete: MĂSURAT = cifră dintr-un raport de pe placă (din hub); CALCUL = aritmetică pe cifre măsurate; DEDUS = estimare.

## 1. Sursa cifrelor

- **Profilul pe programe** (singurul profil întreg al pasului pe 8 biți din ultimele zile; rulările automate au profilul „sărit”):
  `rezultate/os-automat/2026-12-19/ciclu-20261219-1123.txt`, rândurile 815–860 (comanda Q-1, cand-766a, OS `cc2afbf`,
  cyber-gpu `e475dbb`): #513 12 × 768, **lot 6 × 512**, date sintetice, **70 514 µs pe pas, 494 de lansări, mediana pe 400 de pași**.
  E lanțul implicit de azi (`--pas-q8` cu v10, cap, v3, `-wq`, `-wqa`, `-cst`, `-pmax`, A1). Martorul os-630 (70,334 ms) diferă cu 0,3 %.
- **Forma lui Kronos** (lot 6 × adunare 4): `rezultate/os-automat/2026-12-23/ciclu-auto-20261223-1114.txt`, rândurile 354–494:
  **~273,4 ms pe pas** (placa), „pasul întreg” ≈ placa (de ex. 273 189 față de 273 361 µs la pasul 78 000).
- Recordul 46 016 simb/s (`placa/record.json`) e la **lot 9** (100,1 ms, 4 608 simboluri): aceeași rețetă a pasului, lot mai mare.

## 2. Pasul la lot 6 (70,5 ms), pe bucăți — MĂSURAT, grupat de noi

| Bucata (programele) | ms | din pas |
|---|---|---|
| A. Înmulțirile Linear pe 8 biți: `mm_s8_v9n_nt_rs` (96), `_geluf_pm`, `_gelu_pm`, `_res` (144 de produse) | 22,81 | **32,3 %** |
| B. Atenția: dS `attn_back_tile0_tc_v4` 5,88 + dQKV `attn_back_tile_tc16_v4` 5,48 + înainte `attn_fwd_tc` 3,14 | 14,49 | **20,6 %** |
| C. Rotunjirile pe 8 biți: `q8_wq` 6,51 (49) + `q8_wmax` 2,61 + `q8_rows` 1,85 + `q8_wscale` / `_g` 0,98 | 11,94 | **16,9 %** |
| D. Capul (f16): `mm_tc_v10n_nn_t2` 2,50 + `mm_tc_v10_nt` 2,41 + `mm_tc_v10_tn` 2,13 + eroarea `xent_o16` 1,25 | 8,29 | **11,8 %** |
| E. Optimizatorul: `opt_step` 4,79 + `gnorm` 0,73 | 5,52 | **7,8 %** |
| G. LayerNorm: `ln_back_res` 1,95 + `ln_fwd_q8` 1,47 + restul 0,12 | 3,55 | **5,0 %** |
| F. Sumele pe coloane (bias, γ/β ale LayerNorm): `colsum_part` 3,43 (73) + `colsum_tab` 0,06 | 3,49 | **4,9 %** |
| H. Restul: `f16_copy`, `emb_back`, `emb_fwd`, `copy_b128` (lotul) | 0,39 | 0,6 % |
| **Suma programelor** | **70,48** | 99,95 % (33 µs = golurile dintre lansări care nu intră în profil) |

Din bucata C, copiile int8 ale **greutăților** (etapa „q8”, 3 lansări) sunt **1,63 ms (2,3 %)**; restul de ~10,3 ms (14,6 %) sunt
rotunjirile perechilor dY / X (48 de perechi) și ale rândurilor. Pe etape (MĂSURAT): înapoi 62,1 %, înainte 25,5 %, opt 7,8 %,
q8 2,3 %, eroarea 1,7 %, f16 0,2 %.

**Cât de bine lucrează fiecare bucată** (CALCUL: operațiile numărate de noi din forma modelului, împărțite la timpul măsurat):
- A: 12 straturi × 7,08 M greutăți × 2 × 3 produse × 3 072 simboluri = 1,57 Top în 22,8 ms → **~69 Top/s pe 8 biți**.
- D: 3 produse × 77,3 GFLOP = 232 GFLOP în 7,0 ms → **~33 TFLOP/s** (Cyber-GPU, C-178: 77–91 % din plafonul măsurat d3 = 40,3).
- B: Cyber-GPU (C-178 §1) numără ~114 GFLOP în 14,5 ms → **~7,9 TFLOP/s ≈ 20 % din d3**: atenția e bucata cea mai ineficientă.
- C și F sunt bucăți care doar citesc / scriu memorie (fără înmulțiri). Perechile dY / X (`q8_wmax` + `q8_wq`, 9,1 ms) ating
  ~37,7 M valori pe strat × 12 straturi; citite de două ori în f32 și scrise în int8, asta înseamnă ~3–4,5 GB (DEDUS), adică
  330–500 GB/s. E aproape de viteza copierii măsurate (`kc` 280 GB/s copiați = ~560 GB/s citit + scris). Se câștigă doar mutând
  **mai puțini octeți**, nu cu un program mai rapid.

## 3. Pasul lui Kronos (6 × 4 = 24 de ferestre, 273,4 ms) — CALCUL din profilul de mai sus

| Bucata | ms | din pas | Cum |
|---|---|---|---|
| 4 × (înainte + înapoi), fără optimizator | 259,8 | 95,1 % | 4 × (70,48 − 5,52) |
| … din care copiile int8 ale greutăților + `f16_copy`, refăcute la fiecare micro-lot | 7,2 | 2,6 % | 4 × (1,63 + 0,17); greutățile nu se schimbă în pas |
| Optimizatorul, o dată pe pas | 5,5 | 2,0 % | MĂSURAT la lot 6 |
| Adunările gradientului (`acc = acc + g` × 2, `g = acc + g` × 1) | ~6,3 | ~2,3 % | DEDUS: 3 × 1,18 GB la ~560 GB/s |
| Neexplicat | ~1,8 | ~0,6 % | 273,4 − 259,8 − 5,5 − 6,3 |

- **Procesorul e ascuns complet:** în fiecare pas procesorul așteaptă placa ~200 ms din 273 („așteptarea părților”, rândurile 499–563
  ale raportului din 23 dec 11:14); pregătirea pasului următor (~50 ms) se face în timp ce placa lucrează. Nu e niciun câștig de
  viteză pe partea procesorului: totul e pe placă.
- Pe simbol: lot 6 = 22,9 µs, lot 9 = 21,7 µs (−5,4 %). Lotul mai mare câștigă puțin, dar cere memorie (vezi `MEMORIA.md`).

## 4. Ce reiese, pe scurt

1. Jumătate din pas sunt înmulțirile (A + D = 44 %), care merg deja aproape de plafonul plăcii: acolo nu se mai câștigă mult.
2. **Atenția (21 %) lucrează la ~20 % din plafon**: e cel mai mare câștig posibil. Drumul cunoscut (F7, −6,4 ms) e oprit de regula LL;
   variantele A2, B, F1, D1 sunt închise.
3. **Rotunjirile + sumele pe coloane (22 %) sunt trafic de memorie**: aici se câștigă doar cu mai puțini octeți (pasul 3, locurile 1, 3, 4).
4. La forma lui Kronos se adaugă ~5 % muncă care se poate ocoli (greutățile rotunjite de 4 ori, adunările gradientului).
