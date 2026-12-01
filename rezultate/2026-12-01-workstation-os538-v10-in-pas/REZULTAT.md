# os-538 — v10 în pasul întreg (`--pas-v10`, P6-293), între doi martori P3p

Pornit de centru 30 nov 23:25, gata 1 dec 00:13. Jurnale: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-2343 / -2358.txt`, `2026-12-01/ciclu-auto-20261201-0013.txt`. Date reale, lot 6 × 512, aceeași pornire.

| Rând | Pas placă (median, 10 pași) | simb/s | Pasul întreg |
|---|---|---|---|
| 1: martor P3p | 109,06 ms | 28 168 | 109,00 ms |
| 2: **P3p + `--pas-v10`** | **108,24 ms** | **28 380** | 107,92 ms (28 466) |
| 3: martor P3p | 109,18 ms | 28 135 | 109,13 ms |

- **v10 în pas: −0,88 ms față de media martorilor (109,12) = −0,8 %**, peste zgomotul de 0,3–0,6 ms și încadrat de martori de ambele părți. Toate trei = oracolul S141 în pașii 1–10 (aceleași numere).
- **Record nou: 28 380 simb/s** (vechiul 28 238, os-530). Față de Windows / PyTorch (39 115): 0,726×.
- Predicția: qkv pe v10 = 822 ‰ din v9 la înmulțirea singură; în pas câștigul e mic pentru că qkv e doar o parte a pasului — conform așteptării.
- E10 nu a apărut (rândurile 2–3 cu resetul din interior).
- **Confirmare (00:18–01:08, ordinea inversă, aceeași pornire): v10 108,66 ms / martor 109,26 ms / v10 108,26 ms (28 375 simb/s).** v10 iar mai rapid (−0,8 % în medie, −0,6 % și −0,9 %), aceleași numere ca oracolul, fără E10. **Recordul 28 380 simb/s e confirmat în două porniri.** (Jurnale `2026-12-01/ciclu-auto-20261201-0038 / -0053 / -0108.txt`.)
- **A doua confirmare (a treia pornire, 06:00–06:48, predată de Kronos prin K2): v10 108,23 ms / martor 109,11 ms / v10 108,15 ms (28 404 simb/s).** v10 iar −0,8 / −0,9 %. **Record actualizat: 28 404 simb/s** (108,15 ms), aceleași numere ca oracolul, fără E10. Jurnale `2026-12-01/ciclu-auto-20261201-0618 / -0633 / -0648.txt`.
- **A patra pornire, nucleul os-542 (09:50–10:18): v10 107,92 ms (28 464 simb/s) / martor 108,96 ms.** os-542 nu strică nimic; **record actualizat: 28 464 simb/s** (−1,0 % față de martor). Jurnale `2026-12-01/ciclu-auto-20261201-1003 / -1018.txt`.
- **Umplutura pe os-543 (12:47–13:18):** rândul 1 (v10) — pașii 1–9 la 107,5–108,6 ms (aceleași numere), apoi **ceasul termic a oprit proba după pasul 9: „încetinire termică (software)”, motiv 0x20** — prima dată în toate rulările; fără temperatura plăcii în jurnal. Rândul 2 (martor P3p) a mers: 108,94 ms. Fără verdict de viteză (rândul v10 neterminat). `ciclu-auto-20261201-1303 / -1318.txt`.
- **Umplutura blândă pe os-544 (14:02–14:33, fără cererea de viteză):** v10 108,62 ms / martor 109,02 ms (−0,4 %, mai puțin decât de obicei), **fără oprire termică**. `ciclu-auto-20261201-1418 / -1433.txt`.
- **os-545 (18:00–18:48, predat de Kronos prin K2), temperatura în jurnal: v10 107,70 ms (28 525 simb/s) / martor 108,98 ms / v10 108,29 ms.** Fără oprire termică; temperaturi citite 32–51 °C. **Record actualizat: 28 525 simb/s** (−1,2 % față de martor). Jurnale `2026-12-01/ciclu-auto-20261201-1818 / -1833 / -1848.txt`.
