# os-536 — pașii #513 în fereastra de viteză maximă (`--viteza-513`) vs aceiași pași în afara ei

Pornit de centru 17:30, gata 18:03. Jurnale: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-1748.txt` (rândul 1), `ciclu-auto-20261130-1803.txt` + `gpu-jurnal-296.txt` (rândul 2). Aceeași pornire, P3p, date reale, lot 6 × 512.

| Rând | Fereastra | Pas placă (median) | simb/s | Ceas nucleu | Putere mediană |
|---|---|---|---|---|---|
| 1: `--viteza-513` | **ÎN fereastră** (cerere reînnoită după pasul 5, acceptată, apel 258 ms; 0 seturi în afara ferestrei) | **108,85 ms** | 28 222 | 1 935 MHz, P0 ×10 | 134 W |
| 2: martor (fără) | ÎN AFARA ferestrei (pașii la 738–743 s) | 109,10 ms | 28 157 | 1 950 MHz, P8 ×4 / P0 ×6 | 93 W |

- Diferență: **−0,25 ms = 0,23 %** (sub zgomotul de 0,3–0,6 ms). În rândul 1: 108,54 ms înainte de reînnoire / 108,85 după (verdict RM: NoEffect).
- Predicție (OS): după / înainte 970–1 000 ‰ → ieșit ~1 003 ‰, adică în marginea de sus: **prezisă corect că nu aduce mult**.
- **Verdict GHID §3: diferență < 1 % → punctul se închide.** Placa merge deja la ~1 935–1 965 MHz (peste boost-ul de 1 770) și în afara ferestrei; recordurile de până acum rămân bune. E12 nu costă viteză, doar eticheta „în afara ferestrei”.
- Aceleași numere ca oracolul S141 în pașii 1–10; E10 nu a apărut (rândul 2 cu resetul din interior).
