# PREDICTIE-40 — trecerea 42 (2026-12-27 08:13), scrisă după citirea diff-ului, înainte de modele și de rularea uneltelor

Întrebarea: OS `main` `18126e15..84701eef` (P6-636, cheia G a pazei în punct; biblioteca Cyber-GPU `b6f38fa` → `367721c`).
1. R40-1 nu e legată în `84701ee`: proba `fab92af` cerută acum pe `84701ee` e tot REFUZATĂ înainte de primul pas, iar `reparatii-5/R40-1/reparatie.diff` se aplică (cu deplasare). Cred: DA (95 %).
2. P6-636 nu adaugă nicio scriere nouă în `/disk/antrenare/`: refuzul cheii G iese înainte de orice scriere, punctul neatins. Cred: DA (90 %).
3. Cu R40-1 reparată, copia 88.000 (fără cheile pazei) e primită cu G 250 (`punct lipsa, rand 250: DA`). Cred: DA (90 %).
4. Noaptea din 117.064 cu `--garda-creste 250` e primită (punctul are `scara 16384` = plafonul, cheia G lipsă). Cred: DA (90 %).
5. `finish_folded` cu zonele sortate (`cb9f0e6`) dă exact aceleași refuzuri ca vechea buclă, și cu scutirea de la 0x708. Cred: DA (85 %).
6. `tools/verifica-rand.py` pe `84701ee` primește rândul probei (codul 0). Cred: DA (90 %).

## După (08:15)
1. DA: `row_phase_513` (`gpu_i14.rs` r. 23554) neschimbat; `git apply --check` pe `84701ee` trece (deplasare 21 de rânduri); unealta `proba` pe cererea `84701ee#2`: REFUZAT (R40-1), lista aceeași, 304 B, `4325c7b4…`.
2. DA: refuzul cheii G (`gpu_i14.rs` r. 18640) iese cu `return Ok(false)` din ramura care doar citește punctul (r. 18535–18560 scriu numai rânduri în raport). Citit de două ori.
3. DA, 4. DA: `model_t42.py` (A), din cheile reale din raportul nopții 2 (`scara 16384, garda_buni 20775, garda_refaceri 3`).
5. DA: 20.000 de încercări, 0 deosebiri (`model_t42.py` (B)).
6. DA: `verifica-rand.py` pe `84701ee`: PRIMIT, codul 0.
