# U1 — os-535, P3p pe date reale + martor dw-lat (aceeași pornire)

Pornit de centru 16:20 (predarea automată K2 lipsește), terminat 16:53. Jurnal: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-1638.txt` (rândul 1), `ciclu-auto-20261130-1653.txt` + `gpu-jurnal-293.txt` (rândul 2).

| Rând | Pas placă (median, 10 pași) | simb/s | Puterea mediană | Ceasul nucleului |
|---|---|---|---|---|
| 1: P3p `--pas-v9-nt-plin --date-reale --lot-513 6` | **108,83 ms** | **28 227** | 64,9 W | 1 935 MHz |
| 2: martor `--pas-dw-lat --date-reale --lot-513 6` | 109,45 ms | 28 067 | 72,1 W | 1 965 MHz |

- Diferență P3p − martor: **−0,62 ms** (−0,57 %), la fel ca os-530 (−0,4 ms medie). Ambele: pasul #513 = oracolul S141 în pașii 1–10.
- **E10 nu a apărut** (rândul 2 a pornit cu resetul din interior, `i7-citit: ok`).
- Fereastra de viteză: numărătoarea merge, dar pașii #513 sunt tot în afara ferestrei de 600 s (E12) → os-536 `--viteza-513` rezolvă.
- Verdict: confirmă că P3p e rețeta de pas de bază; nu e record nou (28 238 la os-530 rămâne).
