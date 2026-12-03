# os-568 — `--pas-q8-pf` (citirile capătului pornite înainte, C-169 S7), 20:38; `gpu-jurnal-421/422/423`. Toate 3 rândurile au trecut.
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| martor `--pas-q8` | 78,19 ms | 39 290 | 1,0190 |
| `--pas-q8 --pas-q8-pf` | 77,72 ms | 39 524 | 1,0190 |
| martor | 77,90 ms | 39 436 | 1,0190 |
- Aceleași numere, `mm_s8 _pf in pas` = 1. **−0,32 ms** față de media martorilor (prezis −1,0…−3,0: sub). După regula Cyber-GPU (0,3–0,8 ms) → **opțiune, nu implicit**. Diferența e aproape de zgomotul dintre martori (0,29 ms) → o a doua citire înainte de orice decizie.
