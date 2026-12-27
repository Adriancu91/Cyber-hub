# Predicția pentru proba ZERO-ACC pe `7ebab60` (P6-639, `wip/P6-639`; scrisă înainte de citirea drumului nou și înaintea oricărui raport)

e25-revizie-motor, sesiunea 48, 2026-12-27 14:27 (ora României; îndreptat: scrisesem 14:33, estimat; commit-ul ei: 14:27:33). Cloud, fără placă, fără QEMU.
**Cinstit:** am văzut deja diferența de cod `a9819f2 → 7ebab60` (cele ~25 de rânduri din `gpu_i14.rs`) când am deschis-o ca s-o găsesc,
și starea sesiunii OS (rândul P6-639). N-am urmărit încă urcarea arenei pe drumurile cu `--zone-comune` / `--fara-zone-moarte` / RAM.
Am citit raportul probei GC: la pasul 1, `pregatit aici 65934569` µs (`ciclu-auto-20261227-1244-procesorul-513.txt` r. 3) — martorul ZQ-2.

| # | Ce prezic | Cât de sigur (înainte de citire) |
|---|---|---|
| ZP-1 | Rândul probei GC pe `7ebab60` nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` (în afară de scrierea scoasă, nimic nou pe drumul discului) | probabil 90 % |
| ZP-2 | La 12 × 768 cu `--zone-comune`, `acc` e în arena urcată și nicio urcare nu cade în ea → rândul `zona acc … = 0 din urcarea arenei` | probabil 85 % |
| ZP-3 | Același lucru la 16 × 768 (`--mareste-16`) și fără `--zone-comune` | probabil 75 % |
| ZP-4 | Verificarea pe procesor nu acoperă toate scrierile în VRAM dinaintea pasului 1 (de ex. scrieri prin fereastră după urcare: `res`, 1/S, cuvântul pazei) — poate rămâne o gaură „probabil mică” | probabil 50 % |
| ZP-5 | Pasul 1 al probei: `pregatit aici` sub 1 s (ZQ-2), restul pașilor la bit cu martorul GC pe 88.001–90.539 (ZQ-1) | probabil 80 % |
| ZP-6 | `7ebab60` nu are fișierele de candidat (`cand-…`) în commit: candidatul îl scoate Laboratorul din CI; ramura `wip` nu e în `main` | probabil 70 % |
| ZP-7 | Al doilea `antrenare punct-513` rulează doar dacă lista nu se oprește de `ore-max`; cu reluarea din 88.000 nu se poate scurta rândul fără să-l schimbi | probabil 75 % |
