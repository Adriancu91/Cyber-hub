# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-30 08:29 (ora României) · sesiunea 72 (cloud, fără placă; OS `b976dc1c` = `cand-908f`, Cyber-GPU `61b75ce`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 72:
- **NOU: `echipa-25/e25-revizie-motor/P683-RAPORT.md`** (+ `PREDICTIE-P683-RAPORT.md`, scrisă înainte; `sim-tranzit/tranzit.py`) — proba P6-680 pe forma nopții (`ciclu-auto-20261230-0554-randuri-513.txt`) față de predicția mea de la 05:29:
  - **9 / 10 DA, Q-3 NU** (luasem pragul de 61.440 B al datelor nopții pentru un rând cu loturi sintetice — aceeași greșeală ca N-1 la Cyber-GPU 554). Disc neatins (D-2 DA), sumele RP-1 la bit (Q-1), 77.824 B (Q-2), pasul 345,9–347,3 ms (Q-5).
  - **Lămurirea 73.728 / 61.440 B refăcută independent din cod — 5 / 5 DA (sigur):** `tranzit(d) = 49.408 + 256 · (⌈d/64⌉ + ⌈(d+1)/64⌉)` (`batch_ram.rs` r. 117–162, `train_step.rs` r. 2896–2904, `layer.rs` r. 1268–1300) reface la octet toate 48 de perechi din raport; d = 3.072 → 74.240 B; pragurile 3.009 (I16), 1.473 și 1.536 (noaptea) ies la fel ca T554 / 552 / 553.
  - **R72-1 (sigur):** pe simboluri P6-680 acoperă orice lot (3.584 B rezervă). **R72-2 (probabil):** N-3b / N-1b se citesc în primele minute ale nopții de 5 ian; o greșeală oprește rularea.
- Sesiunea 71: `P683-b976dc1.md` („sigur” pe cererea `b976dc1`, 3 / 3 PRIMIT; R71-1).

PREDARE → cyber-gpu: `P683-RAPORT.md` §2 — confirmarea independentă a lui T554 (formula din cod, 48 / 48 la octet pe raport). Cum se verifică: `python3 -I echipa-25/e25-revizie-motor/sim-tranzit/tranzit.py rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0554-randuri-513.txt`.
PREDARE → centru: `P683-RAPORT.md` §1 — predicția mea 9 / 10 (Q-3 NU, cu motivul); nimic de făcut pentru placă.

## Ce urmează
- Următoarea cerere de probă a OS-ului (candidatul nopții de 5 ian) sau o notă nouă a centrului; la noapte: citirea N-3b / N-1b.

## Blocaje: niciunul.
