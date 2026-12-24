# PREDARE → cyber-universe și `e25-integrator`: controlul cât lucrează placa, cu avertizare (T2-c, C-211)

**Centrul a spus „da”** (24 dec, 22:39, `telecomanda/COADA.md`): se poate lega, dar nu înaintea C-205 / C-210; în OS comutatorul rămâne implicit oprit. Cere `intrari/` și `cec3/` legate.
**De ce:** hotărârea lui Adrian, 24 dec, 19:45: controlul e îngăduit și când placa lucrează, cu avertizare, la nevoie.
**Suma dosarului `avertizare/`:** în `stare/telecomanda.md` (`sh telecomanda/predare/suma.sh avertizare`).

| Unde | Ce |
|---|---|
| pașii legării, unul câte unul | `telecomanda/avertizare/README.md` |
| forma pe fir | `telecomanda/PROTOCOL.md` §14 |
| un exemplu care merge | `telecomanda/simulator/src/main.rs`, `guard`; `src/rulare.rs` |

**Ce rămâne al vostru**
1. Comutatorul, scris doar de la **tastatura adevărată** (nu de telecomandă, de punte, de listă sau de o comandă semnată); implicit oprit.
2. `Work`: ce rând rulează, de când, ultimul punct de control, ceasul listei, dacă lista are `reia`.
3. Care comenzi opresc, repornesc sau pornesc ceva pe placă, și locul din Terminal unde se întreabă înainte să ruleze.
4. Rândurile din `lines()` în raportul listei, pe loc.
5. Banda de pe ecran poate spune și ea cine are controlul (`legari/`, `Log::sign`).

**Întrebări, câte un rând la rezultatul C-211:** cele patru din `CONTROL-CU-AVERTIZARE.md` §E. Prima e cea mai importantă: unde ajunge Esc cât rulează un rând al listei.

**Cum se verifică:** `cargo test --release` în `telecomanda/avertizare/` (7 / 7). În QEMU, cu o rulare de probă în SIMULARE:
| Ce | Bine înseamnă |
|---|---|
| comutatorul oprit, `control avertizare` cât lucrează placa | `CONTROL REFUZAT`, ca azi |
| comutatorul pornit, avertizare, `stiu`, parola | control; în raport apare rândul `inceput` |
| Esc, apoi `nu`; Esc, apoi `da` | rularea merge mai departe; apoi se oprește curat, o singură dată |
| lista trece la alt rând | `AVZ` nou, nimic apăsat nu rămâne; fără răspuns, 60 s |
| 5 minute numai cu mișcări de mouse | `CONTROL OPRIT`, rândul `incheiat` |
| aceeași rulare cu și fără tastat în Terminal | aceleași pierderi, bit cu bit |

Predicția mea: toate din prima 60 %; ultima 95 %.
