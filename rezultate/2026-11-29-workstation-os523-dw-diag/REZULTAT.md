# os-523 — dW scurt în fereastră + proba de diagnostic P3l (C-168 p.3)

- Rulat: 29 nov ~12:15–12:55, `ceas 70`, nucleul os-523 (`a7341e5`). Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-234.txt` (dW) și `gpu-jurnal-235.txt` (diag). 0 seturi în afara ferestrei, 0 „NU TRECE”, toate aceiași biți.

## Rândul 1 — dW (qkv-513-dw), acum în fereastră

| program | @64k | @100k |
|---|---|---|
| v8n | 1,464 ms | 1,477 |
| v8r | 1,546 | 1,546 |
| v9_tn | 1,830 | **1,371** |
| v9n_tn | 1,634 | 1,442 |

→ **la 100 KiB, v9_tn bate v8n pe dW cu −6 %.** Cu qkv (−15 %) și dX (−10 %), v9 @100k e acum cel mai rapid pe toate trei formele lotului 6.

## Rândul 2 — diagnostic pe qkv-513 cu operanzi repetați (martor v9n_nt)

| variantă | @64k | @100k | față de martor @64k / @100k | prezis |
|---|---|---|---|---|
| martor v9n_nt | 1,141 | 0,902 | — | — |
| d1_l1 | 0,921 | 0,860 | −19 % / −5 % | E2 −15…−35 % |
| d2_nosts | 0,830 | 0,822 | −27 % / −9 % (−10 % / −4 % față de d1) | E3 încă −5…−20 % |
| d3_noldg | 0,596 | **0,539** | −48 % / −40 % | E4 ≤ 0,57 ms ✓ |

- E1 ✓ (fără eroare, aceiași biți). E2 ✓ la 64k, sub prag la 100k. E3 ✓ la 64k, la limită la 100k. **E4 ✓.**
- Citire simplă: fără încărcările din memoria mare a plăcii (d3), înmulțirea merge cu ~40 % mai repede → **frâna rămasă e așteptarea datelor din memorie**, nu calculul. Interpretarea fină o face Cyber-GPU.
