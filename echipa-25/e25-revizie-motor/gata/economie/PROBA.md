# Proba pe rapoartele adevărate de azi (24 dec 2026, 19:37) — față de citirea centrului
Comanda: `citeste_raport.py --zi rezultate/os-automat/2026-12-24 --de-la 1526 --pana-la 1809`; ieșirea întreagă: `PROBA-IESIRE.md` (0,04 s). Predicția: `PREDICTIE.md`.

| Raportul | Ce a scris centrul cu mâna | Ce dă unealta | La fel? |
|---|---|---|---|
| `ciclu-auto-…-1801/1804/1807/1809` | patru NU A RULAT, `reteta 1 are faza pe bucati (K = 4)` (`rezultate/2026-12-24-workstation-dp/REZULTAT.md`) | patru **NU A RULAT**, motivul cuvânt cu cuvânt, fără pași, fără NaN, fără puncte | da |
| punctul la DP | la fel, `e01eb2b4…` (din `raport-20261224-1759.txt`, r. 12 și 1020) | **nedovedit** — raportul listei nu e în hub | nu se poate din hub; cu `--lista` da (testul „la fel” trece pe hub-ul inventat) |
| `ciclu-auto-…-1526` | NaN la 90.290, pierderea 2,7153902 | NaN la pasul 90290, pierderea 2.7153902; REIAU din 77139; puncte 80000 / 84000 / 88000 (`e01eb2b4…`) | da |
| `ciclu-auto-…-1624` | NaN la 90.290, 2,7153902; reluarea din 88.000 (r. 267) | NaN la pasul 90290, pierderea 2.7153902; REIAU din 88000; niciun punct scris | da |
| `ciclu-20261224-1527` (Q-25, lista) | — | 6 rânduri; [3/6] oprit la NaN; un singur `antrenare punct-513` (pasul 88000, `e01eb2b4…`) → „nu am ce compara” | (predicția: da) |

În plus (aceeași rulare): noaptea 1 (`ciclu-auto-…-0324`) → 116964 pași, 44986 simboluri/s, 11 puncte, modelul de la capăt; M-1 de la 10:29 (`ciclu-20261224-1144`) → ÎNTRERUPT, fără `-- gata`, fără REZULTAT. **Predicția s-a adeverit pe toate rândurile.** O greșeală prinsă înainte de predare: viteza lua întâi rândul lui `antrenare mini` (alt model); îndreptat (doar rândurile `antrenare #513`).
