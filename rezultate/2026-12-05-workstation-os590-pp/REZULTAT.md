# os-590 — pasul `--pas-q8-pp` (C-169 §70 R5) — workstation, 5 dec 2026

Pornit 08:16 (centru, `porneste-test`). Rândurile (aceeași pornire, alternat, lot 6, date reale; peste `-wqa -cst`): martor / `-pp` / martor. Jurnale `rezultate/os-automat/2026-12-05/gpu-jurnal-461/462/463.txt`.

| Rând | us pe pas (median) | simb/s | pierderea pas 1 | produse pe `mm_s8_v9n_nt_rs_pp` |
|---|---|---|---|---|
| martor 1 | 71 802 | 42 784 | 1,0190 | — |
| **`-pp`** | **71 428** | **43 008** | 1,0190 | **96** ✓ |
| martor 2 | 71 613 | 42 897 | 1,0190 | — |

- Lansările pe pas neschimbate (853 total, 494 q8, 420 v10), pierderea identică.
- **`-pp` față de media martorilor: −0,28 ms** (−0,37 față de primul, −0,19 față de al doilea; zgomotul martorilor 0,19 ms). Prezis −0,4…−1,0 (ca la D3, câștigul real e sub jumătate).

**Verdict: NU devine implicit** — sub pragul de 0,3 ms al regulii pentru piese Cyber-GPU (< 0,3 → renunțat; aproape de zgomot). Rămâne opțiune (`--pas-q8-pp`), la decizia Cyber-GPU. Recordul oficial rămâne os-588 `-cst` 42 948 simb/s (109,8 %); martorii de azi 42 784 / 42 897 îl confirmă.
