# os-517 — proba `mm_tc_v9` (C-168 p.3) — corectă, dar MAI LENTĂ; X5 ratată

- Rulat: 29 nov ~01:21, `ceas 70`, nucleul os-517 (`1c55c09`); rândul `test-placa --tablou-viteza --viteza-1800 --mm-tc --mm-tc-v6 --mm-tc-v7 --mm-tc-v8 --mm-tc-v8r --mm-tc-v9 --mm-tc-64k --mm-tc-dxdw --mm-tc-doar-64k` (verificat cu `tools/verifica-rand.py`). Raportul citit de pe stick (`E:\auto\raport-20261129-0123.txt`; nu ajunsese încă în `os-automat/`).
- 0 seturi în afara ferestrei.
- `mm_tc_v9_nn@64k` (136 registre, blocuri de 256, 40 KiB comuni): **ACEIAȘI BIȚI** la qkv-513-dx (singura formă pe care o acceptă: transpunerile sunt fixate) → X4 CONFIRMATĂ pe forma rulată.
- **Timp dX: v9_nn 1,166 ms** față de v8r 0,934 / v8n 0,948 → **de ~1,25× mai lent**. X5 (0,70–0,80 ms, 27–31 TFLOP/s) **RATATĂ** — „sub 25 = modelul din §2 e greșit” (propunerea Cyber-GPU).
- Bănuială de verificat de Cyber-GPU: 136 de registre → mai puține grupuri pe SM (ocupare), care mănâncă câștigul din instrucțiunile tăiate.
- Sursa: `E:\auto\raport-20261129-0123.txt` (copiat de centru).
