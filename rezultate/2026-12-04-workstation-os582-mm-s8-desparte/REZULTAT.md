# os-582 — `--mm-tc --mm-s8-desparte` (C-169 §63, în afara pasului) — workstation, 4 dec 2026

Pornit 15:36 (centru). Jurnal `rezultate/os-automat/2026-12-04/gpu-jurnal-445.txt`. Un rând.

- Seturi mici: **9 / 9 TREC** (D0 aceiași biți, D2 C neatins).
- Medianele pe formă (µs, D0 / D1 / D2):

| Forma | D0 | D1 | D2 |
|---|---|---|---|
| inainte-qkv | 173,0 | 79,6 | 57,0 |
| dx-qkv | 125,7 | 29,5 | 17,7 |
| dx-out | 59,9 | 29,6 | 17,6 |
| dx-fc | 164,6 | 29,4 | 17,6 |
| dw-qkv | 147,1 | 26,8 | 16,1 |
| dw-out | 71,5 | 9,4 | 8,9 |
| dw-fc | 163,8 | 29,7 | 17,5 |
| dw-proj | 166,6 | 30,0 | 17,4 |

- Totaluri × 12: **D0 = 12,86 ms** (prezis 11,6–12,6 → puțin peste), **D1 = 3,17 ms** (prezis 2,6–5,5 ✓), **D2 = 2,04 ms**; D1 − D2 = 1,13 ms × 12.
- Lanț fără erori, placa sănătoasă.

**Verdict:** proba e validă (în afara pasului, doar măsurare). Cifrele merg la Cyber-GPU pentru decizia §63 (unde se pierde timpul în `mm_s8_v9n_nt_rs`).
