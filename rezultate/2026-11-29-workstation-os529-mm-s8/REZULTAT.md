# os-529 — C-169 I2: `mm_s8` (înmulțirea pe întregi de 8 biți) pe formele #513 — CORECTĂ, dar încă LENTĂ

- Rulat: 29 nov ~21:15–21:36, `ceas 70`, nucleul os-529 (`6e75b44`), rândul `--mm-tc … --mm-tc-doar-dw --mm-tc-s8`. Sursa: `rezultate/os-automat/2026-11-29/ciclu-auto-20261129-2136.txt`, `gpu-jurnal-252.txt`. Lanțul 1 241 s, **0 seturi în afara ferestrei**.
- **53 / 53 seturi ACEIAȘI BIȚI** (50 mici cu toate cele 8 opțiuni, extremele −128×−128 / −128×127, plus cele 3 forme mari #513 în VRAM, garda neatinsă).

| formă | `mm_s8` (primul, tiparul vechi 128×128) | cel mai bun f16 azi (v9 @100k) | `mm_tc` (primul f16) |
|---|---|---|---|
| qkv-513 6144×2304×768 | **5,58 ms (3,9 TOPS)** | 0,834 ms (~26 TFLOP/s) | ~21,1 ms |
| dX 6144×768×2304 | **5,55 ms (3,9 TOPS)** | 0,829 ms | ~21,0 ms |
| dW 2304×768×6144 | **7,40 ms (2,9 TOPS)** | 1,365 ms (măsurat și aici) | ~21,3 ms |

- **Predicția centrului (scrisă 17:10) RATATĂ:** am zis qkv 0,6–1,0 ms; placa dă 5,58 ms, de ~6,7 ori mai lent decât v9. `mm_s8` e de ~3,8 ori mai rapid decât primul `mm_tc` (f16), adică e la nivelul unei generații vechi de program: tiparul `mm_tc128` din 25 nov, cu felii încărcate octet cu octet (riscul scris de OS în planul P6-284).
- **Ce înseamnă:** circuitele pe 8 biți calculează corect pe placa noastră (I1 + I2 bit cu bit). Viteza depinde acum doar de program: lui `mm_s8` îi lipsesc tot ce a făcut v5 → v9 rapide (citiri late de 16 octeți, `ldmatrix`, trepte de memorie comună cu `cp.async`, 100 KiB, bloc lat). **Poarta P-I se judecă abia după I3**, cum scrie planul.
