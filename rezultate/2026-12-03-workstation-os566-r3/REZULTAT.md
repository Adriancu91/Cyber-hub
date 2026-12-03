# os-566 — `--pas-v10-cap-r3` (`xent_r3`), 18:40; `gpu-jurnal-413/414/415`. Toate 3 rândurile au trecut.
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| martor `--pas-v10` (cap-r + opt2 implicite) | 105,06 ms | 29 241 | 1,0106 |
| `--pas-v10 --pas-v10-cap-r3` | **104,37 ms** | **29 434** | 1,0106 |
| martor | 104,90 ms | 29 284 | 1,0106 |
- Aceleași numere. **−0,61 ms** față de media martorilor (prezis −0,19…−0,35: mai bine). În profil `xent_r3` 0,576 ms (prezis 0,54–0,70: DA; `xent_r` 0,890).
- **Record pe calea f16 exactă: 29 434 simb/s** (75,3 % din Windows + PyTorch). Propun să devină implicit (Cyber-GPU).
