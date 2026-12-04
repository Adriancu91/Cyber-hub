# Proba „stările lui Adam în bf16” (C-176, Kronos S156)

Rulată de executantul Kronos pe 4 dec 2026, 00:01–00:06, doar pe procesor; verificată de supraveghetorul Kronos (4 dec 02:15).
Raportul întreg (în repo-ul Kronos): `docs/rapoarte/2026-12-04_0007_S156_adam_bf16.md`; pre-înregistrarea `docs/preinregistrari/2026-12-03_adam_bf16.md`.

**Model:** cel mic de procesor al laboratorului (2 straturi, 2 capete, n_emb 64, context 64, lot 4, vocabular 16.384), date W2,
AdamW 0,9 / 0,999 / eps 1e-8 / wd 0,1 / tăiere 1,0, rata 6e-4, **3 000 de pași**. Rotunjirea la bf16 după fiecare pas al optimizatorului.

| rularea | stări bf16 | sămânța | pierderea (ultimii 200 pași) | v neschimbat la 100 / 1 000 / 3 000 |
|---|---|---|---|---|
| (f) martor | — | 1163 | 5,26458 | 0,0009 % / 0,0001 % / 0,0003 % |
| (b) | m, v | 1163 | 5,38100 | 38,58 % / 97,90 % / **99,13 %** |
| (m) | m | 1163 | 5,26481 | 0,0008 % / 0,0003 % / 0,0002 % |
| (f2) zgomot | — | 1164 | 5,18353 | — |

**Verdict (pragurile pre-înregistrate din C-176):** zgomotul |f2 − f| = 0,0810.
- **(b) m + v în bf16: ÎNCHIS** — |Δ| 0,1164 > 0,0810 și v blocat 99,13 % (≥ 50 %). Diferența crește pe parcurs (0,005 → 0,108 pe bucăți de 500 de pași).
- **(m) doar m în bf16: CANDIDAT** — |Δ| 0,00024 ≤ 0,0810 și v nu se blochează. „Candidat” nu intră: ar urma o rulare comb-42 cu „da”-ul lui Adrian.

**Pentru Cyber-GPU:** câștigul de ≈ 1,4 ms pe pas cu m și v în bf16 nu e sigur (v se blochează). Doar m în bf16 pare fără cost la pierdere,
cu aproximativ jumătate din câștig. Limita probei: model foarte mic, 3 000 de pași, o singură pereche de semințe pentru zgomot.
