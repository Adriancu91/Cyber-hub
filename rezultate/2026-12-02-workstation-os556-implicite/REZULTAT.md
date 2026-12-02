# os-556 — îmbunătățirile de azi devenite implicite (pornit prin K2 20:11; `gpu-jurnal-381/382/383`). Toate 3 rândurile au trecut.

| Rând | Pas placă | simb/s | Pierderea pas 1 / pas 10 |
|---|---|---|---|
| `--pas-v10` (capul f16 implicit) | 105,30 ms | 29 173 | 1,0106 / 1,9417 |
| `--pas-q8` (`-v2` implicit) | 84,15 ms | 36 507 | 1,0190 / 1,9513 |
| martor `--pas-v10 --pas-v10-fara-cap` | 108,45 ms | 28 326 | 1,0106 / 1,9417 |

- Implicitele merg exact ca opțiunile explicite (aceleași numere, aceleași timpi). Nimic de reparat.

## Noaptea (K2 22:30; `gpu-jurnal-385/386/387`)
- `--pas-q8` lot 2: pierderi 1,0773 / 1,1453 — **identice cu os-551** (v2 nu schimbă numerele); verificarea veche Q3 tot 0 (așteaptă verdictul Cyber-GPU după S152).
- `--pas-v10` implicit: 105,59 ms (29 095). `--pas-q8 --pas-q8-v10`: 83,95 ms (36 591), aceleași pierderi.
