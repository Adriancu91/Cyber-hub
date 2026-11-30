# os-535 — C-168 v10 F2: operanzii pe 16 biți în memoria plăcii (`--mm-tc-f16`) — POARTA G-v10 TRECUTĂ

- Rulat 30 nov 14:30–14:41, `ceas 60`, nucleul os-535 (`81bd97e`), rândul `test-placa --tablou-viteza --mm-tc --mm-tc-f16`. Sursa: `rezultate/os-automat/2026-11-30/gpu-jurnal-290.txt` (17 / 17 pași, 0 „NU TRECE”).
- 40 / 40 seturi mici aceiași biți; pe qkv-513 @100k v10 dă aceiași biți ca v9.

| qkv-513 @100k | timp | TFLOP/s | prezis de Cyber-GPU |
|---|---|---|---|
| `mm_tc_v9n_nt` (martor) | 0,894 ms | 24,3 | — |
| `mm_tc_v9_nt` (martor, cel mai bun v9) | 0,832 ms | 26,1 | — |
| **`mm_tc_v10n_nt`** | **0,684 ms** | **31,8** | 0,70–0,82 ✓ (puțin mai bine) |
| `mm_tc_v10_nt` | 0,703 ms | 30,9 | 0,66–0,76 ✓ |

- **Cel mai bun v10 = 822 ‰ din cel mai bun v9 (−18 %)**; poarta G-v10 (≤ 950 ‰) trecută. Modelul „timpul urmează octeții citiți” se confirmă a doua oară (după `mm_s8`).
- Rândul nu a cerut `--viteza-1800` (probă scurtă, în fereastra de 600 s). dX / dW pe v10 și v10 în pas: nemăsurate încă.
