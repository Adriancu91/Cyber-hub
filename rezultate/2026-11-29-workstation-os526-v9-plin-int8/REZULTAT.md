# os-526 — v9 „după umplere” în pas (P6-282, PREDARE P3o) + prima probă int8 pe placă (C-169 I1)

- Rulat: 29 nov ~17:35–18:00, `ceas 70`, nucleul os-526 (`7f7c371`), 4 rânduri, **toate au rulat** (E10 nu s-a repetat: rândul 2 a mers de data asta). Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-247…250.txt`, `ciclu-auto-20261129-1739/1744/1750/1753.txt`.

## C-168 — v9 „plin”
| rând | ce | ms pe pas placă | simb/s |
|---|---|---|---|
| (1) lot 2 `--pas-v9-plin` | regula după umplere = 1, 13 `v9_nt` lat + 37 `v9_tn` lat; **oracolul = ACELEAȘI NUMERE** | 46,87 | 21 847 |
| (2) martor lot 6 `--pas-treapta` (= os-524) | | 111,75 | 27 490 |
| (3) lot 6 `--pas-v9-plin` | 13 + 37 lansări late | **109,89** | **27 955** |
| record (os-525 `--pas-dw-lat`) | | 109,03 | 28 175 |

- `--pas-v9-plin` e cu −1,86 ms mai rapid decât martorul, dar **cu +0,86 ms mai lent decât `--pas-dw-lat` (os-525)**. Deci lățirea tuturor celor 13 + 37 de lansări nu ajută peste ce dădea deja capul lat; nu e record. Predicțiile U5 / U6 le compară Cyber-GPU. „NU TRECE” la lot 6 e verdictul obișnuit al lot 6 pe loturile sintetice (ca la os-522 / os-524 / os-525).

## C-169 I1 — `mma16_s8`, înmulțirea pe întregi de 8 biți pe circuitele speciale: **TRECE**
- **11 / 11 seturi ACEIAȘI BIȚI ca oracolul** (8 aleatoare + −128×−128, −128×127, identitatea); timp median 8 192 ns pe o trimitere (un singur warp — timpul nu spune nimic despre viteză, doar că merge).
- Primul program pe 8 biți rulat vreodată pe placa noastră. Poarta pentru I2 (`mm_s8` pe formele #513) e deschisă.
