# os-517 — proba `mm_tc_v9` (C-168 p.3) — corectă, dar MAI LENTĂ; X5 ratată

- Rulat: 29 nov ~01:21, `ceas 70`, nucleul os-517 (`1c55c09`); rândul `test-placa --tablou-viteza --viteza-1800 --mm-tc --mm-tc-v6 --mm-tc-v7 --mm-tc-v8 --mm-tc-v8r --mm-tc-v9 --mm-tc-64k --mm-tc-dxdw --mm-tc-doar-64k` (verificat cu `tools/verifica-rand.py`). Raportul citit de pe stick (`E:\auto\raport-20261129-0123.txt`; nu ajunsese încă în `os-automat/`).
- 0 seturi în afara ferestrei.
- `mm_tc_v9_nn@64k` (136 registre, blocuri de 256, 40 KiB comuni): **ACEIAȘI BIȚI** la qkv-513-dx (singura formă pe care o acceptă: transpunerile sunt fixate) → X4 CONFIRMATĂ pe forma rulată.
- **Timp dX: v9_nn 1,166 ms** față de v8r 0,934 / v8n 0,948 → **de ~1,25× mai lent**. X5 (0,70–0,80 ms, 27–31 TFLOP/s) **RATATĂ** — „sub 25 = modelul din §2 e greșit” (propunerea Cyber-GPU).
- Bănuială de verificat de Cyber-GPU: 136 de registre → mai puține grupuri pe SM (ocupare), care mănâncă câștigul din instrucțiunile tăiate.
- Sursa: `E:\auto\raport-20261129-0123.txt` (copiat de centru).

## Completare 29 nov 04:10 — toate cele șase programe (din raportul de pe stick; rândurile `kt` au doar qkv)

| program | registre | formă | timp @64k | cel mai bun de azi | verdict |
|---|---|---|---|---|---|
| v9_nt | 128 | qkv | 1,153 ms | v8r 0,981 | mai lent |
| v9n_nt | 160 | qkv | 1,135 ms | v8r 0,981 | mai lent |
| v9_nn | 136 | dX | 1,166 ms | v8r 0,934 / v8n 0,948 | mai lent |
| v9n_nn | 168 | dX | 0,997 ms | v8r 0,934 / v8n 0,948 | mai lent (~5 %) |
| v9_tn | 128 | dW | 1,818 ms | v8n 1,495 | mai lent |
| v9n_tn | 160 | dW | 1,631 ms | v8n 1,495 | mai lent |

Toate șase: aceiași biți (X4 confirmată). **Niciunul nu bate v8n/v8r pe nicio formă** → `--pas-v9` (os-519) nu are rost pe placă în forma de azi. Corectez rândul de mai sus: au rulat toate șase, fiecare pe forma lui.
