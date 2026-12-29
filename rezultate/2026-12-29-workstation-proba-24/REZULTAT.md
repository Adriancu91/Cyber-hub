# Proba-24 pe placă — prima probă de 24 × 768, drumul M (29 dec 2026)

**Pe scurt: forma de 24 de straturi ÎNCAPE în memoria plăcii exact cum s-a prezis, dar n-a făcut niciun pas.** Rularea s-a oprit singură, curat, înaintea pasului 1: comenzile unui pas nu încap în zona de comenzi. Nimic scris pe disc. Verdictul după regulile scrise înainte: Cyber-GPU și revizia motorului.

- **Ce a rulat:** `cand-886b` = OS `01e3b0b` (P6-662 + T57), lista `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 o., sha256 `5d1531d6…7f96`). Pornită de centru la 03:06 (`DECIZII.md` 29 dec 03:05); OS-ul a pornit la 03:08, a terminat la ~03:19 (cele două rânduri: 247 s și 237 s). Ambele revizii scriseseră „sigur” pe `01e3b0b`.
- **Rapoartele:** brut `D:\auto\raport-20261229-0308.txt` (324.626 o., pe stație); în hub `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-0313.txt` și `…-0317.txt`.

| Ce s-a prezis (`DRUM-24.md` §5) | Ce a ieșit pe placă |
|---|---|
| `marit (--mareste-24 …): 12 -> 24 straturi x E 768, 98032128 -> 183086592 greutati` | la fel, la ambele rânduri |
| E11 `131072 KiB, DA` | `131072 KiB, DA` |
| `lot 3 x 128 … arena 3348 MiB (± 1) … socotit pe forma marita, 24 straturi (T51-1)` | `arena 3348 MiB … 24 straturi (T51-1)` |
| poarta P-A: simboluri `6384 MiB -> INCAPE (marja 833 ± 40)`; bucăți `4510 MiB -> INCAPE` | `6384 MiB -> INCAPE (marja 833 MiB)`; `4510 MiB -> INCAPE (marja 2707 MiB)` |
| 4.000 de pași pe rând, trecerea după 300 s | **0 pași din 4.000, la ambele rânduri** |

- **De ce s-a oprit** (rândurile 281 și 290 din `…-0313.txt`): `comenzile unui pas (paza pe doua locuri, P6-624): 367376 octeti (7633 lansari: 30 parti pana la taietura + 1 dupa) din zona de comenzi de 128 KiB` → `oprita: argument invalid: antrenare-513: comenzile unui pas nu incap in zona de comenzi (P6-307)`. La 24 de straturi cu 8 loturi adunate sunt 7.633 de lansări pe pas.
- **Disc:** `punct.ck` = pasul 117064, sha256 `20a677559ad9707d…1c8c` la ambele capete; `punct-proba.ck` neatins (tot punctul PF-4, pasul 8000, `b384a116…`). Nimic scris.
- **De citit de Cyber-GPU / OS / revizii (nu le judec eu):**
  1. rândul 293: `ks: starea de performanta necitita: eroare hardware 0xffffffff` la sfârșitul ambelor rânduri — la PF-4 era `starea de performanta la final: P0`. E urmarea opririi timpurii sau altceva?
  2. raportul agentului (`agent-20261229.txt`): „12 scrieri cerute în afara zonei permise (11 la i8e-golden, 1 la i14-simbol)” și „procesul nr. 9 oprit forțat (cod −9) la 581 s”. Obișnuite sau noi?
  3. un rând cu 0 pași e raportat „toti pasii au trecut” / „TRECE” la lanț și nu are `NU A RULAT`: raportul ar trebui să spună limpede că antrenarea #513 nu a rulat.
- **Placa:** 50–51 °C, cel mult ~77 W (n-a apucat să lucreze). Stația s-a întors singură în Windows.
- **Ce urmează:** Cyber-GPU + OS: cum încap comenzile unui pas la 24 de straturi (zonă mai mare, tăietură în mai multe părți, sau mai puține loturi adunate), cu simulare și cu „sigur” ×2; apoi proba se reia cu aceeași listă.
