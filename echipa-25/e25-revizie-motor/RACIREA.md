# Runda a cincea (4) — La ce rată se oprește răcirea nopții

**e25-revizie-motor · 24 dec 2026, 09:44 · doar citire de cod și de rapoarte.**

**Răspunsul: la 0.** Răcirea e liniară până la zero, fix la capătul bugetului; nu există o rată minimă („podea”). Sigur (Kronos + OS + raport).
- **Kronos (rețeta nopții):** `module/model_trepte.py:153-161`, `rata_dupa_ceas`: f = min(1, t / încălzire, (buget − t) / răcire), rata = vârf × max(0, f).
  Chemată în buclă la `model_trepte.py:217`. Testul lui: `teste/test_laborator_trepte.py:141` cere rata **0,0** la t = buget.
- **OS / Cyber-GPU:** `crates/gpu-compute/src/run_loop.rs:39-48`, `ClockLr::at`: aceeași formulă, `max(0, f)` scris ca în Python.
- **MĂSURAT la A:** ultimul pas 116.964, rata **1,21e-8** (`ciclu-auto-20261224-0324.txt` r. 2103) = 6e-4 × 2 · 10⁻⁵: pasul a pornit cu ~0,09 s înaintea bugetului.
  Pe cele 4.560 s ale răcirii (~16.690 de pași la A, `NOAPTEA-MA.md` § 1) rata medie e 3e-4 (jumătate din vârf); ultimii ~1.670 de pași (10 %) merg sub 6e-5.
- **Ce NU e rețeta nopții:** alte module Kronos au o rată finală: `module/model_racit.py:32-48` (implicit 10 % din vârf) și `module/model_gpt.py:21`
  („fractie_rata_finala”, implicit 10 %). Nopțile din OS nu le folosesc (rețeta e `ModelTrepte`, ceasul `ClockLr`).
- **Pentru SIM-N (capătul răcirii cântărește ~0,05 la modelul mic):** o podea (de exemplu 10 % = 6e-5) ar fi o **schimbare de rețetă**, nu de motor:
  o hotărăște Kronos, într-o pre-înregistrare, și se schimbă la amândouă brațele deodată (altfel A / B nu se mai compară). În OS ar cere un câmp nou
  în `reteta.json` citit de `ClockLr` (azi nu există). Nicio propunere de cod de la mine.
