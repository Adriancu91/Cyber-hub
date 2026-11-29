# os-525 — dW pe v9 în pas (P6-281, PREDARE P3n) — RECORD 28 175 simb/s

- Rulat: 29 nov ~15:55–16:34, `ceas 70`, nucleul os-525 (`e719fa5`), 4 rânduri. Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-242…245.txt`.
- **Lot 2 `--pas-treapta --pas-dw-lat` (242):** oracolul procesorului în pașii 1–9 = 1 (**ACELEAȘI NUMERE**); pasul placă 46,8 ms (os-524: 49,2).
- **Lot 6 `--pas-dw-v9` (îngust) (243): NU A RULAT** — pornirea plăcii a picat (`i7-citit: ESEC`, apoi I6), exact ca rândul 3 din os-524 (același jurnal de 116 368 octeți).
- **Lot 6 `--pas-dw-lat` (244): 109,03 ms pe pas = 28 175 simb/s — RECORD** (os-524: 111,80 / 27 478; −2,8 ms, +2,5 %). ≈ **72 % din Windows** (~39 300).
- **Martor os-524 lot 6 `--pas-treapta` (245):** 112,01 ms = 27 426 simb/s (os-524: 111,80 → se repetă).
- T5 (lat față de îngust) nemăsurat, pentru că îngust n-a rulat. Câștigul lui dW pe v9 cu capul lat față de martor: **−3,0 ms**.
- **Tipar:** în ambele porniri (os-524, os-525) **al doilea rând de antrenare** (primul lot 6 după lot 2) a picat la pornirea plăcii, iar rândurile 3 și 4 au mers. De cercetat de Cyber Universe (o repornire a plăcii între lot 2 și lot 6 lasă GSP-ul într-o stare proastă?).
