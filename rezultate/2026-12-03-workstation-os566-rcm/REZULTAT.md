# os-566 — `--pas-q8-rcm` (`q8_rows_cm`), 17:35; `gpu-jurnal-409/410/411`. Toate 3 rândurile au trecut.
| Rând | Pas placă | simb/s | Pierderi pas 1 |
|---|---|---|---|
| martor `--pas-q8` (v3 + v10 + cap implicite) | 77,91 ms | 39 428 | 1,0190 |
| `--pas-q8 --pas-q8-rcm` | 79,81 ms | 38 492 | 1,0190 |
| martor | **77,79 ms** | **39 492** | 1,0190 |
- **rcm NU câștigă: +1,96 ms** (prezis −0,8…−1,5). Aceleași pierderi, `q8_rows_cm in pas` = 1. În profil: `q8:copie-greutati` **5,61 ms** (96 lansări; prezis 2,1–2,7, era 3,57) + `q8_rows_cm` 4,46 ms (48 lansări).
- Martorii (v3 implicit în os-566): 77,91 / 77,79 → **39 492 simb/s, cel mai bun de până acum (101,0 % din Windows)**; a patra și a cincea citire peste Windows.
