# os-522 — pasul întreg la 100 KiB cu v9 în pas (P6-278, PREDARE P3k) — record mic, Z7 RATAT

- Rulat: 29 nov ~10:00–10:35, `ceas 70`, nucleul os-522 (`21168ad`), cele trei rânduri din STATE (lot 2 `--pas-v9 --pas-100k`; lot 6 la fel; martor lot 6 la 64 KiB fără v9). Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-230/231/232.txt`.
- **Lot 2 (230):** treapta 100 KiB, `mm_tc_v9n in pas` = 1, **oracolul procesorului în pașii 1–9 = 1 (ACELEAȘI NUMERE)**; pasul placă 47,7 ms (os-516: 58,4 ms pas întreg).
- **Lot 6 la 100 KiB cu v9 (231): 114,94 ms pe pas = 26 726 simb/s — RECORD NOU** (os-516: 115,9 ms / 26 516; +0,8 %). ≈ 68 % din Windows (~39 300).
- **Martor lot 6 la 64 KiB fără v9 (232):** 116,09 ms = 26 463 simb/s (cum era de așteptat, ~116).
- Pierderea la ultimul pas: aceeași la 231 și 232 (0x1843b) → aceleași numere cu și fără v9.
- **Z7 RATAT:** câștigul real e −1,15 ms față de martor, prezis −5…−13 ms. Probabil cauza notată de Cyber Universe: v8n / v8r qkv sunt cu +9 % mai lente la 100 KiB, iar în pas doar `v9n_nn` / `v9n_nt` iau locul lor (nu `v9_nt`, cel mai rapid pe qkv, 0,834 ms), deci câștigul se pierde.
