# os-539 — v10 pe dX și dW (`--mm-tc --mm-tc-f16-dxdw`, P6-294, PREDAREA Cyber-GPU C-168 v10 F4a)

Predat de Kronos (K2) la ~07:01, înainte de S146 B R0; gata 07:11. Jurnal: `rezultate/os-automat/2026-12-01/ciclu-auto-20261201-0711.txt`.

**Corectitudine: 88 / 88 rulări cu aceiași biți** (80 pe seturi mici față de `mm_tc`, 8 pe dX / dW la mărimea pasului).

| qkv-513 @100k | cel mai bun v9 | cel mai bun v10 | v10 / v9 | Poarta (≤ 950 ‰) |
|---|---|---|---|---|
| **dX** | `v9n_nn` 0,829 ms (26,2 TFLOP/s) | `v10_nn` **0,656 ms** (33,1 TFLOP/s) | **792 ‰** | trece |
| **dW** | `v9_tn` 1,372 ms (15,9 TFLOP/s) | `v10_tn` **0,944 ms** (23,0 TFLOP/s) | **688 ‰** | trece |

- Cu qkv înainte (822 ‰, os-535), v10 e acum mai rapid pe toate cele trei înmulțiri mari ale pasului. dW câștigă cel mai mult (−31 %).
- Variantele `n` / `_t2` sunt mai lente decât cele simple la v10 (dX 0,684, dW 1,056) → în pas merg `v10_nn` și `v10_tn`.
- Următorul: **v10 pe dX și dW în pasul întreg** (F4b) — estimare a centrului: încă −1…−2 % pe pas peste recordul 28 404 (doar o parte a pasului sunt aceste înmulțiri); de măsurat cu martori în aceeași pornire.
