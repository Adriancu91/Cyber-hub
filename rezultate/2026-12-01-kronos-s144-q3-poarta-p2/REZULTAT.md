# S144 B Q3 — poarta P-II (antrenare cu înmulțirile pe 8 biți)

Laboratorul Kronos (Windows + PyTorch), 30 nov 18:33–21:08 antrenarea (2 865 pași = baza S135 (0), 5 856 MB, 63 °C). Examenele au căzut de două ori pe placă (`torch._int_mm`: CUBLAS_STATUS_NOT_SUPPORTED, n = 258); reîncercarea pe procesor 1 dec 02:29–04:14 (cod 0). Cifrele: `C:\Kronos\cyberspace\lucru\laborator\S144_Q3\examene.json` (citite de centru din `lucru/cascada/S144_ex_cpu.log`).

| | Q3 (8 biți) | Baza S135 (0) | Prag P-II | |
|---|---|---|---|---|
| română (bpb) | **1,5314** | 1,5343 | ≤ 1,5443 | ține (chiar −0,0029) |
| `examen_bpb` (val) | **0,5400** | 0,5444 | ≤ 0,5494 | ține (−0,0044) |
| r1 instrucțiuni | 35,63 | — | — | — |

- **Verdict centrului după GHID §3: poarta P-II TRECUTĂ** — învățarea cu înmulțirile pe 8 biți nu pierde nimic față de baza f16 (diferențele sunt în zgomotul măsurat, z ≈ 0,003).
- Verdictul oficial îl scrie Kronos în raportul S144 B (pragurile din pre-înregistrare); dacă diferă, contează al lor.
- Urmarea (GHID §3): **prioritatea 1 pe placă devine pasul pe 8 biți** (Release-urile S2 / S3 ale Cyber-GPU / OS); C-169 III / IV rămân cum sunt.
- Atenție tehnică: examenele pe placă în PyTorch cer lungimi multiplu de 8 la `_int_mm` — de reparat în unealta de examene (nu în `kronos/`), cu „da”-ul lui Adrian.
