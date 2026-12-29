# Proba-24 reluată pe placă — zona de comenzi de 1 MiB (29 dec 2026)

**Pe scurt: de data asta comenzile încap și Kronos de 24 de straturi A FĂCUT primii 10 pași pe placă (~237 ms pasul, în faza pe bucăți), apoi s-a oprit singur la pasul 11.** Aceeași oprire, în același loc, la ambele rânduri. Nimic scris pe disc. Verdictul după regulile scrise înainte: Cyber-GPU și revizia motorului.

- **Ce a rulat:** `cand-886d` = OS `951105d` (P6-666 zona de comenzi 1 MiB doar pe `--mareste-24`, P6-668), aceeași listă `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 o., `5d1531d6…7f96`). Pornită de centru la 12:12 (`DECIZII.md` 29 dec 12:11); OS-ul 12:18–~12:30 (rândurile: 261 s și 243 s). Ambele revizii: „sigur”.
- **Rapoartele:** brut `D:\auto\raport-20261229-1218.txt` (360.485 o.); în hub `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-1224.txt` și `…-1228.txt`.

| Ce se citește | Ce a ieșit (la fel la ambele rânduri) |
|---|---|
| zona de comenzi (ZR-1) | `comenzile unui pas: 367376 octeti (7633 lansari in 31 parti) din zona de comenzi de 1024 KiB -> INCAPE (rezerva 681200 octeti)` |
| forma | `12 -> 24 straturi x E 768, 98032128 -> 183086592 greutati` |
| memoria | arena 3348 MiB; simboluri `6384 MiB -> INCAPE (marja 832 MiB)`; bucăți `4510 MiB -> INCAPE (marja 2706 MiB)`; liber după arenă 3042 MiB |
| pașii | **10 din 4.000**; pierderea pasului 1: 7,3962, a pasului 10: 7,3703 (rd. 1) / 7,3676 (rd. 2) |
| pasul (bucăți, lot 3 × 8) | placa ~236,2 ms (7 trimiteri), **pasul întreg ~237,0 ms** (pașii 3–10) |
| oprirea | `placa nu a terminat partea 12 a pasului 11 (ultima inregistrare 0x0, asteptat 0x2c1ff; doua locuri, paza); proba oprita, fara reincercare` → `NU A TERMINAT` |
| după oprire | `antrenare mini pe placa: oprita: timeout dupa 2000000 us`; cele 16 simboluri generate pe placă: trec; `starea de performanta la final: P0` |
| trecerea la simboluri (300 s) | neatinsă (ceasul la sfârșit 5,2 s) |

- **Disc:** `punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete; `punct-proba.ck` neatins (pasul 8000, `b384a116…`). Nimic scris.
- **Placa:** 38–58 °C, cel mult ~218 W; la capăt P0. Stația s-a întors singură în Windows.
- **Informativ (nu e verdict):** pe bucăți, 24 de straturi la 3 × 8 = ~237 ms pe pas, față de 114,7 ms la 16 straturi la 6 × 4 (PF-4) — de ~2,07 ori mai lent, pe doar 8 pași curați. Pasul pe simboluri la 24 de straturi încă nu e măsurat.
- **De lămurit de Cyber-GPU / OS / revizii:** de ce placa nu termină partea 12 a pasului 11 (se repetă identic, deci nu e întâmplare); de ce antrenarea mini de după oprire dă timeout, deși simbolurile generate trec; și de ce simularea n-a prins nici oprirea asta (`--lungi -513-mareste-24-proba` rulează 3 + 3 pași, nu 11).
