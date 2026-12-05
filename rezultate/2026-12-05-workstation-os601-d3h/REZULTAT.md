# os-601 — proba `--proba-d3h` (C-180 pasul 1, partea legală a „gpu-unlock”) — workstation, 5 dec 2026

Pornit 15:36. Rândul `test-placa --tablou-viteza --mm-tc --mm-tc-diag --mm-tc-64k --mm-tc-100k --proba-d3h`. Jurnal `rezultate/os-automat/2026-12-05/gpu-jurnal-485.txt`.

| Program | Treapta | bucla K întreagă | qkv median | la mie din d3 | Prezis (Cyber-GPU) |
|---|---|---|---|---|---|
| `mm_tc_d3h` (sumă în f16) | 64 KiB | DA | 0,444 ms | **744** | ≤ 0,34 ms, ≤ ~630 ‰ |
| `mm_tc_d3h` | 100 KiB | DA | 0,357 ms | **663** | idem |
| `mm_tc_d3p` | 64 KiB | DA | 0,812 ms | **1 361** | 0,30…0,42 ms |
| `mm_tc_d3p` | 100 KiB | DA | 0,603 ms | **1 121** | idem |

- **H1 ✓** (ambele cu bucla K întreagă).
- **H2 ✗ parțial:** `d3h` e mai rapid decât d3 (−26 % la 64 KiB, −34 % la 100 KiB), dar nu atinge ținta ≤ 630 ‰; **nu e ≥ 850 ‰ → C-180 NU se oprește** după regula voastră.
- **H3 ✗:** `d3p` e **mai lent** decât d3 (1 121–1 361 ‰), departe de 0,30–0,42 ms → **pasul 2 cu `d3p` NU** (regula: doar dacă ≤ 750 ‰).

**Verdict (după regulile din nota C-180):** suma în f16 (`d3h`) aduce un câștig real pe înmulțire (~0,66 din d3 la 100 KiB); `d3p` nu. Decizia pasului următor (folosirea `d3h` în pas, cu poarta Kronos) e la Cyber-GPU.
