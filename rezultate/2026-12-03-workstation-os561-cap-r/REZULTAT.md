# os-561 — `--pas-v10-cap-r` (`xent_r`, F4f), 08:12; `gpu-jurnal-398/399`
| Rând | Pas placă | simb/s | Pierderi |
|---|---|---|---|
| martor `--pas-v10` | 105,51 ms | 29 115 | 1,0106 / 1,9417 |
| `--pas-v10 --pas-v10-cap-r` | 105,22 ms | 29 194 | 1,0106 / 1,9417 |
- Aceleași numere; **−0,29 ms** (prezis −0,45…−0,75: sub; pragul Cyber-GPU 0,25 → la limită). Un singur martor (rândul 1 din aceeași pornire a fost q8-v3) — de repetat cu martor de ambele părți înainte de a deveni implicit.
