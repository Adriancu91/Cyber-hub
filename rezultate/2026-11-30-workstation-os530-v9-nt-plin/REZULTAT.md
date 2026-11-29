# os-530 — P3p (`--pas-v9-nt-plin`, qkv `_nt` lat după umplere, peste `--pas-dw-lat`) — egal cu recordul, −0,6 ms față de martor

- Rulat 29 nov ~23:30–23:50, `ceas 70`, nucleul os-530 (`22db121`), 4 rânduri, toate au rulat. Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-259…262.txt`.

| rând | ms pe pas placă | simb/s |
|---|---|---|
| (1) lot 2 `--pas-v9-nt-plin` — oracolul = ACELEAȘI NUMERE; 13 `v9_nt` late | 49,19 | 20 818 |
| (2) lot 6 P3p | **109,04** | **28 172** |
| (3) martor lot 6 `--pas-dw-lat` (aceeași pornire) | 109,64 | 28 018 |
| (4) lot 6 P3p, repetat | **109,10** | **28 157** |

- **P3p e mai rapid decât martorul din aceeași pornire cu −0,57 ms** (de două ori la fel: −0,60 / −0,54), adică peste zgomotul de ~0,5 ms dintre porniri, dar măsurat în aceeași pornire.
- Față de recordul os-525 (109,03): egal (109,04 / 109,10). Recordul oficial rămâne 28 175 simb/s; P3p e de acum cel mai bun pas „pe medie”.
- Lot 2: 49,19 ms (os-525 cu `dw-lat` 46,84; os-526 `v9-plin` 46,87) → la lot 2, lățirea qkv `_nt` costă ~2,3 ms. De văzut de Cyber-GPU (lot 2 are alte forme).
