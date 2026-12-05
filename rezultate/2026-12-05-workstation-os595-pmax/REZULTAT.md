# os-595 — pasul `--pas-q8-pmax` (C-169 §80) — workstation, 5 dec 2026

Pornit 09:12 (centru, `porneste-test`). Rândurile (aceeași pornire, alternat, lot 6, date reale; `-wqa -cst` implicite): martor / `-pmax` / martor. Jurnale `rezultate/os-automat/2026-12-05/gpu-jurnal-465/466/467.txt`.

| Rând | us pe pas (median) | simb/s | pierderea pas 1 | lansări pe pas (q8) |
|---|---|---|---|---|
| martor 1 | 71 699 | 42 845 | 1,0190 | 853 (494) |
| **`-pmax`** | **70 265** | **43 720** | 1,0190 | 853 (494) |
| martor 2 | 71 556 | 42 931 | 1,0190 | 853 (494) |

- **`-pmax` față de media martorilor: −1,36 ms** (−1,43 / −1,29; zgomotul martorilor 0,14 ms). Prezis (Cyber-GPU) −1,3…−1,7 → **în predicție**.
- Aceeași pierdere la pasul 1, aceleași lansări pe pas.

**Verdict: DA — implicit sub `--pas-q8`** (regula ≥ 0,8 ms). **Record nou: 43 720 simb/s = 111,8 % din Windows + PyTorch (39 115)** (înainte 42 948 = 109,8 %).
