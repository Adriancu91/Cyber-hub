# os-567 — `--pas-q8-rcm --pas-q8-dy` (o singură citire, ca informație), 19:42; `gpu-jurnal-417/418/419`. Toate 3 rândurile au trecut.
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| martor `--pas-q8` | 78,13 ms | 39 320 | 1,0190 |
| `--pas-q8 --pas-q8-rcm --pas-q8-dy` | 81,01 ms | 37 923 | 1,0190 |
| martor | 78,00 ms | 39 386 | 1,0190 |
- Aceleași numere, 48 de perechi dX / dW. **+2,94 ms (mai lent)**, cum aștepta Cyber-GPU (același program `q8_rows_cm`). `-rcm` și `-dy` ies din coadă.
