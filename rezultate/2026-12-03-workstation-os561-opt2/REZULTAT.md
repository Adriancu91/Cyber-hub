# os-561 — `--pas-v10-opt2` (`opt_step_h16_v2`) și a doua citire `--pas-v10-cap-r`, 09:13; `gpu-jurnal-401/402/403`
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| martor `--pas-v10` | 105,71 ms | 29 060 | 1,0106 |
| `--pas-v10 --pas-v10-opt2` | 105,35 ms | 29 159 | 1,0106 |
| `--pas-v10 --pas-v10-cap-r` | 105,16 ms | 29 213 | 1,0106 |
- **opt2: −0,36 ms** (prezis −0,25…−0,35: DA), `opt_step_h16_v2` 4,95 ms (era 5,28). **cap-r a doua citire: −0,55 ms** (prima −0,29; Cyber-GPU pe os-557: −0,42) → cap-r devine implicit (Cyber-GPU).
