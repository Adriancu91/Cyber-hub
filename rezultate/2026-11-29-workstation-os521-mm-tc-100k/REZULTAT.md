# os-521 — proba `mm_tc` la treapta de 100 KiB (C-168 p.3, P3j) — v9 CÂȘTIGĂ la 100 KiB

- Rulat: 29 nov ~07:15–07:59, `ceas 70`, nucleul os-521 (`f1ec23b`); rândul `test-placa --tablou-viteza --viteza-1800 --mm-tc --mm-tc-v6 --mm-tc-v7 --mm-tc-v8 --mm-tc-v8r --mm-tc-v9 --mm-tc-64k --mm-tc-100k --mm-tc-dxdw --mm-tc-doar-64k`. Sursa: `rezultate/os-automat/2026-11-29/ciclu-auto-20261129-0759.txt` (jurnal `gpu-jurnal-228.txt`, 17 / 17 pași TREC).
- **Z4 CONFIRMATĂ:** placa a luat treapta de 100 KiB fără eroare; toate seturile au ACEIAȘI BIȚI (0 „NU TRECE”).
- **Z5 CONFIRMATĂ (pe qkv și dX):** v9n −16 % (dX) și −21 % (qkv) de la 64 la 100 KiB, în intervalul prezis −10…−25 %.
- **Atenție:** lanțul a ținut 2 610 s, peste fereastra de 1 800 s → **6 seturi afară, toate dW** (v8r, v9_tn, v9n_tn, la 64 și 100 KiB). Timpii dW de aici NU sunt valabili.

| formă | cel mai bun până azi | v9 @100k (cel mai bun) | câștig |
|---|---|---|---|
| qkv | v8r@64k 0,980 ms (22,2 TFLOP/s) | **v9_nt 0,834 ms (~26 TFLOP/s)** | **−15 %** |
| dX | v8r@64k 0,933 / v8n@100k 0,921 ms | **v9n_nn 0,829 ms** | **−10…−11 %** |
| dW | v8n@64k 1,488 ms | în afara ferestrei — de remăsurat | ? |

Celelalte @100k în fereastră: v9n_nt qkv 0,897; v9_nn dX 1,166 (fără câștig); v8n@100k qkv 1,107 / dX 0,921 / dW 1,497; v8r@100k qkv 1,073 / dX 0,950.

**Concluzie:** prima înmulțire care bate v8r/v8n pe formele lotului 6. Pasul următor: v9 @100k în pas (Cyber-GPU Z3 / Z6–Z7, deja în lucru) și o probă dW scurtă, care să încapă în fereastră.
