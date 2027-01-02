# T94 — formele vechi și noi ale preludiului `cyber_pagina` (P6-766), pe Node

- `proba.mjs`: 6 perechi (formă veche / formă nouă) × 4 stări de plecare ale proprietății = 24 de cazuri; compară descrierea
  rămasă sau aruncarea. `put` e citirea mea a lui `vm::put` (`js/src/vm.rs`, P6-766), scrisă în JS: câmpurile `undefined`
  lipsesc din descriere. Nimic din codul OS-ului nu rulează aici.
- Rulare: `node proba.mjs` (Node 22). Ieșirea: `rezultat_t94.txt` — 24 de cazuri, 0 diferite (predicția 91).
- Separat, în clona OS la `7a1f0ec8`: `cargo test --release --test host` în `js/` = 6 / 6 verzi, cu testul nou
  `prelude_put_is_define_property` (o repetare a cifrei sesiunii OS, fără predicție scrisă înainte).
- Nu schimbă nimic; nu cere probă în QEMU în plus față de `web` (TRECE la sesiunea OS).
