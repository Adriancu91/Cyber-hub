# os-537 — E10: tot jurnalul LibOS (P6-292), 3 rânduri în aceeași pornire

Pornit de centru 22:10, gata 22:58. Jurnale: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-2228 / -2243 / -2258.txt`, `gpu-jurnal-300 / 301 / 302.txt` (câte 156 de rânduri `text e10 libos`).

| Rând | Pas placă (median, 10 pași) | simb/s |
|---|---|---|
| 1: P3p date reale lot 6 | 109,04 ms | 28 174 |
| 2: martor dw-lat (resetul din interior) | 109,01 ms | 28 180 |
| 3: P3p (resetul din interior) | 109,06 ms | 28 167 |

- **E10 nu a apărut** în niciunul din cele 3 rânduri (rândurile 2 și 3 au pornit curat). Toate trei = oracolul S141 în pașii 1–10.
- Pentru E10 avem acum **3 fotografii de reușită** ale jurnalelor LibOS (perechea de comparat când pică din nou). Al treilea test la rând fără E10 pe rândurile 2–3 (os-535 U1, os-536, os-537) — E10 pare mai rar decât credeam; nu e reparat, doar nu s-a arătat.
- P3p vs martor în această pornire: diferență ~0 (în zgomot); în os-530 / os-535 P3p era cu 0,4–0,6 ms mai rapid. Niciun record nou.
