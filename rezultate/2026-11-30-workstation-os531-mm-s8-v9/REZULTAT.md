# os-531 — C-169 I3: `mm_s8` pe scheletul v9 — **POARTA P-I TRECUTĂ pe 3 din 3** (×2,6 … ×5,1 față de cel mai bun f16)

- Rulat 30 nov ~03:05–03:28, `ceas 70`, nucleul os-531 (`6b514d9`), rândul `--mm-tc … --mm-tc-s8 --mm-tc-s8-v9`. Lanțul 1 332 s, **0 seturi în afara ferestrei**. Sursa: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-0328.txt`.
- **36 / 36 rulări ACEIAȘI BIȚI** ca oracolul (27 pe seturi mici + 9 mari), garda neatinsă peste tot.

| formă #513 | cel mai bun f16 (v9 @100k) | `mm_s8_v9n_nt` @100k | câștig | `mm_s8_v9_nt` @100k (lat) | `mm_s8_v9n_nt` @64k | poarta P-I |
|---|---|---|---|---|---|---|
| qkv 6144×2304×768 | 0,834 ms | **0,320 ms (68 TOPS)** | **×2,61** | 0,391 | 0,392 | ≤ 0,556 ✓ |
| dX 6144×768×2304 | 0,829 ms | **0,242 ms (90 TOPS)** | **×3,43** | 0,351 | 0,309 | ≤ 0,553 ✓ |
| dW 2304×768×6144 | 1,365 ms | **0,268 ms (81 TOPS)** | **×5,09** | 0,472 | 0,375 | ≤ 0,910 ✓ |

- Primul `mm_s8` (os-529, tiparul vechi): 5,58 / 5,55 / 7,40 ms → pe scheletul v9 de **17–28 de ori mai rapid**.
- Predicția centrului pentru I3 (scrisă 29 nov 17:10): qkv 0,30–0,45 ms — **0,320 ✓**.
- **Ce NU spune încă:** (1) în pas, operanzii trebuie rotunjiți la 8 biți înainte (o trecere în plus de citit / scris, nemăsurată); (2) la dW proba a ținut B ca [n, k] — în pas, aranjarea poate cere o transpunere; (3) **dacă Kronos învață la fel de bine pe 8 biți se află abia la poarta P-II** (laboratorul S144). Viteza unei înmulțiri singure ≠ viteza pasului.
- Socoteala (DEDUS): înmulțirile f16 din pasul lot 6 ≈ 70–76 ms din ~109. La ×2,6–5 pe ele, plus costul rotunjirii, pasul ar coborî spre ~55–70 ms ⇒ **~44 000–56 000 simb/s, adică ×1,1–1,4 față de Windows** — de confirmat pe placă, după P-II.

## Confirmare (pornirea de la 03:47, același nucleu, `ciclu-auto-20261130-0413.txt`)
| formă | prima rulare | a doua | 
|---|---|---|
| qkv | 0,320 ms (68,0 TOPS) | **0,318 ms (68,5 TOPS)** |
| dX | 0,242 ms (89,9 TOPS) | **0,242 ms (90,0 TOPS)** |
| dW | 0,268 ms (81,1 TOPS) | **0,268 ms (81,2 TOPS)** |
- Aceleași cifre la ±1 %, iar ambele rulări au fost în fereastra de viteză (0 seturi afară). **Rezultatul e confirmat.**
