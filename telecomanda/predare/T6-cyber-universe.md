# PREDARE → cyber-universe: plafonul cât lucrează placa (T6, C-211)

**Ce:** `telecomanda/plafon/` — biblioteca `cyber_telecomanda_plafon` (Rust, `no_std + alloc`, fără dependențe, fără `unsafe`). Suma: în `stare/telecomanda.md`; `sh telecomanda/predare/suma.sh plafon`.
**Regula și octeții:** `telecomanda/PROTOCOL.md` §12. **Pașii legării:** `telecomanda/plafon/README.md`. Nu intră înaintea C-205 / C-210. Se leagă odată cu T1 sau după; nu cere control.
**Un singur lucru nou pe Release** (`REGULI.md` §6): până trece proba de pe workstation, legată cu un comutator, oprită implicit; fără ea rămâne plafonul de azi.

## Ce rămâne ca azi (C-198 2.4), nu se schimbă
Firul pașilor legat de nucleul lui, rezervat; scrierile ecranului în rafale de cel mult 64 KiB; cel mult 10 cadre / s; telecomanda citește doar copia din RAM; „oprește antrenarea” = calea Esc; controlul refuzat cât lucrează placa.

## Ce e nou
1. Întrebarea `start` dinaintea fiecărui cadru, în locul plafonului fix, și `done` după.
2. **Firul antrenării lasă pentru fiecare pas două numere** (când s-a terminat, cât a ținut), într-un loc fără lacăt și fără alocare, din care firul telecomenzii le ia cel mai târziu la 1 s. Nimic altceva nu se adaugă în pas.
3. Cuvântul `placa` în `SAL `, mesajul `PLC `, rândul `poza`.
4. În jurnalul OS-ului, la fiecare schimbare de treaptă, un rând cu `verdict()`: `telecomanda: placa: 10 -> 5 cadre/s; pasul cu cadru X us, dupa cadru Y us, linistit Z us, cost N la mie`.
5. Pentru proba centrului: `--ecran-ab` cu codorul nou (`CEC3`) și cu trimiterea adevărată; vezi `T6-centru.md`.

**Peste ce se pune:** legarea `CEC3` pregătită de `e25-integrator` (`echipa-25/e25-integrator/legari/telecomanda/cec3/`). Codorul e neschimbat, deci ea rămâne bună. `start` / `done` vin în jurul cadrului din bucla ei, în locul celor 100 ms din „ritm redus”.

## Cum se verifică
- `cargo test --release` în `plafon/`: 13 / 13.
- În QEMU nu e placă: o „antrenare” care doar face pași pe procesor ajunge ca să vedeți mesajele și treptele (ca `telecomanda/simulator/src/antrenare.rs`). Viteza nu se judecă acolo.

## Întrebare (un rând la rezultatul C-211 ajunge)
**11.** Unde se știe în OS că un pas de antrenare s-a terminat, și poate firul pașilor să lase acolo cele două numere fără să aștepte după nimeni?
