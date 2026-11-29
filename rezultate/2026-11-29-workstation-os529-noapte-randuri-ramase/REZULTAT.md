# Noaptea 29 nov 22:40 — nucleul os-529: rândurile rămase (W8, T5) + repetarea recordului

- Rulat ~22:45–23:00, `ceas 70`, nucleul os-529 de pe stick, 4 rânduri lot 6, **toate au rulat** (E10 nu a apărut). Sursa: `rezultate/os-automat/2026-11-29/gpu-jurnal-254…257.txt`.

| rând | ce | ms pe pas placă | simb/s | data trecută |
|---|---|---|---|---|
| (1) `--pas-treapta-ingust` | treapta pe lansare, fără capul lat (W8) | 111,55 | 27 538 | n-a rulat (os-524) |
| (2) `--pas-treapta --pas-dw-v9` | dW pe v9 îngust (T5) | 110,09 | 27 904 | n-a rulat (os-525) |
| (3) `--pas-treapta --pas-dw-lat` | **repetarea recordului** | **109,69** | **28 006** | 109,03 (os-525) |
| (4) `--pas-treapta --pas-v9-plin` | repetarea v9 „plin” | 110,30 | 27 852 | 109,89 (os-526) |

- **Zgomotul de la o pornire la alta: ~0,4–0,7 ms** (109,03 → 109,69; 109,89 → 110,30). Diferențele sub ~0,5 ms nu se pot citi dintr-o singură rulare.
- **T5:** dW lat față de dW îngust = −0,40 ms (prezis −0,2…−0,6) ✓.
- **W8:** fără capul lat 111,55 față de cu cap lat 111,80 / 111,75 (os-524 / os-526) → capul lat nu aduce nimic măsurabil la treapta pe lansare.
- Ordinea rămâne: `--pas-dw-lat` e cel mai rapid în ambele rulări (109,03 / 109,69); `--pas-v9-plin` e cu ~0,6–0,9 ms în urmă de fiecare dată. Recordul oficial rămâne 109,03 ms / 28 175 simb/s.
